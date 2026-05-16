import pytest

from src.gui_agent_policy.action_parser import ActionParseError, parse_action
from src.gui_agent_policy.schema import ActionType


def test_parse_click():
    action = parse_action("CLICK(x=10, y=20)")
    assert action.action_type == ActionType.CLICK
    assert action.x == 10
    assert action.y == 20


def test_parse_type():
    action = parse_action('TYPE(text="coffee")')
    assert action.action_type == ActionType.TYPE
    assert action.text == "coffee"


def test_invalid_action():
    with pytest.raises(ActionParseError):
        parse_action("TAP(10,20)")
