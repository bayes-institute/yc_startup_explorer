# Payments Overview | Owny API

**URL:** https://developers.owny.com/concepts/payments/overview/
**Description:** How payments work on the Owny platform

---

## Payments Overview

### Payment types

Type	Routing
Domestic wire (USD to US banks)	Fedwire (same-day)
International wire (USD or any supported non-USD currency)	Correspondent banking (1–3 business days)

### How a payment flows

You submit a wire (REST POST /v1/payments/wires or an ISO 20022 pacs.008).
Owny validates it, places the funds on hold, and screens the payment.
The wire is submitted to the network.
You receive status updates by webhook (REST) or pacs.002 (ISO 20022) until it settles.

### Key ideas

Beneficiaries are registered in advance and referenced by beneficiaryAccountId.
Amounts are in major units (e.g. dollars or euros); the wire fee is added on top of the instructed amount.
Idempotency protects against duplicate submission — see API Basics.

### Related

Wires API
Wires concept
Currencies & Settlement
