# Osseus -- Investment Memo

**Batch:** S26 | **Stage:** Early
**Tagline:** The intelligent development platform for robotics
**Website:** https://osseus.ai

---

## 1. Industry Reality and Underlying Pain

Building a robot is one of the most cross-disciplinary engineering challenges in existence. A single robot requires mechanical design (CAD, manufacturing tolerances, materials selection), electrical design (ECAD, power systems, PCB layout), software (firmware, drivers, control systems, higher-level autonomy), and systems integration (testing, validation, requirements management). These disciplines are traditionally siloed -- a mechanical engineer works in SolidWorks, an electrical engineer works in Altium, a software engineer works in GitHub, and a systems engineer maintains requirements in a separate document management system. The connections between all these artifacts are maintained informally, in people s heads, in Slack conversations, and in email threads with suppliers.

When a hardware change is made -- a component is swapped, a dimension is revised, a board layout changes -- the downstream impact propagates invisibly. A mechanical change may invalidate an electrical constraint. An electrical change may require a software driver update. A component substitution may violate a requirement. Discovering these dependencies happens reactively, at integration time, when the cost of rework is highest. Design reviews in robotics are often postmortems disguised as previews.

The problem is compounded by the component supply chain. Robotics uses specialized components -- actuators, sensors, embedded systems -- that have long lead times, are often available from a small number of suppliers, and can make an entire design unmanufacturable if a key part goes end-of-life or is unavailable in a given region.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge to make this the right time to attack robotics development infrastructure:

**The robotics industry is at a scale inflection.** The combination of AI-enabled perception and manipulation, cheaper compute, and improving actuator technology is driving a wave of robotics startups and established companies scaling production. Teams that were building one-off research prototypes are now trying to build to production. The development process that works for a lab demo does not work for a product.

**AI can now understand engineering artifacts.** Reading and interpreting CAD files, schematics, BOMs, and test results to extract semantic meaning -- not just store files -- is now tractable with the combination of specialized parsers and LLMs. The ability to build a live dependency graph across these artifacts, and to reason about what a change in one artifact implies for all connected artifacts, is genuinely new.

**Remote and distributed engineering teams have broken informal coordination.** The mental model of a robot dependency graph used to live in a small team that sat together. As teams grow, distribute geographically, and engage more contractors and suppliers, that informal coordination breaks down.

---

## 3. What Customers Did Before

Robotics engineering teams have historically used a combination of tools that were not designed for cross-disciplinary robotics workflows:

- **PLM systems (PTC Windchill, Dassault ENOVIA, Siemens Teamcenter):** Designed for mechanical engineering in automotive and aerospace manufacturing. Expensive, complex to implement, and not designed for the software and electrical side of a modern robot.
- **GitHub for software, Jira for issues, Google Drive for documents, email for suppliers:** The default startup toolkit. Lacks any integration across disciplines and generates no cross-artifact dependency tracking.
- **Manual change impact analysis:** When a component changes, an experienced engineer mentally traces the impact across the design. Slow, error-prone, and does not scale as team size and design complexity grow.
- **Excel for BOM management:** Ubiquitous and fragile. Multi-team BOMs managed in spreadsheets generate version conflicts, missing updates, and no connection to the underlying design files.
- **Email with suppliers:** Supplier feedback -- on manufacturability, lead times, component substitutions -- arrives via email and is immediately disconnected from the design context.

## 4. Product Mechanics

Osseus is building a connected development platform specifically for robotics. Core capabilities:

