# Introduction | Owny API

**URL:** https://developers.owny.com/get-started/introduction/
**Description:** Welcome to the Owny External API

---

## Introduction

### Capabilities

Wire payments

Send domestic and international wires in any supported currency, with same-day settlement for domestic USD.

Accounts & transactions

List the accounts available to your client and query transaction history with filters.

Webhooks

Subscribe to payment-status and deposit events via push or poll delivery.

ISO 20022 messaging

Send pacs.008 / pacs.009 and receive pacs.002 status reports over HTTPS.

### Two integration channels

The platform offers two independent channels over the same payment rails — use either or both:

REST API	ISO 20022
Format	JSON	ISO 20022 XML
Authentication	Bearer token	Bearer token
Status updates	Webhooks + polling	pacs.002 status reports
Best for	Fintechs and platforms	Banks and SWIFT members

### Next steps

Quickstart — your first API call
Authorization — credentials and tokens
API Basics — request format, pagination, errors
