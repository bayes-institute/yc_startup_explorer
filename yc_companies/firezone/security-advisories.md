# Security Advisories & Vulnerability Disclosures | Firezone

**URL:** https://www.firezone.dev/security-advisories
**Description:** Official Firezone security advisories: published vulnerabilities with affected components, vulnerable and fixed versions, impact, and remediation guidance.

---

#### Email sign-in one-time code could be brute-forced, allowing account takeover

Firezone's email sign-in one-time code had insufficient entropy and the verification endpoint enforced no per-code attempt limit, so a distributed attacker could brute-force a live code within its 15-minute window and sign in as another user. The issue has been resolved in the managed service; no action is required.

Component: Portal
Fixed in: Resolved in the managed service
June 22, 2026
