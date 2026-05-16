from __future__ import annotations

from dataclasses import dataclass, field
from typing import List

from .schema import Action, ActionType, ScreenSize


@dataclass
class GuardResult:
    action: Action
    warnings: List[str] = field(default_factory=list)
    blocked: bool = False


class ActionGuard:
    """Post-process model actions before execution.

    The guard focuses on simple but useful engineering constraints:
    1. keep click coordinates inside the screen;
    2. detect duplicated actions;
    3. block premature COMPLETE when required keywords are not observed.
    """

    def __init__(self, screen: ScreenSize, duplicate_window: int = 3) -> None:
        self.screen = screen
        self.duplicate_window = duplicate_window
        self.history: list[str] = []

    def validate(self, action: Action, screen_text: str = "") -> GuardResult:
        warnings: list[str] = []
        blocked = False

        if action.action_type == ActionType.CLICK:
            original = (action.x, action.y)
            action.x = min(max(action.x or 0, 0), self.screen.width - 1)
            action.y = min(max(action.y or 0, 0), self.screen.height - 1)
            if original != (action.x, action.y):
                warnings.append(f"Coordinate clamped from {original} to {(action.x, action.y)}")

        command = action.to_command()
        recent = self.history[-self.duplicate_window :]
        if command in recent and action.action_type != ActionType.COMPLETE:
            warnings.append("Repeated action detected in recent history")
            blocked = True

        if action.action_type == ActionType.COMPLETE and "success" not in screen_text.lower():
            warnings.append("COMPLETE is blocked because success signal is missing")
            blocked = True

        if not blocked:
            self.history.append(command)

        return GuardResult(action=action, warnings=warnings, blocked=blocked)
