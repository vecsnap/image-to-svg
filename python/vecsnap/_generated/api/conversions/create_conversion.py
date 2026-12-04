from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_conversion_body import CreateConversionBody
from ...models.created_conversion import CreatedConversion
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateConversionBody,
    retry_after: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(retry_after, Unset):
        headers["Retry-After"] = retry_after

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/conversions",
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
    *,
    client: AuthenticatedClient,
    body: CreateConversionBody,
    retry_after: str | Unset = UNSET,
) -> Response[CreatedConversion | Error]:
    """Create a conversion

     Converting is FREE: 1 credit = 1 image, spent when the image is UNLOCKED (here with `unlock: true`,
    or later with POST /conversions/{id}/unlock). A free conversion counts against the daily caps
    (guests 3 a UTC day, free accounts 10, customers 100). A guest never unlocks: `unlock: true` answers
    it 403 `account_required`; nor does a connected app's pass (403 `pass_not_allowed`: the person
    unlocks). Accepted formats: PNG, JPG, WebP, AVIF, GIF, BMP, TIFF, SVG and PDF (read by their bytes;
    an animation or a multi-page TIFF at its first frame), at most 4096×4096. HEIC, SVGZ: send a PNG
    (the website converts it in the browser). Repeating an `idempotencyKey` answers 200 with the
    conversion it already made, never a second one and never a second charge.

    Args:
        retry_after (str | Unset):
        body (CreateConversionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatedConversion | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        retry_after=retry_after,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateConversionBody,
    retry_after: str | Unset = UNSET,
) -> CreatedConversion | Error | None:
    """Create a conversion

     Converting is FREE: 1 credit = 1 image, spent when the image is UNLOCKED (here with `unlock: true`,
    or later with POST /conversions/{id}/unlock). A free conversion counts against the daily caps
    (guests 3 a UTC day, free accounts 10, customers 100). A guest never unlocks: `unlock: true` answers
    it 403 `account_required`; nor does a connected app's pass (403 `pass_not_allowed`: the person
    unlocks). Accepted formats: PNG, JPG, WebP, AVIF, GIF, BMP, TIFF, SVG and PDF (read by their bytes;
    an animation or a multi-page TIFF at its first frame), at most 4096×4096. HEIC, SVGZ: send a PNG
    (the website converts it in the browser). Repeating an `idempotencyKey` answers 200 with the
    conversion it already made, never a second one and never a second charge.

    Args:
        retry_after (str | Unset):
        body (CreateConversionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatedConversion | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        retry_after=retry_after,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateConversionBody,
    retry_after: str | Unset = UNSET,
) -> Response[CreatedConversion | Error]:
    """Create a conversion

     Converting is FREE: 1 credit = 1 image, spent when the image is UNLOCKED (here with `unlock: true`,
    or later with POST /conversions/{id}/unlock). A free conversion counts against the daily caps
    (guests 3 a UTC day, free accounts 10, customers 100). A guest never unlocks: `unlock: true` answers
    it 403 `account_required`; nor does a connected app's pass (403 `pass_not_allowed`: the person
    unlocks). Accepted formats: PNG, JPG, WebP, AVIF, GIF, BMP, TIFF, SVG and PDF (read by their bytes;
    an animation or a multi-page TIFF at its first frame), at most 4096×4096. HEIC, SVGZ: send a PNG
    (the website converts it in the browser). Repeating an `idempotencyKey` answers 200 with the
    conversion it already made, never a second one and never a second charge.

    Args:
        retry_after (str | Unset):
        body (CreateConversionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatedConversion | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        retry_after=retry_after,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateConversionBody,
    retry_after: str | Unset = UNSET,
) -> CreatedConversion | Error | None:
    """Create a conversion

     Converting is FREE: 1 credit = 1 image, spent when the image is UNLOCKED (here with `unlock: true`,
    or later with POST /conversions/{id}/unlock). A free conversion counts against the daily caps
    (guests 3 a UTC day, free accounts 10, customers 100). A guest never unlocks: `unlock: true` answers
    it 403 `account_required`; nor does a connected app's pass (403 `pass_not_allowed`: the person
    unlocks). Accepted formats: PNG, JPG, WebP, AVIF, GIF, BMP, TIFF, SVG and PDF (read by their bytes;
    an animation or a multi-page TIFF at its first frame), at most 4096×4096. HEIC, SVGZ: send a PNG
    (the website converts it in the browser). Repeating an `idempotencyKey` answers 200 with the
    conversion it already made, never a second one and never a second charge.

    Args:
        retry_after (str | Unset):
        body (CreateConversionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatedConversion | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            retry_after=retry_after,
        )
    ).parsed
