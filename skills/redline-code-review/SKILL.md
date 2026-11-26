---
name: redline-code-review
description: Reviews code changes against the team's checklist and reports problems ranked by severity with file and line references. Use when the user asks for a code review, a PR review, or to check a diff or branch before merging.
---

# Redline: code review

## Workflow
1. Get the change: `git diff main...HEAD` (or the PR diff with `gh pr diff <number>`).
2. Read [reference/checklist.md](reference/checklist.md).
3. Read each changed file in full, not only the diff lines, so you understand the context.
4. Report using the format below. Only report problems you can point to in the code.

## Report format
```
## Must fix
- path/file.ts:42 — what is wrong, and what breaks because of it. Suggested fix.

## Should fix
- ...

## Nits
- ...

Verdict: Approve / Approve with fixes / Request changes
```
Leave out empty sections. If there are no problems, say so in one line.

## Rules
- Severity: **Must fix** = bug, security hole, data loss, broken build. **Should fix** = likely bug or maintainability problem. **Nit** = style.
- Do not comment on formatting the linter already enforces.
- Do not suggest rewrites of code the change did not touch.
