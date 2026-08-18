# Recurring Plans - Autumn

**URL:** https://docs.useautumn.com/documentation/modelling-pricing/recurring
**Description:** Grant customers a recurring allowance of consumable features like messages, credits, or API calls

---

### On this page

Setting up
Attaching a subscription
Billing intervals
Billing interval vs reset interval
Managing subscriptions
Subscription statuses

## Recurring Plans

### ​
Setting up

CLI
Dashboard
Define a recurring plan in your autumn.config.ts:
autumn.config.ts
import { feature, item, plan } from 'atmn';

export const messages = feature({
  id: 'messages',
  name: 'Messages',
  type: 'metered',
  consumable: true,
});

export const pro = plan({
  id: 'pro',
  name: 'Pro',
  price: { amount: 20, interval: 'month' },
  items: [
    item({
      featureId: messages.id,
      included: 1000,
      reset: { interval: 'month' },
    }),
  ],
});

See all 21 lines
Push changes with atmn push.

### ​
Attaching a subscription

Use billing.attach to attach a subscription to a customer. With redirectMode: "always", a checkout URL is always returned for the customer to complete payment or confirm the plan change.

TypeScript
Python
cURL
import { Autumn } from "autumn-js";

const autumn = new Autumn({ secretKey: "am_sk_..." });

const response = await autumn.billing.attach({
  customerId: "user_123",
  planId: "pro",
  redirectMode: "always",
});

// Redirect customer to complete payment or confirm plan change
redirect(response.paymentUrl);

Show customer object after attaching

When a subscription is created, Autumn:

Creates a Stripe subscription with the plan’s prices
Grants the customer their included balances for each consumable feature
Starts the billing cycle — balances reset automatically at the start of each period

### ​
Billing intervals

Plans support the following billing intervals:

Interval	Description
week	Billed every week
month	Billed every month
quarter	Billed every 3 months
semi_annual	Billed every 6 months
year	Billed annually

You can create a separate plan for each interval you want to support. For example, if you want to support monthly and annual plans, you can create a pro_monthly plan and a pro_annual plan.

You can also configure a custom interval_count to charge at non-standard intervals (e.g., every 2 months).

#### ​
Billing interval vs reset interval

The billing interval (how often the customer is charged) and the reset interval (how often their feature balance replenishes) are configured independently. They don’t have to match.

Example
A plan billed at $200/year could grant 100 messages/month. The customer pays once a year, but their message balance resets to 100 every month.

This is useful when you want to offer an annual discount while still metering usage on a shorter cycle.

### ​
Managing subscriptions

Once a customer has an active subscription, you can manage upgrades, downgrades, and cancellations. See Managing Subscriptions for details on:

Upgrades — prorated charges for switching to a higher-priced plan
Downgrades — scheduled at end of billing period
Cancellations — immediate or end-of-period

### ​
Subscription statuses

Status	Description
active	Subscription is in good standing
trialing	Customer is in a free trial period
past_due	Payment failed, needs attention
scheduled	Will activate at end of current billing period (e.g., downgrade)
expired	Subscription has ended
