# Adapted — VC Analyst Investment Memo

**YC Batch:** W24 | **Location:** San Francisco, CA | **Category:** Digital Health / Fitness / AI
**Team:** 2 | **Founded:** 2024 | **Website:** https://adapted.app
**Data Confidence:** Low-Medium — YC profile and App Store presence provide basic traction signal; no revenue figures, no named customers, extremely early stage with a single founder listed

---

## Industry Reality and Underlying Pain

Athletic injury is simultaneously one of the most predictable and most neglected problems in sports medicine. Sports scientists have known for decades that the majority of common athletic injuries — ACL tears, hamstring strains, shin splints, ankle sprains, lower back pain — are significantly preventable through targeted prehabilitation: structured exercise programs that strengthen the tissues, movement patterns, and muscle imbalances that make athletes injury-prone. The evidence base for prehab is robust; the gap is access, personalization, and consistency of execution.

Physical therapy is the primary professional solution for injury rehabilitation, but it is structurally limited in several important ways. A typical physical therapy course involves multiple weekly in-person sessions with a licensed PT, costing several hundred dollars per session with insurance copays or full out-of-pocket costs for the uninsured. Access is geographically constrained — quality sports PTs are concentrated in major metropolitan areas and near professional sports programs, not in the suburban neighborhoods and secondary cities where most recreational athletes live and train. Appointment scheduling creates latency between injury onset and treatment, and the PT-designed home exercise program given to patients to execute between sessions is notoriously under-followed because it comes as a printed sheet with generic exercise descriptions, disconnected from the patient's daily training context and without any adaptive feedback mechanism.

For the broader population of athletes who are not yet injured but want to prevent injury — the prehab use case — the access problem is even more severe. A healthy recreational runner does not have a clinical reason to see a PT, insurance will not cover it, and paying out of pocket for preventive care that has no immediate symptomatic urgency is a high-friction ask. The result is that prehab remains a competitive advantage reserved for elite athletes with dedicated athletic trainers and medical staff, while the 100 million recreational athletes in the US go without.

## Why This Problem Deserves a Company Now

The enabling technology is the combination of large language models that can reason about exercise science and individual medical history, personalization algorithms that can adapt program difficulty and focus in real time, and mobile platform maturity that makes a high-quality interactive training app accessible to any smartphone user. The cost of delivering a personalized, adaptive prehab program has dropped from "requires a licensed PT at $200/session" to "requires a well-designed AI inference pipeline at cents per interaction." This cost collapse makes it economically viable to serve recreational athletes at consumer price points while maintaining a quality of personalization that was previously only accessible at clinical price points.

The fitness app market has also demonstrated that athletes will pay for software-delivered fitness guidance — Whoop, Strava, and Nike Training Club have collectively proven that the subscription model works in this category. The specific gap Adapted is filling — evidence-based, injury-focused, sports-specific prehab rather than generic fitness — represents a defensible niche within the broader fitness app category where clinical authority matters more than entertainment value.

## What Customers Did Before

Before Adapted, a recreational athlete dealing with a recurring injury or trying to prevent one had limited options. They could search YouTube for sport-specific prehab exercises and assemble their own program — a time-consuming, technically uncertain process where most athletes lack the anatomy knowledge to know whether the exercises they find are appropriate for their specific movement patterns and injury history. They could buy a generic flexibility or injury prevention book or program — many exist, but none adapt to the individual's training load, progress, or sport. They could see a PT, but the access and cost barriers described above make this the exception rather than the norm. They could ask their coach, but most coaches are not trained in sports medicine and appropriately refer athletes upward rather than designing rehabilitation programs.

The consequence of these workarounds was a chronic underinvestment in prehab across the athletic population, reflected in the high recurrence rates for common athletic injuries. A runner who sprains their ankle, does three days of ice and elevation, and returns to running without addressing the underlying balance and proprioception deficits is highly likely to sprain again. The absence of accessible, personalized follow-through programming is the direct cause of this recurrence pattern.

## Product Mechanics

Adapted is an iOS application that collects information about the user's injury history, sport, and training goals and generates a personalized prehab and mobility program. The intake process captures not just current injuries but past injury history — anterior cruciate ligament reconstruction, shoulder impingement, chronic ankle instability — and maps the user's sport-specific movement demands against their individual vulnerability profile. The program generation produces a structured exercise protocol with session-level organization, exercise descriptions explaining what each movement targets and why it was chosen for this specific user, and adaptive difficulty progression based on user feedback and performance data.

The adaptive quality of the program is a core differentiator relative to static injury prevention programs. Sessions get harder, easier, or shift focus based on how the user's body responds — indicating that Adapted is collecting some form of user-reported feedback after each session and using it to modify subsequent programming. The content layer includes sport-specific programs and educational articles on injury prevention topics (visible on the website: "How to Prevent Lower Back Pain From Rucking," "How to Prevent Shin Splints From Running and Rucking," "How to Prevent Recurring Ankle Sprains") that serve both organic search acquisition and in-app education. The app has reached 1,000+ athletes with a global App Store rating of 4.6/5.0 — modest but positive early traction signals.

