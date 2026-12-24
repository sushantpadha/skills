@AGENTS.md

## Delegation

- Set `model` explicitly on every Agent call. Use `haiku` for mechanical passes, `sonnet` for routine tasks, and `opus` only when I ask or the task truly needs it. An omitted `model` inherits the parent model.
- Prefix supported shell commands with `rtk` yourself. A hook rewrites unprefixed ones, and in auto mode that rewrite bounces the call for a second review.

## Browser work

- After a browser action fails with a stale or missing element, take a fresh snapshot and use a locator from it before retrying.
