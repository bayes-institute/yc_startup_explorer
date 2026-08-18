# dotenvx Customer Story - Open Source Secrets Management | Superagent

**URL:** https://www.superagent.sh/customer-stories/dotenvx
**Description:** How dotenvx uses Superagent for continuous adversarial testing, upstream security patches, and a managed disclosure workflow for critical open source.

---

## How dotenvx hardens open source secrets management

Superagent probes dotenvx continuously and turns findings into upstream patches the dotenvx team can review, merge, and ship.

6.7M+
weekly downloads
5.5K+
github stars
250
npm dependents

dotenvx is the encrypted successor to dotenv, the library a huge share of the JavaScript ecosystem reaches for to manage secrets and environment variables. Scott Motte created it and maintains it. When a project sits this close to secrets, security has to cover the full path from adversarial testing to patch review to managed disclosure.

The challenge

Scott and the Superagent team first crossed paths over open source contributions to dotenv, the project he created and has carried for years.

For Scott, security tends to arrive as an inbox. Every "hey I think I found something" email lands next to the rest of the work: releases, issues, docs, compatibility questions, and the steady stream of small decisions that keep a widely used package stable for everyone depending on it.

And the hardest part was never the emails that came in. It was knowing there were probably vulnerabilities nobody had reported yet, with no realistic way to go find them himself.

Why Superagent

The useful part was not just finding issues. It was getting work back in a form Scott could actually use: small, reviewable patches that fit the project and left him in control of what shipped.

Adversarial testing. The system probes dotenvx the way an attacker would, chaining findings together and surfacing exploit paths that don't have a CVE number yet because nobody has found them.

Upstream patches. Findings come back as patches Scott can read, own, and merge into dotenvx itself. The fix lands in the project where the dependency actually lives.

How it's wired in

Continuous adversarial testing. The research loop runs against dotenvx on an ongoing basis, keeping pressure on the same surfaces an attacker would study.

A patch the maintainer merges. When something turns up, Scott gets a patch he can review and ship. The fix lands upstream before any CVE is public, with disclosure handled on a managed timeline.

Clear ownership. The offensive work runs outside Scott's day-to-day queue. The decision about what becomes part of dotenvx stays with him.

"Superagent pointed their agents at dotenvx. It chained vulnerabilities together the way a real attacker builds a kill chain and found exploit paths. It patched them. A week later, a threat intelligence scanner flagged the same vulnerability. By then it was already fixed. That's what a compressed time delta looks like."

Results

The blind gap is covered. The dangerous part of maintaining critical software is the gap between a vulnerability existing and the maintainer learning about it. That gap used to be open-ended for Scott: a day, a year, or however long until someone happened to email him. Now the project has a standing research loop looking for those issues on his side.

Patches land ahead of disclosure. Fixes reach the upstream project before the vulnerability is something an attacker can read about.

Scott stays focused on the product. He can spend more time on the developer experience people touch every day, while the deeper adversarial work keeps running in the background.

// quotes in this story are from
Scott Motte
Creator & Maintainer, dotenvx
connect on x ↗

share this story
[ x ]
[ linkedin ]
[copy]

### The challenge

Scott and the Superagent team first crossed paths over open source contributions to dotenv, the project he created and has carried for years.

For Scott, security tends to arrive as an inbox. Every "hey I think I found something" email lands next to the rest of the work: releases, issues, docs, compatibility questions, and the steady stream of small decisions that keep a widely used package stable for everyone depending on it.

And the hardest part was never the emails that came in. It was knowing there were probably vulnerabilities nobody had reported yet, with no realistic way to go find them himself.

### Why Superagent

The useful part was not just finding issues. It was getting work back in a form Scott could actually use: small, reviewable patches that fit the project and left him in control of what shipped.

Adversarial testing. The system probes dotenvx the way an attacker would, chaining findings together and surfacing exploit paths that don't have a CVE number yet because nobody has found them.

Upstream patches. Findings come back as patches Scott can read, own, and merge into dotenvx itself. The fix lands in the project where the dependency actually lives.

### How it's wired in

Continuous adversarial testing. The research loop runs against dotenvx on an ongoing basis, keeping pressure on the same surfaces an attacker would study.

A patch the maintainer merges. When something turns up, Scott gets a patch he can review and ship. The fix lands upstream before any CVE is public, with disclosure handled on a managed timeline.

Clear ownership. The offensive work runs outside Scott's day-to-day queue. The decision about what becomes part of dotenvx stays with him.

"Superagent pointed their agents at dotenvx. It chained vulnerabilities together the way a real attacker builds a kill chain and found exploit paths. It patched them. A week later, a threat intelligence scanner flagged the same vulnerability. By then it was already fixed. That's what a compressed time delta looks like."

### Results

The blind gap is covered. The dangerous part of maintaining critical software is the gap between a vulnerability existing and the maintainer learning about it. That gap used to be open-ended for Scott: a day, a year, or however long until someone happened to email him. Now the project has a standing research loop looking for those issues on his side.

Patches land ahead of disclosure. Fixes reach the upstream project before the vulnerability is something an attacker can read about.

Scott stays focused on the product. He can spend more time on the developer experience people touch every day, while the deeper adversarial work keeps running in the background.

### // secure code and agents

get started in minutes.
