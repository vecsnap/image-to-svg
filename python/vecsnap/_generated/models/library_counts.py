from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

T = TypeVar("T", bound="LibraryCounts")


@_attrs_define
class LibraryCounts:
    """How many images each filter shows.

    Attributes:
        all_ (int):
        unlocked (int):
        not_downloaded (int):
        failed (int):
        deleted (int): How many wait in Recently deleted.
    """

    all_: int
    unlocked: int
    not_downloaded: int
    failed: int
    deleted: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        all_ = self.all_

        unlocked = self.unlocked

        not_downloaded = self.not_downloaded

        failed = self.failed

        deleted = self.deleted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "all": all_,
                "unlocked": unlocked,
                "notDownloaded": not_downloaded,
                "failed": failed,
                "deleted": deleted,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        all_ = d.pop("all")

        unlocked = d.pop("unlocked")

        not_downloaded = d.pop("notDownloaded")

        failed = d.pop("failed")

        deleted = d.pop("deleted")

        library_counts = cls(
            all_=all_,
            unlocked=unlocked,
            not_downloaded=not_downloaded,
            failed=failed,
            deleted=deleted,
        )

        library_counts.additional_properties = d
        return library_counts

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
