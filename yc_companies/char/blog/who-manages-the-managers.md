# Who manages the managers? — Char and the daily note

**URL:** https://char.com/blog/who-manages-the-managers
**Description:** Why the next work surface is a private daily note: close to Slack, close to meetings, and ready for the agents everyone is learning to manage.

---

## Who manages the managers?

John Jeong
·
May 8, 2026

### Why now

Four things I believe, that won't change for the next ten years:

Taste is the last moat. AI flattens execution. The gap between people with craft and people without is widening, not narrowing. A statistical average has no point of view. Great work still requires someone who refuses the average.

Preference is the forcing function for collaboration. Orgs are shrinking — AI resolves inefficiency faster than headcount. But the work that matters still needs people, because no single person can hold design, engineering, marketing, sales at the same level of attention simultaneously. Collaboration doesn't disappear. It becomes more deliberate.

Everyone is becoming a manager. Whether you call yourself one or not, you're running a fleet of agents to get your work done — Cursor for code, Claude for drafts, ChatGPT for research, Devin for tickets. The traditional org-chart model — decisions flow down, ICs execute — is breaking. There's no more pure IC. Every knowledge worker is dispatching, reviewing, and rerouting work all day.

Humans are naturally poor at managing complexity. Entropy always wins. The most senior operators have an EA, a Chief of Staff, sometimes a COO. The rest of us just deal with it — at 11 PM, in our heads, while our brain becomes the API between Slack and Linear and Gmail.

The four compose into one question: if everyone is becoming a manager, who manages the managers?

### What we got wrong

We wrote the launch post as After the meeting ends. The short version: we launched Char as an AI meeting notetaker, shipped 21 versions, swapped storage layers mid-flight, removed features users relied on, and watched 200 of our earliest adopters churn out instead of upgrading.

Most of it worked. Some of it broke trust.

The part we could not stop seeing was the same one my friend had already solved with Slack DM-to-self. Tools capture slices. People carry the connection.

So we split. The original Char — privacy-first, on-device, BYOK, OSS — lives on as anarlog. It serves the people who showed up for those constraints, honestly, under its own name. Char is something different.

### What Char actually is

Char is a daily note that carries work forward.

The notepad is the form factor — because that's the surface where my friend's Slack-DM workflow already lives, and where every operator I respect already drafts their day. We're not asking anyone to switch surfaces. We're giving them a real one.

Underneath the notepad is the part that matters: a context layer. Tuesday's note has context from Monday's. Thursday's meeting references a decision from Tuesday's. When you ask "what did we decide about pricing?" Char doesn't search a folder of markdown — it traverses a graph of context that's been building for weeks.

You type a checkbox. An agent can pick it up — researching, drafting, scheduling. You stay in command of what matters. You approve what leaves.

Meeting capture is the cold-start wedge, not the product. A new user opens Char on day one. Their first meeting fills the daily note with action items before they've typed anything. The blank-page problem is gone on day one. From there the notepad accumulates — your meetings, your screen, your integrations, your stray thoughts — until tomorrow's note knows yesterday's context.

### Where this goes

I think about Char in three tiers. They map to the roles every growing organization adds, in this exact order, when it can afford them.

Executive Assistant. A daily note that evolves throughout your day. Captures meetings. Surfaces what's next. Tells you what you forgot. "You need to follow up with X, send the thing to Y, prep for Z tomorrow". This is what Char does today.

Chief of Staff. Tasks aren't just things you don't have to execute — they're things you don't have to manage either. Char drafts the email you would've drafted. Routes the spec to your IDE. Closes the loop with the customer. Learns your patterns over time, does more of what you would've done.

Chief Operating Officer. When everyone on a team has their own daily note, those notes become a shared operating layer. Context flows between people automatically. Decisions leave a trail. Half of every team's meetings exist to keep humans aligned on what's happening. Char is what makes those meetings shorter.

That's the company we're building. Not "AI for notes". A daily note where work is remembered, delegated, checked, and handed off.

### Who this is for, honestly

The wedge is founders, operators, and small teams. Not because the TAM is founders — it isn't — but because they feel the pain hardest, they'll try unfinished products, and they write checks themselves.

But the real customer is anyone who would benefit from an EA they can't afford. Anyone who's currently being the integration layer between their own tools. Anyone whose Slack DM-to-self has become their operating system because nothing real is close enough.

If you've ever finished a long day of meetings and wondered where it all went — Char is for you.

We're opening this in private beta. I'm onboarding every user personally for now.

Join the private beta →

### More from Char

After the meeting ends
A year ago we launched Char as an AI meeting notetaker. We came out the other side believing the real problem was never how you capture a meeting — it's what happens after. Char is built around that answer.
