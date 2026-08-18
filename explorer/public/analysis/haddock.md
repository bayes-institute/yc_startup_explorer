# haddock — Investment Memo

**Batch:** W22 | **Stage:** Series A / Growth | **Location:** Barcelona, Spain | **Team:** 40
**Website:** haddock.app | **Industries:** Fintech, SaaS, B2B, AI, Restaurant Operations

---

## 1. Industry Reality and Underlying Pain

Restaurants operate on margins that range from 3% to 9% net — among the thinnest of any industry. The difference between a profitable and an unprofitable restaurant often comes down to food cost control, supplier price management, and operational oversight. Yet the average restaurant owner has no real-time visibility into any of these levers.

The operational reality is fragmented across paper invoices from multiple suppliers, a POS system that tracks sales but not costs, spreadsheets or notebooks for inventory, and a monthly reconciliation process done by hand that surfaces problems weeks after they occurred. A supplier charging 10 cents more per avocado than the agreed price will not be caught until the end of the month — if it is caught at all.

The problem compounds with scale. A restaurant group operating five locations across a city relies on a central back-office team to manually process invoices, reconcile statements, and chase supplier disputes. This team is expensive, the work is error-prone, and the insights it produces are always backward-looking. By the time a food cost problem is identified, the margin has already been lost.

The European and particularly Spanish hospitality sector (HORECA — hotels, restaurants, cafes) is large, fragmented, and notably underdigitized compared to North American equivalents. Most operators still manage supplier invoices on paper or in basic email threads.

---

## 2. Why This Problem Deserves a Company Now

Three forces make 2021-2026 a compelling window for restaurant operations software with AI automation:

**Document AI maturity.** OCR and LLM-based document parsing can now extract structured data from handwritten or printed supplier invoices with high accuracy, across Spanish, French, and other European languages. This capability did not exist at commercial accuracy until 2020-2021. It removes the most expensive manual step in the back-office workflow.

**Post-COVID margin pressure.** Hospitality operators came out of 2020-2022 with severely compressed margins, labor cost pressure, and food inflation. The financial stakes of operational inefficiency have increased, making operators more willing to invest in systems that demonstrably reduce cost and error.

**AI agent frameworks.** The emergence of AI agents capable of executing multi-step operational workflows — not just surfacing data but taking action on it — allows haddock to move from a passive system of record to an active system of action. Reconciliation, invoice validation, and incident resolution are now automatable tasks, not just visible ones.

---

## 3. What Customers Did Before

Restaurant operators before haddock had four options for managing purchase and cost operations:

- **Paper and spreadsheets:** The dominant approach across independent and small-chain operators. Invoices arrive by email or physical paper. Someone manually enters the data. Reconciliation is done monthly on a spreadsheet. Errors are common, caught late, and expensive to resolve.
- **Generic accounting software (Sage, QuickBooks, Xero):** Handles basic bookkeeping but is not restaurant-specific. Does not understand recipes, dish margins, food cost percentages, or supplier price variation by ingredient. Requires manual data entry from invoices.
- **Legacy restaurant ERP systems (Mapal, Apicbase):** Restaurant-specific but expensive, complex to implement, and typically sold only to large chains. Small and mid-size operators cannot afford or operate them.
- **Manual back-office teams:** Multi-location restaurant groups employ bookkeepers or operations managers whose primary job is processing invoices and reconciling accounts. This is expensive and produces no structural improvement over time.

---

## 4. Product Mechanics

haddock has two integrated product layers: a System of Record and Systems of Action.

**System of Record (the data foundation):**

- **Invoice digitization:** haddock ingests supplier invoices (email PDFs, scanned images, EDI) and extracts structured data using document AI. All invoices are stored in the cloud with searchable history.
- **Price monitoring:** The system tracks the cost of each ingredient across invoices over time. When a supplier raises the price of a product relative to the agreed reference price, haddock flags the variance in real time — not at month end.
- **Purchase history and forecasting:** Users can see what they bought, when, at what price, and from whom. Purchase forecasts for the following month are generated from this history.
- **Bill of materials (recipe costing):** Restaurants can build recipes in the system; haddock automatically updates the cost of each dish as ingredient prices change, maintaining real-time margin visibility per menu item.
- **POS integration:** haddock connects to the restaurant POS to pull sales data, giving a complete P&L view — revenue from the POS side, costs from the invoice side — in a single dashboard.
- **Staff cost tracking:** Payroll uploads allow labor cost to be included in the full financial picture.

**Systems of Action (AI agent layer):**

- **Automated reconciliation:** AI agents autonomously match invoices to delivery notes and purchase orders, flagging discrepancies without human review of each document.
- **Invoice validation:** Agents check invoices against agreed supplier price lists and reference prices, flagging violations automatically.
- **Incident resolution:** When a pricing discrepancy or delivery error is detected, the system creates an incident ticket and can initiate resolution workflows.

The product architecture gives restaurants what amounts to a finance department that works in real time, at a fraction of the cost of hiring one.

---

## 5. Key Wedge and Differentiation

The initial wedge was invoice digitization — a well-defined, high-value pain point that every restaurant operator could understand. The time saved on manual data entry justified the cost of the software immediately, without requiring operators to change behavior or trust an AI recommendation.

The current differentiation is the combination of the system of record with agentic automation. Competitors who offer invoice digitization provide visibility but not action. haddock AI agents turn the data into autonomous execution — reconciliation happens without anyone queuing up the work.

The longer-term moat is data density. haddock accumulates ingredient-level purchase price data across its customer base over time. This creates a market benchmark for supplier pricing — a restaurant operator can see not just their own price for chicken breast but how it compares to what similar operators in their region are paying. This benchmark intelligence is a retention lock-in and a potential premium product feature.

