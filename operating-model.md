# Operating model

## Work classes
- Trivial: localized, low-risk edit; use lightweight plan and tests.
- Standard: feature/bug/refactor spanning components; OpenSpec change required.
- High-risk: security, DLP policy, personal data, auth, migrations, public API, cross-service contract, production behavior; mandatory human checkpoint before implementation and before release.

## Human checkpoints
1. Product/requirements ambiguity affecting expected behavior.
2. Architecture decision with material cost, security, data, or compatibility consequences.
3. New external dependency or permission scope.
4. Sensitive-data collection, retention, or export changes.
5. Destructive migration or irreversible operation.
6. PR creation if repository policy or CLI prompts for authorization.
7. All merge and production deployment actions.

## Work item lifecycle
Intake -> Discover -> Explore/Propose -> Specify -> Design -> Tasks -> Contract agreement -> Implement -> Verify -> Review -> Commit -> PR -> Human merge/deploy.

## Handoffs
Each agent returns: task, findings, files touched, decisions, tests, risks, blockers, and next owner. The Chief Architect checks that handoffs are complete and consistent.
