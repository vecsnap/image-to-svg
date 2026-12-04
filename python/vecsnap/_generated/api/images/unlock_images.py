from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.unlock_images_body import UnlockImagesBody
from ...models.unlock_images_response_200 import UnlockImagesResponse200
from ...types import Response


def _get_kwargs(
    *,
    body: UnlockImagesBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/images/unlock",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | UnlockImagesResponse200 | None:
    if response.status_code == 200:
        response_200 = UnlockImagesResponse200.from_dict(response.json())

        return response_200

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
) -> Response[Error | UnlockImagesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: UnlockImagesBody,
) -> Response[Error | UnlockImagesResponse200]:
    """Unlock several images

     1 credit per image not yet unlocked, in ONE transaction: all or nothing. A short balance unlocks
    none (402); so does an image with no finished result (409 `not_ready`) or whose hold is still
    running (409 `unlock_pending`). An image already unlocked spends nothing, so a retry is safe.

    Args:
        body (UnlockImagesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UnlockImagesResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: UnlockImagesBody,
) -> Error | UnlockImagesResponse200 | None:
    """Unlock several images

     1 credit per image not yet unlocked, in ONE transaction: all or nothing. A short balance unlocks
    none (402); so does an image with no finished result (409 `not_ready`) or whose hold is still
    running (409 `unlock_pending`). An image already unlocked spends nothing, so a retry is safe.

    Args:
        body (UnlockImagesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UnlockImagesResponse200
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: UnlockImagesBody,
) -> Response[Error | UnlockImagesResponse200]:
    """Unlock several images

     1 credit per image not yet unlocked, in ONE transaction: all or nothing. A short balance unlocks
    none (402); so does an image with no finished result (409 `not_ready`) or whose hold is still
    running (409 `unlock_pending`). An image already unlocked spends nothing, so a retry is safe.

    Args:
        body (UnlockImagesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UnlockImagesResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: UnlockImagesBody,
) -> Error | UnlockImagesResponse200 | None:
    """Unlock several images

     1 credit per image not yet unlocked, in ONE transaction: all or nothing. A short balance unlocks
    none (402); so does an image with no finished result (409 `not_ready`) or whose hold is still
    running (409 `unlock_pending`). An image already unlocked spends nothing, so a retry is safe.

    Args:
        body (UnlockImagesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UnlockImagesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
