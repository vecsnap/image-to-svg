from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_image_conversion_body import CreateImageConversionBody
from ...models.created_conversion import CreatedConversion
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: CreateImageConversionBody,
    retry_after: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(retry_after, Unset):
        headers["Retry-After"] = retry_after

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/images/{id}/conversions".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CreatedConversion | Error | None:
    if response.status_code == 200:
        response_200 = CreatedConversion.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = CreatedConversion.from_dict(response.json())

        return response_201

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
) -> Response[CreatedConversion | Error]:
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
    body: CreateImageConversionBody,
    retry_after: str | Unset = UNSET,
) -> Response[CreatedConversion | Error]:
    """Convert an image again

     A new version of the image with today's engine, from the bytes it was made from: the API copies them
    (its result's kept original, else a version's upload while kept), so nothing is uploaded again.
    Every rule of POST /conversions applies: free (an unlocked image's re-runs always are), counted by
    the daily caps. With no `tool`, `preset`, `options` or `cleanOptions`, the newest version's own
    recipe is kept; `{"maxColors": N}` redraws it with at most N colors (GET /conversions/{id}/palette
    previews it first); a `preset` that is not the version's redraws it in that preset, without the
    version's options. For an SVG, `tool: redraw` redraws a Clean's image and `tool: clean` with
    `cleanOptions` cleans it again with other settings. 409 `original_not_kept` when the image's file is
    no longer kept: upload it again.

    Args:
        id (UUID):
        retry_after (str | Unset):
        body (CreateImageConversionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatedConversion | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        retry_after=retry_after,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateImageConversionBody,
    retry_after: str | Unset = UNSET,
) -> CreatedConversion | Error | None:
    """Convert an image again

     A new version of the image with today's engine, from the bytes it was made from: the API copies them
    (its result's kept original, else a version's upload while kept), so nothing is uploaded again.
    Every rule of POST /conversions applies: free (an unlocked image's re-runs always are), counted by
    the daily caps. With no `tool`, `preset`, `options` or `cleanOptions`, the newest version's own
    recipe is kept; `{"maxColors": N}` redraws it with at most N colors (GET /conversions/{id}/palette
    previews it first); a `preset` that is not the version's redraws it in that preset, without the
    version's options. For an SVG, `tool: redraw` redraws a Clean's image and `tool: clean` with
    `cleanOptions` cleans it again with other settings. 409 `original_not_kept` when the image's file is
    no longer kept: upload it again.

    Args:
        id (UUID):
        retry_after (str | Unset):
        body (CreateImageConversionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatedConversion | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        retry_after=retry_after,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateImageConversionBody,
    retry_after: str | Unset = UNSET,
) -> Response[CreatedConversion | Error]:
    """Convert an image again

     A new version of the image with today's engine, from the bytes it was made from: the API copies them
    (its result's kept original, else a version's upload while kept), so nothing is uploaded again.
    Every rule of POST /conversions applies: free (an unlocked image's re-runs always are), counted by
    the daily caps. With no `tool`, `preset`, `options` or `cleanOptions`, the newest version's own
    recipe is kept; `{"maxColors": N}` redraws it with at most N colors (GET /conversions/{id}/palette
    previews it first); a `preset` that is not the version's redraws it in that preset, without the
    version's options. For an SVG, `tool: redraw` redraws a Clean's image and `tool: clean` with
    `cleanOptions` cleans it again with other settings. 409 `original_not_kept` when the image's file is
    no longer kept: upload it again.

    Args:
        id (UUID):
        retry_after (str | Unset):
        body (CreateImageConversionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatedConversion | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        retry_after=retry_after,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateImageConversionBody,
    retry_after: str | Unset = UNSET,
) -> CreatedConversion | Error | None:
    """Convert an image again

     A new version of the image with today's engine, from the bytes it was made from: the API copies them
    (its result's kept original, else a version's upload while kept), so nothing is uploaded again.
    Every rule of POST /conversions applies: free (an unlocked image's re-runs always are), counted by
    the daily caps. With no `tool`, `preset`, `options` or `cleanOptions`, the newest version's own
    recipe is kept; `{"maxColors": N}` redraws it with at most N colors (GET /conversions/{id}/palette
    previews it first); a `preset` that is not the version's redraws it in that preset, without the
    version's options. For an SVG, `tool: redraw` redraws a Clean's image and `tool: clean` with
    `cleanOptions` cleans it again with other settings. 409 `original_not_kept` when the image's file is
    no longer kept: upload it again.

    Args:
        id (UUID):
        retry_after (str | Unset):
        body (CreateImageConversionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatedConversion | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            retry_after=retry_after,
        )
    ).parsed
