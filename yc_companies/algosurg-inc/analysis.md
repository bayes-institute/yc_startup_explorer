# AlgoSurg -- VC Analyst Investment Memo

**YC Batch:** W18 | **Location:** India | **Category:** MedTech, Robotic Surgery, AI, AR
**Team:** 8 | **Founded:** 2018 | **Website:** algosurg.com
**Data Confidence:** Low-Medium -- website provides product framing but limited customer or revenue data

---

## Industry Reality and Underlying Pain

Surgical planning and execution is undergoing a technology-driven transformation as robotic surgery systems (Intuitive Surgical Da Vinci, Stryker Mako, Smith+Nephew Cori) require increasingly sophisticated software to plan, simulate, and execute procedures. The core pain is the gap between the capabilities of next-generation surgical hardware and the software intelligence required to use that hardware at its full potential.

In orthopedic surgery specifically -- total knee replacement (TKR) and total hip replacement (THR), which are among the highest-volume elective surgeries globally -- pre-operative planning is critical to patient outcomes. The surgeon must determine implant sizing, component positioning, and bone resection plans based on the patient CT or X-ray images. This process today is time-consuming (typically 1-2 hours per case for a thorough plan), requires specialized software that is expensive and learning-curve-intensive, and is often underdone in time-pressed surgical workflows.

The transition to robotic surgery adds a new requirement: the robot must be programmed with the surgical plan before the procedure begins. For Mako (the market-leading robotic arthroplasty system), this means a pre-operative CT scan is processed and the surgeon creates a digital plan that the robot executes during surgery. The bottleneck is the software and workflow required to go from patient images to a validated surgical plan. If this process can be automated or accelerated, it reduces surgeon prep time, enables more robotic procedures per surgeon, and can improve consistency of outcomes.

3D printing of patient-specific instruments (PSI) and implants represents a parallel trend: custom surgical guides and implants designed from patient images can improve surgical precision but require the same image-to-plan workflow that AlgoSurg is automating.

## Why This Problem Deserves a Company Now

AlgoSurg was founded in 2018 and participated in W18, as robotic surgery was transitioning from novelty to standard of care in orthopedics. Stryker Mako had achieved significant market penetration in TKR and THR by 2018, and competitive systems from Zimmer Biomet and Smith+Nephew were entering the market. This proliferation of robotic systems created demand for independent software that could work across multiple robot platforms, rather than being locked into each system proprietary planning software.

AI-based medical image analysis (using deep learning for automatic segmentation of bone anatomy from CT images) had matured sufficiently by 2018 to enable practical automation of the image-to-plan workflow that previously required manual annotation by a technician. The combination of robotic surgery adoption and AI image analysis capability created the window AlgoSurg is operating in.

## What Customers Did Before

Hospitals and surgical teams using robotic orthopedic systems were using the proprietary planning software provided by the robot manufacturer. Stryker Mako comes with its own planning software; Zimmer Biomet ROSA has its own. This creates fragmentation: a surgeon using multiple robot systems must learn multiple planning tools. For custom 3D printing workflows, separate specialized software (Materialise, Conformis) handles the image-to-plan-to-print pipeline.

Medical device companies wanting to add AI surgical planning to their robotic systems have faced the choice of building the capability in-house (expensive, requires specialized ML talent) or licensing from a software provider (expensive, limited options). AlgoSurg positioning as a white-label AI surgical planning platform for device companies addresses this gap.

## Product Mechanics

AlgoSurg offers several AI software solutions. For robotic TKR and THR: automation of the image-to-surgical-plan workflow, taking patient CT or X-ray images and generating a validated pre-operative plan faster and more consistently than manual methods. For 3D printing workflows: automation of the design process for patient-specific instruments and implants, reducing the manual CAD work required to go from patient images to a printable design. The website also describes a white-label offering -- a branded surgical AI tool for medical device companies that want to offer AI planning under their own brand.

The company distinguishes between Gen-2 AI planning (automating patient image to surgery plan) and Gen-3 intelligent systems (real-time intra-operative integration and decision support based on digital twin simulations) -- positioning the latter as the strategic roadmap rather than current product.

## Key Wedge and Differentiation

