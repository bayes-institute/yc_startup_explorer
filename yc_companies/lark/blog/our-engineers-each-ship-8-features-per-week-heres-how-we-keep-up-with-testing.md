# We Ship 8 Features a Week Per Engineer. Here's How We Keep Up With Testing.

**URL:** https://getlark.ai/blog/our-engineers-each-ship-8-features-per-week-heres-how-we-keep-up-with-testing
**Description:** AI coding agents increased our feature velocity so much that testing became the bottleneck. So we gave every branch its own production-like environment — and let AI test those too.

---

## We Ship 8 Features a Week Per Engineer. Here's How We Keep Up With Testing.

#### The old way was brutal

To test a new feature, you had to stop what you were doing, check out the branch, spin up the local environment, poke around, find the bugs, write them up, and hand them back to the agent. By the time you'd done that for three PRs, the day was gone.

We knew we needed two things: live preview environments for every branch, and automated tests that could run against them without anyone babysitting the process.

#### Preview environments: the easy part

We built a system where every feature branch gets its own live environment at <branch-slug>.preview.getlark.ai. It's a t3.medium running the full stack — frontend, API, Postgres, cache — spun up automatically when a PR is labeled deploy-preview. The URL gets posted as a comment on the PR. When the PR closes, the instance is terminated. The whole thing costs about $1.13 per branch per day.

The infrastructure is simple by design: EC2, S3, Route53, Docker Compose, and Caddy for TLS. About 400 lines of shell. No Kubernetes, no Terraform state, no new abstractions to maintain.

But a preview environment without automated verification is just staging with a different URL.

#### The harder part: actually testing them

This is where Lark comes in — and honestly, it's what made the whole system worthwhile.

Instead of writing Playwright scripts that break every time the UI shifts, our coding agents write Lark tests in plain English alongside the feature implementation. They describe what the feature should do the way you'd explain it to a teammate. Lark's AI agents run those tests against the preview environment automatically on every push.

The result is a fully autonomous loop: the agent implements the feature, the preview environment spins up, Lark runs the tests, and the PR only merges when everything passes. We don't touch it until it's green.

#### Why it's different from writing tests yourself

Lark tests don't break when the UI evolves — the agents adapt instead of relying on hardcoded selectors. They cover the frontend, backend APIs, and async workflows without requiring you to stitch together multiple tools. And because they're written in plain English, a coding agent can author them end-to-end with no hand-holding.

When something does fail — in a preview environment, in staging, or in production — we get an alert in Slack with logs and screenshots attached. Not a vague CI red. An actual explanation of what broke.

#### The outcome

We ship faster than we did when we were writing tests by hand, and we do it with more confidence. The coding agents handle implementation. Lark handles verification. We handle decisions.

If you're building a preview environment setup and want the testing side handled for you, book a demo.

### Tests should write themselves. Now they do.

### Tests should write themselves. Now they do.

### Tests should write themselves. Now they do.
