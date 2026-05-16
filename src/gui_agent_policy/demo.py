from __future__ import annotations

import json
from pathlib import Path

from .action_parser import ActionParseError, parse_action
from .executor_guard import ActionGuard
from .prompt_builder import build_prompt
from .replay_analyzer import analyze_failures
from .schema import ScreenSize


ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    sample = json.loads((ROOT / "examples" / "sample_task.json").read_text(encoding="utf-8"))
    prompt = build_prompt(
        task=sample["task"],
        screen_description=sample["screen_description"],
        history=sample["history"],
    )
    print("===== Prompt =====")
    print(prompt)

    print("\n===== Action Guard Demo =====")
    guard = ActionGuard(ScreenSize(width=1080, height=2400))
    simulated_outputs = [
        'CLICK(x=1200, y=830)',
        'CLICK(x=1079, y=830)',
        'CLICK(x=1079, y=830)',
        'TYPE(text="coffee")',
        'COMPLETE()',
    ]

    for output in simulated_outputs:
        try:
            action = parse_action(output)
            result = guard.validate(action, screen_text=sample["screen_description"])
            print(f"raw={output} -> action={result.action.to_command()}, blocked={result.blocked}, warnings={result.warnings}")
        except ActionParseError as exc:
            print(f"raw={output} -> parse error: {exc}")

    print("\n===== Failure Analysis =====")
    failures = json.loads((ROOT / "examples" / "failure_cases.json").read_text(encoding="utf-8"))
    print(analyze_failures(failures))


if __name__ == "__main__":
    main()