---

## 6. Customer Profile

**Primary (wedge):** Independent restaurants and small restaurant groups (2-10 locations) in Spain and Europe operating in the HORECA segment. Decision-maker is typically the owner or general manager. Primary pain is manual invoice processing, cost visibility, and supplier price disputes.

**Secondary (expansion):** Multi-location restaurant chains and franchise operators where the back-office team is drowning in invoice volume. Enterprise buyers want automation at scale — multiple locations feeding a single consolidated data view with AI agents handling routine reconciliation work.

**Geography:** Barcelona-headquartered, primarily Spanish market initially. The HORECA segment across Southern Europe (Spain, France, Italy, Portugal) is a natural expansion given language similarity and market structure.

---

## 7. Business Model and Pricing

No explicit pricing is disclosed on the public website, but the product is clearly B2B SaaS. Based on typical restaurant operations software pricing:

- **Per-location monthly subscription:** Restaurant SaaS for independent operators typically prices at $100-$500/month per location. Multi-location groups often receive volume discounts.
- **Tiered by feature set:** The AI agent layer would likely be a premium tier above the base system of record.
- **Potential usage-based components:** For high-volume invoice processing or API integrations with POS systems.

At 40 employees across four years post-YC (W22 = early 2022, now 2026), the company has meaningful scale for an early-stage European B2B SaaS. The team size and operational duration suggest either significant revenue traction or continued VC-backed growth investment.

---

## 8. Competitive Landscape

**European restaurant operations platforms:** Apicbase (Belgium) and Mapal (Spain/UK) serve larger enterprise restaurant chains with complex menu engineering and food cost management. They are expensive and require significant implementation effort — accessible mainly to large chains. haddock competes at the SMB end and moves up-market.

**Invoice digitization SaaS (Hubdoc, Dext, AutoEntry):** General-purpose invoice capture tools used by accountants and SMBs. Not restaurant-specific, no food cost or recipe integration, and no AI agent automation layer.

**POS-native cost management:** Some POS providers (Toast, Square for Restaurants) offer basic food cost modules. These are shallow, lack the invoice digitization depth, and do not cover multi-supplier price monitoring. They also lock data in the POS ecosystem.

**Direct competitors in Spain/HORECA:** The public data does not identify a dominant direct competitor in the Spanish market at haddock scale, suggesting they may be the category leader in their home market.

---

## 9. Expansion Path

**Within Spain and European HORECA:** Deepening penetration in the Spanish market and expanding to Portugal, France, and Italy — markets with similar HORECA structure, significant restaurant density, and comparable underdigitization.

**Enterprise and multi-location chains:** Moving up-market from independent restaurants to national franchise brands and hotel groups. The AI agent layer is more compelling at scale — a 50-location operator processing thousands of invoices per month gets dramatically more value from automated reconciliation than a single-location restaurant.

**Supplier network integration:** If haddock integrates directly with supplier ERPs and procurement systems, it can eliminate the invoice as an artifact entirely, receiving structured purchase order confirmations in real time.

**Financial services adjacency:** With rich cash flow and purchase data, haddock could offer working capital financing to restaurant operators (invoice factoring, short-term credit against known payables). The data makes underwriting risk substantially more accurate than external credit models.

**North America:** The restaurant operations software market in the US and Canada is larger and more developed, but also more competitive. Toast, MarginEdge, and Restaurant365 are established players. European success and a distinct AI agent architecture would be the entry thesis.

---

## 10. What Is Missing from Public Data

- Customer count and total locations managed not disclosed.
- Annual recurring revenue not public; unable to assess growth rate or efficiency.
- Net revenue retention rate not available; this is the key metric for a restaurant SaaS business.
- Geographic revenue split (Spain vs. rest of Europe vs. other) not available.
- Specific AI agent adoption rate among customers — are restaurants actually using the automated reconciliation, or primarily the system of record?
- Churn rate and reasons for churn not disclosed; restaurant industry closure rates are high and create inherent churn pressure.
- Pricing model and ARPU not publicly available.
- Fundraising history beyond YC not publicly available.
- Competitive displacement rate — are they winning against existing tools or capturing greenfield operators?

---

## 11. Founder Interview Questions

1. What is your current customer count, total locations managed, and annual recurring revenue, and what has been your month-over-month growth rate over the past 12 months?

2. How do you define and measure the ROI you deliver to a restaurant customer — what is the average time saved on invoice processing and the average financial recovery from caught supplier pricing errors per month?

3. The AI agent layer for reconciliation and incident resolution is central to your current positioning — what percentage of your customers have adopted this automation, and what has been the impact on their engagement and retention?

4. Your customer base is fundamentally exposed to restaurant closure risk — what is your gross churn rate, and what percentage of churn is from business closure versus switching to a competitor or canceling?

5. You have 40 employees after four years — what is your geographic distribution, and how has the team composition evolved as you added the AI agent capability on top of the original SaaS system of record?

6. Describe your enterprise go-to-market motion — how do you sell to a 20-location restaurant chain versus a single independent operator, and what is the sales cycle and contract structure for each?

7. The ingredient price benchmark thesis is interesting — do you currently offer any market pricing intelligence derived from aggregate customer data, and is there evidence that customers would pay a premium for that capability?

8. What is your net revenue retention rate, and what are the primary expansion revenue drivers within an existing customer account?

9. You mention AI agents for reconciliation, invoice validation, and incident resolution — which of these is most adopted, which delivers the most measurable value, and which is hardest to get right technically?

10. European HORECA is your current market — what is your North American expansion thesis, and do you believe you can win in the US against MarginEdge and Restaurant365 with your current product architecture?
