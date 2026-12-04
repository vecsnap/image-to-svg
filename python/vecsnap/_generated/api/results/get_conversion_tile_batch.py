from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_conversion_tile_batch_body import GetConversionTileBatchBody
from ...models.get_conversion_tile_batch_response_200 import (
    GetConversionTileBatchResponse200,
)
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: GetConversionTileBatchBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/conversions/{id}/tiles/batch".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | GetConversionTileBatchResponse200 | None:
    if response.status_code == 200:
        response_200 = GetConversionTileBatchResponse200.from_dict(response.json())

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | GetConversionTileBatchResponse200]:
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
    body: GetConversionTileBatchBody,
) -> Response[Error | GetConversionTileBatchResponse200]:
    """Tiles of several layers at once

     The tiles of every layer one view shows (the picture, its Shapes ID picture, the outline), in one
    request: each ask is POST /conversions/{id}/tiles's, answered in the same order. At most 24 tiles in
    all, of one revision (`variant`) and one preview count (`palette`) at most; ask another's apart; it
    succeeds or fails whole. One request at a time per account makes files: another meanwhile waits its
    turn (up to 15 s), then, or with 8 already waiting, is refused with 429 `derive_busy` (nothing done;
    ask again after Retry-After).

    Args:
        id (UUID):
        body (GetConversionTileBatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetConversionTileBatchResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: GetConversionTileBatchBody,
) -> Error | GetConversionTileBatchResponse200 | None:
    """Tiles of several layers at once

     The tiles of every layer one view shows (the picture, its Shapes ID picture, the outline), in one
    request: each ask is POST /conversions/{id}/tiles's, answered in the same order. At most 24 tiles in
    all, of one revision (`variant`) and one preview count (`palette`) at most; ask another's apart; it
    succeeds or fails whole. One request at a time per account makes files: another meanwhile waits its
    turn (up to 15 s), then, or with 8 already waiting, is refused with 429 `derive_busy` (nothing done;
    ask again after Retry-After).

    Args:
        id (UUID):
        body (GetConversionTileBatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetConversionTileBatchResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: GetConversionTileBatchBody,
) -> Response[Error | GetConversionTileBatchResponse200]:
    """Tiles of several layers at once

     The tiles of every layer one view shows (the picture, its Shapes ID picture, the outline), in one
    request: each ask is POST /conversions/{id}/tiles's, answered in the same order. At most 24 tiles in
    all, of one revision (`variant`) and one preview count (`palette`) at most; ask another's apart; it
    succeeds or fails whole. One request at a time per account makes files: another meanwhile waits its
    turn (up to 15 s), then, or with 8 already waiting, is refused with 429 `derive_busy` (nothing done;
    ask again after Retry-After).

    Args:
        id (UUID):
        body (GetConversionTileBatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetConversionTileBatchResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: GetConversionTileBatchBody,
) -> Error | GetConversionTileBatchResponse200 | None:
    """Tiles of several layers at once

     The tiles of every layer one view shows (the picture, its Shapes ID picture, the outline), in one
    request: each ask is POST /conversions/{id}/tiles's, answered in the same order. At most 24 tiles in
    all, of one revision (`variant`) and one preview count (`palette`) at most; ask another's apart; it
    succeeds or fails whole. One request at a time per account makes files: another meanwhile waits its
    turn (up to 15 s), then, or with 8 already waiting, is refused with 429 `derive_busy` (nothing done;
    ask again after Retry-After).

    Args:
        id (UUID):
        body (GetConversionTileBatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetConversionTileBatchResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
