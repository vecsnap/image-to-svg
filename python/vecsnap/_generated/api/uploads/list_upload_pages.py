from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_upload_pages_response_200 import ListUploadPagesResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    input_key: str,
    first: int | Unset = 1,
    count: int | Unset = 6,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["inputKey"] = input_key

    params["first"] = first

    params["count"] = count

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/uploads/pages",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ListUploadPagesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListUploadPagesResponse200.from_dict(response.json())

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
) -> Response[Error | ListUploadPagesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    input_key: str,
    first: int | Unset = 1,
    count: int | Unset = 6,
) -> Response[Error | ListUploadPagesResponse200]:
    """List a PDF upload's pages

     How many pages an uploaded PDF has, and a small picture of each page in one window of them, to
    choose the page a conversion draws (POST /conversions `page`). The upload must be the caller's.
    Nothing is kept: the pictures come back in the answer, at most 12 at a time.

    Args:
        input_key (str):
        first (int | Unset):  Default: 1.
        count (int | Unset):  Default: 6.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListUploadPagesResponse200]
    """

    kwargs = _get_kwargs(
        input_key=input_key,
        first=first,
        count=count,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    input_key: str,
    first: int | Unset = 1,
    count: int | Unset = 6,
) -> Error | ListUploadPagesResponse200 | None:
    """List a PDF upload's pages

     How many pages an uploaded PDF has, and a small picture of each page in one window of them, to
    choose the page a conversion draws (POST /conversions `page`). The upload must be the caller's.
    Nothing is kept: the pictures come back in the answer, at most 12 at a time.

    Args:
        input_key (str):
        first (int | Unset):  Default: 1.
        count (int | Unset):  Default: 6.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListUploadPagesResponse200
    """

    return sync_detailed(
        client=client,
        input_key=input_key,
        first=first,
        count=count,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    input_key: str,
    first: int | Unset = 1,
    count: int | Unset = 6,
) -> Response[Error | ListUploadPagesResponse200]:
    """List a PDF upload's pages

     How many pages an uploaded PDF has, and a small picture of each page in one window of them, to
    choose the page a conversion draws (POST /conversions `page`). The upload must be the caller's.
    Nothing is kept: the pictures come back in the answer, at most 12 at a time.

    Args:
        input_key (str):
        first (int | Unset):  Default: 1.
        count (int | Unset):  Default: 6.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListUploadPagesResponse200]
    """

    kwargs = _get_kwargs(
        input_key=input_key,
        first=first,
        count=count,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    input_key: str,
    first: int | Unset = 1,
    count: int | Unset = 6,
) -> Error | ListUploadPagesResponse200 | None:
    """List a PDF upload's pages

     How many pages an uploaded PDF has, and a small picture of each page in one window of them, to
    choose the page a conversion draws (POST /conversions `page`). The upload must be the caller's.
    Nothing is kept: the pictures come back in the answer, at most 12 at a time.

    Args:
        input_key (str):
        first (int | Unset):  Default: 1.
        count (int | Unset):  Default: 6.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListUploadPagesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            input_key=input_key,
            first=first,
            count=count,
        )
    ).parsed
