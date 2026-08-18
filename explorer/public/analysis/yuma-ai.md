# Investment Memo: Yuma AI
**Batch:** W23 | **Category:** AI, Customer Support, Conversational AI | **Stage:** Growth | **Location:** Boston, MA

---

## 1. Industry Reality and Underlying Pain

Customer support is the largest and most structurally miserable back-office function in e-commerce. A large Shopify brand generating $10-50M in annual revenue might receive 200-800 support tickets per day -- WISMO (Where Is My Order?), returns initiation, refund requests, cancellation processing, subscription changes, address edits, product compatibility questions. These tickets are repetitive, predictable in structure, and require access to order data, carrier APIs, and policy lookup tables to resolve -- but until recently, resolving them required a human agent to perform that lookup and compose a response.

The economic model that emerged was offshore outsourcing: Filipino, Indian, or Eastern European support agents at $5-12/hour, managed through Zendesk or Gorgias queues. The quality is systematically mediocre -- agents have limited product knowledge, inconsistent brand voice, and high turnover. First response times average 24 hours. The merchant outcome is customer dissatisfaction, elevated churn, and a support cost that scales linearly with order volume rather than declining as the business grows.

The promise of automation has been made to this segment repeatedly -- chatbots, decision trees, canned responses -- and has consistently failed. The pre-LLM chatbot experience was so universally bad that "you're talking to a bot" became synonymous with "you will not get help."

---

## 2. Why This Problem Deserves a Company Now

The LLM capability threshold crossed in late 2022 changed the economics of automated support resolution in a fundamental way. GPT-3.5 and GPT-4 demonstrated that language generation quality could match or exceed offshore human agents in tone, comprehension, and contextual response -- while operating at near-zero marginal cost per response.

What remained was the action layer: a language model that can compose a great reply is not useful if it cannot actually process the refund, update the shipping address, or cancel the subscription. The AI agent architecture -- LLMs connected to APIs, able to take actions in external systems rather than just produce text -- solved this in 2023. Yuma's positioning as an action-taking AI agent (not a response-suggesting chatbot) is precisely aligned with this capability unlock.

The Shopify ecosystem creates a bounded, integrable action surface: Shopify's API exposes order management, inventory, subscription apps (Recharge, Skio), and return platforms (Loop, AfterShip) -- exactly the systems a support agent needs to resolve the vast majority of tickets. This ecosystem integration is achievable and creates a moat against generic LLM deployments.

Guillaume Luccisano's origin story -- releasing a prototype in December 2022 and being overwhelmed with demo requests -- is the canonical validation signal: pull-based demand before a formal product exists.

---

## 3. What Customers Did Before

Large Shopify merchants historically managed support through:

- **Offshore BPO teams:** Effective for scale but expensive in aggregate, with quality that is difficult to control and improve. Turnover among offshore agents is high, creating constant retraining costs.
- **Helpdesk software with macro-based automation (Zendesk, Gorgias):** Rule-based automation that handles the most templated cases (automatic order status response for WISMO if a tracking number exists) but requires human handling for anything outside the template. Automation rates of 10-20% were considered good.
- **In-house support teams:** Higher quality but linear cost scaling -- every 500 additional daily tickets requires approximately 2-3 FTEs, indefinitely.
- **DIY chatbots (Intercom, Drift):** Deployed for pre-purchase questions but almost universally ineffective for post-purchase support due to inability to take actions (refunds, cancellations) without human handoff.

The shared failure mode: every prior approach either produced poor quality or did not scale cost-effectively. Yuma's claimed 75-89% autonomous resolution rate (up from 60-80% in earlier documentation) is 4-5x better than pre-LLM automation, which is the structural breakthrough.

---

## 4. Product Mechanics

Yuma's platform operates across four AI agent types:

**Support AI:** The core product. Plugs into helpdesk software (Gorgias, Zendesk, Kustomer, Gladly, Re:amaze) and Shopify. Handles WISMO, returns, refunds, cancellations, subscription changes, and address edits autonomously -- taking actions in Shopify and connected apps, not just composing replies. 75+ pre-built automations. Real-time carrier data integration.

