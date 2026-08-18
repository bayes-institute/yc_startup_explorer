# Investment Memo: Lovage

**Batch:** W22 | **Stage:** Seed (operating since 2020) | **Team:** 3 | **Location:** Orem, UT
**Tagline:** Automatically fill empty appointment slots for beauty professionals
**Website:** https://getlovage.com | **YC:** https://www.ycombinator.com/companies/lovage

---

## 1. Industry Reality and Underlying Pain

Beauty professionals -- barbers, hair stylists, nail technicians, estheticians, lash technicians -- operate on a perishable inventory model. An empty appointment slot is revenue that is permanently, irretrievably lost. Unlike a retailer who can sell tomorrow the product not sold today, a stylist 2pm slot on Tuesday is gone if it goes unfilled. Industry data on appointment-based small businesses consistently shows cancellation and no-show rates of 10-30%, representing a material portion of potential revenue that evaporates weekly.

The marketing response to this problem has historically been expensive, generic, and slow: run Instagram ads, post manually to stories, text regulars, offer discounts. None of these approaches are real-time or reactive to actual schedule availability. A barber who has a cancellation at 9am cannot efficiently fill that 2pm slot through manual effort -- the lead time is too short and the marketing lift too high.

Instagram is the primary discovery and marketing channel for beauty professionals. It is where clients find new stylists, where existing clients stay engaged, and where aesthetic work is showcased. But creating consistent, on-brand social content requires design skill, time, and regularity that most self-employed beauty professionals lack. The gap between "Instagram matters for my business" and "I post consistently on Instagram" is large and well-documented across the SMB beauty segment.

The deeper pain is that the booking system and the marketing system are completely disconnected. A barber Vagaro or Booksy account knows exactly when slots are open; their Instagram account has no idea. Filling that gap -- making the marketing system react to actual availability in real time -- is the core Lovage insight.

---

## 2. Why This Problem Deserves a Company Now

Three enabling conditions came together around 2020-2022 that make this product tractable:

**Booking system API maturity.** Vagaro, Square Appointments, Booksy, StyleSeat, and GlossGenius all now provide API access that allows third-party software to read availability data in real time. Five years earlier, these integrations were either unavailable or unreliable.

**Instagram native booking integration.** Instagram Book Now button, link-in-bio booking, and direct booking integrations with beauty-sector platforms mean that a story or post can drive an immediate booking action without friction. The content-to-booking conversion flow is now seamless on the consumer side.

**AI content generation quality.** Generative AI for image and text content has reached a quality level where on-brand social content for small businesses is producible automatically. The combination of a style reference (the professional existing content, brand colors, portfolio images) with AI generation can produce content that looks intentional and native to the professional aesthetic.

The combination of these three -- reactive availability data, direct booking conversion, and automated content generation -- is what makes Lovage possible in a way it was not in 2015.

---

## 3. What Customers Did Before

Beauty professionals have historically managed the empty slot problem through four inadequate mechanisms:

**Text messages to loyal clients.** This works for a small number of regulars but does not scale, is time-consuming to execute, and only reaches existing clients rather than new ones.

**Manual social media posts.** Posting a last-minute availability story on Instagram manually. Requires design effort, scheduling time, and consistent execution to be effective. Most professionals post sporadically and inconsistently.

**Discounts and promotions.** Dropping prices to attract last-minute bookings. This fills slots but trains clients to expect discounts, damages perceived value, and reduces per-appointment revenue.

**Accepting the loss.** The default outcome. Empty slots are normalized as a cost of doing business despite representing real revenue loss. A professional with 2-3 empty slots per week at an average ticket of $60-80 is losing $6,000-12,000+ annually.

**Paid Instagram or Facebook ads.** Running targeted ads requires budget, design skill, and campaign management expertise that most sole-proprietor beauty professionals lack. The return on ad spend for last-minute slot filling is typically poor because the lead time is short.

---

## 4. Product Mechanics

Lovage integrates with the professional existing booking system via API to monitor appointment availability in real time. When an open slot appears -- either as a cancellation, a no-show, or upcoming unbooked capacity -- Lovage triggers its content generation pipeline.

