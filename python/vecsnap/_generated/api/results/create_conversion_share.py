from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_conversion_share_response_200 import (
    CreateConversionShareResponse200,
)
from ...models.create_conversion_share_response_201 import (
    CreateConversionShareResponse201,
)
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/conversions/{id}/share".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CreateConversionShareResponse200 | CreateConversionShareResponse201 | Error | None:
    if response.status_code == 200:
        response_200 = CreateConversionShareResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = CreateConversionShareResponse201.from_dict(response.json())

        return response_201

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
) -> Response[
    CreateConversionShareResponse200 | CreateConversionShareResponse201 | Error
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[
    CreateConversionShareResponse200 | CreateConversionShareResponse201 | Error
]:
    """Share a result

     A public link where anyone downloads this result's SVG free, with no account. Only once its image is
    unlocked (or for a Clean, whose files are free): before, 402 `unlock_required`, and nothing is
    spent. One live link per result: asked again, the same link (200).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateConversionShareResponse200 | CreateConversionShareResponse201 | Error]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> CreateConversionShareResponse200 | CreateConversionShareResponse201 | Error | None:
    """Share a result

     A public link where anyone downloads this result's SVG free, with no account. Only once its image is
    unlocked (or for a Clean, whose files are free): before, 402 `unlock_required`, and nothing is
    spent. One live link per result: asked again, the same link (200).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateConversionShareResponse200 | CreateConversionShareResponse201 | Error
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[
    CreateConversionShareResponse200 | CreateConversionShareResponse201 | Error
]:
    """Share a result

     A public link where anyone downloads this result's SVG free, with no account. Only once its image is
    unlocked (or for a Clean, whose files are free): before, 402 `unlock_required`, and nothing is
    spent. One live link per result: asked again, the same link (200).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateConversionShareResponse200 | CreateConversionShareResponse201 | Error]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> CreateConversionShareResponse200 | CreateConversionShareResponse201 | Error | None:
    """Share a result

     A public link where anyone downloads this result's SVG free, with no account. Only once its image is
    unlocked (or for a Clean, whose files are free): before, 402 `unlock_required`, and nothing is
    spent. One live link per result: asked again, the same link (200).

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateConversionShareResponse200 | CreateConversionShareResponse201 | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
