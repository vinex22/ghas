# GHAS — GH-500 Hands-On Course 🛡️

This repo is my personal training ground for the **GitHub Advanced Security (GHAS) GH-500** certification.
Learn by doing: every concept is paired with a lab you actually run in this repo.

> Owner: `vinex22` · Tutor: GitHub Copilot

## The 5 exam domains

| # | Domain | Weight | Folder |
|---|--------|--------|--------|
| 1 | GHAS overview & Security Overview | ~15% | [`modules/01-overview`](modules/01-overview) |
| 2 | Secret scanning | ~20% | [`modules/02-secret-scanning`](modules/02-secret-scanning) |
| 3 | Code scanning (CodeQL) | ~30% | [`modules/03-code-scanning`](modules/03-code-scanning) |
| 4 | Dependency management (Dependabot) | ~20% | [`modules/04-dependency-management`](modules/04-dependency-management) |
| 5 | Managing & administering GHAS | ~15% | [`modules/05-administration`](modules/05-administration) |

## How we work

1. You read a short module README (concepts + exam tips).
2. You run the lab steps (real GitHub features on this repo).
3. You answer the **checkpoint questions** at the end of each module.
4. We review, then move on.

## Progress tracker

- [ ] Module 1 — Overview
- [ ] Module 2 — Secret scanning
- [ ] Module 3 — Code scanning
- [ ] Module 4 — Dependency management
- [ ] Module 5 — Administration

## Vulnerable sample app

[`vulnerable-app/`](vulnerable-app) contains intentionally insecure code used as targets
for code scanning, secret scanning, and dependency labs. **Never deploy it anywhere.**
