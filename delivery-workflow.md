# Delivery workflow

1. **Intake:** identify business outcome, scope, constraints, and risk.
2. **Discovery:** inspect current repository and runtime assumptions.
3. **Explore:** use OpenSpec explore for uncertainty and questions.
4. **Propose:** create a change with requirements and design.
5. **Contract:** agree API, database, event, and UI contracts.
6. **Tasks:** split work into independently verifiable tasks.
7. **Implement:** delegate bounded tasks; avoid concurrent conflicting edits.
8. **Verify:** run tests and compare implementation with OpenSpec.
9. **Review:** independent code and security review.
10. **Correct:** resolve findings and rerun relevant tests.
11. **Commit:** inspect staged diff; use conventional commit.
12. **PR:** push branch and create PR with evidence. No merge/deploy.

OpenSpec command names vary by version/profile. Current OpenSpec 2.x commonly exposes `/opsx:explore`, `/opsx:propose`, `/opsx:apply`, `/opsx:verify`, `/opsx:sync`, and `/opsx:archive`; installed skills and CLI output are authoritative for the target project.
