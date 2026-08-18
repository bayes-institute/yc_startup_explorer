# Rally -- VC Investment Memo

**Batch:** W25 | **Stage:** Early | **Location:** Berlin, Germany | **Team:** 5 | **Founded:** 2025
**Website:** https://getrally.com | **YC Partner:** Aaron Epstein
**Founders:** Nick Telecki (CEO), Thiago Peres (CTO)

---

## 1. Industry Reality and Underlying Pain

Fleet management is one of the largest unresolved operational finance problems in the European
economy. Over EUR 1 trillion is spent annually on fleet-related expenses across Europe -- fuel,
EV charging, tolls, parking, maintenance, and driver-related costs -- and the vast majority of
that spend flows through infrastructure built in the 1960s. The European fuel card market is
dominated by a handful of legacy networks -- DKV, UTA (now DKV Mobility), Allstar, and WEX --
whose core technology, pricing models, and customer experience have not meaningfully evolved in
decades.

The fundamental problem is not the existence of fleet cards but their structural architecture.
Legacy fuel cards are network-restricted: a card issued by UTA is accepted only at UTA-affiliated
stations, forcing fleet managers to choose between network coverage and price optimization. They
carry opaque markup-above-pump pricing rather than transparent pump-price billing, meaning fleet
operators pay materially more per liter than the pump price visible to a retail customer. They
provide limited or delayed transaction data, making real-time spending control and fraud detection
impossible. They generate paper receipts and manual reconciliation workflows that require dedicated
finance headcount. And they are single-purpose: a fuel card cannot pay for EV charging, tolls,
parking, or maintenance without requiring a separate card or expense reimbursement process.

The result is that European fleet operators -- delivery services, field technicians, construction
companies, logistics providers -- manage a fragmented, opaque, and expensive cost base that
consumes significant management attention and represents billions of euros in avoidable spend.

---

## 2. Why This Problem Deserves a Company Now

Several forces converge to make 2025 the right moment for a new fleet financial infrastructure
company in Europe.

First, the Visa network has become genuinely universal across European fuel and EV infrastructure
in a way that was not true a decade ago. Building a fleet card on top of Visa acceptance means
99%+ station acceptance with no proprietary network build required -- removing the single largest
barrier that previously protected legacy fleet card networks from competition.

Second, EV adoption has created a structural break in the existing fleet card system. The legacy
networks' fuel station-centric model cannot accommodate EV charging at scale. Fleet operators
transitioning to mixed EV-ICE fleets need a unified payment and expense platform that covers
both fuel and charging -- a requirement that no incumbent cleanly satisfies.

Third, the modernization of European financial infrastructure -- open banking, PSD2, and the
proliferation of fintech-native payment processing -- has dramatically reduced the cost and
complexity of launching a regulated financial product. What required a banking license and years
of infrastructure build a decade ago can now be assembled in months with the right payment
processor and card network partners.

Fourth, the fleet management software layer (telematics, ERP integration, VAT reclaim
automation) has matured enough that a new entrant can integrate quickly with existing systems
rather than building everything from scratch.

---

## 3. What Customers Did Before

European fleet operators managing expenses before Rally relied on:

- **Legacy fuel card networks (DKV/UTA, Allstar, WEX, Esso):** Network-restricted acceptance,
  pump-price markups, limited real-time data, paper receipts, and manual reconciliation. The
  dominant status quo, but economically expensive and operationally burdensome.
- **Separate EV charging accounts:** For fleets beginning to transition to EVs, a completely
  separate charging account (with IONITY, Plugsurfing, or other EV networks) running alongside
  the fuel card -- no unified view or consolidated billing.
- **Corporate credit or debit cards:** Larger companies sometimes issue corporate Visa or
  Mastercard cards for drivers, but without fleet-specific controls (spending categories,
  per-vehicle limits, real-time alerts), these are effectively unmanaged.
- **Manual expense reimbursement:** Drivers paying for fuel or EV charging personally and filing
  reimbursement claims -- the highest-friction and lowest-control option, common in smaller fleets.
- **Manual receipt collection and VAT reclaim:** Fleet finance teams manually collecting paper
  receipts from drivers, digitizing them, and submitting VAT reclaim requests -- a labor-intensive
  process that frequently results in missed reclaims.

The Autohero case study makes the pre-Rally experience concrete: their previous provider (UTA)
charged notable markups over market fuel prices, network restrictions prevented access to cheaper
independent stations, and receipt reconciliation across 10 European markets consumed significant
finance team time.

---

## 4. Product Mechanics

Rally's platform integrates payment, spending control, and financial reporting into a single
product for fleet operators across Europe.

**Universal Visa Fleet Card:** Drivers carry a Rally Visa card accepted at 99%+ of fuel and EV
stations across 30+ European countries, plus tolls, parking, and general vehicle expenses.
Billing is at pump price with no markup -- Rally earns from a transparent per-card fee rather
than from hidden pricing spreads. Cards are configurable with per-driver and per-vehicle spending
limits, category restrictions (preventing premium fuel purchases), and real-time transaction
alerts.

