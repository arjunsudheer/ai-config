---
name: software-design
description: "Use when implementing or refactoring code with an emphasis on maintainable design, focused unit tests, and useful documentation."
license: Apache-2.0
---

# Software Design

Complexity accumulates incrementally; make small improvements as you work.

## Workflow

1. **Research before editing:** Use the Context7 CLI as the primary source for current documentation. If Context7 is unavailable, use fetch MCP as the fallback live documentation source. When documentation is not directly available, use the most reliable source available and keep the implementation aligned with the repository's conventions.

2. **Consider [software design principles](references/design.md#design-principles) before diving straight into the edits**. Does the requested change belong in the existing structure, or does it need a refactor the user should approve?

3. **Implement the requested change**. Make sure to follow repository conventions where appropriate.

4. **Add unit tests and appropriate documentation**. Unit tests should cover the behavior exposed by public interfaces, testing the expected case, edge cases, and error conditions when appropriate. Documentation should be maintained in the form of interface comments that explain the module at a high level, implementation comments (JavaDocs/Docstrings, or the language-specific equivalent), and inline comments to explain non-obvious decisions.

5. **Review and improve the change**. Ask the read-only `design-reviewer` custom agent to review the diff against the design principles and red flags in `references/design.md`. Provide the original request, the diff, and the affected public interfaces. Address useful local suggestions, rerun the relevant tests, then send the updated diff for another review. Repeat for up to three review rounds, stopping earlier when there are no actionable findings. Do not apply a finding that changes scope or requires a structural decision without user approval. Report any unresolved findings and why they remain.
