# AGENTS.md (scope rules for Kimi K3.2 Flash and other coding agents)

Copy this file to the root of your project and edit the paths.

## Scope

- Work only inside the folders named in the task. If none are named, work only in `src/` and `tests/`.
- Do not read, edit or delete files outside that scope. If the task needs it, stop and ask.
- Never touch `.env`, credentials, CI config, lockfiles or build config unless the task says so.

## Effort and length

- Prefer the simplest change that solves the task.
- Keep replies short: what changed, how it was verified, what is left.
- Stop after two polish passes on visual work unless asked for more.

## Verification

- Run the tests and the build before saying you are done. Paste the command and the result.
- Do not skip, delete or weaken tests to make them pass.
