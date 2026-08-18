# Hebbian Robotics Data Quality API - Hebbian Robotics

**URL:** https://docs.hebbianrobotics.com/
**Description:** Evaluate data quality without training a robotics model.

---

### On this page

## Hebbian Robotics Data Quality API

### ​
Start here

1. Authenticate
Authenticate for a bearer token.
2. Make a request
List your datasets and retrieve available measurements.
3. Understand metrics
Learn what different fields mean and how values can be compared.
4. Browse endpoints
Official API reference.

### 1. Authenticate

Authenticate for a bearer token.

### 2. Make a request

List your datasets and retrieve available measurements.

### 3. Understand metrics

Learn what different fields mean and how values can be compared.

### 4. Browse endpoints

Official API reference.

### ​
Endpoints

Endpoint	Use it to
GET /api/v1beta/access	Check the scope and capabilities of a bearer token.
GET /api/v1beta/quality/datasets	List the datasets you can read and their available quality metrics.
GET /api/v1beta/quality/video-characteristics	Video characteristics such as blur, Temporal Information, and luminance.
GET /api/v1beta/quality/hand-activity	Measured hand visibility, active manipulation, and hand-object contact.
GET /api/v1beta/quality/content-diversity	Observed environments, visible and interacted objects, action verbs, and object-action pairs.

See Quickstart to get started or browse the complete API reference.

Understand quality metrics defines response conventions; Build a quality-control check shows how to combine selected measurements without prescribing your acceptance policy.

The API reference is generated from the live OpenAPI 3.1 contract. If a guide and the reference differ, follow the reference and let us know.
