# Playwright PR Agents | Libretto

**URL:** https://libretto.sh/debug-agents
**Description:** Automatically investigate failing Playwright scripts against the live page and open a GitHub pull request with a proposed fix.

---

## Automatically fix failing Playwright scripts

Keep the browser automations you already run. When one fails, Libretto investigates the live page and opens a GitHub pull request with a proposed code fix.

GET STARTED
or TALK TO A DEV

Open
Libretto autofix for Playwright failure
libretto-agent wants to merge 1 commit into main
workflows/book-appointment.ts
- await page.locator('input[name="username"]').fill(login);
+ await page.locator('input[name="login"]').fill(login);

The sign-in field is name="login", confirmed by inspecting the live page.

### Keep Your Scripts. Add The Repair Loop.

Your existing Playwright script runs normally. The PR agent starts only after a failure, when it can investigate what changed and propose a fix.

#### Keep your existing Playwright scripts

Add Libretto at the failure boundary without changing your fixtures, retries, logging, or deployment.

#### Use any browser provider

Run locally, in your own infrastructure, or with a hosted browser provider. The agent uses the live page you already created.

#### Bring your own model keys

Choose your LLM provider and keep its API key in your own environment.

#### Free to use

Libretto does not charge for the PR agent. Your model and browser providers may still charge for their usage.

### Frequently Asked Questions

---
## Images

![image](images/03_logo-dark.svg)
