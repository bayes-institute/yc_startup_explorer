# API Reference | Owny API

**URL:** https://developers.owny.com/apis/overview/
**Description:** Overview of the Owny External API endpoints

---

## API Reference

### Endpoints

Wires
Domestic and international USD/EUR wire transfers
Accounts
List and read the accounts available to your client
Transactions
Query and filter transaction history
Webhooks
Register and manage event subscriptions

### API conventions

Convention	Description
Base URL	https://api.external.owny.com/v1/ (Production) · https://api.external.sandbox.owny.com/v1/ (Sandbox)
Authentication	Bearer token in Authorization header (see Authorization)
Content type	application/json for REST request and response bodies
Idempotency	Include an Idempotency-Key header on POST requests
Pagination	page and pageSize query parameters on list endpoints

### Quick reference

Action	Method	Endpoint
Send wire	POST	/v1/payments/wires
Get wire	GET	/v1/payments/wires/{id}
Cancel wire	POST	/v1/payments/wires/{id}/cancel
List accounts	GET	/v1/accounts
List account transactions	GET	/v1/accounts/{id}/transactions
List all transactions	GET	/v1/transactions
Register webhook	POST	/v1/webhooks/registrations