**Real-Time Controls and Fraud Detection:** Fleet managers access a dashboard showing live
transaction data across the entire fleet. Spending limits and category restrictions are enforced
at the point of transaction. The platform sends instant alerts for suspicious transactions and
enables one-tap approval workflows for out-of-policy spending.

**Receipt Capture and Reconciliation:** Drivers submit receipts via WhatsApp (Rally's AutoMatch
feature links submitted receipts to the correct transaction automatically). This eliminates manual
receipt collection and generates digitized, VAT-compliant transaction records. The platform
prepares consolidated invoices with full VAT breakdowns per legal entity, suitable for local
auditor requirements.

**ERP Integration:** Rally integrates directly with fleet operators' ERP and accounting systems,
automating the data flow from transaction to financial record -- eliminating manual data entry and
accelerating month-end close.

**Multi-Entity Group Structure:** For multinational fleet operators, Rally supports a hierarchical
account structure: one group account with multiple subsidiary entities, each with its own billing
in local currency with correct local VAT treatment, role-based access for local administrators,
and consolidated group reporting for the parent finance team.

**AI-Driven Optimization:** The platform generates data-driven recommendations -- optimal
refueling times (late afternoon/evening for lower prices), identification of wasteful fuel type
choices (premium diesel vs. standard diesel saving up to $15,000 annually), and routing
suggestions that align with cheaper fueling stations.

The Autohero pilot validates the product: in a two-week pilot with 14 drivers, Autohero saved
approximately $10,000 in fuel costs (roughly 20% lower than their incumbent provider UTA) and
scaled from $5,000 to $20,000 in monthly fuel volume within one month after the pilot.

---

## 5. Key Wedge and Differentiation

Rally's primary wedge is price transparency combined with network universality. The legacy fuel
card market is profitable to its incumbents precisely because of opaque pricing spreads and
network lock-in. By building on Visa (universal acceptance) and billing at pump price (zero
markup), Rally makes a genuinely different economic offer: a demonstrably cheaper card that works
at more stations.

The second wedge is the modern software layer. Legacy fleet card providers offer minimal digital
infrastructure: paper invoices, delayed transaction data, no real-time controls. Rally's real-time
dashboard, AI-driven insights, WhatsApp receipt capture, and ERP integration create an experience
that is qualitatively different from the incumbent offering.

The third wedge is EV-native architecture. Rally built the platform to handle fuel, EV charging,
and all other fleet expenses under one card and one billing structure -- a capability the
incumbents cannot easily add because their core infrastructure is built around fuel station
network relationships.

---

## 6. Customer Profile

Rally's target customers are European businesses that operate vehicle fleets of meaningful size:

- **Logistics and last-mile delivery:** Companies like Autohero (AUTO1 Group) operating delivery
  fleets across multiple European countries. High transaction volume, multi-country complexity,
  cost-sensitive business model, strong ROI case.
- **Field services:** Companies like Prosegur (security services) and Thermondo (home energy
  services) operating technician fleets. Geographic spread, per-technician cost control, and
  consolidated reporting are the primary needs.
- **Hospitality and retail delivery:** Companies like Burgermeister (restaurant chain) and Huel
  (consumer brand) managing distribution and operations vehicles across regions.
- **Energy and construction:** Companies operating mixed vehicle fleets across Europe.

The buyer persona is the Head of Fleet, Head of Finance, or CFO at the operating company.
Customer size segmentation: solo and 2-10 card fleets sign up directly (pre-paid); 10-50 card
fleets can choose pre-paid or post-paid; 50+ card fleets require a sales conversation. This
tiered model allows Rally to serve a broad range while focusing sales resources on the largest
accounts.

---

## 7. Business Model and Pricing

Rally's stated pricing model is based on a transparent per-card fee with no hidden fees, billing
at pump price (no markup), and no card minimums. Revenue likely comes from:

- **Interchange fees:** Visa card transactions generate interchange revenue for the card issuer,
  which Rally captures as part of its financial structure.
- **Per-card subscription fee:** A monthly or annual fee per card, transparently disclosed.
- **Value-added services:** ERP integration, advanced analytics, or managed account services for
  large enterprise customers may carry additional fees.

The zero-markup, transparency-first model means Rally earns less per liter than legacy competitors
but competes on volume and retention rather than margin extraction. The model is sustainable if
the card fee and interchange revenue cover operating costs at scale and if customer retention is
high due to demonstrated savings and product quality.

The Autohero case illustrates the scaling dynamic: once a pilot is successful, usage ramps rapidly
-- from $5K to $20K in monthly fuel spend in a single month. Projected annual savings for
Autohero with full fleet rollout exceed $30,000.

---

## 8. Competitive Landscape

**DKV Mobility (formerly DKV + UTA merger):** The largest European fleet card network after the
merger of DKV and UTA. Dominant market share, deep relationships with fuel station networks, but
built on legacy infrastructure with the pricing model Rally is attacking. The explicit incumbent
in the Autohero case study.

**Allstar Business Solutions (UK-focused):** A major UK fleet card provider. Less relevant for
multi-country European operations.

**WEX:** US-headquartered but with European fleet card operations. Similar legacy network
structure to DKV.

