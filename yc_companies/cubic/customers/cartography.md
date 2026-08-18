# cubic customers: How a linux foundation project cut review times by 76%

**URL:** https://www.cubic.dev/customers/cartography
**Description:** cubic is the #1 AI code reviewer in 3rd party benchmarks. It helps teams like n8n and Granola catch bugs in complex codebases.

---

### Cartography

### The Challenge

“One of the biggest struggles in open source is giving fast feedback while keeping a quality bar.” — Alex Chantavy

Maintainers faced a backlog of PRs. Contributors waited weeks for an initial response. Minor style issues either consumed reviewer time or were ignored altogether.

“We went from apologizing for two‑week silences to giving feedback before contributors go for coffee.” — Alex Chantavy

### The “Aha” Moment: AI Awareness & Rule Inference

Shortly after installing cubic, Alex noticed it suggesting rules based on existing coding patterns. One particular rule stood out: a decorator frequently applied to certain functions.

Although Alex had never documented it formally, cubic recognized its consistent use.

With Alex’s approval, cubic quickly turned this informal convention into a documented, enforceable rule, ensuring consistency across the entire repository.

“It saw the convention, created a rule, and applied it repo‑wide. That was the aha moment for me.” — Alex Chantavy

### Immediate Impact

cubic integrated quickly with GitHub, learned project-specific rules, and immediately began reviewing new pull requests.

2 — Real‑World Bug Catching

cubic flagged that a batch request to AWS’s Resource Groups Tagging API exceeded the documented 20‑item limit: an error no unit test covered. This was the exact comment: Link.

3 — Faster, Friendlier Community Reviews

With routine checks automated, maintainers could focus on architecture and functionality. Contributors received clear feedback immediately, keeping them engaged.

### Results

76% faster PR merges (down to 10h 34m)

Feedback in minutes, not weeks

More maintainer time for high-level design and security

Engaged, motivated contributors

### cubic vs GitHub Copilot

Comparing cubic head-to-head with GitHub Copilot, Alex shared:

“The comments I got from cubic were definitely more useful than the ones from Copilot. cubic found issues Copilot missed and gave clearer suggestions.” — Alex Chantavy

### Ready to Accelerate Your Reviews?

Discover how cubic can improve your review process: book a demo today.
