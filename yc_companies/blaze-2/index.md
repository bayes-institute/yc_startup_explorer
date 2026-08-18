# Overview - Blaze Docs

**URL:** https://docs.blaze.money/
**Description:** Understand how Blaze works before you start building

---

### On this page

What You Can Build
Money Flows
Collecting Money
Sending Money
Example Flows
When to Use What
Supported Payment Methods
Resource Hierarchy
Quick Example
Why Blaze
SDKs & Libraries
Next Steps

## Overview

### ​
What You Can Build

Collect Payments
Accept payments via payment links, virtual accounts, cards, and crypto. Funds land in your Blaze balance automatically.
Send Payouts
Send money to bank accounts or crypto wallets in 40+ countries via ACH, SEPA, SPEI, SWIFT, and on-chain rails.
Virtual Accounts
Issue dedicated account numbers or deposit addresses for each customer. Funds are routed and settled automatically, no manual reconciliation.
Stablecoin Settlement
Receive fiat payments and settle in USDC, or accept stablecoin deposits and pay out in local currency.

### Collect Payments

Accept payments via payment links, virtual accounts, cards, and crypto. Funds land in your Blaze balance automatically.

### Send Payouts

Send money to bank accounts or crypto wallets in 40+ countries via ACH, SEPA, SPEI, SWIFT, and on-chain rails.

### Virtual Accounts

Issue dedicated account numbers or deposit addresses for each customer. Funds are routed and settled automatically, no manual reconciliation.

### Stablecoin Settlement

Receive fiat payments and settle in USDC, or accept stablecoin deposits and pay out in local currency.

### ​
Money Flows

Blaze supports flexible money movement between fiat and stablecoins:

#### ​
Collecting Money

Payment Links
One-time invoices. Your customer pays via a URL and the funds land in your Balance.
Virtual Accounts
Recurring deposits. Your customer sends to a dedicated account number or deposit address and the funds land in your Balance.

Flow: Customer pays (fiat or crypto) -> Funds land in your Balance -> Transaction recorded -> Webhook sent

### Payment Links

One-time invoices. Your customer pays via a URL and the funds land in your Balance.

### Virtual Accounts

Recurring deposits. Your customer sends to a dedicated account number or deposit address and the funds land in your Balance.

#### ​
Sending Money

Withdrawals
Pay out from your Balance to a bank account or crypto wallet.
Peer-to-Peer Payments
Send money directly to another Blaze user in seconds.
Payment Links
Share a link to request a payment and get paid.

Withdrawal flow: Create a withdrawal -> Funds deducted from your Balance -> Money sent to the external account -> Transaction recorded -> Webhook sent

### Withdrawals

Pay out from your Balance to a bank account or crypto wallet.

### Peer-to-Peer Payments

Send money directly to another Blaze user in seconds.

### Payment Links

Share a link to request a payment and get paid.

#### ​
Example Flows

Scenario	How It Works
Collect USD, settle in USDC	Customer pays via ACH -> Blaze converts -> USDC settled to your wallet
Collect MXN, keep as balance	Customer pays via SPEI -> Funds land in your MXN balance
Pay out from USDC to bank	Withdraw from USDC balance -> Blaze converts -> Delivered via local rails
Cross-border payout	Withdraw USD -> Recipient receives MXN via SPEI

### ​
When to Use What

Scenario	Use This
Customer needs to pay you once	Payment Link
Customer needs to pay you regularly	Virtual Account
You need to send money to a customer	Withdrawal to External Account
You need to move money between internal accounts	Transfer
You need to see all money movement	List Transactions
You want to track customer-specific activity	Create Customer first, then attach accounts

### ​
Supported Payment Methods

Method	Rails
Bank transfers	ACH, SEPA, SPEI, SWIFT, Faster Payments, PIX
Cards	Debit and credit cards
Stablecoins	USDC on Stellar, Ethereum, and Polygon

### ​
Resource Hierarchy

Everything in Blaze hangs off your business account:

Your business account
+-- Balance (your available funds)
+-- Customers
|   +-- External Accounts (where you send money)
|   +-- Virtual Accounts (where customers deposit)
+-- Charges (direct card payments)
+-- Payment Links (standalone payment collection)
+-- Transactions (all money movement)
+-- Webhooks (event notifications)

### ​
Quick Example

Create a payment link in seconds. All requests use the base URL https://api.blaze.money/v1.

curl -X POST https://api.blaze.money/v1/payment-links \
  -H "Authorization: Bearer sk_live_..." \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 100.00,
    "currency": "USD",
    "note": "Invoice #1234"
  }'

{
  "data": {
    "id": "pl_abc123",
    "object": "payment_link",
    "url": "https://pay.blaze.money/K7X3M9NP",
    "status": "created",
    "amount": 100.00,
    "currency": "USD",
    "created_at": "2026-03-14T10:30:00Z"
  }
}

New to the API shape? See API Conventions for response envelopes, ID prefixes, and timestamps, and Authentication for keys and scopes.

### ​
Why Blaze

One API, global coverage: Access local payment rails in 40+ countries and SWIFT in 150+ without integrating multiple providers
Fiat + stablecoins in one integration: Collect in fiat, settle in USDC, or vice versa, no separate crypto integration needed
Real-time settlement: Instant conversions and payments with stablecoins and select local methods
Transparent pricing: No hidden fees or unfair spreads. Competitive, real-time FX rates

### ​
SDKs & Libraries

REST API
Direct HTTP integration, the primary way to use Blaze
TypeScript SDK
A typed Node.js SDK, @blaze-money/sdk. Python SDK coming soon.

### REST API

Direct HTTP integration, the primary way to use Blaze

### TypeScript SDK

A typed Node.js SDK, @blaze-money/sdk. Python SDK coming soon.

### ​
Next Steps

Quickstart
Build your first integration in 5 minutes
Authentication
Learn how to authenticate your requests
Collecting Payments
Start collecting money from customers
Sending Payouts
Send money to external accounts

### Quickstart

Build your first integration in 5 minutes

### Authentication

Learn how to authenticate your requests

### Collecting Payments

Start collecting money from customers

### Sending Payouts

Send money to external accounts
