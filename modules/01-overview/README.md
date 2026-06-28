# Module 1 — GHAS Overview & Security Overview

## Concepts (exam-critical)

**GitHub Advanced Security (GHAS)** is a set of security features. Know which are *free on public repos* vs *require a GHAS license on private/internal repos*:

| Feature | Public repo | Private repo |
|---------|-------------|--------------|
| Dependency graph | Free | Free |
| Dependabot alerts & updates | Free | Free |
| Secret scanning (alerts) | Free | **GHAS license** |
| Push protection | Free | **GHAS license** |
| Code scanning (CodeQL) | Free | **GHAS license** |
| Security Overview (org/enterprise) | n/a | **GHAS license** |

**Security Overview** = the org/enterprise-level dashboard aggregating alerts across repos. Filters by alert type, repo, team. Found at `https://github.com/orgs/<org>/security`.

### The three pillars
1. **Code scanning** — finds vulnerabilities in *your* code (SAST, powered by CodeQL).
2. **Secret scanning** — finds committed credentials/tokens.
3. **Dependency management** — Dependabot finds vulnerable *third-party* dependencies.

## Lab 1.1 — Enable the features

On GitHub: **Settings → Code security and analysis** for this repo. Enable:
- [ ] Dependency graph
- [ ] Dependabot alerts
- [ ] Dependabot security updates
- [ ] Secret scanning + Push protection
- [ ] Code scanning (we'll add CodeQL via Actions in Module 3)

## Checkpoint questions
1. Which GHAS features are free on public repos but need a license on private repos?
2. Where does an enterprise admin view aggregated alerts across all org repos?
3. CodeQL analyzes which kind of risk — your own code, or third-party dependencies?
