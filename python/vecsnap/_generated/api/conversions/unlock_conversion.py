from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.unlock_conversion_response_200 import UnlockConversionResponse200
from ...types import Response


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/conversions/{id}/unlock".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | UnlockConversionResponse200 | None:
    if response.status_code == 200:
        response_200 = UnlockConversionResponse200.from_dict(response.json())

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
) -> Response[Error | UnlockConversionResponse200]:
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
) -> Response[Error | UnlockConversionResponse200]:
    """Unlock a conversion's image

     1 credit, at most once per image (the same uploaded bytes in this account). After it every result of
    the image downloads in every format and every re-run of it is free. A repeat, or a conversion of an
    image already unlocked, spends nothing (`spent: 0`), so a retry is safe. A POST, never folded into
    the download: a GET that spends a credit is a GET a link previewer spends.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UnlockConversionResponse200]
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
) -> Error | UnlockConversionResponse200 | None:
    """Unlock a conversion's image

     1 credit, at most once per image (the same uploaded bytes in this account). After it every result of
    the image downloads in every format and every re-run of it is free. A repeat, or a conversion of an
    image already unlocked, spends nothing (`spent: 0`), so a retry is safe. A POST, never folded into
    the download: a GET that spends a credit is a GET a link previewer spends.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UnlockConversionResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Error | UnlockConversionResponse200]:
    """Unlock a conversion's image

     1 credit, at most once per image (the same uploaded bytes in this account). After it every result of
    the image downloads in every format and every re-run of it is free. A repeat, or a conversion of an
    image already unlocked, spends nothing (`spent: 0`), so a retry is safe. A POST, never folded into
    the download: a GET that spends a credit is a GET a link previewer spends.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UnlockConversionResponse200]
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
) -> Error | UnlockConversionResponse200 | None:
    """Unlock a conversion's image

     1 credit, at most once per image (the same uploaded bytes in this account). After it every result of
    the image downloads in every format and every re-run of it is free. A repeat, or a conversion of an
    image already unlocked, spends nothing (`spent: 0`), so a retry is safe. A POST, never folded into
    the download: a GET that spends a credit is a GET a link previewer spends.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UnlockConversionResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
