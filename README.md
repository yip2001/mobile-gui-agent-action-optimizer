# Mobile GUI Agent Action Optimizer

> A lightweight, publishable demo project for mobile GUI Agent task execution.  
> 面向移动端 GUI Agent 多步任务执行场景的动作约束、Prompt 构造与失败案例复盘工具。

## Project Background

Mobile GUI Agents need to complete tasks by observing a user instruction, a screenshot description, and historical actions, then generating the next executable action such as opening an app, clicking a coordinate, typing text, scrolling a page, or completing the task.

In practice, GUI Agents often fail because of:

- inaccurate click coordinates;
- repeated actions;
- invalid action formats;
- premature `COMPLETE` before the task is actually finished;
- missing state memory across multiple steps.

This project provides a small but complete engineering demo to standardize action output, constrain unsafe actions, analyze failure cases, and build clearer prompts for GUI Agent decision-making.

## Key Features

- **Structured Action Schema**: supports `OPEN`, `CLICK`, `TYPE`, `SCROLL`, and `COMPLETE` actions.
- **Action Parsing and Validation**: parses model outputs and checks whether they follow the allowed action format.
- **Coordinate Correction**: clamps click coordinates into the valid screen range.
- **Duplicate Action Guard**: detects repeated operations and prevents the agent from getting stuck.
- **Prompt Builder**: builds a structured prompt from task, screen state, and action history.
- **Failure Case Replay**: summarizes common GUI Agent failure patterns from historical records.

## Repository Structure

```text
mobile-gui-agent-action-optimizer/
├── README.md
├── requirements.txt
├── src/
│   └── gui_agent_policy/
│       ├── __init__.py
│       ├── schema.py
│       ├── action_parser.py
│       ├── executor_guard.py
│       ├── prompt_builder.py
│       ├── replay_analyzer.py
│       └── demo.py
├── examples/
│   ├── sample_task.json
│   └── failure_cases.json
└── tests/
    ├── test_action_parser.py
    └── test_executor_guard.py
```

## Quick Start

```bash
pip install -r requirements.txt
python -m src.gui_agent_policy.demo
```

Run tests:

```bash
pytest -q
```

## Example Action Format

```text
OPEN(app="Meituan")
CLICK(x=512, y=830)
TYPE(text="coffee")
SCROLL(direction="down")
COMPLETE()
```

## Demo Output

The demo will:

1. build a structured GUI Agent prompt;
2. parse several simulated model outputs;
3. validate and correct actions;
4. detect duplicate actions;
5. summarize failure cases.

## My Role

This project is a cleaned and reproducible demo inspired by GUI Agent task-execution practice. My work focuses on:

- prompt template design;
- action-space formatting and constraints;
- failure case replay and debugging;
- coordinate correction and duplicate-action prevention;
- using AI Coding tools to accelerate code reading, debugging, and script generation.

## Notes

This repository is a public demo version. It does not include any private competition data, proprietary baseline code, or confidential evaluation materials.
