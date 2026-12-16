# PPT Workflow

[中文](README.md) · [MIT](LICENSE)

An Agent Skill for planning and delivering presentations. Keep source notes, design decisions, slide cues, speaker notes and checks in portable Markdown files. The workflow instructions and templates are in Chinese.

## Install in Codex

```sh
git clone --branch v0.1 https://github.com/lqx7626-create/ppt-workflow.git "$HOME/.codex/skills/ppt-workflow"
```

Start a new session and try this prompt.

> $ppt-workflow Prepare an eight-minute talk from my notes. Write in English. Show me the central argument and slide plan before producing the deck.

## Project tools

Run from the repository root with Python 3.9+ and no third-party packages.

```sh
python scripts/project.py init my-talk
python scripts/project.py check examples/demo 110 130
```

Initialization preserves existing files. The [example](examples/demo/03-逐页分镜.md) totals 120 seconds across three slides. Replace examples/demo with your own folder after filling in the storyboard. Use consecutive slide numbers and whole seconds. The optional minimum and maximum are inclusive. Invalid input and out-of-range totals return a nonzero exit code.

The helper calculates planned time. Actual rehearsal, PPTX generation, animations and rendering depend on the host and its tools. See the [workflow](SKILL.md) and [review checklist](references/review.md).