- **Live dependency graph:** Plugs into the tools a team already uses -- CAD, ECAD, GitHub, Jira, docs, messaging, test runs -- and builds a live map of relationships between every part, board, requirement, test, and decision in the robot stack. This graph is the foundation for all downstream intelligence.
- **Change impact analysis:** When a hardware change is made, the dependency graph automatically traces downstream impact across mechanical, electrical, and software. Agents identify which requirements may be compromised, which tests may be invalidated, and which components may be affected.
- **AI-assisted design review (AutoReview):** Engineers see why a design might not work, what has been tried before, and why something was built the way it was, pulled from prior conversations between engineers and with suppliers. This converts design reviews from reactive to informed.
- **Automated fix generation:** Agents create fixes for affected hardware and software on branches, then re-run tests to confirm the new design does not break downstream.
- **Supplier integration:** Suppliers comment directly on parts through secure links instead of back-and-forth over email. Their feedback -- manufacturability flags, cost reduction suggestions, lead time warnings -- is remembered and surfaced automatically the next time someone designs something similar.
- **Robotics component marketplace:** Teams can list spare parts and hardware for others to buy or rent during prototyping. Designs can be evaluated against real component availability. If a part has a long lead time, engineers can find compatible alternatives in their area.
- **Pricing tiers:** Builder (individual, one private workspace), Team (2-25 people, shared projects, role-based collaboration), Enterprise (custom teams, VPC/on-prem, SSO, audit logs). Marketplace is free to browse with a commission only on completed transactions.

---

## 5. Key Wedge and Differentiation

The fundamental wedge is the dependency graph as a system of record for cross-disciplinary robotics development.

No existing tool -- PLM, GitHub, Jira, or any combination -- maintains live semantic relationships across mechanical, electrical, software, and supplier artifacts simultaneously. The graph is the moat: once a team has their design relationships mapped in Osseus, the cost of reconstructing that context elsewhere is enormous.

Additional differentiators:
- **Supplier memory:** The persistent memory of supplier feedback across projects is a unique capability. Manufacturability insights that currently live in email inboxes become searchable institutional knowledge.
- **Marketplace and component availability integration:** Embedding real component availability data into the design process -- so engineers know during design whether a part is available, not after -- is a practical problem no existing tool solves.
- **Physical-AI model long-term vision:** The platform is building deep engineering understanding of robots that can eventually train physical-AI models reasoning jointly across geometry, electronics, kinematics, components, software, and real-world performance.
- **Security by architecture:** Osseus enforces confidentiality at the access control layer -- an agent is only connected to the systems and records its owner is already permitted to access.

## 6. Customer Profile

**Primary:** Robotics engineering teams of 5-50 people building a physical robot product for commercial deployment. This includes Series A-C robotics startups, aerospace and defense contractors building autonomous systems, and larger OEMs launching robotics product lines.

**Sweet spot:** A team of 10-25 engineers across mechanical, electrical, and software disciplines working on a robot that is past the pure research phase and heading toward production. The team is large enough that informal cross-disciplinary coordination is breaking down, but small enough that enterprise PLM systems are overkill.

**Buyer:** VP of Engineering or CTO at a robotics startup; Program Manager at a defense contractor. The buying decision is often triggered by a painful integration failure or a missed milestone caused by an undiscovered cross-disciplinary dependency.

---

## 7. Business Model and Pricing

Osseus has a clear tiered pricing structure:

- **Builder:** For individual robotics builders. One private workspace with CAD, ECAD, schematic, and BOM imports; AI AutoReview; issue tracking; BOM cost-opportunity analysis; marketplace intelligence; and lightweight supplier review links.
- **Team (2-25 people):** Everything in Builder plus requirements linked to designs and validation, shared multi-project workspaces, engineer/manufacturer/supplier roles, team permissions and approval workflows, connected external revision systems, cross-project supplier constraint memory, and team-wide BOM and change-impact views. Priority onboarding and integration support included.
- **Enterprise:** Custom seats, multiple programs and business units, SSO, audit logs, retention, access controls, private cloud/VPC/on-prem deployment, custom CAD/PLM/ERP integrations, organization-wide design intelligence and reporting.
- **Marketplace:** Free to browse and use on any plan. Osseus takes a commission only on completed purchases and swap rentals.

The tiered SaaS model with a marketplace overlay is well-suited to robotics: platform revenue is recurring and grows with team size, while the marketplace creates network-effect dynamics and additional revenue.

---

## 8. Competitive Landscape

**Traditional PLM (PTC, Siemens, Dassault):** Expensive, complex, designed for mature manufacturing processes rather than agile robotics development. Serve large enterprises and are rarely used by startups.

**GitHub + Jira + Notion + Drive:** The default toolkit for startups. Osseus competes by being genuinely integrated across disciplines -- GitHub cannot model the relationship between a PCB and a mechanical part.

**Arena PLM (PTC), Propel PLM:** Cloud PLM products that are more accessible than traditional PLM but still focused primarily on mechanical/electrical BOM management without robotics-specific AI capabilities.

