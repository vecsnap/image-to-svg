from typing import Literal

WebhookEventType = Literal[
    "conversion.completed", "conversion.expired", "conversion.failed"
]

WEBHOOK_EVENT_TYPE_VALUES: set[WebhookEventType] = {
    "conversion.completed",
    "conversion.expired",
    "conversion.failed",
}


def check_webhook_event_type(value: str) -> WebhookEventType:
    if value in WEBHOOK_EVENT_TYPE_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {WEBHOOK_EVENT_TYPE_VALUES!r}"
    )
