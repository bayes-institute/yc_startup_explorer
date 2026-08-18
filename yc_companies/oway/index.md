# Obtain access token

**URL:** https://docs.shipoway.com/
**Description:** Exchange client credentials for an access token.

The returned token includes scopes that determine API access:
- `shipper` scope grants access to `/v1/shipper/**` endpoints
- `carrier` scope grants access to `/v1/carrier/**` endpoints
- Partners with both scopes can access both APIs with a single token

The returned token should be included in subsequent API requests as a Bearer token
in the authorization header: `authorization: Bearer {access_token}`

Tokens are valid for the duration specified in `expires_in` (seconds).
We recommend caching tokens and refreshing them before expiration.


---

### OWAY AUTH API

Authentication
Obtain access token
POST

### OWAY SHIPPER API

Quotes
Request a shipping quote
POST
Get a quote by ID
GET
Shipments
Create a new shipment
POST
Confirm a shipment by order number
PUT
Get a shipment by order number
GET
Get a shipment document by order number
GET
Cancel a shipment by order number
PUT
Get itemized invoice for a delivered shipment
GET
Tracking
Track a shipment by order number
GET
Appointments
Upsert appointment requirement for a stop
PUT
Upload a supporting document for an appointment
POST
Read merged appointment requirement for a stop
GET
Delete a supporting document for an appointment
DEL
Read generated appointment PDF
GET

### OWAY CARRIER API

Offers
List offers
GET
Get offer by identifier
GET
Reject an offer
PUT
Accept an offer
PUT
Bundles
List bundles for this carrier
GET
Get a single bundle by ID
GET
Accept a bundle
PUT
Reject a bundle
PUT
Shipments
Confirm shipment pickup
PUT
Get shipment by identifier
GET
Submit GPS location for a shipment
POST
Report a shipment exception or delay
POST
Confirm shipment delivery
PUT
Get shipment document
GET
Get shipment tracking history
GET
Request upload URL for signature or proof of delivery
POST
List shipments
GET
Lanes & Coverage
Submit trip data
POST

## Obtain access token

## 200

Token successfully generated

## 400

Invalid request: missing required fields

## 401

Unauthorized: invalid credentials
