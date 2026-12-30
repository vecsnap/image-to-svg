from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.picture_of import PictureOf, check_picture_of
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.edge_color import EdgeColor


T = TypeVar("T", bound="Picture")


@_attrs_define
class Picture:
    """A picture of an image, signed for the hour.

    Attributes:
        url (str): The same URL for an hour: a browser's cache holds it.
        expires_in (int): Seconds left of the URL's life.
        of (PictureOf): What it shows: the drawing (`result`), or the upload a version is made from (`upload`).
        edge (list[EdgeColor] | Unset): The colors a transparent drawing meets the page with, each with its share of the
            drawing's edge (0 to 1), the largest first: white here means it needs a dark page to be seen. Empty when nothing
            of it is clear. Absent where it was not read: a file with no picture, a conversion made before 2026-12-29.
    """

    url: str
    expires_in: int
    of: PictureOf
    edge: list[EdgeColor] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        expires_in = self.expires_in

        of: str = self.of

        edge: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.edge, Unset):
            edge = []
            for edge_item_data in self.edge:
                edge_item = edge_item_data.to_dict()
                edge.append(edge_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "expiresIn": expires_in,
                "of": of,
            }
        )
        if edge is not UNSET:
            field_dict["edge"] = edge

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.edge_color import EdgeColor

        d = dict(src_dict)
        url = d.pop("url")

        expires_in = d.pop("expiresIn")

        of = check_picture_of(d.pop("of"))

        _edge = d.pop("edge", UNSET)
        edge: list[EdgeColor] | Unset = UNSET
        if _edge is not UNSET:
            edge = []
            for edge_item_data in _edge:
                edge_item = EdgeColor.from_dict(edge_item_data)

                edge.append(edge_item)

        picture = cls(
            url=url,
            expires_in=expires_in,
            of=of,
            edge=edge,
        )

        picture.additional_properties = d
        return picture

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
