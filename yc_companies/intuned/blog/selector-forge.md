# Introducing Selector Forge: an AI selector builder for the browser - Intuned Blog

**URL:** https://intunedhq.com/blog/selector-forge
**Description:** Why good selectors look identical to bad ones until they break — and the AI behind Selector Forge that tells them apart.

---

## Introducing Selector Forge: an AI selector builder for the browser

### Introduction

At Intuned's core is a coding agent that writes and maintains browser automations. Early on, the code it wrote was already good. The selectors were the weak spot, and not in the way you'd expect. They looked right. A bad selector and a good one are nearly identical on the page; the difference only shows up later, when one of them quietly starts matching the wrong element. The agent couldn't see that coming any better than a person can.

And fixing them was not easier. The errors were clear (sometimes), but agents in general can't land on a working selector without rounds of trial and error against the page. Each test is another tool call, dumping useless output into their context. Better prompting barely helped.

To deal with this, we ended up splitting them: the agent decides what it wants to grab, and a separate tool decides how to grab it. That tool is now the AI engine behind Selector Forge, a browser extension to create reliable selectors: point it at an element and you get a selector that works.

### How does it work? How is it different than what's out there?

DevTools' Copy Selector and the pickers on the Chrome Store all work the same way: walk up the page and grab whatever's there. They can't tell a meaningful anchor from a throwaway one, so they keep everything:

Copy
#block-symsoft-content > div > main > div.field.field--name-dynamic-block-fieldnode-solicitation-fields-block.field--type-ds.field--label-hidden.field__item > div > div > div > div > div > div > div > dl > div:nth-child(1) > dd

The worst parts were the throwaway stuff baked right in: a random id like widget-12i4a3, or styling classes like .flex, .text-12, .font-bold, the Tailwind soup that's all over the modern web. Those describe how the element looked the day you clicked it, not what it is. The next deploy changes the id, a restyle drops the class, and the selector is dead while the element hasn't moved an inch.

A good selector keeps only what means something:

Anchor to what a human chose. data-testid="login-button" is real; widget-12i4a3 is generated and .font-bold is decoration. Telling them apart is most of the job.

Anchor to the label and you can trust the result. This is the one I care about most. That element above sits next to a label that says "Solicitation Type," so anchor to the label:

### The story: from internal tool to extension

The engine fixed the agent. Our Solution Engineers, the ones building customer automations every day, saw it working there and asked for it themselves, so we wrapped it in a small extension. They know what a reliable selector is worth, and it became their first move whenever they work a page directly: debugging a run, scoping a new site, checking a case the agent flagged. That's when we decided to ship it.

### Try it out

Selector Forge on the Chrome Web Store
Selector Forge on Firefox
Selector Forge on Github

### More articles for you

#### How bot detection works (and why your automation gets blocked)

A builder's guide to the bot detection stack: IP and TLS fingerprinting, browser and framework signals, behavioral analysis, and CAPTCHAs, and the specific things that get a legitimate scraper or RPA flow caught.

#### Run Webwright scripts in the cloud with Intuned

Webwright writes you a working browser script. The webwright-to-intuned skill turns that craft into a hosted API your product can call, with your logic untouched.

#### Playwright for Browser Automation

A comprehensive guide to using Playwright for deterministic browser automation — from navigation and element finding to data extraction, actions, and advanced techniques.

##### Use cases

Integrations
RPA
Scrapers

##### Product

##### Social

X/Twitter
LinkedIn
YouTube
Discord

##### Legal
