# Security — Qlo

**URL:** https://www.getqlo.com/security
**Description:** Security at Qlo: how we protect customer data — SOC 2 Type II audit underway, encryption, access control, AI data isolation, and our subprocessor list.

---

## Security at Qlo.

How we protect customer data and operate a trustworthy platform

Effective Date: July 5, 2026  ·  Last Updated: July 5, 2026

Qlo provides an AI-native underwriting workstation for commercial Managing General Agents (MGAs) and program administrators. Our customers entrust us with sensitive submission, broker, and operational data. We treat that responsibility seriously.

This page summarizes our security program, the certifications we hold or are pursuing, the third-party services we rely on, our approach to AI and customer data, and how to report a security concern. It is intended to be a useful starting point for prospective customers, security teams, and partners performing vendor diligence on Qlo. For deeper detail, our customers and prospects can request our security questionnaire responses, security whitepaper, or (when available) SOC 2 Type II report.

### Compliance and certifications

SOC 2 Type II

Qlo is currently undergoing a SOC 2 Type II audit conducted by an independent CPA firm in accordance with the AICPA Trust Services Criteria. The audit observation period is scheduled to begin July 1, 2026, with report issuance expected in Q4 2026. The completed report will be available to prospective and existing customers under NDA upon request.

Our security program is continuously monitored using Vanta, providing automated evidence collection and ongoing visibility into the operating effectiveness of our controls.

#### SOC 2 Type II

Qlo is currently undergoing a SOC 2 Type II audit conducted by an independent CPA firm in accordance with the AICPA Trust Services Criteria. The audit observation period is scheduled to begin July 1, 2026, with report issuance expected in Q4 2026. The completed report will be available to prospective and existing customers under NDA upon request.

#### Penetration testing

Independent third-party penetration testing of the Qlo platform is scheduled for Q3 2026, with the testing report and a summary of remediation actions to be made available to customers under NDA upon completion. Penetration testing will be conducted on a recurring annual cadence thereafter.

#### Other frameworks

Our application-level controls are designed to support alignment with widely recognized frameworks including ISO 27001 and the privacy provisions of the California Consumer Privacy Act (CCPA/CPRA) and other U.S. state privacy laws. Where customer requirements call for additional certifications, we engage with customers in good faith to evaluate scope and timing.

### How we protect customer data

Encryption

All customer data is encrypted in transit using TLS 1.2 or higher, and at rest in our primary data stores using AES-256 encryption. Object storage uses server-side encryption with managed keys. Database backups and document storage are encrypted on the same basis as primary data.

Access control

Access to production systems and customer data is restricted to authorized engineering personnel on a least-privilege basis. Multi-factor authentication is enforced on all production system access. Tenant isolation in the application is enforced at multiple layers — JWT claims, middleware ownership checks, and tenant-scoped database queries — to ensure customer data cannot be accessed across tenants.

Hosting and data residency

All production infrastructure runs on Google Cloud Platform (GCP) in U.S.-based regions (primary: us-east4, Northern Virginia). We use managed GCP services (Compute Engine, Cloud SQL for PostgreSQL, Cloud Storage, Document AI, Pub/Sub) within private VPC networks, with encryption at rest, automated backups, and point-in-time recovery enabled. Each environment (development/testing, staging, and production) runs in a dedicated GCP project for isolation. Our migration off AWS is complete: all customer data has been migrated to Google Cloud Storage, and a residual historical copy on AWS S3 remains only pending scheduled deletion (no active processing); see the Subprocessor list below.

Logging and monitoring

Application activity is logged with structured trace IDs to support audit and investigation. Application logs are aggregated in Google Cloud Logging and BigQuery and retained according to our retention schedule. Infrastructure-level activity is logged through GCP Cloud Audit Logs. We use Google Cloud Monitoring with real-time alerting for application and infrastructure observability, and host-based intrusion detection on production systems.

Backup and recovery

Customer data is protected by automated daily database snapshots and continuous transaction-log backups with point-in-time recovery, with a target Recovery Point Objective (RPO) of approximately five (5) minutes and Recovery Time Objective (RTO) of approximately thirty (30) minutes. Backups are encrypted at rest and tested periodically.

#### Encryption

All customer data is encrypted in transit using TLS 1.2 or higher, and at rest in our primary data stores using AES-256 encryption. Object storage uses server-side encryption with managed keys. Database backups and document storage are encrypted on the same basis as primary data.

#### Access control

