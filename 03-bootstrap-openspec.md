# Prompt: install and initialize OpenSpec

Run these steps in the target repository after reviewing the official OpenSpec setup instructions for the current release.

Typical bootstrap:
1. Check `node --version` and `npm --version`.
2. Install the current OpenSpec CLI using the official documented command, commonly `npm install -g @fission-ai/openspec@latest`.
3. Run `openspec init` and select Claude Code integration when prompted.
4. Review generated `openspec/config.yaml`, profile, and generated skill links/copies.
5. Run `openspec update` if the docs/CLI indicate integrations need refreshing.
6. Restart Claude Code and inspect available `/opsx:*` or `/openspec-*` skills.
7. Run an explore-only test; do not create or implement a real change during bootstrap.

Do not assume old `/opsx:` command files or OpenSpec 1.x syntax. OpenSpec 2.x uses skills; exact invocation depends on CLI version and installed profile. Do not overwrite `.agents/skills` or `.claude/skills` custom content. If a command differs, inspect `openspec --help`, `openspec config profile`, and official docs.
