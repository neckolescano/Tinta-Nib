# Review checklist

Replace these with your team's own rules.

## Correctness
- Errors from network, file and database calls are handled, not swallowed.
- Edge cases: empty lists, null/undefined, zero, very large input.
- Async code awaits what it needs; no unhandled promise rejections.

## Security
- No secrets, API keys or tokens in code or logs.
- User input is validated before it reaches a database query, shell command or HTML.
- New endpoints check authentication and authorization.

## Tests
- New behavior has a test. Bug fixes have a test that failed before the fix.

## Project rules
- (Add your rules here, e.g. "State management uses Riverpod", "All dates stored in UTC".)
