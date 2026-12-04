from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    TypeVar,
    cast,
)
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.webhook_event_type import WebhookEventType, check_webhook_event_type

if TYPE_CHECKING:
    from ..models.conversion import Conversion


T = TypeVar("T", bound="WebhookEvent")


@_attrs_define
class WebhookEvent:
    """An event VecSnap POSTs to a webhook endpoint, signed by the Standard Webhooks scheme. Answer 2xx within 15 seconds.

    Attributes:
        object_ (Literal['event']):
        id (UUID): The same as the `webhook-id` header: dedupe on it, events may come more than once.
        type_ (WebhookEventType): `conversion.completed` (its result is ready), `conversion.failed` or
            `conversion.expired` (it ended without one).
        timestamp (datetime.datetime): When the conversion ended.
        livemode (bool):
        data (Conversion): A conversion: one image redrawn as SVG, and where it stands.
    """

    object_: Literal["event"]
    id: UUID
    type_: WebhookEventType
    timestamp: datetime.datetime
    livemode: bool
    data: Conversion
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_

        id = str(self.id)

        type_: str = self.type_

        timestamp = self.timestamp.isoformat()

        livemode = self.livemode

        data = self.data.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "type": type_,
                "timestamp": timestamp,
                "livemode": livemode,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.conversion import Conversion

        d = dict(src_dict)
        object_ = cast(Literal["event"], d.pop("object"))
        if object_ != "event":
            raise ValueError(f"object must match const 'event', got '{object_}'")

        id = UUID(d.pop("id"))

        type_ = check_webhook_event_type(d.pop("type"))

        timestamp = datetime.datetime.fromisoformat(d.pop("timestamp"))

        livemode = d.pop("livemode")

        data = Conversion.from_dict(d.pop("data"))

        webhook_event = cls(
            object_=object_,
            id=id,
            type_=type_,
            timestamp=timestamp,
            livemode=livemode,
            data=data,
        )

        webhook_event.additional_properties = d
        return webhook_event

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
