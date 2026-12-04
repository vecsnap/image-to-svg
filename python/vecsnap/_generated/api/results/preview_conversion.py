from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.preview_conversion_layer import (
    PreviewConversionLayer,
)
from ...models.preview_conversion_response_200 import PreviewConversionResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    format_: str | Unset = UNSET,
    layer: PreviewConversionLayer | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["format"] = format_

    json_layer: str | Unset = UNSET
    if not isinstance(layer, Unset):
        json_layer = layer

    params["layer"] = json_layer

    json_variant: str | Unset = UNSET
    if not isinstance(variant, Unset):
        json_variant = str(variant)
    params["variant"] = json_variant

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/conversions/{id}/preview".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PreviewConversionResponse200 | None:
    if response.status_code == 200:
        response_200 = PreviewConversionResponse200.from_dict(response.json())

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
) -> Response[Error | PreviewConversionResponse200]:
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
    format_: str | Unset = UNSET,
    layer: PreviewConversionLayer | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Response[Error | PreviewConversionResponse200]:
    """Preview the result

     A short-lived URL for a web file's rendered PNG, on EVERY tier: the free tier is the product demo, a
    full-quality conversion, this preview and its figures, with the SVG withheld. Served inline (a PNG
    is inert). `format` names a web file of `result.formats` that is not `currentColor` (its background
    kept or dropped); absent, the web default's. 2048 px on its long side, at the drawing's own aspect.
    `layer=outline`: the anchor-point view at the same size, lying exactly on it (black hairlines and
    squares on transparency). `layer=plot`: what a machine draws at the same size, in one ink; with
    `variant`, under its edits and colors, as its file downloads, with that drawing's figures in `plot`.
    `layer=cut`: the CUT-READY picture of the DESIGN file `format` names (a design file of outlines:
    what a cutter's blade follows), a revision's too.

    Args:
        id (UUID):
        format_ (str | Unset):
        layer (PreviewConversionLayer | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PreviewConversionResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        format_=format_,
        layer=layer,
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
    format_: str | Unset = UNSET,
    layer: PreviewConversionLayer | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Error | PreviewConversionResponse200 | None:
    """Preview the result

     A short-lived URL for a web file's rendered PNG, on EVERY tier: the free tier is the product demo, a
    full-quality conversion, this preview and its figures, with the SVG withheld. Served inline (a PNG
    is inert). `format` names a web file of `result.formats` that is not `currentColor` (its background
    kept or dropped); absent, the web default's. 2048 px on its long side, at the drawing's own aspect.
    `layer=outline`: the anchor-point view at the same size, lying exactly on it (black hairlines and
    squares on transparency). `layer=plot`: what a machine draws at the same size, in one ink; with
    `variant`, under its edits and colors, as its file downloads, with that drawing's figures in `plot`.
    `layer=cut`: the CUT-READY picture of the DESIGN file `format` names (a design file of outlines:
    what a cutter's blade follows), a revision's too.

    Args:
        id (UUID):
        format_ (str | Unset):
        layer (PreviewConversionLayer | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PreviewConversionResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
        format_=format_,
        layer=layer,
        variant=variant,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    format_: str | Unset = UNSET,
    layer: PreviewConversionLayer | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Response[Error | PreviewConversionResponse200]:
    """Preview the result

     A short-lived URL for a web file's rendered PNG, on EVERY tier: the free tier is the product demo, a
    full-quality conversion, this preview and its figures, with the SVG withheld. Served inline (a PNG
    is inert). `format` names a web file of `result.formats` that is not `currentColor` (its background
    kept or dropped); absent, the web default's. 2048 px on its long side, at the drawing's own aspect.
    `layer=outline`: the anchor-point view at the same size, lying exactly on it (black hairlines and
    squares on transparency). `layer=plot`: what a machine draws at the same size, in one ink; with
    `variant`, under its edits and colors, as its file downloads, with that drawing's figures in `plot`.
    `layer=cut`: the CUT-READY picture of the DESIGN file `format` names (a design file of outlines:
    what a cutter's blade follows), a revision's too.

    Args:
        id (UUID):
        format_ (str | Unset):
        layer (PreviewConversionLayer | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PreviewConversionResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        format_=format_,
        layer=layer,
        variant=variant,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    format_: str | Unset = UNSET,
    layer: PreviewConversionLayer | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Error | PreviewConversionResponse200 | None:
    """Preview the result

     A short-lived URL for a web file's rendered PNG, on EVERY tier: the free tier is the product demo, a
    full-quality conversion, this preview and its figures, with the SVG withheld. Served inline (a PNG
    is inert). `format` names a web file of `result.formats` that is not `currentColor` (its background
    kept or dropped); absent, the web default's. 2048 px on its long side, at the drawing's own aspect.
    `layer=outline`: the anchor-point view at the same size, lying exactly on it (black hairlines and
    squares on transparency). `layer=plot`: what a machine draws at the same size, in one ink; with
    `variant`, under its edits and colors, as its file downloads, with that drawing's figures in `plot`.
    `layer=cut`: the CUT-READY picture of the DESIGN file `format` names (a design file of outlines:
    what a cutter's blade follows), a revision's too.

    Args:
        id (UUID):
        format_ (str | Unset):
        layer (PreviewConversionLayer | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PreviewConversionResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            format_=format_,
            layer=layer,
            variant=variant,
        )
    ).parsed
