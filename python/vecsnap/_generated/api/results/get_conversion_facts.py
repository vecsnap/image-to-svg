from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_conversion_facts_response_200 import GetConversionFactsResponse200
from ...types import Response


def _get_kwargs(
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/conversions/{id}/facts".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | GetConversionFactsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetConversionFactsResponse200.from_dict(response.json())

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
) -> Response[Error | GetConversionFactsResponse200]:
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
) -> Response[Error | GetConversionFactsResponse200]:
    """The result's facts

     Every tier: the engine's facts of the default file, in the ENGINE's names (the same object the
    site's examples show): the counts a layers panel would sum (anchor points, paths, circles,
    rectangles, rings, strokes, repeats, elements, the words kept as text) and every color the file
    draws with what it paints and its share of the frame. `lane`: whether the upload looks like what
    VecSnap is built for (`in`: logos, icons, illustrations) or like a photograph (`photo`), read by the
    engine before converting; null when not read (a result converted before it). `lineArt`: whether the
    drawing is made of lines, so a single-line version may suit it. `plot`: a single-line version's
    figures for a machine.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetConversionFactsResponse200]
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
) -> Error | GetConversionFactsResponse200 | None:
    """The result's facts

     Every tier: the engine's facts of the default file, in the ENGINE's names (the same object the
    site's examples show): the counts a layers panel would sum (anchor points, paths, circles,
    rectangles, rings, strokes, repeats, elements, the words kept as text) and every color the file
    draws with what it paints and its share of the frame. `lane`: whether the upload looks like what
    VecSnap is built for (`in`: logos, icons, illustrations) or like a photograph (`photo`), read by the
    engine before converting; null when not read (a result converted before it). `lineArt`: whether the
    drawing is made of lines, so a single-line version may suit it. `plot`: a single-line version's
    figures for a machine.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetConversionFactsResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Error | GetConversionFactsResponse200]:
    """The result's facts

     Every tier: the engine's facts of the default file, in the ENGINE's names (the same object the
    site's examples show): the counts a layers panel would sum (anchor points, paths, circles,
    rectangles, rings, strokes, repeats, elements, the words kept as text) and every color the file
    draws with what it paints and its share of the frame. `lane`: whether the upload looks like what
    VecSnap is built for (`in`: logos, icons, illustrations) or like a photograph (`photo`), read by the
    engine before converting; null when not read (a result converted before it). `lineArt`: whether the
    drawing is made of lines, so a single-line version may suit it. `plot`: a single-line version's
    figures for a machine.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetConversionFactsResponse200]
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
) -> Error | GetConversionFactsResponse200 | None:
    """The result's facts

     Every tier: the engine's facts of the default file, in the ENGINE's names (the same object the
    site's examples show): the counts a layers panel would sum (anchor points, paths, circles,
    rectangles, rings, strokes, repeats, elements, the words kept as text) and every color the file
    draws with what it paints and its share of the frame. `lane`: whether the upload looks like what
    VecSnap is built for (`in`: logos, icons, illustrations) or like a photograph (`photo`), read by the
    engine before converting; null when not read (a result converted before it). `lineArt`: whether the
    drawing is made of lines, so a single-line version may suit it. `plot`: a single-line version's
    figures for a machine.

    Args:
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetConversionFactsResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
