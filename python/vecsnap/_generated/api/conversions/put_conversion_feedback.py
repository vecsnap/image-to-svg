from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.put_conversion_feedback_body import PutConversionFeedbackBody
from ...models.put_conversion_feedback_response_200 import (
    PutConversionFeedbackResponse200,
)
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: PutConversionFeedbackBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/conversions/{id}/feedback".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | PutConversionFeedbackResponse200 | None:
    if response.status_code == 200:
        response_200 = PutConversionFeedbackResponse200.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | PutConversionFeedbackResponse200]:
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
    body: PutConversionFeedbackBody,
) -> Response[Error | PutConversionFeedbackResponse200]:
    """Give a verdict

     One per result, given or changed: thumbs up or down; a down's reasons; a note; and `lookWanted`, to
    ask us to look at it and answer by email. A thumb down with a reason gives an unlocked image's
    credit back, once per image and a few times per account: `creditBack` says what became of it
    (`given`; `already`, for this image; `limit`; `none`, when none was spent).

    Args:
        id (UUID):
        body (PutConversionFeedbackBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutConversionFeedbackResponse200]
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
    body: PutConversionFeedbackBody,
) -> Error | PutConversionFeedbackResponse200 | None:
    """Give a verdict

     One per result, given or changed: thumbs up or down; a down's reasons; a note; and `lookWanted`, to
    ask us to look at it and answer by email. A thumb down with a reason gives an unlocked image's
    credit back, once per image and a few times per account: `creditBack` says what became of it
    (`given`; `already`, for this image; `limit`; `none`, when none was spent).

    Args:
        id (UUID):
        body (PutConversionFeedbackBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutConversionFeedbackResponse200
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
    body: PutConversionFeedbackBody,
) -> Response[Error | PutConversionFeedbackResponse200]:
    """Give a verdict

     One per result, given or changed: thumbs up or down; a down's reasons; a note; and `lookWanted`, to
    ask us to look at it and answer by email. A thumb down with a reason gives an unlocked image's
    credit back, once per image and a few times per account: `creditBack` says what became of it
    (`given`; `already`, for this image; `limit`; `none`, when none was spent).

    Args:
        id (UUID):
        body (PutConversionFeedbackBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PutConversionFeedbackResponse200]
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
    body: PutConversionFeedbackBody,
) -> Error | PutConversionFeedbackResponse200 | None:
    """Give a verdict

     One per result, given or changed: thumbs up or down; a down's reasons; a note; and `lookWanted`, to
    ask us to look at it and answer by email. A thumb down with a reason gives an unlocked image's
    credit back, once per image and a few times per account: `creditBack` says what became of it
    (`given`; `already`, for this image; `limit`; `none`, when none was spent).

    Args:
        id (UUID):
        body (PutConversionFeedbackBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PutConversionFeedbackResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
