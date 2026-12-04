from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.get_conversion_facts_response_200_lane_type_0 import (
    GetConversionFactsResponse200LaneType0,
    check_get_conversion_facts_response_200_lane_type_0,
)

if TYPE_CHECKING:
    from ..models.get_conversion_facts_response_200_colors_item import (
        GetConversionFactsResponse200ColorsItem,
    )
    from ..models.get_conversion_facts_response_200_plot_type_0 import (
        GetConversionFactsResponse200PlotType0,
    )
    from ..models.get_conversion_facts_response_200_summary import (
        GetConversionFactsResponse200Summary,
    )


T = TypeVar("T", bound="GetConversionFactsResponse200")


@_attrs_define
class GetConversionFactsResponse200:
    """
    Attributes:
        summary (GetConversionFactsResponse200Summary):
        colors (list[GetConversionFactsResponse200ColorsItem]):
        ground (None | str): The ground the engine detected, kept or not, or null.
        lane (GetConversionFactsResponse200LaneType0 | None): The upload's lane: `in` or `photo`; null when not read.
        line_art (bool | None): Whether the drawing is line art, read from the result; null when not read.
        plot (GetConversionFactsResponse200PlotType0 | None): A single-line version's figures for a machine; null for
            any other, or when not read.
    """

    summary: GetConversionFactsResponse200Summary
    colors: list[GetConversionFactsResponse200ColorsItem]
    ground: None | str
    lane: GetConversionFactsResponse200LaneType0 | None
    line_art: bool | None
    plot: GetConversionFactsResponse200PlotType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_conversion_facts_response_200_plot_type_0 import (
            GetConversionFactsResponse200PlotType0,
        )

        summary = self.summary.to_dict()

        colors = []
        for colors_item_data in self.colors:
            colors_item = colors_item_data.to_dict()
            colors.append(colors_item)

        ground: None | str
        ground = self.ground

        lane: None | str
        if isinstance(self.lane, str):
            lane = self.lane
        else:
            lane = self.lane

        line_art: bool | None
        line_art = self.line_art

        plot: dict[str, Any] | None
        if isinstance(self.plot, GetConversionFactsResponse200PlotType0):
            plot = self.plot.to_dict()
        else:
            plot = self.plot

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "summary": summary,
                "colors": colors,
                "ground": ground,
                "lane": lane,
                "lineArt": line_art,
                "plot": plot,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_conversion_facts_response_200_colors_item import (
            GetConversionFactsResponse200ColorsItem,
        )
        from ..models.get_conversion_facts_response_200_plot_type_0 import (
            GetConversionFactsResponse200PlotType0,
        )
        from ..models.get_conversion_facts_response_200_summary import (
            GetConversionFactsResponse200Summary,
        )

        d = dict(src_dict)
        summary = GetConversionFactsResponse200Summary.from_dict(d.pop("summary"))

        colors = []
        _colors = d.pop("colors")
        for colors_item_data in _colors:
            colors_item = GetConversionFactsResponse200ColorsItem.from_dict(
                colors_item_data
            )

            colors.append(colors_item)

        def _parse_ground(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ground = _parse_ground(d.pop("ground"))

        def _parse_lane(data: object) -> GetConversionFactsResponse200LaneType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                lane_type_0 = check_get_conversion_facts_response_200_lane_type_0(data)

                return lane_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetConversionFactsResponse200LaneType0 | None, data)

        lane = _parse_lane(d.pop("lane"))

        def _parse_line_art(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        line_art = _parse_line_art(d.pop("lineArt"))

        def _parse_plot(data: object) -> GetConversionFactsResponse200PlotType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                plot_type_0 = GetConversionFactsResponse200PlotType0.from_dict(data)

                return plot_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetConversionFactsResponse200PlotType0 | None, data)

        plot = _parse_plot(d.pop("plot"))

        get_conversion_facts_response_200 = cls(
            summary=summary,
            colors=colors,
            ground=ground,
            lane=lane,
            line_art=line_art,
            plot=plot,
        )

        get_conversion_facts_response_200.additional_properties = d
        return get_conversion_facts_response_200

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
