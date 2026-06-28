# Module 5 — Managing & Administering GHAS

## Concepts (exam-critical)

- **Enabling GHAS** at org/enterprise level; **license consumption** is per *active committer* across GHAS-enabled repos. A committer counts once even across many repos.
- **Security configurations** (org level) — bundle settings (code scanning, secret scanning, Dependabot, push protection) and apply them to many repos at once. Replaces the older "default settings for new repos" flow.
- **Security Overview** dashboards: alert trends, coverage, risk; available at org and enterprise scope.
- **Roles**: who can view/dismiss alerts — write access sees code scanning/Dependabot; **security manager** role grants org-wide read of security alerts + manage settings without admin.
- **Policies** at enterprise level can enforce/allow features down to orgs.
- **API / webhooks**: alerts available via REST/GraphQL; automate triage and export.
- **Notifications**: alert recipients, watching, and `CODEOWNERS` interplay.

## Lab 5.1 — Explore Security Overview
If this repo is in your enterprise org, open `https://github.com/orgs/<org>/security`
and filter by alert type and repo.

## Lab 5.2 — Security configuration
In the org settings, create a **security configuration** and apply it to a repo. Note which
features it can toggle.

## Lab 5.3 — Security manager role
Review the **security manager** role permissions vs an org admin.

## Checkpoint questions
1. How are GHAS licenses consumed/counted?
2. What does a security configuration let an admin do?
3. What can a *security manager* do that a regular member cannot?
4. Name two ways to programmatically export alerts.