The differentiation is a platform that works across multiple surgical robot systems rather than being proprietary to one. Medical device companies that want to add AI surgical planning to their products need a software partner, not a competitor. The white-label model is strategically smart: it allows AlgoSurg to grow through device company distribution without needing to build a direct hospital salesforce, which would be prohibitively expensive at an 8-person team.

The India base is both a cost advantage (engineering and AI talent at lower cost than US or European equivalents) and a potential market opportunity: Indian hospitals are adopting robotic surgery systems at growing rates, and the planning software market in India is underdeveloped relative to Western markets.

## Customer Profile

AlgoSurg has two distinct customer profiles. First, medical device companies (OEM model): orthopedic implant manufacturers, robotic surgery system makers, and 3D printing companies that want to add AI planning capabilities to their products. This is likely the primary revenue driver given the white-label positioning. Second, hospitals and surgical centers (direct model): surgical teams that want AI-assisted pre-operative planning independent of what their device supplier provides. The website mentions being trusted by MedTech leaders, suggesting established OEM relationships.

## Business Model and Pricing

For the OEM white-label model, the business model is likely a licensing fee plus per-use fee structure -- a medical device company integrates AlgoSurg AI into their workflow and pays per procedure planned. For direct hospital sales, a SaaS subscription per surgeon or per hospital site is typical. Specific pricing is not publicly disclosed. The India-based team and 8-person headcount suggest this is still a relatively early-stage commercial operation despite being founded in 2018.

## Competitive Landscape

The competitive landscape includes Materialise (Belgium, the dominant provider of surgical planning and 3D printing software, publicly traded), Stryker Software Lab and Zimmer Biomet proprietary planning tools (for their own systems), Geomagic (3D Systems), and newer AI surgical planning startups. Materialise is the most significant direct competitor given its breadth of orthopedic planning and 3D printing tools. The competitive advantage AlgoSurg must sustain is either deeper AI automation of the planning workflow, faster implementation, or better multi-system compatibility than what Materialise or device-specific tools offer.

## Expansion Path

The Gen-3 roadmap (real-time intra-operative AI based on digital twin simulations) is the high-value expansion if it can be achieved. Intra-operative guidance systems (the software that guides the robot during surgery, not just plans it beforehand) are where the highest surgical impact and highest revenue opportunity sit. This is technically much harder than pre-operative planning but is the category where Stryker Mako and competitors are investing heavily. Expanding beyond orthopedics into cardiac surgery planning, spinal surgery, and general laparoscopic surgery planning would expand the addressable market significantly.

## What Is Missing from Public Data

The AlgoSurg website describes capabilities and vision but provides limited customer validation. Key unknowns include: named OEM partner companies (the website says trusted by MedTech leaders but does not name them), annual revenue and growth rate for a company now 7 years old, the regulatory clearance status of the software in key markets (510(k) in the US, CE Mark in Europe), and the specific performance metrics (accuracy of automated planning vs manual, time savings per case) that form the commercial value proposition.

## Founder Interview Questions

1. Which medical device companies are your current OEM white-label customers, and what is the total annual procedure volume you are supporting across all customers?
2. What is your FDA regulatory status -- do your surgical planning tools require 510(k) clearance or CE Mark, and what is your current regulatory standing in the US and EU?
3. Materialise is the established leader in surgical planning and 3D printing software -- where do you win against them, and what customer situations do you target where they are weakest?
4. What is the measurable time and accuracy improvement from AI-automated planning vs manual planning in your current system?
5. You describe Gen-3 as real-time intra-operative integration -- how far away is this capability, and what would be required to achieve FDA clearance for intra-operative AI guidance?
6. The India location gives you a cost advantage -- how does your engineering cost per hire compare to US-based competitors, and how do you recruit AI/ML talent in India for specialized medical imaging work?
7. What is your revenue and growth rate for the past 3 years, and what has been the primary constraint on faster growth?
8. How do you handle the clinical validation requirement -- what evidence do you have that AI-planned surgeries result in outcomes as good as or better than manually planned surgeries?
9. What is your product roadmap beyond TKR and THR -- which surgical specialties are next, and on what timeline?
10. With 8 people and this product scope, how do you allocate engineering resources between maintaining existing products and building new capabilities?
