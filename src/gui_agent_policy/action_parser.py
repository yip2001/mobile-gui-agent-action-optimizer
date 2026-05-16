from __future__ import annotations

import re
from typing import Match

from .schema import Action, ActionType


_ACTION_RE = re.compile(r"^(?P<name>OPEN|CLICK|TYPE|SCROLL|COMPLETE)\((?P<body>.*)\)$")
_KV_RE = re.compile(r"(\w+)\s*=\s*(\".*?\"|'.*?'|-?\d+)")


class ActionParseError(ValueError):
    """Raised when a model output cannot be parsed into a valid action."""


def _strip_quote(value: str) -> str:
    if (value.startswith('"') and value.endswith('"')) or (
        value.startswith("'") and value.endswith("'")
    ):
        return value[1:-1]
    return value


def _extract_pairs(body: str) -> dict[str, str]:
    return {k: _strip_quote(v) for k, v in _KV_RE.findall(body)}


def parse_action(output: str) -> Action:
    """Parse a model output string into an Action.

    Supported formats:
        OPEN(app="Meituan")
        CLICK(x=100, y=200)
        TYPE(text="coffee")
        SCROLL(direction="down")
        COMPLETE()
    """
    text = output.strip()
    match: Match[str] | None = _ACTION_RE.match(text)
    if not match:
        raise ActionParseError(f"Invalid action format: {output}")

    name = match.group("name")
    body = match.group("body")
    pairs = _extract_pairs(body)
    action_type = ActionType(name)

    if action_type == ActionType.OPEN:
        app = pairs.get("app")
        if not app:
            raise ActionParseError("OPEN requires app")
        return Action(action_type=action_type, app=app)

    if action_type == ActionType.CLICK:
        if "x" not in pairs or "y" not in pairs:
            raise ActionParseError("CLICK requires x and y")
        return Action(action_type=action_type, x=int(pairs["x"]), y=int(pairs["y"]))

    if action_type == ActionType.TYPE:
        typed_text = pairs.get("text")
        if typed_text is None:
            raise ActionParseError("TYPE requires text")
        return Action(action_type=action_type, text=typed_text)

    if action_type == ActionType.SCROLL:
        direction = pairs.get("direction")
        if direction not in {"up", "down", "left", "right"}:
            raise ActionParseError("SCROLL direction must be one of up/down/left/right")
        return Action(action_type=action_type, direction=direction)

    return Action(action_type=action_type)
