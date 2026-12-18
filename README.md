# ai-config

Reusable agent skills and custom subagent definitions for Codex and GitHub Copilot.

## Included configuration

### Skills

- `software-design`: Implements and refactors code with maintainable design, focused unit tests, and useful documentation.

### Agents

- `design-reviewer`: Reviews code changes for design red flags and gives read-only, actionable feedback.

### Hooks

- `.codex/hooks/hooks.json` and `.copilot/hooks/hooks.json`: Codex and GitHub Copilot hook configurations.
- `scripts/hooks/`: Shared Python scripts used by the hooks.
- The Copilot `rm` hook asks for approval in interactive sessions. Codex `PreToolUse` hooks do not support an `ask` decision, so Codex uses its native permission policy instead.

## Sync global configuration

```bash
./scripts/sync-config.sh
```
