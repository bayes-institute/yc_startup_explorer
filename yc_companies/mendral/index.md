# Mendral | Platform Engineering on Autopilot

**URL:** https://mendral.com/
**Description:** Mendral is the AI DevOps Engineer — three always-on agents for security, reliability, and performance, plus custom automations for any DevOps work specific to your stack. Automates supply-chain defense, CI fixes, and build performance.

---

## Hero

For Engineering teams
Platform Engineering
on Autopilot.

Built by the team behind Docker & Dagger.

Automating the DevOps work your engineers shouldn't be doing by hand. Supply chain security, flaky CI, slow builds, and anything else specific to your stack.

Try it on your repo
Talk to a founder
Today on your team
LIVE
BLOCKEDRisky merge on checkout flow
AI-generated PR regressed the refund path.

## Platform Engineering
on Autopilot.

## AI made writing code fast.
It made everything else harder.

## Everything that happens
after the PR opens.

## Catches what static review misses.

## Reads the source code, not the advisory.

## Repairs builds before they block your team.

## First responder.

## Runs your team's own recurring work.

## One agent. Every signal.

## DevEx leads using
Mendral every day.

## From the team behind
Docker & Dagger.

## Coding agents write.
Mendral ships.

Built by the team behind Docker & Dagger.

Automating the DevOps work your engineers shouldn't be doing by hand. Supply chain security, flaky CI, slow builds, and anything else specific to your stack.

Every engineering team has the same problem: shipping faster than they can review, deploy, and debug. The bottleneck moved from typing the code to everything around it: review, CI, deploys, incidents, the eng-ops backlog.

Ramp built an AI agent for it internally. Cloudflare did. Coinbase did. Most teams can't justify a year of platform engineers building agent infrastructure from scratch.

Mendral is that, without the 12-month build. Built by the engineers who scaled Docker's CI, now deployed at PostHog, Metabase, Luminai, and several other teams.

One agent. One memory. What it learns from your incidents and past PRs sharpens every review, CI fix, and triage.

Weighs the diff against your test history and your past incidents.

bug (P1): This refactor to payments/charge-create reintroduces the async race that caused INC-412 (Jan '26 — 3.2% refund failures). Same handler, same pattern.

Knows when a dep is unmaintained, freshly published, or shipping postinstall malware.

security (P1): expr-eval@2.0.2 — two unpatched HIGH-severity CVEs, and the package is unmaintained (last publish 2020). Suggested alternative: mathjs or expr-eval-fork@2.0.2+ (prototype-pollution fix).

View advisories · Prompt for AI agents

Investigates the failure. Opens the fix PR.

addSnapshots had no retry protection. Transient 504/500 errors failed ~1 CI shard per week since May 8.

Exponential backoff (1s, 2s, 4s) for 5xx. Respects Retry-After on 429. 4xx fails fast.

Deploy timeline, suspect commit, rollback PR. Ready when on-call arrives.
