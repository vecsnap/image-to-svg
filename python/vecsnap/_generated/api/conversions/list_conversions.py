from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_conversions_live import (
    ListConversionsLive,
)
from ...models.list_conversions_response_200 import ListConversionsResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    live: ListConversionsLive | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_live: str | Unset = UNSET
    if not isinstance(live, Unset):
        json_live = live

    params["live"] = json_live

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/conversions",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ListConversionsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListConversionsResponse200.from_dict(response.json())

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
) -> Response[Error | ListConversionsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    live: ListConversionsLive | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
) -> Response[Error | ListConversionsResponse200]:
    """List conversions

     The caller's conversions, newest first, a page at a time: pass a page's `nextCursor` back as
    `cursor`. With `live=true`, only the LIVE ones (waiting, queued, processing), oldest first: the
    queue as the server holds it, in one page (`limit` and `cursor` are then refused).

    Args:
        live (ListConversionsLive | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListConversionsResponse200]
    """

    kwargs = _get_kwargs(
        live=live,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    live: ListConversionsLive | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
) -> Error | ListConversionsResponse200 | None:
    """List conversions

     The caller's conversions, newest first, a page at a time: pass a page's `nextCursor` back as
    `cursor`. With `live=true`, only the LIVE ones (waiting, queued, processing), oldest first: the
    queue as the server holds it, in one page (`limit` and `cursor` are then refused).

    Args:
        live (ListConversionsLive | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListConversionsResponse200
    """

    return sync_detailed(
        client=client,
        live=live,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    live: ListConversionsLive | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
) -> Response[Error | ListConversionsResponse200]:
    """List conversions

     The caller's conversions, newest first, a page at a time: pass a page's `nextCursor` back as
    `cursor`. With `live=true`, only the LIVE ones (waiting, queued, processing), oldest first: the
    queue as the server holds it, in one page (`limit` and `cursor` are then refused).

    Args:
        live (ListConversionsLive | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListConversionsResponse200]
    """

    kwargs = _get_kwargs(
        live=live,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    live: ListConversionsLive | Unset = UNSET,
    limit: int | Unset = 20,
    cursor: str | Unset = UNSET,
) -> Error | ListConversionsResponse200 | None:
    """List conversions

     The caller's conversions, newest first, a page at a time: pass a page's `nextCursor` back as
    `cursor`. With `live=true`, only the LIVE ones (waiting, queued, processing), oldest first: the
    queue as the server holds it, in one page (`limit` and `cursor` are then refused).

    Args:
        live (ListConversionsLive | Unset):
        limit (int | Unset):  Default: 20.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListConversionsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            live=live,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