**Pleo / Soldo / Spendesk (business expense management):** Fintech-native expense management
platforms with multi-currency capabilities. These serve broader business expense use cases and
have fleet as one of many categories. They lack the fleet-specific features (EV charging,
per-vehicle controls, VAT reclaim optimization) that Rally has built natively.

**Revolut Business / Airwallex:** General-purpose business fintech. Lack fleet-specific features
and EV infrastructure.

**Telematics providers (Verizon Connect, Samsara, Webfleet):** If a telematics provider builds
a native payment product, they would approach from the fleet management software side rather
than the payments side. This would be a credible long-term threat from the adjacent category.

Rally's competitive moat deepens as more customers' EV transitions make the universal
fuel-plus-EV card increasingly essential. The legacy incumbents' response is structurally
constrained by their network-centric business models.

---

## 9. Expansion Path

**Geographic depth within Europe:** Rally currently operates in 30+ European countries for card
acceptance but has business registration available in 21 countries. Expanding the number of
registration countries deepens the multi-entity group offering.

**Module expansion (insurance, maintenance, telematics):** Fleet finance extends beyond payment
-- insurance premiums, maintenance scheduling and payment, telematics subscriptions, and driver
payroll are all fleet-related financial flows. Each represents an incremental revenue stream.

**SMB market at scale:** The prepaid card model allows Rally to serve very small fleets (1-10
vehicles) with essentially no sales motion. At scale, a large number of small fleet customers
can constitute meaningful aggregate revenue.

**Latin America and international expansion:** The founders' backgrounds include operational
experience in LATAM (Thiago Peres was acquired by the largest LATAM e-commerce company at 22)
and global strategy experience at Delivery Hero (Nick Telecki across 50+ markets). The fleet
finance problem is not uniquely European.

**Data and AI product:** The transaction-level data Rally accumulates across its fleet customer
base -- time-of-day price variations, regional price differentials, station-level pricing
patterns -- is a dataset with significant intelligence value for route optimization, cost
benchmarking, and fuel procurement strategy.

---

## 10. What Is Missing from Public Data

- **Revenue and growth metrics:** ARR, MRR, and card count are not publicly disclosed. The pilot
  data from Autohero suggests strong usage growth within individual customers, but total business
  scale is unknown.
- **Card network and regulatory structure:** The specific arrangement underlying Rally's Visa card
  issuance (partner bank, BIN sponsor, e-money license holder) is not publicly detailed. The
  regulatory structure in each of 30+ European countries is a key diligence question.
- **Interchange economics:** The specific per-card fee and interchange revenue structure are not
  publicly disclosed, making it difficult to model unit economics.
- **Customer concentration:** Whether the customer base is broadly distributed or concentrated in
  a small number of large accounts (like Autohero) affects revenue stability.
- **EV charging infrastructure:** The extent to which Rally's EV charging acceptance truly covers
  IONITY, Fastned, Tesla Supercharger, and public AC chargers is not fully detailed -- this is a
  key capability claim that needs verification given fragmentation of EV charging networks.

---

## 11. Founder Interview Questions

1. Walk me through the unit economics of a typical 100-card fleet customer: what is the annual
   per-card fee, what interchange revenue do you earn on their monthly fuel and EV spend, and what
   does the gross margin on that account look like after card issuance and platform costs?

2. The Autohero pilot showed strong results -- $10,000 saved in two weeks across 14 drivers. Has
   Autohero since expanded to a full fleet rollout, and if so, what does the current scale of
   that relationship look like in terms of monthly volume and card count?

3. DKV Mobility is the dominant incumbent and the explicit competitor in your customer case
   studies. When you lose a deal to DKV or lose a customer back to DKV, what is the stated
   reason, and how often does that happen?

4. What is the regulatory structure underpinning the Rally card -- specifically, which entity
   holds the e-money license or banking license in each country where you issue cards, and how
   does that structure scale as you enter more registration countries?

5. EV charging acceptance is central to your differentiation narrative, but the EV charging
   network in Europe is still fragmented across IONITY, Fastned, Tesla (closed network), and
   public AC infrastructure. What percentage of European EV charging volume is actually covered
   by the Rally card today?

6. Nick, you scaled a delivery startup to $3M ARR in one year and then managed global strategy
   at Delivery Hero across 50+ markets. What specific insights from those experiences directly
   inform how you are building and scaling Rally?

7. You are a team of 5 in Berlin. What are the two or three hires that would most accelerate
   Rally's growth in the next 12 months, and what roles are you currently recruiting for?

8. For a 100-vehicle multi-country fleet, what does the full sales and implementation cycle look
   like -- from initial outreach to cards delivered and first transaction -- and who at the
   customer is involved in the decision?

9. The ERP integration and automated VAT reclaim features are significant differentiation against
   legacy providers. Which ERPs are currently supported, and how long does a typical ERP
   integration take for a new customer?

10. What is the three-year vision: is Rally a European fleet financial OS that expands module by
    module within Europe, or is it a global fleet payments platform -- and how does that strategic
    choice shape the fundraising, hiring, and partnership decisions you are making today?
