# General availability & our seed round · S2

**URL:** https://s2.dev/blog/ga
**Description:** S2 is generally available, backed by a $3.85M seed round led by Accel, and ready for production durable stream workloads.

---

##### On this page

## General availability & our seed round

### What we do

S2 is making real-time, serverless data infra for AI builders. We give users an API for durable streams, unlimited in number and storage.

The need for real-time infra is everywhere today: token streaming, live observability, agent communication. This has only reinforced our original thesis that streams need to be as simple, reliable, and scalable as object storage.

Our customers are now creating millions of durable streams and pushing terabytes of data, each week.

S2 is such a useful primitive for building realtime features. We use it to stream telemetry data so that users can see in realtime things like logs and metrics. It’s been rock solid and reliable—the kind of infra that just works™.

— Rafael Garcia, CTO, Kernel

S2 solved our problem with reliably streaming long-running AI sessions. Before, connection drops could cause lost data and broken streams. S2's bottomless storage means our customers can stream for hours and network hiccups don’t matter.

— Matt Aitken, CEO, Trigger.dev

### The gap we fill

Companies have been stitching complex systems together to try to acommodate the demands of real-time AI applications.

LLMs return token streams. Sandboxed execution involves remote I/O streams. Agent sessions evolve as a sequence of events. How do you ensure real-time visibility with long-term history? What does distributed plumbing for multi-agent architectures look like?

With traditional infra like Kafka, NATS, or Redis Streams, you are forced to choose between cardinality of streams and durability.

What if one serverless resource could persist every agent action at the session-level — and make it instantly visible to any number of readers?

### General availability

GA reflects our confidence in the maturity of the service, and our commitment to stay highly available, durable, and consistent. As a data infra company, this is existential for us.

So many aspects of our work have given us this confidence: we gained experience running production workloads for our customers; focused on clarifying, simplifying, and hardening our architecture; invested heavily in verification through simulation.

### Where we are going

Reliability, scalability, performance, and security will always be a priority.

What we have in mind as we evolve the product, shaped by what we have heard from users —

Features for agent builders: first-class support for forking, integrations
Security: bring-your-own-key encryption, stateless access tokens
Expansion: additional cloud regions, and customer VPCs
Higher layers: queuing, large messages, and more to come

We are so excited to continue the work of making streams a cloud storage primitive. Thank you to all of our customers, testers, and open source adopters.

If you are new to S2, try it out with free credits! You can also connect with us on email or Discord.

### All our investors

Accel, Adam Suskin, Alessandro Puppo, Aman Sidhant, Amitav Chakravartty, Andrew Stanton, Benjamin Bryant, Brian Kim, Chalmers Brown, Charles Zedlewski, Deep Kapur, Dennis Beatty, Eight Capital, Fredrik Björk, Grayscale Ventures, Hemanth Soni, James Wu, Jeff Ling, Jeremy Hindle, JJ Fliegelman, Kevin Li, Keyur Govande, Li Sabhaya Capital, Lyon Wong, Manju Rajashekhar, Materialized View Capital, Micah Wylde, Michael Shimeles, Mokhtar Bacha, Nikitha Suryadevara, Nimit Maru, Orange Collective, Paul Masurel, Pioneer Fund, Race Capital, Rafael Garcia, Ritual Capital, Rush Sadiwala, Satish Talluri, Shane Barratt, Spot VC, Theo Browne, Transpose Platform, Twenty Two Ventures, Uncorrelated Ventures, Victor Mota, Y Combinator
