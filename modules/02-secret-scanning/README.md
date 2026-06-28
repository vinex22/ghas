# Module 2 — Secret Scanning

## Concepts (exam-critical)

- **Secret scanning** detects known secret *patterns* (partner patterns from 100+ providers) committed to a repo — across full git history and new pushes.
- **Push protection** *blocks* a push that contains a detected secret before it lands. User can bypass with a reason (and admins get notified).
- **Partner patterns**: GitHub notifies the partner (e.g., AWS) automatically when their secret type is found in a public repo.
- **Custom patterns**: define your own regex at repo/org/enterprise level (requires GHAS).
- **Validity checks**: GitHub can verify whether a detected token is still active.
- Alerts states: **open**, **resolved** (revoked / false positive / used in tests / won't fix).

## Lab 2.1 — Trigger a secret scanning alert

The file [`fake-secrets.md`](fake-secrets.md) contains **fake, non-functional** example tokens
in known formats. After enabling secret scanning, check:
**Security → Secret scanning alerts**.

## Lab 2.2 — Test push protection

1. Enable push protection (Module 1).
2. Try to commit a string matching a partner pattern (e.g., a fake `AKIA...` AWS key).
3. Observe the push being blocked. Practice the bypass flow and note the reason options.

## Checkpoint questions
1. Difference between secret scanning *alerts* and *push protection*?
2. What are the valid reasons to bypass push protection?
3. What is a custom pattern and at what scopes can it be defined?
4. What does a "validity check" tell you about a detected secret?
