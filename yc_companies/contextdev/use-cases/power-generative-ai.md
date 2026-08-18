# Generative AI for Marketing - On-Brand AI Content | Context.dev

**URL:** https://www.context.dev/use-cases/power-generative-ai
**Description:** Use generative AI for marketing with real-time brand data. Generate on-brand content, images, and UIs with accurate logos, colors, and company context from any domain.

---

### Context.dev

## Generative AI for Marketing

Pass any domain to get logos, colors, and company data. Use generative AI for marketing with real brand context to create on-brand content, images, and UIs in seconds.

### From domain to on-brand AI output in three steps

##### Fetch brand data

Pass any company domain to get logos, colors, fonts, and company metadata in a single API call.

const brand = await client.brand
  .retrieve({
    domain: "nike.com"
  })

##### Enrich your LLM prompt

Inject brand assets and context directly into your system prompt alongside the user query.

messages: [{
  role: "system",
  content: `Use these brand
    colors: ${brand.colors}`
}]

##### Generate on-brand content

Your model produces images, copy, and UIs that match the brand perfectly — no manual editing needed.

// Brand-aligned output
"Here's your Nike ad
 using #040404 and the
 official swoosh logo"

### Brand data to AI output in one flow

### Teams building AI that needs brand awareness

##### AI Content Generators

Building tools that create marketing content

##### AI Design Tools

Creating automated design systems and assets

##### Marketing Automation

Automating personalized campaign creation

##### AI Writing Assistants

Helping users write brand-aligned copy

##### Presentation Builders

Generating branded slide decks automatically

##### Social Media Tools

Creating branded social content at scale

##### AI Chatbots & Agents

Building intelligent conversational assistants

##### Sales Outreach Tools

Personalizing automated sales sequences

### Ship an agent that actually knows things.
