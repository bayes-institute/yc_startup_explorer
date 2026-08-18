# Customer Stories - Karate Labs

**URL:** https://karatelabs.io/customers
**Description:** How teams ship with Karate Labs. Customer stories and case studies from Fortune 500 enterprises using Karate for unified API and UI testing.

---

#### Streamlining Core Banking: Overcoming Challenges with Karate Test Framework

Hosted with Alberto Ceballos, 25 years in IT including two decades at GFT IT Consulting — on how his team built a complete shift-left testing framework for a Tier-1 bank’s multi-year core banking migration. Moderated by Benjamin Bischoff.

Watch the webinar
                Click to play
              
            

            
              The challenge
              A Tier-1 US bank embarked on a multi-year programme to replace its mainframe core banking system with a cloud-based platform. The new architecture spans 50–60 microservices (mostly Java Spring Boot), each owned by a separate team. Functional testing was only happening in integrated environments — meaning issues surfaced too late, cost too much to fix, and slowed production deployments. Kafka was a critical communication layer but was barely tested. There was no schema registry, no consistent reporting, and no shared definition of what a “component test” even meant across teams.
            

            
              What they did
              GFT was engaged from the beginning of the programme. They started by defining and documenting a test strategy with an aligned stakeholder — a step Alberto calls “the single most important thing in a complex environment.” They then chose Karate for component testing and extended it using Java interoperability to cover databases, JMS, AWS services (S3, SQS), Redis, and Kafka:
              
                Embedded everything locally — Kafka, databases, Redis, and AWS services all brought up as embedded instances, so developers could test their service in total isolation without any external dependencies
                Karate mocks for cross-service dependencies — external services mocked using Karate so each team tests only what they own, with full control over the mock’s behaviour from the test itself
                Same tests reused for performance — Karate’s built-in Gatling integration let them reuse component tests as performance benchmarks without duplicating scripts
                Custom functional reporting layer — built on top of Karate’s execution reports to give stakeholders a view of test status aligned to business scenarios, not technical scenarios
              
            
          

          
            
              Key takeaways
              
                Test strategy comes before test tooling. In a 50+ microservice environment, aligning teams on what “component test” even means took months — but it was the prerequisite for everything else.
                True shift-left means testing locally without any external dependency. Developers could run the full automated suite on their branch before pushing — no waiting for an integrated environment. Alberto calls this “the game changer.”
                Java interoperability is the key extension point. Karate’s open architecture let GFT build a custom library covering databases, JMS, AWS, and Redis — using the same Karate DSL for everything.
                Read the documentation before building from scratch. GFT built their own Kafka testing layer, only to discover Karate already had one. Alberto’s advice: check what Karate offers first.
                Open source is the way in for IT consultants. As an external consultant, selling licenses to clients is hard. Starting with Karate’s open-source core removes that friction entirely.
                Separate the catch-up phase from the ongoing phase. GFT started with an isolated QA team to automate existing functionality, then embedded those skills into each service team once the backlog was cleared.
                The same test suite works across environments. Tests written for local component testing also run against integrated environments — just swap the config and skip the embedded setup.
              

              
                Watch the full webinar on YouTube

---

## Images

![Alberto Ceballos presenting Streamlining Core Banking with Karate Test Framework](images/07_hqdefault.jpg)
