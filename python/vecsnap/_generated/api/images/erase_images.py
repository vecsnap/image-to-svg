from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.erase_images_body import EraseImagesBody
from ...models.erase_images_response_200 import EraseImagesResponse200
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: EraseImagesBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/images/erase",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EraseImagesResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = EraseImagesResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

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
) -> Response[EraseImagesResponse200 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: EraseImagesBody,
) -> Response[EraseImagesResponse200 | Error]:
    """Erase images now

     With `{ ids }`: those images, in ONE transaction, each one's outcome said back: `erased`,
    `not_deleted` (it is in the library: only Recently deleted is erased now), `not_found`. With `{ all:
    true }`: every image in Recently deleted ("Erase all now"); "all" is said, never inferred. Exactly
    one of the two. Versions erased are gone for good, their files deleted.

    Args:
        body (EraseImagesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EraseImagesResponse200 | Error]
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
    body: EraseImagesBody,
) -> EraseImagesResponse200 | Error | None:
    """Erase images now

     With `{ ids }`: those images, in ONE transaction, each one's outcome said back: `erased`,
    `not_deleted` (it is in the library: only Recently deleted is erased now), `not_found`. With `{ all:
    true }`: every image in Recently deleted ("Erase all now"); "all" is said, never inferred. Exactly
    one of the two. Versions erased are gone for good, their files deleted.

    Args:
        body (EraseImagesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EraseImagesResponse200 | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: EraseImagesBody,
) -> Response[EraseImagesResponse200 | Error]:
    """Erase images now

     With `{ ids }`: those images, in ONE transaction, each one's outcome said back: `erased`,
    `not_deleted` (it is in the library: only Recently deleted is erased now), `not_found`. With `{ all:
    true }`: every image in Recently deleted ("Erase all now"); "all" is said, never inferred. Exactly
    one of the two. Versions erased are gone for good, their files deleted.

    Args:
        body (EraseImagesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EraseImagesResponse200 | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: EraseImagesBody,
) -> EraseImagesResponse200 | Error | None:
    """Erase images now

     With `{ ids }`: those images, in ONE transaction, each one's outcome said back: `erased`,
    `not_deleted` (it is in the library: only Recently deleted is erased now), `not_found`. With `{ all:
    true }`: every image in Recently deleted ("Erase all now"); "all" is said, never inferred. Exactly
    one of the two. Versions erased are gone for good, their files deleted.

    Args:
        body (EraseImagesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EraseImagesResponse200 | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
