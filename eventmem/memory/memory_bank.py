"""Time-stamped object memory shared by agents."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional

from eventmem.env.observation import ObjectView


@dataclass
class MemoryEntry:
    view: ObjectView
    timestamp: int
    source: str = "observation"


class MemoryBank:
    """Keyed store of the latest known state of each object."""

    def __init__(self) -> None:
        self._entries: Dict[str, MemoryEntry] = {}

    def update(
        self,
        views: Iterable[ObjectView],
        timestamp: int,
        source: str = "observation",
    ) -> None:
        """Record every visible object in ``views``."""
        for view in views:
            if view.visible:
                self._entries[view.object_id] = MemoryEntry(
                    view=view, timestamp=timestamp, source=source
                )

    def get(self, object_id: str) -> Optional[MemoryEntry]:
        return self._entries.get(object_id)

    def all(self) -> List[MemoryEntry]:
        return list(self._entries.values())

    def stale(self, now: int, max_age: int) -> List[MemoryEntry]:
        """Entries not refreshed within ``max_age`` steps."""
        return [e for e in self._entries.values() if now - e.timestamp > max_age]

    def clear(self) -> None:
        self._entries.clear()

    def __len__(self) -> int:
        return len(self._entries)