Access to production systems and customer data is restricted to authorized engineering personnel on a least-privilege basis. Multi-factor authentication is enforced on all production system access. Tenant isolation in the application is enforced at multiple layers — JWT claims, middleware ownership checks, and tenant-scoped database queries — to ensure customer data cannot be accessed across tenants.

#### Hosting and data residency

All production infrastructure runs on Google Cloud Platform (GCP) in U.S.-based regions (primary: us-east4, Northern Virginia). We use managed GCP services (Compute Engine, Cloud SQL for PostgreSQL, Cloud Storage, Document AI, Pub/Sub) within private VPC networks, with encryption at rest, automated backups, and point-in-time recovery enabled. Each environment (development/testing, staging, and production) runs in a dedicated GCP project for isolation. Our migration off AWS is complete: all customer data has been migrated to Google Cloud Storage, and a residual historical copy on AWS S3 remains only pending scheduled deletion (no active processing); see the Subprocessor list below.

#### Logging and monitoring

Application activity is logged with structured trace IDs to support audit and investigation. Application logs are aggregated in Google Cloud Logging and BigQuery and retained according to our retention schedule. Infrastructure-level activity is logged through GCP Cloud Audit Logs. We use Google Cloud Monitoring with real-time alerting for application and infrastructure observability, and host-based intrusion detection on production systems.

#### Backup and recovery

Customer data is protected by automated daily database snapshots and continuous transaction-log backups with point-in-time recovery, with a target Recovery Point Objective (RPO) of approximately five (5) minutes and Recovery Time Objective (RTO) of approximately thirty (30) minutes. Backups are encrypted at rest and tested periodically.

### AI and Customer-Specific Models

Qlo's underwriting workstation includes AI-assisted features for document parsing, submission intake, endorsement extraction, and — for customers who opt in — the training of Customer-Specific AI Models that are dedicated to a single customer's exclusive use. We treat AI governance as a core part of our security program.

#### Customer-Specific AI Models

A Customer-Specific AI Model is an AI agent that Qlo trains, hosts, and operates exclusively for one of our customers. Each model is fine-tuned on that customer's own data (submission documents, broker emails, platform data, behavioral data, and other materials the customer provides) so that the agent learns the customer's underwriting style, appetite, risk preferences, and operating procedures.

#### How we protect data within AI models

