# ISO 20022 Messaging Overview | Owny API

**URL:** https://developers.owny.com/iso20022/overview/
**Description:** Send payments through Owny using ISO 20022 pacs messages

---

## ISO 20022 Messaging Overview

### Supported messages

Message	ISO Code	Direction	Description
pacs.008	FIToFICustomerCreditTransfer	You → Owny	Customer credit transfer
pacs.009	FinancialInstitutionCreditTransfer	You → Owny	Cover payment or interbank transfer
pacs.002	FIToFIPaymentStatusReport	Owny → You	Payment status report (acceptance, processing, settlement, rejection)

pacs.008 — Customer Credit Transfer
pacs.009 — FI Credit Transfer
pacs.002 — Payment Status Report
Connectivity & Onboarding

### Endpoints

Action	Method	Endpoint
Submit customer credit transfer	POST	/v1/iso20022/pacs008
Submit FI credit transfer	POST	/v1/iso20022/pacs009

Each message is a single ISO 20022 XML document in the request body (application/xml, or a client-facing JWE envelope). Messages are validated against the ISO schema; status is returned as a pacs.002.

### Channels

ISO 20022	REST API
Format	ISO 20022 XML	JSON
Authentication	Bearer token	Bearer token
Status updates	pacs.002 status reports	Webhooks + polling
Best for	Banks and SWIFT members	Fintechs and platforms

### Supported currencies

Active: USD, EUR, GBP. Additional currencies are available by request. USD wires to US banks settle same-day via Fedwire; all other routes are international. See Currencies & Settlement.

### Quick reference

Status Lifecycle
Reason Codes
Character Set & Validation
Testing & Sandbox