**Onshape (PTC):** Cloud CAD with built-in collaboration. Addresses mechanical workflow but not the cross-disciplinary dependency graph.

No direct AI-native robotics development platform competitor has been identified at scale.

---

## 9. Expansion Path

**Stage 1 (current):** Land robotics teams of 5-25 engineers, prove the dependency graph and change impact analysis workflow, build supplier memory corpus, and grow the marketplace.

**Stage 2:** Expand to larger robotics organizations (defense contractors, major OEMs) with Enterprise tier. Cross-project intelligence and organizational reporting make Osseus valuable to organizations running multiple robot programs simultaneously.

**Stage 3:** Use the accumulated engineering understanding across many robot designs and supplier interactions to train the physical-AI models described in the company vision -- models that reason jointly over geometry, electronics, kinematics, and real-world performance. This is a genuinely defensible long-term moat.

**Marketplace network effects:** As more teams use the platform, the spare parts marketplace grows denser, making it more valuable to all participants.

**Adjacent verticals:** The core dependency graph and change impact analysis capabilities apply to any complex hardware product -- automotive, aerospace, consumer electronics.

## 10. What Is Missing from Public Data

- **Revenue and customer count:** No disclosed ARR or named customers. At team size 2 and batch S26, the product is likely pre-revenue or very early revenue.
- **Dependency graph implementation depth:** Building a live semantic dependency graph across CAD, ECAD, GitHub, Jira, and supplier communications requires sophisticated parsing of engineering file formats. The technical depth of current implementation is unknown.
- **CAD/ECAD integration specifics:** Which CAD and ECAD tools are currently integrated? SolidWorks, Fusion 360, Altium, KiCad? The breadth of integrations determines how many teams can onboard without workflow disruption.
- **AutoReview accuracy:** How often does the AI change impact analysis catch a real downstream impact versus producing false positives? False positives in a design review tool erode trust quickly.
- **Marketplace traction:** Is the component marketplace live with actual listings, or is it a planned feature?
- **Founder robotics industry experience:** Anish has a biomedical engineering background with compliance AI experience; Ayush has Apple experience building agentic QA systems. Neither bio emphasizes deep robotics industry domain experience specifically.

---

## 11. Founder Interview Questions

1. Can you walk through a specific example of the live dependency graph in action -- a team made a hardware change, Osseus traced the impact, and what specific downstream effects were caught that would have been missed otherwise?

2. Building semantic integration across SolidWorks, Altium, GitHub, and Jira involves parsing very different file formats and data models. Which integrations are live today, and what is the technical approach to extracting semantic meaning from engineering files rather than just storing them?

3. The AI AutoReview capability is only as useful as its accuracy. What is the false positive rate in practice, and how do you handle the trust problem when engineers start ignoring alerts because they see too many irrelevant ones?

4. Neither founder bio emphasizes deep robotics industry experience. How are you getting in front of the engineering leads and CTOs at robotics startups who need to make this buying decision, and who are your first design partners?

5. Traditional PLM vendors have relationships with major robotics OEMs and defense contractors. How do you land in accounts where Windchill or Teamcenter is already deployed, and is your strategy to displace them or to co-exist?

6. The supplier memory capability sounds compelling but requires suppliers to actually use the Osseus interface rather than email. What is the friction in getting suppliers to participate, and how do you bootstrap the network before you have enough teams to make supplier participation worthwhile?

7. The marketplace for spare parts and hardware is a separate product line from the development platform. How are you thinking about the resourcing trade-off between building the core development platform and the marketplace, given you are a 2-person team?

8. The long-term physical-AI model vision requires accumulating a proprietary dataset of robot designs, engineering decisions, and real-world performance across many customers. What are the data ownership and privacy implications for customers whose IP is in effect contributing to that training corpus?

9. Your pricing tiers are visible, which suggests you are thinking about a self-serve or product-led growth motion. At what deal size or team size does the economics work for a sales-assisted motion versus product-led?

10. If a major PLM vendor like PTC acquires a company to add the AI change impact analysis capability, or if Autodesk builds this natively into Fusion 360, how does Osseus compete? What is the defensible moat 3-5 years out?
