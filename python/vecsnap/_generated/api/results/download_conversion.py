from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.download_conversion_as import (
    DownloadConversionAs,
)
from ...models.download_conversion_file import (
    DownloadConversionFile,
)
from ...models.download_conversion_plate import (
    DownloadConversionPlate,
)
from ...models.download_conversion_response_200 import DownloadConversionResponse200
from ...models.download_conversion_retrace import (
    DownloadConversionRetrace,
)
from ...models.download_conversion_size import (
    DownloadConversionSize,
)
from ...models.download_conversion_units import (
    DownloadConversionUnits,
)
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    format_: str | Unset = UNSET,
    as_: DownloadConversionAs | Unset = "svg",
    size: DownloadConversionSize | Unset = UNSET,
    units: DownloadConversionUnits | Unset = UNSET,
    retrace: DownloadConversionRetrace | Unset = UNSET,
    height: str | Unset = UNSET,
    width: str | Unset = UNSET,
    plate: DownloadConversionPlate | Unset = UNSET,
    plate_mm: str | Unset = UNSET,
    margin: str | Unset = UNSET,
    heights: str | Unset = UNSET,
    file: DownloadConversionFile | Unset = UNSET,
    bridge: str | Unset = UNSET,
    inks: str | Unset = UNSET,
    layers: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["format"] = format_

    json_as_: str | Unset = UNSET
    if not isinstance(as_, Unset):
        json_as_ = as_

    params["as"] = json_as_

    json_size: str | Unset = UNSET
    if not isinstance(size, Unset):
        json_size = size

    params["size"] = json_size

    json_units: str | Unset = UNSET
    if not isinstance(units, Unset):
        json_units = units

    params["units"] = json_units

    json_retrace: str | Unset = UNSET
    if not isinstance(retrace, Unset):
        json_retrace = retrace

    params["retrace"] = json_retrace

    params["height"] = height

    params["width"] = width

    json_plate: str | Unset = UNSET
    if not isinstance(plate, Unset):
        json_plate = plate

    params["plate"] = json_plate

    params["plateMm"] = plate_mm

    params["margin"] = margin

    params["heights"] = heights

    json_file: str | Unset = UNSET
    if not isinstance(file, Unset):
        json_file = file

    params["file"] = json_file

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
        "url": "/conversions/{id}/download".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DownloadConversionResponse200 | Error | None:
    if response.status_code == 200:
        response_200 = DownloadConversionResponse200.from_dict(response.json())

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
) -> Response[DownloadConversionResponse200 | Error]:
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
    as_: DownloadConversionAs | Unset = "svg",
    size: DownloadConversionSize | Unset = UNSET,
    units: DownloadConversionUnits | Unset = UNSET,
    retrace: DownloadConversionRetrace | Unset = UNSET,
    height: str | Unset = UNSET,
    width: str | Unset = UNSET,
    plate: DownloadConversionPlate | Unset = UNSET,
    plate_mm: str | Unset = UNSET,
    margin: str | Unset = UNSET,
    heights: str | Unset = UNSET,
    file: DownloadConversionFile | Unset = UNSET,
    bridge: str | Unset = UNSET,
    inks: str | Unset = UNSET,
    layers: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Response[DownloadConversionResponse200 | Error]:
    """Download a file of the result

     A short-lived URL for one of the result's files: `format` names one of `result.formats` by id
    (absent, the web default). Served from the storage domain as an attachment, never inline from this
    origin: SVG is an active document format. Allowed once the conversion's IMAGE is unlocked, on every
    plan; then every format and re-download is free. A locked image answers 402 `unlock_required` (this
    GET never spends). `as` takes the format as a print-ready PDF (`pdf`, a design file's of outlines,
    never its `editableText` twin) or a picture (`png`, a web file's with a preview, `size` px on its
    long side). Any design file, its `editableText` twin included, takes `layers`: its LAYER TREE, the
    drawing as JSON data for a design tool's own layers (groups, ellipses, rectangles, paths,
    components, text; the vocabulary is VecSnap's `LayerTree`). A design file of outlines also takes a
    maker's file: cut-ready (`cut`, each shape minus what is painted over it, for a cutting machine), a
    DXF (`dxf`, `units` mm or in, for a laser or a CNC), an EPS (`eps`, for a print shop), an
    Illustrator file (`ai`, a PDF-compatible `.ai` whose layers are the design file's, for Illustrator
    and other design tools), a 3D print raised `height` mm (`stl`, one body; `3mf`, one object per
    color, for a printer with several filaments), a STENCIL (`stencil`, one connected sheet with the
    drawing cut out of it, every inside piece held by a bridge: an SVG or a DXF by `file`, or a sheet
    per color with `layers`), a sticker's CUT LINE (`cut-line`, the edge of the border the `variant`
    draws round the whole drawing: the line alone as an SVG or a DXF, or a print-and-cut PDF with the
    line over the drawing in a `CutContour` spot color, by `file`), or its LINES: each edge drawn once,
    in a machine's order (`plot`, an SVG; `plot-dxf`, a DXF in `units`): a single-line version's lines,
    any other drawing's outlines. A CAD DRAWING (`cad`) is those lines, each once, as a DXF for a CAD
    program: its curves are arcs, it names its `units` (mm, cm, m, in or ft), and it is up to 100 m
    wide. A machine's SVG (cut-ready, or its lines), a DXF (its pieces or its lines), a CAD drawing, a
    3D print and a stencil take a `width`: the drawing made that wide, its height following its shape
    (as drawn when left out); a cut line's SVG and DXF too, its width the sticker's, the border in. Each
    is made from the stored result on first ask, after the unlock check.

    Args:
        id (UUID):
        format_ (str | Unset):
        as_ (DownloadConversionAs | Unset):  Default: 'svg'.
        size (DownloadConversionSize | Unset):
        units (DownloadConversionUnits | Unset):
        retrace (DownloadConversionRetrace | Unset):
        height (str | Unset):
        width (str | Unset):
        plate (DownloadConversionPlate | Unset):
        plate_mm (str | Unset):
        margin (str | Unset):
        heights (str | Unset):
        file (DownloadConversionFile | Unset):
        bridge (str | Unset):
        inks (str | Unset):
        layers (str | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DownloadConversionResponse200 | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        format_=format_,
        as_=as_,
        size=size,
        units=units,
        retrace=retrace,
        height=height,
        width=width,
        plate=plate,
        plate_mm=plate_mm,
        margin=margin,
        heights=heights,
        file=file,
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
    format_: str | Unset = UNSET,
    as_: DownloadConversionAs | Unset = "svg",
    size: DownloadConversionSize | Unset = UNSET,
    units: DownloadConversionUnits | Unset = UNSET,
    retrace: DownloadConversionRetrace | Unset = UNSET,
    height: str | Unset = UNSET,
    width: str | Unset = UNSET,
    plate: DownloadConversionPlate | Unset = UNSET,
    plate_mm: str | Unset = UNSET,
    margin: str | Unset = UNSET,
    heights: str | Unset = UNSET,
    file: DownloadConversionFile | Unset = UNSET,
    bridge: str | Unset = UNSET,
    inks: str | Unset = UNSET,
    layers: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> DownloadConversionResponse200 | Error | None:
    """Download a file of the result

     A short-lived URL for one of the result's files: `format` names one of `result.formats` by id
    (absent, the web default). Served from the storage domain as an attachment, never inline from this
    origin: SVG is an active document format. Allowed once the conversion's IMAGE is unlocked, on every
    plan; then every format and re-download is free. A locked image answers 402 `unlock_required` (this
    GET never spends). `as` takes the format as a print-ready PDF (`pdf`, a design file's of outlines,
    never its `editableText` twin) or a picture (`png`, a web file's with a preview, `size` px on its
    long side). Any design file, its `editableText` twin included, takes `layers`: its LAYER TREE, the
    drawing as JSON data for a design tool's own layers (groups, ellipses, rectangles, paths,
    components, text; the vocabulary is VecSnap's `LayerTree`). A design file of outlines also takes a
    maker's file: cut-ready (`cut`, each shape minus what is painted over it, for a cutting machine), a
    DXF (`dxf`, `units` mm or in, for a laser or a CNC), an EPS (`eps`, for a print shop), an
    Illustrator file (`ai`, a PDF-compatible `.ai` whose layers are the design file's, for Illustrator
    and other design tools), a 3D print raised `height` mm (`stl`, one body; `3mf`, one object per
    color, for a printer with several filaments), a STENCIL (`stencil`, one connected sheet with the
    drawing cut out of it, every inside piece held by a bridge: an SVG or a DXF by `file`, or a sheet
    per color with `layers`), a sticker's CUT LINE (`cut-line`, the edge of the border the `variant`
    draws round the whole drawing: the line alone as an SVG or a DXF, or a print-and-cut PDF with the
    line over the drawing in a `CutContour` spot color, by `file`), or its LINES: each edge drawn once,
    in a machine's order (`plot`, an SVG; `plot-dxf`, a DXF in `units`): a single-line version's lines,
    any other drawing's outlines. A CAD DRAWING (`cad`) is those lines, each once, as a DXF for a CAD
    program: its curves are arcs, it names its `units` (mm, cm, m, in or ft), and it is up to 100 m
    wide. A machine's SVG (cut-ready, or its lines), a DXF (its pieces or its lines), a CAD drawing, a
    3D print and a stencil take a `width`: the drawing made that wide, its height following its shape
    (as drawn when left out); a cut line's SVG and DXF too, its width the sticker's, the border in. Each
    is made from the stored result on first ask, after the unlock check.

    Args:
        id (UUID):
        format_ (str | Unset):
        as_ (DownloadConversionAs | Unset):  Default: 'svg'.
        size (DownloadConversionSize | Unset):
        units (DownloadConversionUnits | Unset):
        retrace (DownloadConversionRetrace | Unset):
        height (str | Unset):
        width (str | Unset):
        plate (DownloadConversionPlate | Unset):
        plate_mm (str | Unset):
        margin (str | Unset):
        heights (str | Unset):
        file (DownloadConversionFile | Unset):
        bridge (str | Unset):
        inks (str | Unset):
        layers (str | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DownloadConversionResponse200 | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        format_=format_,
        as_=as_,
        size=size,
        units=units,
        retrace=retrace,
        height=height,
        width=width,
        plate=plate,
        plate_mm=plate_mm,
        margin=margin,
        heights=heights,
        file=file,
        bridge=bridge,
        inks=inks,
        layers=layers,
        variant=variant,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient,
    format_: str | Unset = UNSET,
    as_: DownloadConversionAs | Unset = "svg",
    size: DownloadConversionSize | Unset = UNSET,
    units: DownloadConversionUnits | Unset = UNSET,
    retrace: DownloadConversionRetrace | Unset = UNSET,
    height: str | Unset = UNSET,
    width: str | Unset = UNSET,
    plate: DownloadConversionPlate | Unset = UNSET,
    plate_mm: str | Unset = UNSET,
    margin: str | Unset = UNSET,
    heights: str | Unset = UNSET,
    file: DownloadConversionFile | Unset = UNSET,
    bridge: str | Unset = UNSET,
    inks: str | Unset = UNSET,
    layers: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> Response[DownloadConversionResponse200 | Error]:
    """Download a file of the result

     A short-lived URL for one of the result's files: `format` names one of `result.formats` by id
    (absent, the web default). Served from the storage domain as an attachment, never inline from this
    origin: SVG is an active document format. Allowed once the conversion's IMAGE is unlocked, on every
    plan; then every format and re-download is free. A locked image answers 402 `unlock_required` (this
    GET never spends). `as` takes the format as a print-ready PDF (`pdf`, a design file's of outlines,
    never its `editableText` twin) or a picture (`png`, a web file's with a preview, `size` px on its
    long side). Any design file, its `editableText` twin included, takes `layers`: its LAYER TREE, the
    drawing as JSON data for a design tool's own layers (groups, ellipses, rectangles, paths,
    components, text; the vocabulary is VecSnap's `LayerTree`). A design file of outlines also takes a
    maker's file: cut-ready (`cut`, each shape minus what is painted over it, for a cutting machine), a
    DXF (`dxf`, `units` mm or in, for a laser or a CNC), an EPS (`eps`, for a print shop), an
    Illustrator file (`ai`, a PDF-compatible `.ai` whose layers are the design file's, for Illustrator
    and other design tools), a 3D print raised `height` mm (`stl`, one body; `3mf`, one object per
    color, for a printer with several filaments), a STENCIL (`stencil`, one connected sheet with the
    drawing cut out of it, every inside piece held by a bridge: an SVG or a DXF by `file`, or a sheet
    per color with `layers`), a sticker's CUT LINE (`cut-line`, the edge of the border the `variant`
    draws round the whole drawing: the line alone as an SVG or a DXF, or a print-and-cut PDF with the
    line over the drawing in a `CutContour` spot color, by `file`), or its LINES: each edge drawn once,
    in a machine's order (`plot`, an SVG; `plot-dxf`, a DXF in `units`): a single-line version's lines,
    any other drawing's outlines. A CAD DRAWING (`cad`) is those lines, each once, as a DXF for a CAD
    program: its curves are arcs, it names its `units` (mm, cm, m, in or ft), and it is up to 100 m
    wide. A machine's SVG (cut-ready, or its lines), a DXF (its pieces or its lines), a CAD drawing, a
    3D print and a stencil take a `width`: the drawing made that wide, its height following its shape
    (as drawn when left out); a cut line's SVG and DXF too, its width the sticker's, the border in. Each
    is made from the stored result on first ask, after the unlock check.

    Args:
        id (UUID):
        format_ (str | Unset):
        as_ (DownloadConversionAs | Unset):  Default: 'svg'.
        size (DownloadConversionSize | Unset):
        units (DownloadConversionUnits | Unset):
        retrace (DownloadConversionRetrace | Unset):
        height (str | Unset):
        width (str | Unset):
        plate (DownloadConversionPlate | Unset):
        plate_mm (str | Unset):
        margin (str | Unset):
        heights (str | Unset):
        file (DownloadConversionFile | Unset):
        bridge (str | Unset):
        inks (str | Unset):
        layers (str | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DownloadConversionResponse200 | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        format_=format_,
        as_=as_,
        size=size,
        units=units,
        retrace=retrace,
        height=height,
        width=width,
        plate=plate,
        plate_mm=plate_mm,
        margin=margin,
        heights=heights,
        file=file,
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
    format_: str | Unset = UNSET,
    as_: DownloadConversionAs | Unset = "svg",
    size: DownloadConversionSize | Unset = UNSET,
    units: DownloadConversionUnits | Unset = UNSET,
    retrace: DownloadConversionRetrace | Unset = UNSET,
    height: str | Unset = UNSET,
    width: str | Unset = UNSET,
    plate: DownloadConversionPlate | Unset = UNSET,
    plate_mm: str | Unset = UNSET,
    margin: str | Unset = UNSET,
    heights: str | Unset = UNSET,
    file: DownloadConversionFile | Unset = UNSET,
    bridge: str | Unset = UNSET,
    inks: str | Unset = UNSET,
    layers: str | Unset = UNSET,
    variant: UUID | Unset = UNSET,
) -> DownloadConversionResponse200 | Error | None:
    """Download a file of the result

     A short-lived URL for one of the result's files: `format` names one of `result.formats` by id
    (absent, the web default). Served from the storage domain as an attachment, never inline from this
    origin: SVG is an active document format. Allowed once the conversion's IMAGE is unlocked, on every
    plan; then every format and re-download is free. A locked image answers 402 `unlock_required` (this
    GET never spends). `as` takes the format as a print-ready PDF (`pdf`, a design file's of outlines,
    never its `editableText` twin) or a picture (`png`, a web file's with a preview, `size` px on its
    long side). Any design file, its `editableText` twin included, takes `layers`: its LAYER TREE, the
    drawing as JSON data for a design tool's own layers (groups, ellipses, rectangles, paths,
    components, text; the vocabulary is VecSnap's `LayerTree`). A design file of outlines also takes a
    maker's file: cut-ready (`cut`, each shape minus what is painted over it, for a cutting machine), a
    DXF (`dxf`, `units` mm or in, for a laser or a CNC), an EPS (`eps`, for a print shop), an
    Illustrator file (`ai`, a PDF-compatible `.ai` whose layers are the design file's, for Illustrator
    and other design tools), a 3D print raised `height` mm (`stl`, one body; `3mf`, one object per
    color, for a printer with several filaments), a STENCIL (`stencil`, one connected sheet with the
    drawing cut out of it, every inside piece held by a bridge: an SVG or a DXF by `file`, or a sheet
    per color with `layers`), a sticker's CUT LINE (`cut-line`, the edge of the border the `variant`
    draws round the whole drawing: the line alone as an SVG or a DXF, or a print-and-cut PDF with the
    line over the drawing in a `CutContour` spot color, by `file`), or its LINES: each edge drawn once,
    in a machine's order (`plot`, an SVG; `plot-dxf`, a DXF in `units`): a single-line version's lines,
    any other drawing's outlines. A CAD DRAWING (`cad`) is those lines, each once, as a DXF for a CAD
    program: its curves are arcs, it names its `units` (mm, cm, m, in or ft), and it is up to 100 m
    wide. A machine's SVG (cut-ready, or its lines), a DXF (its pieces or its lines), a CAD drawing, a
    3D print and a stencil take a `width`: the drawing made that wide, its height following its shape
    (as drawn when left out); a cut line's SVG and DXF too, its width the sticker's, the border in. Each
    is made from the stored result on first ask, after the unlock check.

    Args:
        id (UUID):
        format_ (str | Unset):
        as_ (DownloadConversionAs | Unset):  Default: 'svg'.
        size (DownloadConversionSize | Unset):
        units (DownloadConversionUnits | Unset):
        retrace (DownloadConversionRetrace | Unset):
        height (str | Unset):
        width (str | Unset):
        plate (DownloadConversionPlate | Unset):
        plate_mm (str | Unset):
        margin (str | Unset):
        heights (str | Unset):
        file (DownloadConversionFile | Unset):
        bridge (str | Unset):
        inks (str | Unset):
        layers (str | Unset):
        variant (UUID | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DownloadConversionResponse200 | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            format_=format_,
            as_=as_,
            size=size,
            units=units,
            retrace=retrace,
            height=height,
            width=width,
            plate=plate,
            plate_mm=plate_mm,
            margin=margin,
            heights=heights,
            file=file,
            bridge=bridge,
            inks=inks,
            layers=layers,
            variant=variant,
        )
    ).parsed
