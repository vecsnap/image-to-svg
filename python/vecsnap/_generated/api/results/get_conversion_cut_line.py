from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_conversion_cut_line_response_200 import (
    GetConversionCutLineResponse200,
)
from ...types import UNSET, Response


def _get_kwargs(
    id: UUID,
    *,
    format_: str,
    variant: UUID,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["format"] = format_

    json_variant = str(variant)
    params["variant"] = json_variant

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/conversions/{id}/cut-line".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | GetConversionCutLineResponse200 | None:
    if response.status_code == 200:
        response_200 = GetConversionCutLineResponse200.from_dict(response.json())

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
) -> Response[Error | GetConversionCutLineResponse200]:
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
    variant: UUID,
) -> Response[Error | GetConversionCutLineResponse200]:
    """Preview the sticker's cut line

     The sticker as it is once cut: a short-lived URL for its picture (the drawing and its border,
    nothing past the cut line; the sticker's white shape alone where `pdf` is false), its real size as
    drawn, and whether a print-and-cut PDF can carry the line. `variant` is a revision with a border
    round the whole drawing (a `silhouette` edit, POST /conversions/{id}/variants) and `format` names a
    design file of outlines. The line is the one that downloads (`as=cut-line`). A revision that draws
    no border is `file_not_makeable`. Made on the first ask. No credit is spent.

    Args:
        id (UUID):
        format_ (str):
        variant (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetConversionCutLineResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        format_=format_,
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
    variant: UUID,
) -> Error | GetConversionCutLineResponse200 | None:
    """Preview the sticker's cut line

     The sticker as it is once cut: a short-lived URL for its picture (the drawing and its border,
    nothing past the cut line; the sticker's white shape alone where `pdf` is false), its real size as
    drawn, and whether a print-and-cut PDF can carry the line. `variant` is a revision with a border
    round the whole drawing (a `silhouette` edit, POST /conversions/{id}/variants) and `format` names a
    design file of outlines. The line is the one that downloads (`as=cut-line`). A revision that draws
    no border is `file_not_makeable`. Made on the first ask. No credit is spent.

    Args:
        id (UUID):
        format_ (str):
        variant (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetConversionCutLineResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
        format_=format_,
        variant=variant,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    format_: str,
    variant: UUID,
) -> Response[Error | GetConversionCutLineResponse200]:
    """Preview the sticker's cut line

     The sticker as it is once cut: a short-lived URL for its picture (the drawing and its border,
    nothing past the cut line; the sticker's white shape alone where `pdf` is false), its real size as
    drawn, and whether a print-and-cut PDF can carry the line. `variant` is a revision with a border
    round the whole drawing (a `silhouette` edit, POST /conversions/{id}/variants) and `format` names a
    design file of outlines. The line is the one that downloads (`as=cut-line`). A revision that draws
    no border is `file_not_makeable`. Made on the first ask. No credit is spent.

    Args:
        id (UUID):
        format_ (str):
        variant (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | GetConversionCutLineResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        format_=format_,
        variant=variant,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    format_: str,
    variant: UUID,
) -> Error | GetConversionCutLineResponse200 | None:
    """Preview the sticker's cut line

     The sticker as it is once cut: a short-lived URL for its picture (the drawing and its border,
    nothing past the cut line; the sticker's white shape alone where `pdf` is false), its real size as
    drawn, and whether a print-and-cut PDF can carry the line. `variant` is a revision with a border
    round the whole drawing (a `silhouette` edit, POST /conversions/{id}/variants) and `format` names a
    design file of outlines. The line is the one that downloads (`as=cut-line`). A revision that draws
    no border is `file_not_makeable`. Made on the first ask. No credit is spent.

    Args:
        id (UUID):
        format_ (str):
        variant (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | GetConversionCutLineResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            format_=format_,
            variant=variant,
        )
    ).parsed
