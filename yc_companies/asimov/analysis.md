# Asimov — VC Analyst Investment Memo

**YC Batch:** W26 | **Location:** San Francisco, CA | **Category:** Robotics Data, Embodied AI
**Team:** 3 | **Founded:** 2026 | **Website:** https://tryasimov.ai/
**Data Confidence:** Medium — website is detailed and specific; limited third-party validation given recency of company.

---

## Industry Reality and Underlying Pain

The humanoid robotics industry is experiencing a moment of genuine inflection. Boston Dynamics, Figure, 1X, Apptronik, Agility Robotics, and a dozen other companies are racing to build general-purpose humanoid robots that can perform physical labor in real environments. The central bottleneck in every one of these programs is training data — specifically, the data that teaches robots how to navigate and manipulate objects in the diverse, messy, unpredictable environments where humans actually live and work. The dominant current approach to collecting this data is teleoperation: a human operator remotely controls a physical robot arm or full robot while the system records what the human's inputs produce. This method is expensive (requires robot hardware), slow (limited by the number of controlled robots deployed), and constrained to lab or warehouse settings where the robot hardware already exists. Crucially, teleoperation data captures human decision-making through the filter of a robot's actuation constraints — the robot's joints, end effectors, and sensors define what is recordable.

Asimov's core insight, spelled out explicitly on their website, is that the world generates 16 hours per day of real-world physical activity per person across 8 billion people, and virtually none of that data is being captured for robotics training. Kitchens, offices, hotels, homes — the places where humanoid robots will actually need to operate — are systematically under-represented in existing training datasets. The data poverty is not absolute: there is YouTube video of humans cooking, cleaning, assembling furniture. But that passive video lacks the egocentric perspective, depth information, body pose data, and semantic annotations that robotics training requires.

## Why This Problem Deserves a Company Now

The timing argument is compelling and relatively simple: humanoid robots have crossed a capability threshold where the limiting factor has shifted from hardware to software, and the limiting factor in software is data. Figure's $675M raise, 1X's deployment deals, and Agility's partnership with Amazon all happened within the 18 months preceding Asimov's founding. Leading labs now have the hardware to deploy and the engineering talent to train, but they are data-constrained. The demand side is real and urgently funded.

On the supply side, the enabling technology is a phone-based head mount that can capture egocentric video with sufficient fidelity for training data — commodity smartphone sensors (RGB camera, IMU, depth sensors on flagship devices) have crossed the minimum bar for what robotics labs need. This means Asimov does not need to develop custom hardware to begin data collection, dramatically lowering the cost and time to market. The crowdsourced human activity data model was pioneered in adjacent domains — scale.ai for image annotation, Remotasks for RLHF labeling — and Asimov is applying the same playbook to embodied AI.

## What Customers Did Before

Before Asimov (and similar services), robotics labs collected training data through three main approaches. The most common was in-house teleoperation: labs employed operators to remotely control robot arms in controlled settings, generating thousands of hours of demonstrations at high per-hour cost with limited environmental diversity. The second approach was sim-to-real transfer: training in photorealistic simulation environments (Isaac Sim, Mujoco) and attempting to transfer learned policies to physical robots, which consistently struggles with the "reality gap" where simulated physics diverges from actual environments. The third approach was collecting passive video from internet sources — YouTube cooking videos, cleaning tutorials — and using them as behavioral priors, with significant limitations in annotation quality and egocentric perspective. All three approaches share the fundamental constraint that they produce data from a narrow distribution of environments and are expensive to scale.

## Product Mechanics

Asimov operates as an end-to-end data collection and annotation service with a two-sided marketplace structure. On the supply side, individual data collectors (people) are recruited to wear a lightweight phone head mount and perform assigned everyday tasks — cooking, cleaning, organizing, running errands — in their natural environments. Collectors apply through the website, are matched to assignments based on phone model, availability, and task demand, record assigned tasks through the app, preview recordings, and upload for review. Approved recording time is eligible for payout after quality assurance. The system is designed so that the work is work people already do — their labor is "made free" in Asimov's framing because the data collection happens simultaneously with tasks they would perform anyway.

On the demand side, robotics labs receive "clean, annotated datasets ready for training." The deliverables include: egocentric video (first-person perspective capturing natural hand-object interactions), 3D body pose data, depth maps, semantic labels, and activity segmentation. Asimov handles hardware distribution (shipping the phone mounts), data collection coordination, quality assurance, and post-processing. The company also has a parallel enterprise track where businesses with physical-task workers (restaurants, hotels, cleaning companies, warehouses) partner to capture data from their employees at scale, with Asimov covering employee salaries in exchange and offering revenue sharing for larger partnerships.

## Key Wedge and Differentiation

