# RADAR -- VC Investment Memo

**Batch:** W13 | **Stage:** Growth / Unicorn | **Location:** New York City, NY | **Team:** 120
**Website:** https://goradar.com | **Founded:** est. 2012-2013 | **Status:** $1B+ valuation (Series B, May 2026)
**Founder:** Spencer Hewett (CEO)

---

## 1. Industry Reality and Underlying Pain

Physical retail is the largest channel in global commerce, accounting for roughly $25 trillion in
annual sales worldwide. Yet the operational infrastructure of a physical store remains startlingly
primitive compared to its e-commerce counterpart. An online retailer knows in real time which
products a visitor viewed, how long they paused, when they abandoned a cart, and what price point
triggered conversion. A physical retailer, by contrast, typically knows only what was purchased at
the point of sale -- and even that data reaches the inventory system with a lag.

The root cause is that physical stores have never had a reliable, real-time system for tracking
where products are. RFID (radio frequency identification) technology was introduced as the
solution to this problem starting in the early 2000s, championed by Walmart and adopted variably
across retail. But RFID as implemented has delivered a fraction of its promise. Fixed RFID readers
are expensive to deploy, require manual scanning, read tags inconsistently across materials
(particularly apparel with metallic hangers), and provide room-level rather than item-level
location accuracy. Item-level inventory accuracy in a typical retail store runs at 65-75% --
meaning one in four items is mislocated, miscounted, or simply invisible to the inventory system.

The practical consequences are severe and well-quantified. Stockouts cost US retailers an
estimated $82 billion annually in lost sales. Misplaced items are the leading cause of phantom
inventory. E-commerce fulfillment from store (ship-from-store, buy-online-pick-up-in-store) fails
at high rates because associates cannot locate inventory reliably. And customer-facing associates
spend significant time searching for items rather than serving customers.

---

## 2. Why This Problem Deserves a Company Now

RADAR's founding thesis -- that RFID technology can be rebuilt from the ground up to achieve
genuinely useful speed and accuracy -- was contrarian when the company went through YC in Winter
2013. The standard view at the time was that RFID was a mature technology that had already been
optimized, and that its limitations were fundamental physics constraints rather than engineering
failures. RADAR's bet was that the limitations were engineering failures: antenna design, signal
processing, reader hardware, and software architecture that had not been rebuilt with modern
approaches.

The timing factors that have strengthened the thesis over the past decade are: the rise of
omnichannel retail (which dramatically increases the cost of inventory inaccuracy because stores
must now fulfill e-commerce orders), the growth of autonomous checkout (driven by labor cost
implications and consumer behavior changes accelerated by Amazon Go), and the increasing strategic
priority that retail CFOs place on store-level technology investment following years of
online-first capital allocation.

At $1B valuation in May 2026, RADAR is not a venture bet in the traditional sense -- it is a
platform that has demonstrated significant commercial traction and is pricing itself for continued
growth at scale.

---

## 3. What Customers Did Before

Retailers managing inventory have historically used:

- **Manual cycle counts:** Associates physically count items in a section of the store on a
  rotating schedule. Low frequency (monthly or quarterly), high error rate, consumes significant
  associate time.
- **POS-driven inventory deduction:** Each sale reduces inventory count in the system. Effective
  for tracking sales but does not account for shrink, misplacement, or vendor errors -- leading
  to inventory records drifting from reality.
- **Legacy RFID deployments:** Companies like Zebra Technologies, Impinj, and Alien Technology
  provide RFID hardware, but these systems require manual gun-scanning by associates, offer
  inconsistent read rates, and do not provide real-time tracking at the item level.
