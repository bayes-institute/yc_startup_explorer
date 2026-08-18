# Introduction - Cardinal Gray API

**URL:** https://docs.cardinalgray.com/introduction#content-area
**Description:** Welcome to Cardinal Gray's API documentation, where you can learn how to use our platform to streamline DMV transaction workflows.

---

### On this page

Authentication
Base URLs

## Introduction

### ​
Authentication

Cardinal Gray supports API-key and Clerk session authentication.

For server-to-server API access, send your API key in the Authorization header:

Authorization: Bearer YOUR_API_KEY

Legacy clients may also send an API key with Authorization: Basic YOUR_API_KEY.

For Clerk-authenticated sessions, send either a Clerk JWT as a bearer token or the Clerk __session cookie:

Authorization: Bearer YOUR_CLERK_JWT

### ​
Base URLs

Production: https://api.cardinalgray.com
Staging: https://api.cardinalzyn.com
