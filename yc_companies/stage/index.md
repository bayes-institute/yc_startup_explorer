# Stage | A better code review platform

**URL:** https://www.stagereview.app/
**Description:** Stage organizes pull requests into logical chapters using AI, so reviewers understand your changes faster.

---

## Code review for modern teams.

## Add subscription billing and RBAC
#842

## PROLOGUE

## WHY THIS PR?

## ROOT CAUSE

## WHAT IT DOES

## KEY CHANGES

## REVIEW FOCUS

## CHAPTERS

AI writes code faster than teams can review it. Stage turns every pull request into a story you can follow.

We couldn't reliably gate premium features because billing and permissions were scattered across ad-hoc role checks.

Entitlement checks were duplicated across a dozen call sites, each reading the user's plan and roles slightly differently, so a Stripe plan change never propagated consistently to what the app actually unlocked.

Premium gating and permissions are handled in one place now, so new features just work with Stripe out of the box.

In-flight sessions need to be backfilled into the new role table before deploy, or requests will 403.

If a webhook is dropped, subscription state in the DB diverges from Stripe. Add a reconciliation job.