Exclusivity. Each Customer-Specific AI Model is dedicated to a single customer. We do not use the trained model — or any weights, parameters, embeddings, or learned representations derived from a customer's data — to provide services to any other customer.
No cross-customer training. A customer's data is never used to train, fine-tune, or improve any model used by any other customer. There is no shared, multi-tenant trained model.
Third-party AI services. Where we use third-party AI services (such as OpenAI's API) as components of a Customer-Specific AI Model or the platform, we use enterprise API agreements that contractually exclude customer-provided inputs from being used to train or improve the underlying third-party models. We apply data masking and filtering to redact or anonymize sensitive personal information before transmission to third-party AI services where reasonably feasible.
Methodology improvements. We may develop and apply general improvements to our training methodology, model architecture, infrastructure, and platform features. Such improvements are derived from our own research, public data, or aggregated and de-identified operational metrics (such as accuracy benchmarks and latency measurements) that cannot identify any customer or individual — never from another customer's data, weights, or trained model.
Termination behavior. Each Customer-Specific AI Model is deleted within thirty (30) days following termination of the customer relationship, in line with our data deletion commitments. Customers may request a configurable retention period for legitimate business continuity reasons (such as regulatory examination or wind-down of in-flight submissions); such retention is subject to mutually agreed terms regarding continued security and ultimate deletion.
Human oversight and audit logs. Outputs of Customer-Specific AI Models are advisory and are intended to support, not replace, the judgment of our customers' licensed underwriters. We maintain reasonable logging and audit capabilities so customers can review AI-assisted outputs and the inputs used to generate them, supporting customer-side model risk management and regulatory compliance.

### Subprocessors

We rely on a small set of carefully selected third-party services ("Subprocessors") to deliver the Qlo platform. Each Subprocessor is bound by written terms that are no less protective of customer data than our own commitments. The following list reflects our current Subprocessors as of the Last Updated date above:

Subprocessor	Purpose	Location
Google Cloud Platform (Google LLC)	Cloud infrastructure: compute (Compute Engine), database (Cloud SQL for PostgreSQL), object storage (Cloud Storage), document text extraction (Document AI), messaging (Pub/Sub), logging and monitoring (Cloud Logging, BigQuery)	United States
OpenAI	Large language model API for email classification, document parsing, structured data extraction, and as a component of Customer-Specific AI Models	United States
Google LLC (Workspace, Gmail API)	Productivity tools and email ingestion mechanism for broker submissions	United States
ConvertAPI	Document format conversion (e.g., Office documents to PDF) during submission processing	United States
Cloudflare, Inc.	Marketing-website hosting and content delivery (www.getqlo.com), including website server logs	United States
Cal.com, Inc.	Demo scheduling for marketing-website visitors (collects name and email only)	United States
Amazon Web Services (AWS)	Legacy document storage (S3): all data has been migrated to Google Cloud Storage; a residual historical copy remains pending scheduled deletion (no active processing)	United States

This list is updated when material changes occur. Existing customers can request notification of changes to the Subprocessor list, in accordance with their executed agreements with Qlo.

### Operational security

Secure development

All code changes are made through a formal change management process: version-controlled in GitHub, reviewed before merge, and deployed through automated CI/CD pipelines (GitHub Actions). Production deployments are containerized with Docker and follow documented release procedures with rollback capability.

Vulnerability management

We monitor dependencies for known vulnerabilities through automated scanning in our CI/CD pipeline and remediate based on severity. Independent penetration testing (Q3 2026, scheduled) supplements our continuous monitoring.

Incident response

Qlo maintains a documented Incident Response Plan with defined severity levels and response targets. In the event of a confirmed security incident affecting customer data, we will notify affected customers without undue delay and in any event within seventy-two (72) hours of confirmation, in accordance with our customer agreements and applicable law.

Personnel and access

All Qlo personnel and contractors are bound by written confidentiality obligations and complete security awareness training. We operate a BYOD environment with security enforced through identity, multi-factor authentication, and cloud-system boundaries — production secrets and customer data are not stored on personal devices.

#### Secure development

All code changes are made through a formal change management process: version-controlled in GitHub, reviewed before merge, and deployed through automated CI/CD pipelines (GitHub Actions). Production deployments are containerized with Docker and follow documented release procedures with rollback capability.

#### Vulnerability management

We monitor dependencies for known vulnerabilities through automated scanning in our CI/CD pipeline and remediate based on severity. Independent penetration testing (Q3 2026, scheduled) supplements our continuous monitoring.

#### Incident response

Qlo maintains a documented Incident Response Plan with defined severity levels and response targets. In the event of a confirmed security incident affecting customer data, we will notify affected customers without undue delay and in any event within seventy-two (72) hours of confirmation, in accordance with our customer agreements and applicable law.

#### Personnel and access

All Qlo personnel and contractors are bound by written confidentiality obligations and complete security awareness training. We operate a BYOD environment with security enforced through identity, multi-factor authentication, and cloud-system boundaries — production secrets and customer data are not stored on personal devices.

### Service status

Real-time service status, planned maintenance, and historical incident reports will be published at https://status.getqlo.com. The status page is being established and will be linked from this page once available.

### Reporting a security issue

We welcome reports of potential security vulnerabilities from researchers, customers, and the broader security community. To report a security issue, please email security@getqlo.com with as much detail as possible to help us reproduce and validate the issue.

We ask that researchers:

Avoid actions that could harm the integrity, availability, or privacy of our systems or other customers' data;
Avoid accessing, modifying, or destroying any data that does not belong to them;
Provide reasonable time for Qlo to investigate and address the issue before any public disclosure; and
Refrain from social engineering, phishing, or denial-of-service activities.

We will not pursue legal action against security researchers who comply with these guidelines and act in good faith. We aim to acknowledge reports within two (2) business days and provide a substantive response within ten (10) business days.

### Documentation available upon request

Existing and prospective customers can request the following documents under NDA:

Security questionnaire responses (e.g., CAIQ, SIG, or customer-specific questionnaires)
Architecture and security whitepaper, including a detailed description of Customer-Specific AI Model architecture and isolation guarantees
SOC 2 Type II report (when available, expected Q4 2026)
Penetration test summary (when available)
Sample Data Protection Addendum and subprocessor list

Please contact security@getqlo.com to request these materials.

#### Privacy

This page covers security. For information about how Qlo handles personal information, please see our Privacy Policy at https://www.getqlo.com/privacy.

#### Contact

Security: security@getqlo.com
Privacy: privacy@getqlo.com
Compliance: compliance@getqlo.com
General: legal@getqlo.com

Qlo, Inc.
1111B S Governors Ave STE 40018
Dover, DE 19904, United States