**Sales AI:** An on-site Q&A widget for product pages -- sizing, compatibility, ingredients, comparisons -- using RAG against the merchant's product catalog. Claims +18% revenue per visitor in A/B testing. Reduces pre-purchase uncertainty, which reduces both abandonment and post-purchase returns.

**Social AI:** Monitors and responds to Facebook and Instagram DMs and comments. Auto-replies to routine questions, moderates spam, amplifies positive mentions, and flags churn signals. Automates up to 60% of social moderation.

**Ask Yuma (Analytics):** Reads all resolved tickets and identifies root causes of support volume -- which product issues, shipping problems, or policy gaps are generating the most tickets -- and surfaces actionable improvements. This converts the support operation from a cost center into a product feedback loop.

The multi-product structure is significant: Yuma is executing a CX platform strategy, not a single-use-case tool. Each product creates a natural upsell motion (Support to Sales to Social to Analytics).

---

## 5. Key Wedge and Differentiation

Yuma's entry wedge is the Support AI for Shopify merchants -- a narrow, well-defined ICP (large Shopify brands, $10M+ revenue, high ticket volume) with a clear ROI calculation (automated ticket handling cost vs. human agent cost). The Shopify ecosystem focus creates integrations that generalist AI support tools (Intercom AI, Zendesk AI) cannot match in depth.

The differentiation compounds through the data layer: every ticket Yuma resolves on behalf of a merchant generates training signal for Yuma's models, improving resolution quality over time. This is distinct from a generic LLM deployment, where the merchant captures no learning from resolved interactions.

The safety architecture -- "15-20 safety checks on every reply before it sends" -- is a meaningful differentiation for enterprise buyers who are risk-averse about AI-generated customer communications. The ability to enforce brand voice, policy compliance, and escalation logic systematically is what separates Yuma from a merchant who simply plugs a raw LLM into their helpdesk.

Guillaume Luccisano is a three-time YC founder (Socialcam W12, Triplebyte S15, Yuma W23) with seed investments in 60+ companies. This pedigree shortens sales cycles (brand recognition in the startup ecosystem), accelerates hiring, and gives the company credibility with enterprise merchants who are evaluating vendors.

---

## 6. Customer Profile

**Primary ICP:** Large Shopify brands -- DTC companies generating $10M-$500M in annual revenue, with:
- High support ticket volume (200+ tickets/day)
- Significant offshore support team or BPO spend
- Gorgias, Zendesk, or similar helpdesk already deployed
- Active on social commerce (Facebook, Instagram)

**Secondary:** Any e-commerce brand using Shopify or Shopify Plus with meaningful customer service volume -- the platform constraint is the helpdesk integration, not the revenue threshold.

**Anti-ICP:** Brick-and-mortar retailers, marketplaces (not direct brand merchants), or brands with highly technical, non-templated support (e.g., B2B software or industrial equipment requiring deep product expertise per ticket).

---

## 7. Business Model and Pricing

Yuma raised a $5M round in October 2024, valuing the company meaningfully above seed. No public pricing is available, but the company has multiple product lines with distinct pricing levers:

**Likely model:** Usage-based or resolution-based pricing
- Charge per automated resolution (e.g., $0.50-$2.00/resolved ticket) -- directly tied to value delivered
- Alternative: Platform subscription + usage tiers (monthly ticket volume bands)
- Enterprise: Custom contract with minimum commitments and per-seat or per-resolution pricing

**Unit economics benchmark:** If Yuma displaces a $7/hour offshore agent handling 50 tickets/day at a fully-loaded cost of ~$70/day, the value of automation is ~$1.40/ticket. Pricing at $0.75-$1.00/resolved ticket gives Yuma substantial margin while providing clear customer ROI.

**ACV range:** Likely $24,000-$120,000 ARR for mid-to-large merchants with 200-1,000 daily tickets at current pricing levels.

Team of 26 at W23 stage suggests meaningful revenue traction -- at a conservative $100K/employee rule of thumb, the company likely has $2-4M+ ARR.

---

## 8. Competitive Landscape

