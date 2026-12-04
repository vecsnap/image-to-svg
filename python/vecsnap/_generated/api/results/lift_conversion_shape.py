from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.lift_conversion_shape_response_200 import LiftConversionShapeResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    shape: int,
    format_: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["shape"] = shape

    params["format"] = format_

    json_variant: str | Unset = UNSET
    if not isinstance(variant, Unset):
        json_variant = str(variant)
    params["variant"] = json_variant

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/conversions/{id}/lift".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | LiftConversionShapeResponse200 | None:
    if response.status_code == 200:
        response_200 = LiftConversionShapeResponse200.from_dict(response.json())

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
) -> Response[Error | LiftConversionShapeResponse200]:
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
    shape: int,
    format_: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Response[Error | LiftConversionShapeResponse200]:
    """Lift a shape

     Every tier, like the preview: two short-lived URLs to MOVE a shape on screen before the move is
    saved. `without` is the web file without the shape (its preview with one hide more, never saved),
    `alone` the shape alone, every other one hidden and drawn whole where another covered it; both 2048
    px on the long side, lying exactly on the preview. `shape` is its number in a revision's edits (the
    Shapes table's `shape`); the ground can only be hidden, never lifted. Moving it is then ONE `place`
    edit (POST /conversions/{id}/variants).

    Args:
        id (UUID):
        shape (int):
        format_ (str | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | LiftConversionShapeResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        shape=shape,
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
    shape: int,
    format_: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Error | LiftConversionShapeResponse200 | None:
    """Lift a shape

     Every tier, like the preview: two short-lived URLs to MOVE a shape on screen before the move is
    saved. `without` is the web file without the shape (its preview with one hide more, never saved),
    `alone` the shape alone, every other one hidden and drawn whole where another covered it; both 2048
    px on the long side, lying exactly on the preview. `shape` is its number in a revision's edits (the
    Shapes table's `shape`); the ground can only be hidden, never lifted. Moving it is then ONE `place`
    edit (POST /conversions/{id}/variants).

    Args:
        id (UUID):
        shape (int):
        format_ (str | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | LiftConversionShapeResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
        shape=shape,
        format_=format_,
        variant=variant,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    shape: int,
    format_: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Response[Error | LiftConversionShapeResponse200]:
    """Lift a shape

     Every tier, like the preview: two short-lived URLs to MOVE a shape on screen before the move is
    saved. `without` is the web file without the shape (its preview with one hide more, never saved),
    `alone` the shape alone, every other one hidden and drawn whole where another covered it; both 2048
    px on the long side, lying exactly on the preview. `shape` is its number in a revision's edits (the
    Shapes table's `shape`); the ground can only be hidden, never lifted. Moving it is then ONE `place`
    edit (POST /conversions/{id}/variants).

    Args:
        id (UUID):
        shape (int):
        format_ (str | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | LiftConversionShapeResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        shape=shape,
        format_=format_,
        variant=variant,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    shape: int,
    format_: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Error | LiftConversionShapeResponse200 | None:
    """Lift a shape

     Every tier, like the preview: two short-lived URLs to MOVE a shape on screen before the move is
    saved. `without` is the web file without the shape (its preview with one hide more, never saved),
    `alone` the shape alone, every other one hidden and drawn whole where another covered it; both 2048
    px on the long side, lying exactly on the preview. `shape` is its number in a revision's edits (the
    Shapes table's `shape`); the ground can only be hidden, never lifted. Moving it is then ONE `place`
    edit (POST /conversions/{id}/variants).

    Args:
        id (UUID):
        shape (int):
        format_ (str | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | LiftConversionShapeResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            shape=shape,
            format_=format_,
            variant=variant,
        )
    ).parsed
