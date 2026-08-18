# Salesforce Integration | Dimely

**URL:** https://dimely.com/integrations/salesforce
**Description:** How Dimely connects to Salesforce: Opportunity-to-invoice automation, account sync, and the contract documents attached to the deal.

---

## Salesforce integration

### What syncs with Salesforce

What Dimely reads from Salesforce

Pulled on a schedule and on change, never rekeyed by hand.

Opportunities, accounts, products, line items, amounts, and close dates
Files and attachments on the opportunity, and on older opportunities for the same account
Governing MSAs attached to deals signed years earlier
Custom fields your team uses to drive billing behavior
What Dimely writes back to Salesforce

Only after the underlying contract data has been validated.

Billing status back onto the opportunity
Links to the drafted order, the invoice, and the source document
Flags when the record disagrees with the signed contract

What Dimely validates before anything moves

Checks run against the signed contract. Anything that fails goes to a person, with the clause cited.

Opportunity amount against the signed order form
Line items against the contracted products
Close date against the signature date and billing effective date
Whether the attached document is the latest duly signed version

How it connects

Connected app with a dedicated integration user. Read scope covers Files and ContentDocument so governing documents are discoverable, not just the opportunity fields.

### What Dimely reads from Salesforce

### What Dimely writes back to Salesforce

### What Dimely validates before anything moves

### How it connects

### More in CRM

HubSpot

Contact and deal sync so revenue signals stay aligned with the pipeline.

#### HubSpot

### See it running on your own Salesforce data

Bring a signed contract. We'll show you exactly what Dimely reads, what it validates that against, and what it writes back before anything reaches Salesforce.

Book a demo
Contact sales

Live in weeks, not quarters
No rip and replace
SOC 2 Type 2
