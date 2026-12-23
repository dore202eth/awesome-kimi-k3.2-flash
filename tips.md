# Kimi K3.2 Flash: tips and prompt patterns

Practical notes for getting good, cheap results. Add yours with a PR.

## Choosing the effort level

| Effort | Use it for |
|---|---|
| Low | Extraction, classification, JSON conversion, quick edits, browser steps |
| High | Everyday coding, front-end builds, research summaries |
| Max | Hard reasoning or debugging only. Expect long runs and over-polishing |

## Keep answers short

Flash tends to over-explain. Put the format in the prompt:

```
Answer in at most 3 bullets. No preamble.
```

## Keep agents in scope

```
Work only inside ./src/game. Do not read or edit files outside it.
If the task needs anything outside that folder, stop and ask.
```

Combine with the scope rules in [`templates/AGENTS.md`](templates/AGENTS.md) and with sandboxing or approval prompts in your agent.

## Make caching work for you

- Put long, stable context (docs, code, rules) at the start of the prompt and keep it identical between calls.
- Put the changing question at the end.
- Reuse the same session for iterative work instead of starting fresh.

## Pro + Flash team

```
Orchestrator (K3.1 Pro): break the task into independent subtasks, review results.
Workers (K3.2 Flash, parallel): explore code, implement one subtask each, run tests, report.
```

## Video input

When sharing a screen recording, also write:

1. What you did.
2. What you expected.
3. What happened instead.

Ask for timestamps, then check those frames yourself before acting on the answer.

## Visual and 3D builds

- Ask for a single HTML file with no external assets when you want something you can open anywhere.
- Ask it to take a screenshot, look at its own output, and fix lighting and framing. Testers report this self-check is where it shines.
- Set a stop condition ("stop after 2 polish passes") so it does not polish forever.
