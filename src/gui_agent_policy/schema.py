from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class ActionType(str, Enum):
    OPEN = "OPEN"
    CLICK = "CLICK"
    TYPE = "TYPE"
    SCROLL = "SCROLL"
    COMPLETE = "COMPLETE"


@dataclass(frozen=True)
class ScreenSize:
    width: int = 1080
    height: int = 2400


@dataclass
class Action:
    action_type: ActionType
    app: Optional[str] = None
    x: Optional[int] = None
    y: Optional[int] = None
    text: Optional[str] = None
    direction: Optional[str] = None

    def to_command(self) -> str:
        if self.action_type == ActionType.OPEN:
            return f'OPEN(app="{self.app}")'
        if self.action_type == ActionType.CLICK:
            return f"CLICK(x={self.x}, y={self.y})"
        if self.action_type == ActionType.TYPE:
            return f'TYPE(text="{self.text}")'
        if self.action_type == ActionType.SCROLL:
            return f'SCROLL(direction="{self.direction}")'
        return "COMPLETE()"
