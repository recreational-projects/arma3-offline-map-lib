"""Implements `Marker`."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal, Self

from attrs import define, field
from attrs.validators import in_, instance_of, optional

from arma3_offline_map_lib.position_2d import Position2D

if TYPE_CHECKING:
    from arma3_offline_map_lib.types_ import DictNode


@define(kw_only=True, frozen=True)
class Marker:
    """Represents a map marker."""

    @classmethod
    def from_data(cls, data: DictNode) -> Self:
        """Construct `Marker` from data parsed from `mission.sqm`."""
        if data["dataType"] != "Marker":
            err_msg = "Can't construct Marker from non-marker data."
            raise ValueError(err_msg)

        return cls(
            name=data["name"],
            position=Position2D.from_a3_position(data["position"]),
            marker_type=data.get("markerType"),
            type_=data["type"],
        )

    name: str = field(validator=instance_of(str))
    """Corresponds to 'Variable Name' in the editor."""
    position: Position2D
    """NB: markers don't have a settable Z (height) position in the editor."""
    marker_type: Literal["ELLIPSE", "RECTANGLE"] | None = field(
        validator=optional(in_({"ELLIPSE", "RECTANGLE"}))
    )
    """Area markers have a value; icon markers have `None`."""
    type_: str = field(validator=instance_of(str))
    """For area markers, same as `marker_type`, but lowercase."""
