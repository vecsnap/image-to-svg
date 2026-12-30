from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_conversion_size_of import (
    GetConversionSizeOf,
)
from ...models.get_conversion_size_response_200 import GetConversionSizeResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    of: GetConversionSizeOf | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_of: str | Unset = UNSET
    if not isinstance(of, Unset):
        json_of = of

    params["of"] = json_of

    json_variant: str | Unset = UNSET
    if not isinstance(variant, Unset):
        json_variant = str(variant)
    params["variant"] = json_variant

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/conversions/{id}/size".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | GetConversionSizeResponse200 | None:
    if response.status_code == 200:
        response_200 = GetConversionSizeResponse200.from_dict(response.json())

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
) -> Response[Error | GetConversionSizeResponse200]:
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
    of: GetConversionSizeOf | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Response[Error | GetConversionSizeResponse200]:
    """The drawing's size as drawn

     The size a machine file (a cut-ready SVG, a DXF, an STL or a 3MF) is made at when no `width` is
    asked: the box of what the drawing paints, its ground left out, in millimeters (at 96 pixels to the
    inch, or at the size an uploaded SVG or PDF declares). Under each background a format has (null
    where nothing is drawn under it); with `variant`, a revision's, under its edits. A download's
    `width` makes the drawing that wide, its height following this shape. With `of=lines`, the size of
    its LINES, no line's thickness counted: what `as=plot`, `as=plot-dxf` and `as=cad` are made at (a
    drawing with no lines to draw, or whose lines cannot be drawn, is refused, `file_not_makeable`, as
    they are). Made with the version; a revision's, and the lines of a version that is not single lines,
    on the first ask. No credit is spent.

    Args:
        id (UUID):
        of (GetConversionSizeOf | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetConversionSizeResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        of=of,
        variant=variant,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    of: GetConversionSizeOf | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Error | GetConversionSizeResponse200 | None:
    """The drawing's size as drawn

     The size a machine file (a cut-ready SVG, a DXF, an STL or a 3MF) is made at when no `width` is
    asked: the box of what the drawing paints, its ground left out, in millimeters (at 96 pixels to the
    inch, or at the size an uploaded SVG or PDF declares). Under each background a format has (null
    where nothing is drawn under it); with `variant`, a revision's, under its edits. A download's
    `width` makes the drawing that wide, its height following this shape. With `of=lines`, the size of
    its LINES, no line's thickness counted: what `as=plot`, `as=plot-dxf` and `as=cad` are made at (a
    drawing with no lines to draw, or whose lines cannot be drawn, is refused, `file_not_makeable`, as
    they are). Made with the version; a revision's, and the lines of a version that is not single lines,
    on the first ask. No credit is spent.

    Args:
        id (UUID):
        of (GetConversionSizeOf | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetConversionSizeResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
        of=of,
        variant=variant,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    of: GetConversionSizeOf | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Response[Error | GetConversionSizeResponse200]:
    """The drawing's size as drawn

     The size a machine file (a cut-ready SVG, a DXF, an STL or a 3MF) is made at when no `width` is
    asked: the box of what the drawing paints, its ground left out, in millimeters (at 96 pixels to the
    inch, or at the size an uploaded SVG or PDF declares). Under each background a format has (null
    where nothing is drawn under it); with `variant`, a revision's, under its edits. A download's
    `width` makes the drawing that wide, its height following this shape. With `of=lines`, the size of
    its LINES, no line's thickness counted: what `as=plot`, `as=plot-dxf` and `as=cad` are made at (a
    drawing with no lines to draw, or whose lines cannot be drawn, is refused, `file_not_makeable`, as
    they are). Made with the version; a revision's, and the lines of a version that is not single lines,
    on the first ask. No credit is spent.

    Args:
        id (UUID):
        of (GetConversionSizeOf | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetConversionSizeResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        of=of,
        variant=variant,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    of: GetConversionSizeOf | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Error | GetConversionSizeResponse200 | None:
    """The drawing's size as drawn

     The size a machine file (a cut-ready SVG, a DXF, an STL or a 3MF) is made at when no `width` is
    asked: the box of what the drawing paints, its ground left out, in millimeters (at 96 pixels to the
    inch, or at the size an uploaded SVG or PDF declares). Under each background a format has (null
    where nothing is drawn under it); with `variant`, a revision's, under its edits. A download's
    `width` makes the drawing that wide, its height following this shape. With `of=lines`, the size of
    its LINES, no line's thickness counted: what `as=plot`, `as=plot-dxf` and `as=cad` are made at (a
    drawing with no lines to draw, or whose lines cannot be drawn, is refused, `file_not_makeable`, as
    they are). Made with the version; a revision's, and the lines of a version that is not single lines,
    on the first ask. No credit is spent.

    Args:
        id (UUID):
        of (GetConversionSizeOf | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetConversionSizeResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            of=of,
            variant=variant,
        )
    ).parsed
