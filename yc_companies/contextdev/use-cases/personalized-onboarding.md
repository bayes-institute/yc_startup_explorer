# Onboarding & Prefilling Demo Accounts | Context.dev

**URL:** https://www.context.dev/use-cases/personalized-onboarding
**Description:** Transform generic trials into familiar, 'this is mine' experiences with Context.dev. Automatically personalize demo accounts with customer logos, colors, and brand data.

---

### Context.dev

## Autofill Onboarding Forms

Pre-fill signup fields from a work email domain in one API call. Users finish onboarding faster, with logos and brand data filled in automatically.

### From signup to branded experience in three steps

##### Capture the domain

Extract the company domain from a work email at signup, or ask for it directly during the onboarding flow.

const domain = email
  .split("@")[1]
// "klarna.com"

##### Call the API

One request returns the complete brand identity — logos, colors, fonts, description, and more.

const brand = await client.brand
  .retrieve({
    domain: "klarna.com"
  })

##### Transform the UI

Inject the brand assets into your interface. Logos, colors, and company context — all applied automatically.

// Personalized in real-time
theme.logo = brand.logos[0]
theme.colors = brand.colors
theme.name = brand.title

### See it in action

#### Onboarding Demo

Create your account to begin

### Teams that need branded onboarding at scale

##### SaaS Applications

Increasing trial conversions & activation

##### B2B Platforms

Delivering enterprise-grade experiences

##### Client Portals

Managing client relationships & deliverables

##### Sales & Marketing Teams

Creating personalized outreach & demos

### Ship an agent that actually knows things.
