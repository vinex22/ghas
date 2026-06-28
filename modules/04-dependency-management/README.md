# Module 4 — Dependency Management (Dependabot)

## Concepts (exam-critical)

- **Dependency graph** — parses manifests/lockfiles to map your dependencies. Prerequisite for the rest.
- **Dependabot alerts** — notify you when a dependency has a known vuln (from the **GitHub Advisory Database** / CVEs).
- **Dependabot security updates** — auto-open PRs to bump *vulnerable* deps to a safe version.
- **Dependabot version updates** — keep deps current on a schedule (configured via `.github/dependabot.yml`), independent of vulns.
- **Dependency review** — on a **pull request**, shows added/removed deps and flags any introducing known vulns *before* merge. Enforce with the dependency review Action / branch protection.
- Severity uses **CVSS**; advisories carry **GHSA** IDs (and often CVE IDs).

## Lab 4.1 — Trigger Dependabot alerts
[`vulnerable-app/requirements.txt`](../../vulnerable-app/requirements.txt) pins old, vulnerable
packages. After enabling Dependabot alerts (Module 1), check **Security → Dependabot**.

## Lab 4.2 — Version updates config
This repo ships [`.github/dependabot.yml`](../../.github/dependabot.yml). Watch Dependabot
open update PRs.

## Lab 4.3 — Dependency review on a PR
Open a PR that adds a vulnerable dependency and observe the dependency review check.

## Checkpoint questions
1. Difference between Dependabot *security updates* and *version updates*?
2. Where does Dependabot get its vulnerability data?
3. What does *dependency review* protect against, and at what point in the workflow?
4. What's the difference between a GHSA ID and a CVE ID?
