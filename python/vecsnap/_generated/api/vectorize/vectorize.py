from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.conversion import Conversion
from ...models.error import Error
from ...models.vectorize_files_body import VectorizeFilesBody
from ...models.vectorize_json_body import VectorizeJsonBody
from ...models.vectorized import Vectorized
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: VectorizeJsonBody | VectorizeFilesBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    accept: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    if not isinstance(accept, Unset):
        headers["Accept"] = accept

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/vectorize",
    }

    if isinstance(body, VectorizeJsonBody):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, VectorizeFilesBody):
        _kwargs["files"] = body.to_multipart()

        headers["Content-Type"] = "multipart/form-data; boundary=+++"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | Conversion | Error | Vectorized | None:
    if response.status_code == 200:
        response_200 = Vectorized.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = Conversion.from_dict(response.json())

        return response_202

    if response.status_code == 303:
        response_303 = cast(Any, None)
        return response_303

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = Error.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | Conversion | Error | Vectorized]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: VectorizeJsonBody | VectorizeFilesBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    accept: str | Unset = UNSET,
) -> Response[Any | Conversion | Error | Vectorized]:
    """Vectorize an image

     Converts one image and hands you its SVG in the same request. Send exactly one of `file`
    (multipart), `url` or `inputKey`. If it finishes within `wait` seconds the answer is 200 with the
    result and its files; otherwise 202 with the conversion, which finishes on its own (`Location` names
    it: read it, stream its events, or await your webhook). Every client MUST handle the 202: most
    images take seconds, a few take minutes. It UNLOCKS unless `unlock` is false: 1 credit per image,
    held now and refunded if the conversion fails; an image already unlocked costs nothing again. Past
    your limit of conversions at once it waits its turn instead of refusing. Test keys: free (the sample
    result). With `Accept: image/svg+xml` a finished conversion answers 303 to the web file itself.

    Args:
        idempotency_key (str | Unset):
        accept (str | Unset):
        body (VectorizeJsonBody):
        body (VectorizeFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Conversion | Error | Vectorized]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        accept=accept,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: VectorizeJsonBody | VectorizeFilesBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    accept: str | Unset = UNSET,
) -> Any | Conversion | Error | Vectorized | None:
    """Vectorize an image

     Converts one image and hands you its SVG in the same request. Send exactly one of `file`
    (multipart), `url` or `inputKey`. If it finishes within `wait` seconds the answer is 200 with the
    result and its files; otherwise 202 with the conversion, which finishes on its own (`Location` names
    it: read it, stream its events, or await your webhook). Every client MUST handle the 202: most
    images take seconds, a few take minutes. It UNLOCKS unless `unlock` is false: 1 credit per image,
    held now and refunded if the conversion fails; an image already unlocked costs nothing again. Past
    your limit of conversions at once it waits its turn instead of refusing. Test keys: free (the sample
    result). With `Accept: image/svg+xml` a finished conversion answers 303 to the web file itself.

    Args:
        idempotency_key (str | Unset):
        accept (str | Unset):
        body (VectorizeJsonBody):
        body (VectorizeFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Conversion | Error | Vectorized
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        accept=accept,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: VectorizeJsonBody | VectorizeFilesBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    accept: str | Unset = UNSET,
) -> Response[Any | Conversion | Error | Vectorized]:
    """Vectorize an image

     Converts one image and hands you its SVG in the same request. Send exactly one of `file`
    (multipart), `url` or `inputKey`. If it finishes within `wait` seconds the answer is 200 with the
    result and its files; otherwise 202 with the conversion, which finishes on its own (`Location` names
    it: read it, stream its events, or await your webhook). Every client MUST handle the 202: most
    images take seconds, a few take minutes. It UNLOCKS unless `unlock` is false: 1 credit per image,
    held now and refunded if the conversion fails; an image already unlocked costs nothing again. Past
    your limit of conversions at once it waits its turn instead of refusing. Test keys: free (the sample
    result). With `Accept: image/svg+xml` a finished conversion answers 303 to the web file itself.

    Args:
        idempotency_key (str | Unset):
        accept (str | Unset):
        body (VectorizeJsonBody):
        body (VectorizeFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Conversion | Error | Vectorized]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
        accept=accept,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: VectorizeJsonBody | VectorizeFilesBody | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
    accept: str | Unset = UNSET,
) -> Any | Conversion | Error | Vectorized | None:
    """Vectorize an image

     Converts one image and hands you its SVG in the same request. Send exactly one of `file`
    (multipart), `url` or `inputKey`. If it finishes within `wait` seconds the answer is 200 with the
    result and its files; otherwise 202 with the conversion, which finishes on its own (`Location` names
    it: read it, stream its events, or await your webhook). Every client MUST handle the 202: most
    images take seconds, a few take minutes. It UNLOCKS unless `unlock` is false: 1 credit per image,
    held now and refunded if the conversion fails; an image already unlocked costs nothing again. Past
    your limit of conversions at once it waits its turn instead of refusing. Test keys: free (the sample
    result). With `Accept: image/svg+xml` a finished conversion answers 303 to the web file itself.

    Args:
        idempotency_key (str | Unset):
        accept (str | Unset):
        body (VectorizeJsonBody):
        body (VectorizeFilesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Conversion | Error | Vectorized
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            accept=accept,
        )
    ).parsed