| Competitor | Strength | Gap vs. Yuma |
|---|---|---|
| Zendesk AI (formerly Cleverly) | Massive installed base, native integration | Generic, not Shopify-specific, lower automation rates |
| Gorgias AI | Built for e-commerce, strong Shopify integration | Rules-based automation, not LLM-native, Yuma can plug into Gorgias |
| Intercom AI (Fin) | Product-market-fit with SaaS support | Not e-commerce-specific, weaker Shopify/order management actions |
| Gladly | Customer service platform with AI features | Platform play, not AI-first, expensive |
| Richpanel | E-commerce helpdesk with AI | Smaller scale, less sophisticated autonomy |
| Ada | Enterprise conversational AI | Not Shopify-specific, more generic |

Yuma's key insight is that the Gorgias and Zendesk deployments by Shopify merchants are not competitive threats -- they are distribution channels. Yuma plugs into these helpdesks and adds AI resolution capability on top. This is strategically important: Yuma does not need to replace the helpdesk; it enhances it.

---

## 9. Expansion Path

**Near-term:**
- Deepen Shopify ecosystem integrations (subscription platforms like Recharge, return platforms like Loop Returns, carrier APIs)
- Expand Social AI to additional platforms (TikTok, WhatsApp -- both growing in e-commerce importance)
- International: Enable multilingual support for global Shopify brands

**Medium-term:**
- Move beyond Shopify to other e-commerce platforms (BigCommerce, WooCommerce, Magento)
- Launch Ask Yuma as a standalone product intelligence tool -- turning support data into product and marketing insights
- Enterprise tier: Custom AI training on merchant-specific data for highly specialized product catalogs

**Long-term:**
- Own the full post-purchase customer experience layer for e-commerce -- from order tracking through returns to loyalty programs
- Potential for proprietary customer data flywheel: aggregate insights across thousands of Shopify brands create benchmarking and industry intelligence products

---

## 10. What Is Missing from Public Data

- **ARR and growth rate:** Team of 26 and $5M raise suggest meaningful traction but no public revenue figures
- **Automation rate by ticket type:** The 75-89% headline needs decomposition -- what is the automation rate for WISMO vs. refunds vs. policy questions, and what is the failure mode distribution?
- **Gross margin:** At scale, what is the AI compute cost as a percentage of revenue, and how does this trend as underlying model costs decline?
- **Customer concentration:** Whether revenue is spread across many merchants or concentrated in a few large accounts
- **Retention and expansion:** NRR -- do merchants expand usage over time as they trust the system with more ticket types, or does usage plateau?
- **Safety incident rate:** How often does Yuma's AI take an incorrect action (wrong refund amount, wrong order cancelled), and what is the liability model when that occurs?
- **Competition from helpdesk incumbents:** Gorgias is an e-commerce-native helpdesk -- if they build a Yuma-equivalent AI layer natively, does that threaten Yuma's position?

---

## 11. Founder Interview Questions

1. You claim 75-89% autonomous resolution -- what is the breakdown by ticket type, and what is the rate of incorrect autonomous actions (wrong refund, wrong cancellation) that require merchant intervention or compensation?

2. Gorgias is an e-commerce-native helpdesk that is actively building AI features -- how do you think about the risk of your primary distribution partner becoming your primary competitor?

3. What is your current ARR, growth rate, and net revenue retention? Do merchants expand usage as they build trust in the system, and what does that expansion motion look like?

4. The AI compute cost per resolved ticket is a critical unit economics lever. What is your gross margin today, and how do you expect it to evolve as you scale and as underlying LLM costs continue to decline?

5. You have multiple product lines (Support AI, Sales AI, Social AI, Ask Yuma). What percentage of your revenue comes from each, and which product has the highest attach rate once a merchant is on the platform?

6. What is the edge case that most often causes Yuma to fail or escalate to a human -- and how are you systematically addressing the most common failure modes?

7. How do you handle brand voice and policy customization at scale -- specifically, how much configuration work does a typical merchant require before Yuma's outputs match their standards, and what does that onboarding look like?

8. As you move from e-commerce into adjacent verticals (SaaS support, B2B), what is the main capability that needs to be built, and is the Shopify-specific depth you have built a moat or a constraint?

9. The "15-20 safety checks on every reply" claim is central to your differentiation. What are those checks, and how do they evolve as ticket types and merchant configurations become more complex?

10. You described getting into this "by accident" after overwhelming demo demand for a prototype. Three YC companies in, what have you learned about the transition from early organic traction to systematic go-to-market, and what is your current CAC and sales motion?
