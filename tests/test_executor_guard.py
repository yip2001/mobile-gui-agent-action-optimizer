from src.gui_agent_policy.action_parser import parse_action
from src.gui_agent_policy.executor_guard import ActionGuard
from src.gui_agent_policy.schema import ScreenSize


def test_coordinate_clamp():
    guard = ActionGuard(ScreenSize(width=100, height=200))
    result = guard.validate(parse_action("CLICK(x=120, y=-3)"))
    assert result.action.x == 99
    assert result.action.y == 0
    assert result.warnings


def test_duplicate_block():
    guard = ActionGuard(ScreenSize())
    first = guard.validate(parse_action("CLICK(x=10, y=20)"))
    second = guard.validate(parse_action("CLICK(x=10, y=20)"))
    assert not first.blocked
    assert second.blocked


def test_complete_block_without_success():
    guard = ActionGuard(ScreenSize())
    result = guard.validate(parse_action("COMPLETE()"), screen_text="Home page")
    assert result.blocked
