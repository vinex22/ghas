# Module 3 — Code Scanning with CodeQL

## Concepts (exam-critical)

- **Code scanning** = SAST. Default engine is **CodeQL**. Results appear under **Security → Code scanning**.
- Setup options:
  - **Default setup** — GitHub auto-configures CodeQL, picks languages & query suites. Easiest.
  - **Advanced setup** — you edit a `codeql.yml` Actions workflow for full control (custom queries, build steps, matrix).
- **CodeQL** treats code as a database and runs **queries** against it. Query suites:
  - `default` (a.k.a. `code-scanning`) — high precision.
  - `security-extended` — more queries, more findings, more noise.
  - `security-and-quality` — security + maintainability.
- Triggers: `push`, `pull_request`, and `schedule` (cron). PR analysis annotates the diff.
- **SARIF** is the standard results format. You can upload third-party SARIF too.
- Alert dismissal reasons: **false positive**, **won't fix**, **used in tests**.
- **Compiled languages** (Java, C/C++, C#, Go) may need a build; **interpreted** (Python, JS/TS, Ruby) usually don't (autobuild).

## Lab 3.1 — Advanced setup workflow

This repo ships [`.github/workflows/codeql.yml`](../../.github/workflows/codeql.yml).
Push it, then watch **Actions → CodeQL** run and populate **Security → Code scanning**.
The target is [`vulnerable-app/app.py`](../../vulnerable-app/app.py) (SQL injection + command injection).

## Lab 3.2 — Read & triage an alert
1. Open a code scanning alert.
2. Read the **data flow path** (source → sink).
3. Dismiss one with a reason, then re-open it.

## Lab 3.3 — Try query suites
Change `queries:` in the workflow to `security-extended` and compare findings count.

## Checkpoint questions
1. Default setup vs advanced setup — when would you choose each?
2. Name the three CodeQL query suites and how they differ.
3. What file format do code scanning tools use to report results?
4. Which languages typically need an explicit build step for CodeQL?
