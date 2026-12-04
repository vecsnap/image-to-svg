from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.get_conversion_facts_response_200_colors_item_roles_item import (
    GetConversionFactsResponse200ColorsItemRolesItem,
    check_get_conversion_facts_response_200_colors_item_roles_item,
)

T = TypeVar("T", bound="GetConversionFactsResponse200ColorsItem")


@_attrs_define
class GetConversionFactsResponse200ColorsItem:
    """
    Attributes:
        key (str):
        roles (list[GetConversionFactsResponse200ColorsItemRolesItem]):
        area (float): Its share of the frame, 0 to 1: for order and words.
    """

    key: str
    roles: list[GetConversionFactsResponse200ColorsItemRolesItem]
    area: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        roles = []
        for roles_item_data in self.roles:
            roles_item: str = roles_item_data
            roles.append(roles_item)

        area = self.area

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "roles": roles,
                "area": area,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        key = d.pop("key")

        roles = []
        _roles = d.pop("roles")
        for roles_item_data in _roles:
            roles_item = check_get_conversion_facts_response_200_colors_item_roles_item(
                roles_item_data
            )

            roles.append(roles_item)

        area = d.pop("area")

        get_conversion_facts_response_200_colors_item = cls(
            key=key,
            roles=roles,
            area=area,
        )

        get_conversion_facts_response_200_colors_item.additional_properties = d
        return get_conversion_facts_response_200_colors_item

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
