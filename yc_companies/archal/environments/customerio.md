# Customer.io - Archal

**URL:** https://docs.archal.ai/environments/customerio#content-area
**Description:** Messaging automation across campaigns, broadcasts, transactional email, segments, customers, and message delivery.

---

### On this page

Compatibility boundary
Curated starting states
Use custom state

## Customer.io

### ​
Compatibility boundary

Local catalog validation: All five published samples passed. Checks cover the state contract, relationships, artifact hash, secret scan, and size limit.

Local catalog validation is not hosted proof. Archal checks current certification, reset, and isolation evidence before admitting new sandboxes. Use the authenticated environment catalog for live availability.

Does not claim actual message delivery or complete Customer.io campaign execution.

### ​
Curated starting states

List the five samples with archal sample list customerio. Each sample is a versioned starting state with a representative read, mutation, expected diff, reset expectation, and verified artifact hash.

Customer.io campaign baseline

Customer.io lifecycle messaging team

Customer.io populated audience

Customer.io failed delivery

Customer.io campaign trigger workflow

### ​
Use custom state

Start from a sample when possible. For custom state, inspect the contract with archal environment describe customerio, then validate the file before creating a sandbox:

archal state validate customerio state.json

Loading state replaces the current collections and establishes a new reset baseline. See Starting state before replacing state in an existing sandbox.
