from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.image_list import ImageList
from ...models.list_images_deleted import ListImagesDeleted
from ...models.list_images_filter import ListImagesFilter
from ...models.list_images_sort import ListImagesSort
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    filter_: ListImagesFilter | Unset = "all",
    sort: ListImagesSort | Unset = "newest",
    q: str | Unset = UNSET,
    deleted: ListImagesDeleted | Unset = UNSET,
    limit: int | Unset = 60,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_filter_: str | Unset = UNSET
    if not isinstance(filter_, Unset):
        json_filter_ = filter_

    params["filter"] = json_filter_

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params["q"] = q

    json_deleted: str | Unset = UNSET
    if not isinstance(deleted, Unset):
        json_deleted = deleted

    params["deleted"] = json_deleted

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/images",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ImageList | None:
    if response.status_code == 200:
        response_200 = ImageList.from_dict(response.json())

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
) -> Response[Error | ImageList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    filter_: ListImagesFilter | Unset = "all",
    sort: ListImagesSort | Unset = "newest",
    q: str | Unset = UNSET,
    deleted: ListImagesDeleted | Unset = UNSET,
    limit: int | Unset = 60,
    cursor: str | Unset = UNSET,
) -> Response[Error | ImageList]:
    """List images

     The caller's library, one entry per image, a page at a time: an image's versions are never cut at a
    page's edge. Pass a page's `nextCursor` back as `cursor`. `deleted=true` lists Recently deleted
    (newest deletion first).

    Args:
        filter_ (ListImagesFilter | Unset):  Default: 'all'.
        sort (ListImagesSort | Unset):  Default: 'newest'.
        q (str | Unset):
        deleted (ListImagesDeleted | Unset):
        limit (int | Unset):  Default: 60.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImageList]
    """

    kwargs = _get_kwargs(
        filter_=filter_,
        sort=sort,
        q=q,
        deleted=deleted,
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
    filter_: ListImagesFilter | Unset = "all",
    sort: ListImagesSort | Unset = "newest",
    q: str | Unset = UNSET,
    deleted: ListImagesDeleted | Unset = UNSET,
    limit: int | Unset = 60,
    cursor: str | Unset = UNSET,
) -> Error | ImageList | None:
    """List images

     The caller's library, one entry per image, a page at a time: an image's versions are never cut at a
    page's edge. Pass a page's `nextCursor` back as `cursor`. `deleted=true` lists Recently deleted
    (newest deletion first).

    Args:
        filter_ (ListImagesFilter | Unset):  Default: 'all'.
        sort (ListImagesSort | Unset):  Default: 'newest'.
        q (str | Unset):
        deleted (ListImagesDeleted | Unset):
        limit (int | Unset):  Default: 60.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImageList
    """

    return sync_detailed(
        client=client,
        filter_=filter_,
        sort=sort,
        q=q,
        deleted=deleted,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    filter_: ListImagesFilter | Unset = "all",
    sort: ListImagesSort | Unset = "newest",
    q: str | Unset = UNSET,
    deleted: ListImagesDeleted | Unset = UNSET,
    limit: int | Unset = 60,
    cursor: str | Unset = UNSET,
) -> Response[Error | ImageList]:
    """List images

     The caller's library, one entry per image, a page at a time: an image's versions are never cut at a
    page's edge. Pass a page's `nextCursor` back as `cursor`. `deleted=true` lists Recently deleted
    (newest deletion first).

    Args:
        filter_ (ListImagesFilter | Unset):  Default: 'all'.
        sort (ListImagesSort | Unset):  Default: 'newest'.
        q (str | Unset):
        deleted (ListImagesDeleted | Unset):
        limit (int | Unset):  Default: 60.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImageList]
    """

    kwargs = _get_kwargs(
        filter_=filter_,
        sort=sort,
        q=q,
        deleted=deleted,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    filter_: ListImagesFilter | Unset = "all",
    sort: ListImagesSort | Unset = "newest",
    q: str | Unset = UNSET,
    deleted: ListImagesDeleted | Unset = UNSET,
    limit: int | Unset = 60,
    cursor: str | Unset = UNSET,
) -> Error | ImageList | None:
    """List images

     The caller's library, one entry per image, a page at a time: an image's versions are never cut at a
    page's edge. Pass a page's `nextCursor` back as `cursor`. `deleted=true` lists Recently deleted
    (newest deletion first).

    Args:
        filter_ (ListImagesFilter | Unset):  Default: 'all'.
        sort (ListImagesSort | Unset):  Default: 'newest'.
        q (str | Unset):
        deleted (ListImagesDeleted | Unset):
        limit (int | Unset):  Default: 60.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImageList
    """

    return (
        await asyncio_detailed(
            client=client,
            filter_=filter_,
            sort=sort,
            q=q,
            deleted=deleted,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
