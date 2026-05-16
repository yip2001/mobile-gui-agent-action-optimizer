from __future__ import annotations

from typing import Iterable


ALLOWED_ACTIONS = [
    'OPEN(app="...")',
    'CLICK(x=..., y=...)',
    'TYPE(text="...")',
    'SCROLL(direction="up/down/left/right")',
    'COMPLETE()',
]


def build_prompt(task: str, screen_description: str, history: Iterable[str]) -> str:
    history_text = "\n".join(f"{i + 1}. {a}" for i, a in enumerate(history)) or "No previous action."
    action_text = "\n".join(f"- {a}" for a in ALLOWED_ACTIONS)

    return f"""You are a mobile GUI Agent. Decide the next executable action.

Task:
{task}

Current screen description:
{screen_description}

Action history:
{history_text}

Allowed actions:
{action_text}

Rules:
1. Output exactly one action.
2. Do not repeat recent actions.
3. Use COMPLETE only when the task has clearly succeeded.
4. For CLICK, choose coordinates near the center of the target element.

Next action:"""