The core differentiation is environmental diversity at scale. Factory teleoperation datasets capture the same tasks repeatedly in the same controlled environments; Asimov's dataset captures organic human behavior across real kitchens, offices, hotels, and warehouses across multiple continents. For humanoid robots that will ultimately be deployed in homes and offices rather than factory floors, this diversity is not merely nice to have — it is the foundational requirement for generalization. The phone-based collection approach is also a significant cost wedge: the hardware required per collector is a consumer device the collector may already own, versus a $50,000-plus robot required for traditional teleoperation approaches. The "we cover salaries" enterprise partnership model for businesses with physical workers creates an institutional supply channel that could scale collection to millions of hours without proportional recruiting costs.

## Customer Profile

The immediate buyers are robotics labs at humanoid robot companies and research institutions. These are technical buyers (data engineers, ML research leads) who evaluate datasets on coverage, annotation quality, format compatibility, and cost per hour. The evaluation process likely involves sample dataset review, test training runs, and cost comparison against in-house teleoperation. The end users of the data are the ML researchers who train the robot policies. Given the W26 batch timing, Asimov is likely in early commercial relationships with a handful of leading labs and has not yet reached volume commercial deployment.

On the supply side, individual collectors are gig workers motivated by payment for activities they are already performing — close in spirit to the Mechanical Turk or Remotasks model but with physical rather than digital task completion.

## Business Model and Pricing

No pricing is publicly listed. (Inference) The likely model is a per-hour or per-dataset pricing structure to robotics labs, reflecting the cost of collection plus margin. Given that teleoperation data collection from specialized operators costs hundreds to thousands of dollars per hour of demonstrations, Asimov's cost basis (paying gig workers at consumer labor rates for everyday tasks) should allow significant margin while undercutting alternative data sources. The enterprise partnership model where Asimov covers employee salaries suggests a different economics: the cost is the employee salary portion covered by Asimov, and revenue comes from selling the resulting datasets to labs. (Inference) Revenue sharing with enterprise partners for larger volumes is mentioned on the website, suggesting a more sophisticated B2B commercial model for institutional suppliers.

## Competitive Landscape

The closest direct competitors are Physical Intelligence (PI), which builds both the data collection infrastructure and the foundation models, and is therefore both a potential customer and a competitive threat. Scale AI has expressed interest in physical world data but has not aggressively entered humanoid-specific collection. Hilsea (formerly Covariant) and other robot learning labs collect proprietary data for internal use. The gig-economy approach to data collection for robotics is being explored by startups including Physio and WorldSense. The key differentiator Asimov would need to establish is that the egocentric, annotated, diverse-environment data it collects is qualitatively different and more training-efficient than alternatives — a claim that would need to be validated by lab customers through actual training results.

## Expansion Path

The logical progression from current position is: (1) land early lab customers with initial dataset contracts, (2) scale the collector network globally using the enterprise partnership channel, (3) build proprietary data infrastructure and annotation pipelines that competitors cannot quickly replicate, and (4) potentially expand from humanoid robotics to adjacent domains (prosthetics training, AR/VR spatial computing, autonomous vehicle edge cases). The enterprise partnership model — where Asimov pays employee salaries in exchange for data collection rights — could be the highest-leverage expansion path if it can be closed with large hospitality or food service chains with tens of thousands of employees.

## What Is Missing from Public Data

Revenue and commercial traction are entirely unknown — the company is very early (founded 2026, W26 batch). There is no public information on the number of collector hours currently in production, which robotics labs are customers, dataset pricing or volume, data annotation methodology or tooling, or quality assurance processes. The competitive dynamics with physical intelligence (PI) and whether Asimov's data is compatible with leading training frameworks is not documented. The regulatory and privacy implications of recording people performing tasks in homes and commercial environments are not addressed publicly.

## Founder Interview Questions

1. Which specific humanoid robot companies or labs are your first paying customers, and what task categories are they prioritizing in their initial data requests?
2. How do you handle privacy and consent at the household level — when a collector is wearing a head mount in a home, are other residents consenting to being recorded?
3. What is the unit economics of your data collection today — what do you pay per hour of collector time, and what do you charge labs per hour of processed, annotated data?
4. Your website mentions multiple continents — where specifically have you deployed collectors, and how does geographic diversity factor into your lab customers' model training strategy?
5. How do you validate that your data actually improves robot policy generalization versus teleoperation data — do you have benchmark results from any lab using your data?
6. The enterprise partnership model (covering employee salaries in exchange for data) is compelling but complex — have you closed any enterprise partnerships, and how long does a typical negotiation take?
7. Physical Intelligence (PI) and other labs are building internal data collection capabilities — what is the risk that the largest potential customers become your largest competitors by building in-house?
8. How do you handle annotation quality at scale — is annotation done by the collectors themselves, outsourced to labeling services, or handled internally?
9. What is the format and tooling for delivering datasets to labs — do customers receive raw video plus annotations in standard formats, or do you have a proprietary data delivery interface?
10. With only three team members, what is the current bottleneck — is it supply (recruiting collectors), demand (closing lab customers), or infrastructure (processing and annotating data at quality)?
