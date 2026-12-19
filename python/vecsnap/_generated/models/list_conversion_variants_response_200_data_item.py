from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.list_conversion_variants_response_200_data_item_colors import (
        ListConversionVariantsResponse200DataItemColors,
    )
    from ..models.list_conversion_variants_response_200_data_item_edits_item import (
        ListConversionVariantsResponse200DataItemEditsItem,
    )


T = TypeVar("T", bound="ListConversionVariantsResponse200DataItem")


@_attrs_define
class ListConversionVariantsResponse200DataItem:
    """
    Attributes:
        id (UUID): A REVISION of the result: GET /conversions/{id}/download?variant=<id> downloads it.
        edits (list[ListConversionVariantsResponse200DataItemEditsItem]): Its edits, in the order applied (before its
            colors); [] for a recolor.
        colors (ListConversionVariantsResponse200DataItemColors): Its canonical mapping: lowercase, identity pairs
            dropped.
        used_at (datetime.datetime):
        in_use (bool): Whether the result is this revision now: the last used, until its person goes back to the result
            as converted. At most one is.
    """

    id: UUID
    edits: list[ListConversionVariantsResponse200DataItemEditsItem]
    colors: ListConversionVariantsResponse200DataItemColors
    used_at: datetime.datetime
    in_use: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        edits = []
        for edits_item_data in self.edits:
            edits_item = edits_item_data.to_dict()
            edits.append(edits_item)

        colors = self.colors.to_dict()

        used_at = self.used_at.isoformat()

        in_use = self.in_use

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "edits": edits,
                "colors": colors,
                "usedAt": used_at,
                "inUse": in_use,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.list_conversion_variants_response_200_data_item_colors import (
            ListConversionVariantsResponse200DataItemColors,
        )
        from ..models.list_conversion_variants_response_200_data_item_edits_item import (
            ListConversionVariantsResponse200DataItemEditsItem,
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        edits = []
        _edits = d.pop("edits")
        for edits_item_data in _edits:
            edits_item = ListConversionVariantsResponse200DataItemEditsItem.from_dict(
                edits_item_data
            )

            edits.append(edits_item)

        colors = ListConversionVariantsResponse200DataItemColors.from_dict(
            d.pop("colors")
        )

        used_at = datetime.datetime.fromisoformat(d.pop("usedAt"))

        in_use = d.pop("inUse")

        list_conversion_variants_response_200_data_item = cls(
            id=id,
            edits=edits,
            colors=colors,
            used_at=used_at,
            in_use=in_use,
        )

        list_conversion_variants_response_200_data_item.additional_properties = d
        return list_conversion_variants_response_200_data_item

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
