# Cumbuca · Regulated Pix and Open Finance infrastructure

**URL:** https://www.cumbuca.com/en/
**Description:** Regulated access to Brazil's Pix and Open Finance networks. No license of your own. No middleware between your stack and the Central Bank. The thin regulated layer companies use to scale.

---

## Your Pix infrastructure,
built on our license.

Regulated access to Brazil's Pix and Open Finance networks without needing your own license, and no middleware between your stack and the Central Bank. A regulated proxy, the thin layer companies use to scale.

Get in touch
→
Scale report

### Your infrastructure. Our license.
One thin layer between you and the regulated ecosystem.

Today every regulated path into Pix and Open Finance runs through a heavy middleware stack, abstractions, your operational data flowing into the provider, outsourced support. Cumbuca collapses that stack into a single thin slice: a transparent regulated proxy that talks straight to the ecosystem.

01
Your infrastructure
02
Cumbuca · regulated proxy
03
Regulated ecosystem

### Direct access. Zero lock-in. Full ownership.

Cumbuca sits between your infrastructure and the regulated ecosystem, forwarding signed requests (mTLS · JWS) in both directions without abstracting, storing, or touching your data beyond what the regulation requires.

#### Direct access

1:1 mapping to the official Open Finance APIs, every endpoint, every parameter. It's not a wrapper. It's a transparent proxy.

#### Zero lock-in

When you get your own license, it's a certificate swap. Your infrastructure stays. Not one line of code changes.

#### Full ownership

You own your infrastructure, your data flows, and your integration logic. We only supply the regulatory bridge.

### Regulated access to Open Finance. No license. No middleware.

A Payment Institution regulated by the Brazilian Central Bank, backed by Y Combinator (S21) and Lightspeed. Three product surfaces, one proxy, no translation layer in between.

#### Payment Initiation

Initiate Pix through Open Finance with direct access to the regulated ecosystem. Billing, sweeping, Recurring Pix, every modality, same contract.

POST
/pix/payments
POST
/recurring-payments
GET
/consents

#### Open Finance Data

1:1 access to accounts, cards, credit, investments and FX data via user consent. Mapped one-to-one to the official endpoints, no translation layer.

GET
/accounts
GET
/credit-cards-accounts
GET
/investments

#### SCR access

Queries against Brazil's Credit Information System through Open Finance, under the holder's consent. Delivered inside the same flow your application already uses for data and payments.

POST
/scr/query
GET
/scr/report
GET
/scr/history

### Same payload. Same response. Only the URL changes.

The proxy is layer 7. You sign with your keys, send to the Cumbuca endpoint, and we re-sign with the regulatory certificates. Call semantics stay identical to the official API.

### 4.2 million active consents in six months.

We closed October with a few hundred consents. Today we're at 4.2 M, adding more than 370 thousand a week. The fastest growth curve of any PISP in Open Finance Brasil.

### Built for real load.

Running on Erlang/OTP, the same stack behind the world's telecom networks. No single point of failure, self-healing processes, horizontal scale by adding nodes. The proxy operates inside the same operational envelope clients face in production.

#### Erlang/OTP foundation

The same stack that runs telecom switching. Self-healing processes, horizontal scale by adding nodes, no internal single point of failure.

#### Enterprise-grade infrastructure

Multi-AZ deployment with automatic failover. Near real-time cross-zone replication. Zero-downtime hot upgrades. Full observability coverage, metrics, traces, signed audit logs.

### Your infrastructure, your way.

We're infrastructure-agnostic. The value is regulated access to the ecosystem, not the infrastructure that runs on top. Pick the path that fits your team and your timeline.

#### Build from scratch

Best for: strong engineering teams that want full control.

#### Use pre-built infrastructure

Best for: teams that want speed and can evolve to custom later.

### What this means for your operation.

#### Costs that don't scale prohibitively

Process payments directly in the regulated ecosystem. No intermediary markup per transaction. Direct access means direct economics.

#### In production in weeks, not years

Getting your own Payment Institution license takes 24–36 months. With pre-built infrastructure you go live in weeks; building from scratch, in months. Both paths skip the line.

#### Full data ownership

Your cryptographic keys, your flows, your data. Contractual guarantee of no commercial access. Cumbuca doesn't sell, analyze, or share your data.

#### Raw data for your own engines

1:1 access to Open Finance, with full transactional data and credit operations. Feed your own underwriting, enrichment, and analytics models directly.

#### A platform that ages well

Every new ecosystem capability ships on the same proxy: Recurring Pix, Contactless Pix, Smart Pix, account data, investments, cards.

#### Exit path already defined

When you get your own license, the transition is a certificate swap. Zero infrastructure change. Zero code rewrite.

### Coverage that keeps up with the growth.

### Tell us about your use case.

We get back to you within one business day, with an engineer in the loop from email one. No SDR. No sales filter.

Get in touch
→
See the scale report
