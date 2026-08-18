# Welcome to Fogbender docs | Fogbender Docs

**URL:** https://fogbender.com/docs
**Description:** Welcome to Fogbender docs

---

## Welcome to Fogbender docs

#### #Data model and terminology

“You” - person responsible for your company’s customer support tooling - usually a founder, customer-facing engineer, or support/success leader.

You can join multiple Fogbender organizations with the same account.

An organization has agents and workspaces.

A workpace has customers.

A customer has users.

Agents are members of your company.

#### #How it works

Embed the Fogbender team messaging widget (iFrame) in your authenticated user dashboard, by using one of our frontend libraries.

Instantiate the team messaging widget by constructing a token that identifies a user and the user’s “customer” (account, group, organization - you may have to map the term your company uses to denote this grouping concept to our “customer”). If Fogbender encounters a customer it hasn’t seen before, it will created it in your Fogbender workspace. Similarly, if it encounters a user it hasn’t seen before, it’ll create the user inside the customer.

When your user posts a message in the team messaging widget, all members of the user’s shared account and all members of your Fogbender organization (the agents) will have an opportunity to respond.

At this point you’ve got your minimally-viable setup for in-app team-to-team support! From here, you can:

Enable the Fogbender GitHub issue tracker integration, to connect customer conversations to issues in your developer-facing issue tracker
Add the Fogbender Slack integration, where customer rooms appears a threads in a single Slack channel
Connect existing Slack Connect channels to customers in Fogbender

## #Get started ➤