The content generation uses the professional existing aesthetic (portfolio images, brand colors, prior posts) as style inputs, combined with the specific availability details (date, time, service type) to generate on-brand Instagram story content. The generated content is posted automatically to the professional Instagram account with a booking link, enabling clients to book the specific open slot directly.

From the index page framing ("Post stories that get you booked"), the product is tightly focused on Instagram Stories as the primary content distribution channel. Stories are the correct format for this use case: they are ephemeral (24 hours), frequent (professionals can post multiple per day without audience fatigue), and consumption patterns make them effective for local service discovery.

The result is a closed-loop system: open slot detected -- on-brand content generated -- posted to Instagram -- client sees, clicks, and books -- slot filled -- revenue recovered. The professional required interaction is minimal to none once set up.

---

## 5. Key Wedge and Differentiation

**Booking system integration is the key technical wedge.** Without knowing a professional real-time availability, any content posting tool is manual or scheduled -- it requires the professional to trigger it. Lovage integration makes the tool reactive: it responds to actual availability changes, which is the only approach that works for last-minute slot fill.

**Zero-effort operation is the right UX for the target customer.** Beauty professionals are not software users. They are skilled tradespeople who are in back-to-back appointments all day. Any tool that requires them to do something in the moment a cancellation happens will fail. Lovage fully automated trigger-to-post flow is correctly designed for this constraint.

**On-brand content generation is the value-add above "just auto-post."** Generic content would be ignored by the professional Instagram audience, which follows them for their specific aesthetic. Content that matches the professional visual identity is more likely to convert because it looks like the professional made it.

**The non-consumption market is large.** The primary competitor to Lovage is doing nothing (accepting the revenue loss), not another software product. This is a favorable competitive dynamic -- the job to be done is being done inadequately by the status quo, and the switching cost from "manual + sporadic" to Lovage is low.

---

## 6. Customer Profile

**Primary ICP:** Self-employed beauty professionals operating independent chairs or small suites. Demographic: 22-45 years old, predominantly female (with a meaningful barber segment that is more male-skewed), active on Instagram, already using a digital booking system (Vagaro, Square, Booksy, or similar), generating $60K-$200K in annual revenue, operating in a metro area where Instagram reach is sufficient for local service discovery.

**Key qualifying signals:** Uses a booking system with API access, has an active Instagram presence (at least 200-500 followers), experiences meaningful cancellation/no-show frequency (2+ per week), and is not already running sophisticated social media marketing.

**Anti-ICP:** Large salons with dedicated marketing staff (have human resources to manage social), professionals with no existing Instagram presence (no audience to post to), professionals whose booking system is not supported by Lovage integrations.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. Given the SMB target market and the recurring value proposition, the likely model is:

**Monthly SaaS subscription:** $50-$149/month per professional. At this price, the ROI case is simple: if Lovage fills one additional appointment per month at $60-80, the tool pays for itself. Two additional appointments per month and the economics are compelling.

**Freemium with limitations:** A possible acquisition motion -- free tier with limited posts per month, paid for full automation. This lowers the barrier for the highly cost-sensitive SMB segment.

**Per-booking success fee:** An alternative model where Lovage takes a small percentage of bookings driven through its content, aligning cost directly with value. This is more complex to implement and track but highly compelling to risk-averse SMB customers.

Given the 2020 founding and W22 batch vintage, Lovage has 4+ years of operating history. The company almost certainly has real revenue data, customer retention data, and CAC/LTV metrics that would clarify the business model strength significantly.

---

## 8. Competitive Landscape

| Competitor | Approach | Gap vs. Lovage |
|---|---|---|
| Fresha | All-in-one booking + marketing | Large platform, marketing tools are generic, no reactive slot-fill automation |
| Vagaro | Booking platform + marketing add-ons | Incumbent booking system; marketing tools are manual or template-based |
| Booksy | Booking + marketing for beauty | Similar to Vagaro; no reactive content generation |
| StyleSeat | Marketplace model | Takes booking fee; no Instagram story generation |
| GlossGenius | Payments + booking + marketing | Stylish product but no reactive availability-triggered posting |
| Canva + Manual Instagram | Design tool + manual posting | The primary status quo; requires human effort for each post |
| Later / Buffer | Social media scheduling | Scheduling tools, not reactive to booking availability |

