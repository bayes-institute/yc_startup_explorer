# How Surge is Organized - Surge

**URL:** https://docs.surge.app/overview/how-surge-is-organized
**Description:** The Project, Account, and User hierarchy, what each level owns, and how the API is structured.

---

### On this page

Two kinds of “user”
The API in brief

## How Surge is Organized

### ​
Two kinds of “user”

This is the most common source of confusion for new developers, so it’s worth being explicit.

Dashboard User	User
What they are	A person who logs in to hq.surge.app to manage API keys, billing, and webhooks	A person provisioned via the API, shown inside embedded UI components
Who creates them	They sign up or receive an invitation	You create them via POST /accounts/{account_id}/users
Where they appear	The Surge dashboard	Inside embeddable inbox and conversation components
Scope	Can belong to multiple projects	Scoped to a single account

### ​
The API in brief

Surge is a REST API. All requests and responses are JSON.

Authenticate with a bearer token:

Authorization: Bearer sk_live_...

Account-scoped endpoints take the account ID in the request path. Because your API key is project-scoped, this is how you target a specific account:

POST /accounts/acct_01jrzhe8d9enptypyx360pcmxj/messages

The base URL is https://api.surge.app. Official SDKs are available for Python, TypeScript, Ruby, and Elixir with pagination helpers, error handling, and webhook signature verification built in.

---
## Images

![Surge hierarchy: Project contains Account, which contains User](images/01_project-hierarchy.svg)
