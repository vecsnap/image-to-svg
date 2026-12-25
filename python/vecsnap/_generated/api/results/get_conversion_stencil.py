from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_conversion_stencil_response_200 import (
    GetConversionStencilResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    format_: str,
    width: str | Unset = UNSET,
    bridge: str | Unset = UNSET,
    inks: str | Unset = UNSET,
    layers: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["format"] = format_

    params["width"] = width

    params["bridge"] = bridge

    params["inks"] = inks

    params["layers"] = layers

    json_variant: str | Unset = UNSET
    if not isinstance(variant, Unset):
        json_variant = str(variant)
    params["variant"] = json_variant

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/conversions/{id}/stencil".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | GetConversionStencilResponse200 | None:
    if response.status_code == 200:
        response_200 = GetConversionStencilResponse200.from_dict(response.json())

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
) -> Response[Error | GetConversionStencilResponse200]:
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
    format_: str,
    width: str | Unset = UNSET,
    bridge: str | Unset = UNSET,
    inks: str | Unset = UNSET,
    layers: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Response[Error | GetConversionStencilResponse200]:
    """Preview the stencil

     The drawing as a STENCIL, shown: one connected sheet with the drawing cut out of it, every inside
    piece held by a bridge. A short-lived URL for the sheet's picture, opaque where the sheet stays and
    clear where it is cut, with how many pieces would fall out, how many bridges hold them, the sheet's
    size, and the colors it could cut. `format` names a design file of outlines; `bridge`, `width`,
    `inks` and `layers` are the download's (`as=stencil`), so it shows the very sheet that downloads. A
    drawing no sheet can be made of is `file_not_makeable`. Made on the first ask. No credit is spent.

    Args:
        id (UUID):
        format_ (str):
        width (str | Unset):
        bridge (str | Unset):
        inks (str | Unset):
        layers (str | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetConversionStencilResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        format_=format_,
        width=width,
        bridge=bridge,
        inks=inks,
        layers=layers,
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
    format_: str,
    width: str | Unset = UNSET,
    bridge: str | Unset = UNSET,
    inks: str | Unset = UNSET,
    layers: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Error | GetConversionStencilResponse200 | None:
    """Preview the stencil

     The drawing as a STENCIL, shown: one connected sheet with the drawing cut out of it, every inside
    piece held by a bridge. A short-lived URL for the sheet's picture, opaque where the sheet stays and
    clear where it is cut, with how many pieces would fall out, how many bridges hold them, the sheet's
    size, and the colors it could cut. `format` names a design file of outlines; `bridge`, `width`,
    `inks` and `layers` are the download's (`as=stencil`), so it shows the very sheet that downloads. A
    drawing no sheet can be made of is `file_not_makeable`. Made on the first ask. No credit is spent.

    Args:
        id (UUID):
        format_ (str):
        width (str | Unset):
        bridge (str | Unset):
        inks (str | Unset):
        layers (str | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetConversionStencilResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
        format_=format_,
        width=width,
        bridge=bridge,
        inks=inks,
        layers=layers,
        variant=variant,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    format_: str,
    width: str | Unset = UNSET,
    bridge: str | Unset = UNSET,
    inks: str | Unset = UNSET,
    layers: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Response[Error | GetConversionStencilResponse200]:
    """Preview the stencil

     The drawing as a STENCIL, shown: one connected sheet with the drawing cut out of it, every inside
    piece held by a bridge. A short-lived URL for the sheet's picture, opaque where the sheet stays and
    clear where it is cut, with how many pieces would fall out, how many bridges hold them, the sheet's
    size, and the colors it could cut. `format` names a design file of outlines; `bridge`, `width`,
    `inks` and `layers` are the download's (`as=stencil`), so it shows the very sheet that downloads. A
    drawing no sheet can be made of is `file_not_makeable`. Made on the first ask. No credit is spent.

    Args:
        id (UUID):
        format_ (str):
        width (str | Unset):
        bridge (str | Unset):
        inks (str | Unset):
        layers (str | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetConversionStencilResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        format_=format_,
        width=width,
        bridge=bridge,
        inks=inks,
        layers=layers,
        variant=variant,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    format_: str,
    width: str | Unset = UNSET,
    bridge: str | Unset = UNSET,
    inks: str | Unset = UNSET,
    layers: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Error | GetConversionStencilResponse200 | None:
    """Preview the stencil

     The drawing as a STENCIL, shown: one connected sheet with the drawing cut out of it, every inside
    piece held by a bridge. A short-lived URL for the sheet's picture, opaque where the sheet stays and
    clear where it is cut, with how many pieces would fall out, how many bridges hold them, the sheet's
    size, and the colors it could cut. `format` names a design file of outlines; `bridge`, `width`,
    `inks` and `layers` are the download's (`as=stencil`), so it shows the very sheet that downloads. A
    drawing no sheet can be made of is `file_not_makeable`. Made on the first ask. No credit is spent.

    Args:
        id (UUID):
        format_ (str):
        width (str | Unset):
        bridge (str | Unset):
        inks (str | Unset):
        layers (str | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetConversionStencilResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            format_=format_,
            width=width,
            bridge=bridge,
            inks=inks,
            layers=layers,
            variant=variant,
        )
    ).parsed