Lovage specific combination -- booking system integration + AI content generation + automatic Instagram story posting triggered by real-time availability -- is not replicated by any of the above. The incumbents could build this as a feature, which is the primary competitive risk: if Vagaro or Booksy adds automated slot-fill content posting, it could eliminate Lovage wedge given their native access to booking data.

---

## 9. Expansion Path

**Horizontal SMB verticals:** The identical problem (cancellations, no-shows, uneven demand, Instagram-driven discovery, appointment-based revenue) exists in: personal training, massage therapy, tattoo artistry, pet grooming, photography, and other appointment-based solo professional services. The technical infrastructure is reusable across all of these.

**Additional marketing channels:** Instagram Stories is the correct starting point, but the same slot-fill content could be distributed to Instagram Feed, Facebook, TikTok (for younger professional demographics), and SMS/WhatsApp for direct client re-engagement. Channel expansion multiplies the reach of each open slot detection.

**Waitlist automation:** When a slot opens, automatically offer it to a managed waitlist of clients who have expressed interest in that professional. This is a natural product adjacency that requires client relationship management features.

**Demand forecasting and dynamic pricing:** Using historical booking patterns to predict likely cancellation windows and enable proactive (not just reactive) marketing. Combined with dynamic pricing suggestions, this moves Lovage from reactive to predictive.

**Enterprise / chain expansion:** Multi-location salon chains have the same slot-fill problem at scale, with the additional complexity of distributing across multiple stylists and locations. A team/enterprise tier with centralized management and per-stylist content generation could address this upmarket segment.

---

## 10. What Is Missing from Public Data

- **Product evolution narrative:** Early news coverage (2022) described Lovage as "virtual receptionists" -- a meaningfully different product positioning from the current "Instagram slot-fill" framing. The pivot is unexplained publicly.
- **Revenue and customer metrics:** Four-plus years of operation and a YC batch affiliation mean there should be substantive data. No revenue, customer count, or retention data is available publicly.
- **Retention data:** SMB churn is typically the key risk in this market. Beauty professionals open and close businesses, change booking systems, and are price-sensitive. Net revenue retention data would be the most important single metric for evaluating business health.
- **CAC and growth channel:** No information on how Lovage acquires customers, what CAC looks like, and whether there is a repeatable growth motion.
- **Booking system integration coverage:** Which booking systems are currently supported is not public. Integration coverage determines how large the available market is in practice.
- **Instagram content quality:** No examples of AI-generated content quality available publicly.

---

## 11. Founder Interview Questions

1. The early 2022 news coverage describes Lovage as building "virtual receptionists" -- walk me through the product evolution from that framing to the current Instagram slot-fill positioning. What did you learn from the earlier product that drove the pivot, and how long did that transition take?

2. What is your current revenue, active customer count, and monthly net revenue retention? For a company operating since 2020, these metrics are the primary signal of business health.

3. Which booking systems do you integrate with today -- specifically, does the integration list cover Vagaro, Square Appointments, Booksy, StyleSeat, and GlossGenius -- and have you encountered deals where the prospect uses a booking system you do not support?

4. Walk me through your attribution model: when a client books an appointment after seeing a Lovage-generated Instagram story, how do you confirm that booking was driven by the story, and what does the incremental booking attribution data show?

5. Beauty professionals are intensely brand-conscious about their visual aesthetic -- how do you ensure the AI-generated content feels like "their" content rather than generic AI output, and what feedback have you received from professionals about content quality?

6. What is the primary reason customers churn, and what does your customer cohort retention look like at 3, 6, and 12 months?

7. You have been building since 2020 -- what has been your primary customer acquisition channel, what is the CAC, and have you found a scalable, repeatable acquisition motion?

8. Fresha, Vagaro, and Booksy all have the booking data natively -- what is your thesis on why they will not build a reactive Instagram content posting feature internally, and what would you do if they launched one?

9. Have you explored expanding to other appointment-based verticals (personal training, massage therapy, tattoo artists) -- if not, what has kept you focused on beauty specifically, and if yes, what did you learn?

10. Austin leads sales and product, Robert and Alexander lead engineering -- as a 3-person team with a 5-year operating history, what does the capital situation and cap table look like, and are there investor dynamics from early rounds that affect how you think about the current fundraise?