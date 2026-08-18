# Plan Variants - Autumn

**URL:** https://docs.useautumn.com/documentation/modelling-pricing/plan-variants
**Description:** Group related plans under one base plan and keep their differences small

---

### On this page

Setting up
How variants work

## Plan Variants

### ​
Setting up

CLI
Dashboard
Define variants from a base plan in autumn.config.ts:
autumn.config.ts
import { feature, item, plan } from 'atmn';

export const emails = feature({
  id: 'emails',
  name: 'Emails',
  type: 'metered',
  consumable: true,
});

export const pro = plan({
  id: 'pro',
  name: 'Pro',
  price: { amount: 20, interval: 'month' },
  items: [
    item({
      featureId: emails.id,
      included: 10000,
      price: {
        amount: 1,
        billingUnits: 1000,
        billingMethod: 'usage_based',
        interval: 'month',
      },
    }),
  ],
});

export const proAnnual = pro.variant({
  id: 'pro_annual',
  name: 'Pro Annual',
  customize: {
    price: { amount: 200, interval: 'year' },
  },
});

export const pro100k = pro.variant({
  id: 'pro_100k',
  name: 'Pro 100k',
  customize: {
    price: { amount: 35, interval: 'month' },
    removeItems: [{ featureId: emails.id, billingMethod: 'usage_based' }],
    addItems: [
      item({
        featureId: emails.id,
        included: 100000,
        price: {
          amount: 0.9,
          billingUnits: 1000,
          billingMethod: 'usage_based',
          interval: 'month',
        },
      }),
    ],
  },
});

Push changes with atmn push.

### ​
How variants work

Each variant is still a plan you can attach by ID, such as pro_annual or pro_100k. The difference is that Autumn keeps it connected to the base plan.

Use variants when plans share most of their features. If a variant changes many unrelated parts of the plan, create a separate plan instead.
