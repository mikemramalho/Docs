# Architecture and responsibility model

## Coordination model
The main Claude Code session acts as Chief Architect. It owns task decomposition, sequencing, coordination, and final synthesis. Domain agents are isolated specialists invoked for bounded work. This is a logical hierarchy, not a persistent distributed service or autonomous background workforce.

## Agent catalog
| Agent | Owns | Must not |
|---|---|---|
| chief-architect | Orchestration, sequencing, status | Merge/deploy |
| product-owner | Outcomes, requirements, acceptance | Invent stakeholder decisions |
| business-analyst | Domain model, rules, workflows | Change scope unilaterally |
| solution-architect | Components, contracts, ADRs | Impose patterns without evidence |
| backend-engineer | Java/Spring implementation | Change API contracts unilaterally |
| frontend-engineer | Angular/MFE implementation | Invent APIs or rely on UI auth |
| database-engineer | PostgreSQL and migrations | Run destructive production SQL |
| qa-engineer | Test strategy and execution | Weaken tests to mask defects |
| security-engineer | Threat model, privacy, DLP | Expose real customer data |
| devops-engineer | Docker, CI, build | Deploy production |
| code-reviewer | Independent diff review | Solely approve own code |

## Parallelism policy
Parallelize discovery, review, and implementation only when file ownership is disjoint and interfaces are agreed. Use a single writer for shared contracts, migrations, package manifests, lockfiles, and central routing/configuration unless explicit coordination exists.
