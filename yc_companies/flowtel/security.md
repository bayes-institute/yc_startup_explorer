# Security Overview | Flowtel

**URL:** https://www.flowtel.ai/security
**Description:** A summary of Flowtel's security program: encryption, access controls, monitoring, and the safeguards protecting guest and hotel data.

---

## Security Overview

LAST UPDATED · JULY 30, 2026

PRIVACY POLICY
TERMS OF SERVICE
DATA PROCESSING ADDENDUM
SUBPROCESSORS
SECURITY OVERVIEW
DATA DELETION INSTRUCTIONS

This document summarizes the security practices of Flowtel (Casixty Inc. d/b/a Flowtel / Flowtel AI) for customer review. It is an overview for transparency and diligence purposes and does not amend any contract unless expressly incorporated by reference. Flowtel's binding security commitments to customers are set out in the Data Processing Addendum, including its Annex 3 (Security Measures).

1. Security Program

Flowtel maintains a written information security program with administrative, technical, and organizational safeguards designed to protect customer data against unauthorized access, disclosure, alteration, and destruction. The program is designed around the nature of the Services — AI-powered voice and messaging for hotels — and the sensitivity of the data processed, including call recordings, transcripts, and reservation details.

2. Hosting and Infrastructure
The Services are hosted on Amazon Web Services (AWS), with customer data stored at rest primarily in the us-east-1 (N. Virginia) region. Backups are retained in-region.
Production infrastructure is logically separated from development and testing environments.
Infrastructure providers and other vendors that process customer data are listed at flowtel.ai/subprocessors and are bound by written data protection obligations.
3. Encryption
Data is encrypted in transit over public networks using TLS.
Customer data, including call recordings and transcripts, is encrypted at rest using industry-standard encryption.
4. Access Controls
Access to production systems and customer data is restricted to personnel who need it for their role, following least-privilege principles.
Access is granted through unique user accounts; shared credentials are prohibited.
Multi-factor authentication is required for access to critical internal systems.
Access rights are reviewed periodically and revoked promptly on role change or departure.
Privileged activity on production systems is logged.
5. Application and Operations Security
Changes to production systems go through code review and change management before deployment.
Dependencies and infrastructure are patched on a routine cadence, with priority handling for critical vulnerabilities.
Monitoring and alerting are in place for service health and security-relevant events (via providers such as Datadog and Sentry).
Logs are protected and retained to support incident investigation.
6. AI and Data Handling
Flowtel does not use identifiable customer data to train or fine-tune AI models made generally available to third parties, and contractually prohibits its AI subprocessors from using customer data for their own independent model training in the configurations Flowtel uses.
Payment flows are designed so that cardholder data is captured by Stripe-hosted payment surfaces or the customer's own booking systems; raw card numbers are not spoken to, stored by, or transmitted through Flowtel systems in the supported configurations.
Data retention is governed by the customer agreement and the DPA; on termination, customer data is returned or deleted as described in DPA Section 9.
7. Personnel
Personnel and contractors with access to customer data are subject to written confidentiality obligations.
Access to production customer content (for example, for troubleshooting a specific interaction) is limited to authorized personnel, logged, and reviewed.
8. Incident Response
Flowtel maintains incident management procedures to detect, investigate, contain, and remediate suspected security incidents.
Flowtel notifies affected customers of a confirmed security incident involving their personal data without undue delay, and in all events within 72 hours of discovery, as committed in the DPA.
9. Business Continuity and Backups
Customer data is backed up on a routine schedule with the ability to restore from recent backups.
Backup and recovery procedures are designed to maintain service and recover from foreseeable emergencies or disasters.
10. Compliance Posture
Flowtel is an early-stage company and does not yet hold SOC 2, ISO 27001, or PCI DSS certifications.
SOC 2 is on Flowtel's compliance roadmap; roadmap status can be shared under NDA on request.
Flowtel's cardholder data environment is designed to be empty: payments are fully outsourced to Stripe (a PCI DSS Level 1 Service Provider) and/or the customer's own payment systems, and only tokens and non-sensitive references pass through Flowtel.
Flowtel can complete reasonable standard security questionnaires (e.g., SIG Lite, CAIQ Lite) for prospective enterprise customers.
11. Shared Responsibility

Security is a shared responsibility. Customers are responsible for:

maintaining secure credentials and access controls for their users;
configuring the Services appropriately for their use cases, including recording disclosures and escalation paths;
ensuring lawful collection and use of guest, caller, and reservation data;
reviewing AI outputs and escalation settings; and
maintaining the security of customer-controlled systems and integrations (PMS, booking engines, CRMs).
12. Contact

Questions about Flowtel's security practices, vulnerability reports, and security documentation requests may be directed to legal@flowtel.ai. Suspected security issues should be reported to the same address with the subject line "SECURITY".

### 1. Security Program

Flowtel maintains a written information security program with administrative, technical, and organizational safeguards designed to protect customer data against unauthorized access, disclosure, alteration, and destruction. The program is designed around the nature of the Services — AI-powered voice and messaging for hotels — and the sensitivity of the data processed, including call recordings, transcripts, and reservation details.

### 2. Hosting and Infrastructure

The Services are hosted on Amazon Web Services (AWS), with customer data stored at rest primarily in the us-east-1 (N. Virginia) region. Backups are retained in-region.
Production infrastructure is logically separated from development and testing environments.
Infrastructure providers and other vendors that process customer data are listed at flowtel.ai/subprocessors and are bound by written data protection obligations.

### 3. Encryption

Data is encrypted in transit over public networks using TLS.
Customer data, including call recordings and transcripts, is encrypted at rest using industry-standard encryption.

### 4. Access Controls

Access to production systems and customer data is restricted to personnel who need it for their role, following least-privilege principles.
Access is granted through unique user accounts; shared credentials are prohibited.
Multi-factor authentication is required for access to critical internal systems.
Access rights are reviewed periodically and revoked promptly on role change or departure.
Privileged activity on production systems is logged.

### 5. Application and Operations Security

Changes to production systems go through code review and change management before deployment.
Dependencies and infrastructure are patched on a routine cadence, with priority handling for critical vulnerabilities.
Monitoring and alerting are in place for service health and security-relevant events (via providers such as Datadog and Sentry).
Logs are protected and retained to support incident investigation.

### 6. AI and Data Handling

Flowtel does not use identifiable customer data to train or fine-tune AI models made generally available to third parties, and contractually prohibits its AI subprocessors from using customer data for their own independent model training in the configurations Flowtel uses.
Payment flows are designed so that cardholder data is captured by Stripe-hosted payment surfaces or the customer's own booking systems; raw card numbers are not spoken to, stored by, or transmitted through Flowtel systems in the supported configurations.
Data retention is governed by the customer agreement and the DPA; on termination, customer data is returned or deleted as described in DPA Section 9.

### 7. Personnel

Personnel and contractors with access to customer data are subject to written confidentiality obligations.
Access to production customer content (for example, for troubleshooting a specific interaction) is limited to authorized personnel, logged, and reviewed.

### 8. Incident Response

Flowtel maintains incident management procedures to detect, investigate, contain, and remediate suspected security incidents.
Flowtel notifies affected customers of a confirmed security incident involving their personal data without undue delay, and in all events within 72 hours of discovery, as committed in the DPA.

### 9. Business Continuity and Backups

Customer data is backed up on a routine schedule with the ability to restore from recent backups.
Backup and recovery procedures are designed to maintain service and recover from foreseeable emergencies or disasters.

### 10. Compliance Posture

Flowtel is an early-stage company and does not yet hold SOC 2, ISO 27001, or PCI DSS certifications.
SOC 2 is on Flowtel's compliance roadmap; roadmap status can be shared under NDA on request.
Flowtel's cardholder data environment is designed to be empty: payments are fully outsourced to Stripe (a PCI DSS Level 1 Service Provider) and/or the customer's own payment systems, and only tokens and non-sensitive references pass through Flowtel.
Flowtel can complete reasonable standard security questionnaires (e.g., SIG Lite, CAIQ Lite) for prospective enterprise customers.

### 11. Shared Responsibility

Security is a shared responsibility. Customers are responsible for:

maintaining secure credentials and access controls for their users;
configuring the Services appropriately for their use cases, including recording disclosures and escalation paths;
ensuring lawful collection and use of guest, caller, and reservation data;
reviewing AI outputs and escalation settings; and
maintaining the security of customer-controlled systems and integrations (PMS, booking engines, CRMs).

### 12. Contact

Questions about Flowtel's security practices, vulnerability reports, and security documentation requests may be directed to legal@flowtel.ai. Suspected security issues should be reported to the same address with the subject line "SECURITY".
