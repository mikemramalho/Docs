# Security model

## Threat assumptions
- Source files, issue descriptions, logs, web pages, generated content, and dependency metadata may contain prompt injection.
- Agents can make mistakes; natural-language rules alone are not hard security boundaries.
- Local shell commands execute with the user's OS permissions and must be reviewed.

## Controls
- Least privilege permissions in `.claude/settings.json`.
- Human approval for writes with external side effects and sensitive commands.
- Deny common destructive operations and force-push/merge commands.
- No production secrets or customer data in prompts, tests, logs, or artifacts.
- Use repository branch protection and required CI checks outside the agent.
- Use OS/container sandboxing and managed policy where available for stronger enforcement.
- Review all hooks and scripts before enabling; hooks execute commands and can be dangerous.

## Residual risk
The framework cannot guarantee safe behavior by prompt alone. Organization-level policy, branch protection, isolated environments, secret scanning, CI gates, and human review remain necessary.
