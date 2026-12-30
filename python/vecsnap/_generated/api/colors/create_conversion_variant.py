from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_conversion_variant_body import CreateConversionVariantBody
from ...models.create_conversion_variant_response_200 import (
    CreateConversionVariantResponse200,
)
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: CreateConversionVariantBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/conversions/{id}/variants".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CreateConversionVariantResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = CreateConversionVariantResponse200.from_dict(response.json())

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
) -> Response[CreateConversionVariantResponse200 | Error]:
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
    body: CreateConversionVariantBody,
) -> Response[CreateConversionVariantResponse200 | Error]:
    """Change a result: recolor it, edit its shapes

     A REVISION of the result. `colors` maps the file's own colors to new ones, every use of each (fills,
    strokes, gradient stops, the ground); two to one value merge them. Keys are the result's paints and
    its ground (`/facts`). `edits` (at most 1000; at most 25 of them slow to replay: simplify, fillet,
    merge, subtract, intersect, exclude, offset, outline, crop, silhouette, knockout) change its shapes,
    applied in order before the colors: hide, duplicate, place, simplify, round, point, corner,
    add_point, delete_point, fillet, merge, arrange, paint, subtract, intersect, exclude, flip, offset,
    outline, stretch, align, weight, crop, silhouette, knockout. Each addresses a shape by its index in
    the table with the background kept; the background can only be hidden, and is no edit's other shape
    (into, by, with). A crop names no shape: `{op: "crop", box: [x0, y0, x1, y1]}` cuts the whole
    drawing to the box, in the file's units as drawn so far, and makes the canvas the box. It is stored
    canonical, and the same one saved again is the same variant, used now. Free; its files download
    under the image's unlock (`/download?variant=`). An edit only the engine draws, the file's own
    geometry (simplify, round, point, corner, add_point, delete_point, fillet, merge, subtract,
    intersect, exclude, offset, outline, weight, crop, knockout), is added once the image is unlocked
    (402 `unlock_required` before, nothing saved); one a saved revision of the result already holds is
    kept.

    Args:
        id (UUID):
        body (CreateConversionVariantBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateConversionVariantResponse200 | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateConversionVariantBody,
) -> CreateConversionVariantResponse200 | Error | None:
    """Change a result: recolor it, edit its shapes

     A REVISION of the result. `colors` maps the file's own colors to new ones, every use of each (fills,
    strokes, gradient stops, the ground); two to one value merge them. Keys are the result's paints and
    its ground (`/facts`). `edits` (at most 1000; at most 25 of them slow to replay: simplify, fillet,
    merge, subtract, intersect, exclude, offset, outline, crop, silhouette, knockout) change its shapes,
    applied in order before the colors: hide, duplicate, place, simplify, round, point, corner,
    add_point, delete_point, fillet, merge, arrange, paint, subtract, intersect, exclude, flip, offset,
    outline, stretch, align, weight, crop, silhouette, knockout. Each addresses a shape by its index in
    the table with the background kept; the background can only be hidden, and is no edit's other shape
    (into, by, with). A crop names no shape: `{op: "crop", box: [x0, y0, x1, y1]}` cuts the whole
    drawing to the box, in the file's units as drawn so far, and makes the canvas the box. It is stored
    canonical, and the same one saved again is the same variant, used now. Free; its files download
    under the image's unlock (`/download?variant=`). An edit only the engine draws, the file's own
    geometry (simplify, round, point, corner, add_point, delete_point, fillet, merge, subtract,
    intersect, exclude, offset, outline, weight, crop, knockout), is added once the image is unlocked
    (402 `unlock_required` before, nothing saved); one a saved revision of the result already holds is
    kept.

    Args:
        id (UUID):
        body (CreateConversionVariantBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateConversionVariantResponse200 | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateConversionVariantBody,
) -> Response[CreateConversionVariantResponse200 | Error]:
    """Change a result: recolor it, edit its shapes

     A REVISION of the result. `colors` maps the file's own colors to new ones, every use of each (fills,
    strokes, gradient stops, the ground); two to one value merge them. Keys are the result's paints and
    its ground (`/facts`). `edits` (at most 1000; at most 25 of them slow to replay: simplify, fillet,
    merge, subtract, intersect, exclude, offset, outline, crop, silhouette, knockout) change its shapes,
    applied in order before the colors: hide, duplicate, place, simplify, round, point, corner,
    add_point, delete_point, fillet, merge, arrange, paint, subtract, intersect, exclude, flip, offset,
    outline, stretch, align, weight, crop, silhouette, knockout. Each addresses a shape by its index in
    the table with the background kept; the background can only be hidden, and is no edit's other shape
    (into, by, with). A crop names no shape: `{op: "crop", box: [x0, y0, x1, y1]}` cuts the whole
    drawing to the box, in the file's units as drawn so far, and makes the canvas the box. It is stored
    canonical, and the same one saved again is the same variant, used now. Free; its files download
    under the image's unlock (`/download?variant=`). An edit only the engine draws, the file's own
    geometry (simplify, round, point, corner, add_point, delete_point, fillet, merge, subtract,
    intersect, exclude, offset, outline, weight, crop, knockout), is added once the image is unlocked
    (402 `unlock_required` before, nothing saved); one a saved revision of the result already holds is
    kept.

    Args:
        id (UUID):
        body (CreateConversionVariantBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateConversionVariantResponse200 | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateConversionVariantBody,
) -> CreateConversionVariantResponse200 | Error | None:
    """Change a result: recolor it, edit its shapes

     A REVISION of the result. `colors` maps the file's own colors to new ones, every use of each (fills,
    strokes, gradient stops, the ground); two to one value merge them. Keys are the result's paints and
    its ground (`/facts`). `edits` (at most 1000; at most 25 of them slow to replay: simplify, fillet,
    merge, subtract, intersect, exclude, offset, outline, crop, silhouette, knockout) change its shapes,
    applied in order before the colors: hide, duplicate, place, simplify, round, point, corner,
    add_point, delete_point, fillet, merge, arrange, paint, subtract, intersect, exclude, flip, offset,
    outline, stretch, align, weight, crop, silhouette, knockout. Each addresses a shape by its index in
    the table with the background kept; the background can only be hidden, and is no edit's other shape
    (into, by, with). A crop names no shape: `{op: "crop", box: [x0, y0, x1, y1]}` cuts the whole
    drawing to the box, in the file's units as drawn so far, and makes the canvas the box. It is stored
    canonical, and the same one saved again is the same variant, used now. Free; its files download
    under the image's unlock (`/download?variant=`). An edit only the engine draws, the file's own
    geometry (simplify, round, point, corner, add_point, delete_point, fillet, merge, subtract,
    intersect, exclude, offset, outline, weight, crop, knockout), is added once the image is unlocked
    (402 `unlock_required` before, nothing saved); one a saved revision of the result already holds is
    kept.

    Args:
        id (UUID):
        body (CreateConversionVariantBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateConversionVariantResponse200 | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
