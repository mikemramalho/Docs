# Prompt: install AISEF in a repository

You are installing AISEF, a reusable engineering framework. First inspect the target repository and git status. Do not overwrite user changes.

Tasks:
1. Explain the repository's current stack, structure, conventions, build/test commands, and existing Claude/OpenSpec configuration.
2. Compare existing files with this framework. Merge carefully; preserve local customizations.
3. Copy only missing framework files or propose diffs for conflicts.
4. Do not enable dangerous permissions, hooks, bypassPermissions, or unrestricted filesystem/network access.
5. Validate YAML/JSON/frontmatter and run scripts/validate-framework.py.
6. Provide exact installation changes and remaining manual steps.
7. Do not install packages, alter secrets, commit, push, or create PR unless explicitly requested.
