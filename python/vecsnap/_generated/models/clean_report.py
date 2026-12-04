from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.clean_report_anchor_points import CleanReportAnchorPoints
    from ..models.clean_report_colors_type_0 import CleanReportColorsType0
    from ..models.clean_report_file_size import CleanReportFileSize
    from ..models.clean_report_steps import CleanReportSteps


T = TypeVar("T", bound="CleanReport")


@_attrs_define
class CleanReport:
    """What a Clean did: the anchors before and after, the upload's size, the distance kept, each step that acted.

    Attributes:
        anchor_points (CleanReportAnchorPoints): The upload's anchor points, and the result's.
        file_size (CleanReportFileSize): The upload's bytes (null when not recorded); the result's are its formats'.
        max_move (float): The distance in px every outline was kept within.
        steps (CleanReportSteps): Each step that acted, by its setting's name: how many shapes it changed (`background`:
            1, found; `maxColors`: how many colors it merged away).
        colors (CleanReportColorsType0 | None): The upload's colors and the result's, when a colors cap was asked; null
            when not.
    """

    anchor_points: CleanReportAnchorPoints
    file_size: CleanReportFileSize
    max_move: float
    steps: CleanReportSteps
    colors: CleanReportColorsType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.clean_report_colors_type_0 import CleanReportColorsType0

        anchor_points = self.anchor_points.to_dict()

        file_size = self.file_size.to_dict()

        max_move = self.max_move

        steps = self.steps.to_dict()

        colors: dict[str, Any] | None
        if isinstance(self.colors, CleanReportColorsType0):
            colors = self.colors.to_dict()
        else:
            colors = self.colors

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "anchorPoints": anchor_points,
                "fileSize": file_size,
                "maxMove": max_move,
                "steps": steps,
                "colors": colors,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.clean_report_anchor_points import (
            CleanReportAnchorPoints,
        )
        from ..models.clean_report_colors_type_0 import (
            CleanReportColorsType0,
        )
        from ..models.clean_report_file_size import CleanReportFileSize
        from ..models.clean_report_steps import CleanReportSteps

        d = dict(src_dict)
        anchor_points = CleanReportAnchorPoints.from_dict(d.pop("anchorPoints"))

        file_size = CleanReportFileSize.from_dict(d.pop("fileSize"))

        max_move = d.pop("maxMove")

        steps = CleanReportSteps.from_dict(d.pop("steps"))

        def _parse_colors(data: object) -> CleanReportColorsType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                colors_type_0 = CleanReportColorsType0.from_dict(data)

                return colors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CleanReportColorsType0 | None, data)

        colors = _parse_colors(d.pop("colors"))

        clean_report = cls(
            anchor_points=anchor_points,
            file_size=file_size,
            max_move=max_move,
            steps=steps,
            colors=colors,
        )

        clean_report.additional_properties = d
        return clean_report

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
