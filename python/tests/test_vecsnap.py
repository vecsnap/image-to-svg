"""``vecsnap`` on a fake transport — what the hand-written layer adds: ``vectorize`` waits through a 202 and asks again
with the same idempotency key, a refusal is a ``VecSnapError``, a webhook is checked by the Standard's own known answer."""
import json

import httpx
import pytest

from vecsnap import VecSnap, VecSnapError, WebhookVerificationError, sign_webhook, verify_webhook

VECTORIZED = {"object": "conversion", "id": "c1", "status": "completed", "files": {"web": "https://files.example/web.svg"}}


def client(answers):
    calls = []

    def handle(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        return answers.pop(0)(request)

    vecsnap = VecSnap(api_key="vs_test_x", base_url="https://api.example/v1", http=httpx.Client(transport=httpx.MockTransport(handle)))
    return vecsnap, calls


def answer(status, body, headers=None):
    return lambda request: httpx.Response(status, json=body, headers=headers or {})


def test_a_file_goes_as_the_form_with_the_key_and_an_idempotency_key():
    vecsnap, calls = client([answer(200, VECTORIZED)])
    assert vecsnap.vectorize(file=b"png", filename="logo.png", options={"maxColors": 4})["files"]["web"]
    request = calls[0]
    assert request.url == "https://api.example/v1/vectorize"
    assert request.headers["authorization"] == "Bearer vs_test_x"
    assert len(request.headers["idempotency-key"]) == 36
    body = request.read().decode()
    assert 'filename="logo.png"' in body and '{"maxColors": 4}' in body


def test_it_waits_through_a_202_then_asks_each_format_for_its_link(monkeypatch):
    monkeypatch.setattr("time.sleep", lambda s: None)
    processing = {"object": "conversion", "id": "c1", "status": "processing"}
    done = {**processing, "status": "completed", "unlocked": True, "result": {"formats": [{"id": "web"}]}}
    vecsnap, calls = client([
        answer(202, processing),
        answer(429, {"error": {"code": "rate_limited", "message": "slow"}}, {"retry-after": "1"}),
        answer(200, done),
        answer(200, {"url": "https://files.example/web.svg", "expiresIn": 3600}),
    ])
    result = vecsnap.vectorize(url="https://example.com/logo.png")
    assert result["files"] == {"web": "https://files.example/web.svg"}
    assert [f"{c.method} {c.url.path}" for c in calls] == ["POST /v1/vectorize", "GET /v1/conversions/c1", "GET /v1/conversions/c1", "GET /v1/conversions/c1/download"]


def test_a_failure_past_the_202_names_the_conversion_and_the_key(monkeypatch):
    monkeypatch.setattr("time.sleep", lambda s: None)
    vecsnap, _ = client([answer(202, {"object": "conversion", "id": "c1", "status": "processing"})])
    with pytest.raises(VecSnapError) as raised:
        vecsnap.vectorize(input_key="inputs/x.png", idempotency_key="my-key", timeout_seconds=0)
    assert (raised.value.code, raised.value.conversion_id, raised.value.idempotency_key) == ("timeout", "c1", "my-key")


def test_a_refusal_is_a_vecsnap_error_with_its_code():
    vecsnap, _ = client([answer(402, {"error": {"code": "insufficient_credits", "message": "buy credits", "requestId": "req_1"}})])
    with pytest.raises(VecSnapError) as raised:
        vecsnap.vectorize(input_key="inputs/x.png")
    assert (raised.value.code, raised.value.status, raised.value.request_id) == ("insufficient_credits", 402, "req_1")
    with pytest.raises(VecSnapError):
        vecsnap.vectorize()


# standard-webhooks `libraries/python/tests/test_webhooks.py` `test_sign_function` — the specification's own vector.
SECRET, ID, AT, BODY = "whsec_MfKQ9r8GKYqrTwjUPD8ILPZIo2LaLaSw", "msg_p5jXN8AQM9LWM0D4loKWxJek", 1614265330, '{"test": 2432232314}'


def test_webhooks_known_answer_and_refusals():
    assert sign_webhook(BODY, SECRET, ID, AT) == "v1,g0hM9SsE+OTPJTGt/tmIKtSyZlE3uFJELVlNIOLJ1OE="
    headers = {"Webhook-Id": ID, "webhook-timestamp": str(AT), "webhook-signature": "v1,AAAA v1,g0hM9SsE+OTPJTGt/tmIKtSyZlE3uFJELVlNIOLJ1OE="}
    assert verify_webhook(BODY, headers, SECRET, now=AT) == {"test": 2432232314}
    for body, now, reason in [(BODY + " ", AT, "bad_signature"), (BODY, AT + 301, "stale")]:
        with pytest.raises(WebhookVerificationError) as raised:
            verify_webhook(body, headers, SECRET, now=now)
        assert raised.value.reason == reason
