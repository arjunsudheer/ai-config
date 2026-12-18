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

## Sync global configuration

```bash
./scripts/sync-config.sh
```