- **Camera-based solutions:** Computer vision systems (including Amazon's Just Walk Out technology)
  use cameras to attempt item tracking. Privacy concerns, high compute cost, and difficulty
  distinguishing products in cluttered environments have limited adoption.
- **External analytics firms:** Foot traffic and heatmap tools provide zone-level store traffic
  data but not item-level product interaction data.

None of these approaches deliver RADAR's stated capability: continuous, real-time, item-level
location accuracy across every product in the store, including tracking each item's movement as
customers interact with it.

---

## 4. Product Mechanics

RADAR's platform is built on a proprietary RF Sensing approach that the company describes as
achieving "unprecedented speed and location accuracy" compared to conventional RFID systems.
The specific technical architecture is not publicly detailed, but the product capabilities include:

**Real-Time Item Tracking:** Every tagged item in the store is continuously tracked in real time,
including its precise location. This includes detecting when items are moved by customers --
picked up, carried, put back, relocated to an incorrect shelf -- which is the item-interaction
data that prior systems could not capture.

**Inventory Management Automation:** Rather than periodic manual counts, associates receive
real-time alerts when items fall below restock thresholds or are detected out of position. The
system enables instantaneous customer stock checks -- an associate can locate a specific item in
real time rather than walking the store floor.

**Autonomous Checkout:** Items are automatically detected and added to a customer's cart as they
are selected, with payment processed automatically at exit -- eliminating the checkout queue
entirely. This requires item-level tracking at a speed and accuracy rate far exceeding what
conventional RFID can deliver.

**Customer-Product Interaction Analytics:** By tracking every movement of every item, RADAR
captures a dataset that has no equivalent in physical retail -- which products customers pick up
and put back, how long they consider a purchase, which placement location generates the highest
pick rate. This is the physical-world equivalent of e-commerce behavioral analytics.

---

## 5. Key Wedge and Differentiation

RADAR's differentiation is technical at the core -- the RF sensing architecture must actually
outperform conventional RFID on speed and accuracy to deliver the use cases it claims. If the
underlying technology delivers on its specifications, the differentiation is durable: the physics
and engineering of the system are not easily replicated by incumbents who built their product
architectures around the older approach.

The second differentiation layer is the data asset. As RADAR deploys across retail stores, it
accumulates item-interaction data at a scale and granularity that no competitor has access to.
This data enables better model training for checkout automation and inventory prediction, creates
network effects (patterns learned from one retailer's deployment improve accuracy for others), and
opens an analytics product line that commands a separate revenue stream.

The third differentiator is the autonomous checkout capability. Checkout friction is one of the
most durable problems in physical retail. Amazon's Just Walk Out demonstrated that consumers are
willing to use frictionless checkout, but Amazon's camera-based system has proven expensive and
difficult to scale. A RFID-based approach that is more cost-effective and does not require
cameras (which carry privacy implications) addresses a clear gap in the market.

---

## 6. Customer Profile

RADAR's natural customers are large-format physical retailers with high SKU counts and high shrink
or inventory accuracy problems. The primary segments are:

- **Apparel specialty retail:** High SKU count, high item interaction (customers handle merchandise
  extensively), high shrink, and strong existing interest in RFID from prior industry experiments.
- **Sporting goods and footwear:** Similar characteristics -- high SKU count, size-variant
  complexity, high customer interaction rates.
- **Grocery and convenience:** Lower per-SKU price points but very high transaction volume and
  extreme pressure on checkout speed; autonomous checkout is the primary use case.
- **General merchandise and department stores:** Large footprint stores with complex inventory
  across many categories where misplacement and stock discrepancy costs are high.

The buyer persona is typically a Chief Operations Officer, VP of Store Operations, or Chief
Technology Officer, supported by a merchandising or supply chain sponsor. The economic case ties
directly to measurable operational KPIs: inventory accuracy percentage, stockout rate, associate
hours spent on inventory tasks, and e-commerce fulfillment accuracy.

---

## 7. Business Model and Pricing

RADAR's pricing model is not publicly detailed. For a hardware-plus-software platform, the likely
model involves:

- **Hardware deployment:** RFID readers, antennas, and edge computing infrastructure installed in
  each store, either sold, leased, or bundled as part of a managed service contract.
- **SaaS subscription:** An annual software license for the inventory management, analytics, and
  checkout platform, likely priced per store or per square footage.
- **Professional services:** Implementation, integration with the retailer's existing ERP and POS
  systems, and staff training.

At the scale implied by a $1B valuation, RADAR has likely moved toward enterprise master services
agreements with large retail chains covering multi-year rollouts across hundreds of stores. The
unit economics are favorable for the customer if inventory accuracy improvements can be
demonstrated to reduce stockouts and associate labor cost -- both of which are measurable.

---

## 8. Competitive Landscape

**Impinj:** The dominant RFID semiconductor and reader company, with the largest installed base of
RFID infrastructure in retail. Impinj is an infrastructure provider rather than a solution
provider -- it does not sell store management software -- but its partners (Zebra, Avery
Dennison, Checkpoint Systems) build solutions on top of Impinj hardware. RADAR is effectively
competing against the entire Impinj ecosystem.

**Zebra Technologies:** A major provider of RFID handheld readers and enterprise mobile computing
for retail. Zebra's RFID solutions require manual scanning by associates rather than continuous
passive tracking -- the key limitation RADAR claims to overcome.

**Amazon Just Walk Out:** Amazon's computer vision-based autonomous checkout technology, licensed
to third-party retailers. Has faced reported reliability challenges and retreated from some initial
deployments. Does not address inventory management or item-interaction analytics.

**Standard Cognition:** Another autonomous checkout technology company using computer vision.
Earlier stage, less public presence.

The structural competitive question is whether RADAR's proprietary RF sensing architecture
genuinely delivers substantially better performance than Impinj-ecosystem competitors. If it does,
the moat is meaningful. If incumbents can replicate the performance with software upgrades on
existing infrastructure, RADAR's competitive position weakens.

---

## 9. Expansion Path

**Geographic expansion:** RADAR's stated focus is the US market. European and Asian retail chains
face identical operational problems, and international expansion represents a large additional
addressable market. The technical platform is geography-independent.

**Vertical deepening:** Within existing retail customers, RADAR can expand from one use case to
multiple. A customer who adopts inventory management as the initial use case can expand to
autonomous checkout and then to customer-product interaction analytics.

**Supply chain integration:** Extending RFID tracking from the store to the distribution center
and in-transit logistics creates a seamless item-level visibility layer across the entire supply
chain -- a dramatically larger TAM than the store level alone.

**Analytics as a standalone product:** The customer-product interaction data RADAR generates --
which products shoppers pick up and consider but do not buy -- is genuinely novel and has value
to brand manufacturers (who pay retailers for shelf space) in addition to the retailers
themselves. A data and analytics product sold to CPG brands would be high-margin.

---

## 10. What Is Missing from Public Data

- **Customer list and store count:** RADAR has not publicly named retail customers. At $1B
  valuation, the business has material commercial traction, but the concentration and composition
  of that customer base are unknown.
- **Revenue and unit economics:** ARR, gross margin, and the per-store economics (hardware cost,
  deployment cost, and annual software fee) are not disclosed.
- **Technical validation details:** The claim of "unprecedented speed and location accuracy"
  relative to conventional RFID is central to the business case. No third-party independent
  benchmark is publicly available.
- **Autonomous checkout deployment scale:** Whether RADAR has deployed autonomous checkout in live
  retail environments at meaningful scale, or whether this is primarily a pipeline capability,
  is unclear.
- **Competitive dynamics with Impinj ecosystem:** Whether major retail chains choosing RFID
  upgrades are selecting RADAR over Impinj partners in competitive evaluations is not available.

---

## 11. Founder Interview Questions

1. Can you describe the technical architecture that delivers speed and location accuracy superior
   to conventional Impinj-based RFID, and has this been independently validated by a third party
   or in a controlled benchmark against a specific competitor system?

2. Who are the retail customers currently live on the RADAR platform, how many total stores are
   deployed, and what does the customer concentration look like?

3. Amazon's Just Walk Out faced significant reliability and adoption challenges. What specific
   technical problems did their camera-based approach fail to solve that RFID-based autonomous
   checkout addresses, and what is your current autonomous checkout deployment track record?

4. Impinj and its ecosystem partners (Zebra, Avery Dennison) have deep relationships with major
   retailers and could potentially improve their software layer to match RADAR's capabilities.
   What is the defensible moat in three years if Impinj invests heavily in the software layer?

5. What does a typical retail deployment look like end-to-end -- from initial sales conversation
   to full store deployment to measurable operational outcome -- in terms of timeline and cost?

6. The Series B at $1B valuation implies a significant step-up in expectations. What revenue and
   growth metrics supported that valuation, and what does the path to exit look like?

7. Which retail vertical has produced the highest customer satisfaction and lowest implementation
   friction, and which has been the most difficult, and why?

8. The customer-product interaction analytics use case is potentially very valuable to CPG brands.
   Is RADAR pursuing a data monetization product sold to brands, and what does the privacy and
   data ownership model look like?

9. What is the single largest technical challenge that remains unsolved in achieving reliable
   autonomous checkout at scale in a general merchandise or grocery environment?

10. Spencer, you have been building RADAR since Winter 2013 -- over 13 years. What has taken
    longest to figure out, what is fundamentally different about the business today compared to
    where you thought it would be five years ago, and what does the next chapter look like?