## Key Wedge and Differentiation

Adapted's specific wedge is the combination of injury-history-aware program generation (not just sport-specific or goal-specific) with in-app explanation of the reasoning behind each exercise. The explanation layer — "every exercise shows what it targets and why it was chosen" — serves two purposes: it builds user trust and compliance (athletes who understand why they are doing an exercise are more likely to execute it correctly and consistently), and it differentiates from generic fitness apps that prescribe without explaining. The injury history input also creates a level of personalization that YouTube searches and static programs cannot match.

The clinical positioning — evidence-based prehab, not generic fitness — creates a different competitive frame than Peloton or Nike Training Club. Users who download Adapted are not looking for entertainment or community; they are managing a specific physical problem, which implies higher intent, higher willingness to pay, and higher retention if the product delivers on its promise.

## Customer Profile

The primary user is a recreational or competitive amateur athlete — runner, rower, CrossFit athlete, team sport player — who has either experienced an injury and wants to prevent recurrence, or who has seen peers get injured and wants to proactively protect themselves. This user is health-conscious, willing to spend on their athletic performance, and likely already using one or more fitness apps (Strava, TrainingPeaks, Whoop). The buyer and user are the same person in this consumer context. Evaluation is driven by the quality and specificity of the program generated at intake — a user who sees their specific injury history and sport reflected in a credible, well-explained program is likely to subscribe; a user who receives a generic program is likely to churn immediately.

## Business Model and Pricing

Adapted almost certainly operates on a consumer subscription model through the iOS App Store (inferred), with pricing likely in the $10-20/month range consistent with comparable fitness apps. Given the 1,000+ user count and no mention of B2B or team-level sales, the current revenue is modest — likely in the low tens of thousands of dollars per month (inference). The content-driven SEO strategy visible in the blog articles suggests an organic acquisition approach rather than paid advertising, which is appropriate for a two-person team. A potential B2B expansion into sports teams, gyms, or physical therapy practices as a white-label platform represents a natural but future monetization lever.

## Competitive Landscape

The primary competitors are existing physical therapy apps (Hinge Health, Kaia Health — though these target clinical/employer benefit rather than direct-to-consumer), generic fitness apps (Nike Training Club, Peloton app), and sport-specific injury prevention programs (Physio Edge, Precision Movement). Hinge Health is the most sophisticated competitor in terms of clinical rigor, but it targets musculoskeletal conditions in an employer benefits context and is priced accordingly. The direct-to-consumer athletic prehab space is notably underpopulated with high-quality offerings, which represents both an opportunity (less competition) and a risk (limited market validation at scale). Whoop is an indirect competitor as a recovery and readiness platform, but does not prescribe exercise programs.

## Expansion Path

The natural expansion is from individual consumer subscription into B2B partnerships with sports organizations: amateur athletic leagues, university athletic programs, fitness studios, physical therapy practices. A PT practice that uses Adapted as a home exercise program delivery tool for discharged patients addresses the well-documented home exercise compliance problem and creates a professional-grade distribution channel. Expansion into additional sports — the current content suggests particular depth in running and rucking — and into the adjacent space of strength and conditioning program design represents natural product extension.

## What Is Missing from Public Data

Revenue figures are not public. The team composition beyond Albert Jo (the sole listed founder) is entirely unknown — whether this is truly a one-person operation or has an unlisted co-founder is unclear. The technical architecture of the AI program generation is not described. User retention and churn data are not available. Funding beyond YC is not mentioned. The process for validating clinical accuracy of the generated programs — whether there is a licensed PT reviewing outputs — is not described and would be a significant concern for clinical positioning.

## Founder Interview Questions

1. You list 1,000+ athletes on the website — what is the paid subscriber conversion rate from downloads, and what does monthly recurring revenue look like today?
2. The app generates personalized prehab programs based on injury history — what is the technical architecture behind that generation, and how do you validate that the programs are clinically appropriate?
3. You are a two-person team (inferred) building in a space where clinical accuracy is essential — do you have any licensed physical therapists advising on or reviewing the program generation logic?
4. What is the 30-day and 90-day retention rate for paid subscribers, and what is the most common reason users churn?
5. The blog targets running and rucking heavily — is that because that is your own athletic background, because it has the best organic search volume, or because it has the most motivated user base in your early cohort?
6. The consumer subscription fitness market has very high top-of-funnel but difficult retention dynamics — how are you thinking about defensibility as larger apps like Whoop or Apple Fitness+ could add injury prevention features?
7. Have you had any inbound from physical therapy practices, athletic trainers, or sports medicine clinics who want to use Adapted as a home exercise delivery tool?
8. What is the current customer acquisition cost through organic search versus app store discovery, and are you profitable on a per-subscriber basis at the current price point?
9. The "evidence-based" positioning is important for trust but requires clinical validation at scale — how are you planning to build or acquire that validation as you grow?
10. What would it take for Adapted to be a $50M ARR business in five years — is that a consumer subscription scale play, a B2B platform play, or something else entirely?
