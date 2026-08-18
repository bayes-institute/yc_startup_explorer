# Security · Hanji

**URL:** https://hanji.dev/security
**Description:** How Hanji handles your documents: retention by lane (sync never stored, async deleted after 3 days), AES-256 + KMS encryption, subprocessors, a hard PHI boundary, HIPAA + BAA, and a SOC 2 Type II audit in progress. We never train on customer data.

---

## Security & trust

What we store and for how long, how it's encrypted, which vendors process it, and the controls around all of it. For a DPA, BAA, or a security questionnaire, email hello@hanji.dev.

Last reviewed July 2026 · Live status

### What the API keeps, and for how long

Retention is per lane, enforced by storage lifecycle rules rather than manual cleanup. We never train on customer data.

### Encryption & infrastructure

#### Encrypted in transit

#### Encrypted at rest

#### US-hosted infrastructure

#### Backups, restore-tested

#### Seven-year audit trail

#### No static deploy credentials

### A hard boundary for PHI

Accounts handling protected health information (PHI) get dedicated PHI API keys that run the pipeline in its strictest mode, enforced in code on every request:

### Subprocessors

Vendors that process customer document content as part of extraction, and the platform vendors behind the dashboard, playground, billing, and monitoring, which sit outside the API document path.

### How we build

The controls that run on every change and every request, not once a year for an audit.

#### Secret scanning + static analysis on every change

Every pull request must pass secret scanning and SAST before it can merge. The checks block, they don't advise.

#### Dependency scanning

Automated vulnerability alerts and security updates across the dependency tree.

#### Protected releases

The main branch requires passing checks; force-pushes and deletions are blocked. Deploys roll out gradually with automatic rollback on health-check failure.

#### Rate limiting everywhere

Per-key rate limits on the API; anonymous surfaces are additionally limited per IP.

#### Monitored end to end

A synthetic probe runs a real extraction through the full pipeline every 5 minutes and feeds the public status page. We find out before you do.

### Compliance & requests

#### HIPAA

We support HIPAA workloads under BAA. PHI runs in production under a signed BAA today.

#### SOC 2 Type II

Our SOC 2 Type II audit is in progress; the observation window closes September 15, 2026. We do not yet hold a report. The controls program behind it runs day to day.

#### Responsible disclosure

Found a vulnerability? Email hello@hanji.dev and we'll get back to you quickly. See security.txt.

#### Access to your documents

The pipeline is automated end to end, and Hanji staff do not routinely access customer documents. The one exception is the page-quality diagnostic lane above; PHI accounts are excluded from it. Production access is limited to the engineering team.

#### Incident notification

We notify affected customers without undue delay, and our BAAs carry HIPAA breach-notification obligations. Suspect an issue? Email hello@hanji.dev.

#### International customers

Processing and storage happen in the United States (AWS us-east-1). Working from the EU, UK, or elsewhere? Email us about data-processing terms for your jurisdiction.
