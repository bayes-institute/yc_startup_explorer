# Investment Memo: rex.fit (The DROP)

**YC Batch:** W23 | **Stage:** Early-Stage / Pre-Series A | **Location:** San Francisco, CA | **Team:** 2

---

## 1. Industry Reality and Underlying Pain

Nutrition tracking is widely acknowledged as the single most effective behavioral intervention for weight management and metabolic health outcomes, yet adherence rates collapse within weeks. The core failure is friction: manual food logging requires users to stop mid-meal, search databases, estimate portion sizes, and enter data — a workflow that is tedious, error-prone, and deeply unpopular. Studies consistently show that food log adherence drops below 30% after the first month, even among motivated users. The $8B+ global nutrition app market (MyFitnessPal, Cronometer, Lose It) is dominated by products that know this friction is fatal but have no structural solution for it — they add gamification, streaks, and reminders as bandaids. Meanwhile, clinical nutrition programs in hospitals and fitness chains face the same problem at an institutional scale: dietitians cannot get reliable dietary recall from patients or members, so interventions are built on guesswork. The downstream cost — poor health outcomes, ineffective coaching programs, member churn — is enormous but diffuse.

## 2. Why This Problem Deserves a Company Now

Three convergent forces make 2023-2025 the right window. First, on-device computer vision has reached sufficient accuracy to classify food items and estimate portion volume from a single image — this was not commercially viable even five years ago. Second, wearable miniaturization (driven by AirPods economics) means a clip-on camera with enough battery and processing power is manufacturable at consumer-grade price points. Third, GLP-1 drug adoption (Ozempic, Wegovy, Mounjaro) has created tens of millions of new patients actively monitoring caloric and protein intake under physician guidance, creating a large, medically motivated cohort that will pay for accurate tracking tools.

## 3. What Customers Did Before

Before the DROP, users faced three unappealing alternatives: (1) manual logging apps such as MyFitnessPal, which require active effort every meal and suffer from massive portion estimation error; (2) doing nothing and relying on perceived hunger cues, which consistently leads to caloric underestimation; (3) working with a human dietitian or nutritionist who relies on self-reported food diaries — inherently unreliable. Fitness chains and gyms offered nutrition coaching as a service, but the data quality problem remained, limiting effectiveness and scalability. Smart scales and CGMs (continuous glucose monitors) address adjacent signals but do not solve the core problem of identifying what was eaten.

## 4. Product Mechanics

The DROP is a clip-on wearable camera worn at chest level. It uses computer vision to automatically recognize food on a plate, estimate portion volume using depth cues or reference objects, classify macronutrients and calories, and log the meal without any active user input. The nutrition estimation engine behind the device has already been productized as a B2B API sold to fitness chains, generating what the company describes as hundreds of thousands of dollars in yearly revenue — indicating the core technology is validated in a commercial context. The consumer product launched on Kickstarter and generated $93k in preorders (~450 units) within roughly one month. The WhatsApp chatbot described on the website suggests a secondary access mode that lowers the hardware adoption barrier, enabling the nutrition coaching experience without the physical device.

## 5. Key Wedge and Differentiation

The wedge is passivity: no other commercially available nutrition tracker eliminates the active logging step entirely. Differentiation rests on three layers. First, the hardware moat — building a computer vision wearable is significantly harder than building an app, deterring pure software competitors. Second, the proprietary food recognition dataset and model, developed by founders with computer vision backgrounds from ETH Zurich, which improves with each meal logged across the user base. Third, the existing B2B API business, which provides recurring revenue, continuous model improvement data, and a natural institutional distribution channel. The founding team's background in autonomous systems and computer vision at one of Europe's leading technical universities is directly relevant and rare.

## 6. Customer Profile

Two distinct customer segments exist. The B2B segment comprises fitness chains, gyms, hospital nutrition programs, wellness centers, and corporate health programs that need reliable dietary data to improve coaching outcomes. These customers have demonstrated willingness to pay for the API at commercial rates. The B2C segment consists of athletes seeking performance nutrition optimization, patients managing metabolic conditions (diabetes, obesity, eating disorders) under clinical guidance, and health-conscious consumers who have tried and abandoned manual logging apps. The GLP-1 patient population is a particularly compelling near-term cohort — these individuals have high medical motivation and physician relationships that could drive institutional referrals.

## 7. Business Model and Pricing

The company has demonstrated two revenue streams. The B2B API is priced as a SaaS subscription or per-call model for fitness chains and wellness platforms — described as generating hundreds of thousands in annual recurring revenue. The consumer hardware (the DROP) was priced for preorder at approximately $207/unit ($93k divided by ~450 units), consistent with early-adopter wearable pricing. A recurring revenue layer (subscription for coaching features, nutrition analytics, or ongoing model improvement) is the logical next step and essential for consumer LTV. The dual-track model is strategically sound: B2B provides stable recurring revenue while B2C builds brand and data flywheel.

## 8. Competitive Landscape

Direct competitors in automated food tracking include: Nix Biosensors (sweat analysis, different modality), Healbe GoBe (caloric absorption via galvanic skin response, accuracy challenged in studies), and mobile camera apps (Snap Nutrition, Calorie Mama) that require active photo-taking. None has eliminated the friction of intentional capture. In the broader nutrition app space, MyFitnessPal (acquired by Francisco Partners), Cronometer, and Lose It dominate by user count but are built on manual logging. Apple food-tracking features in Apple Watch represent a credible long-term platform risk. Google food recognition in Google Lens is a potential API competitor in the B2B space. The risk from Big Tech is real but currently unaddressed at the hardware wearable layer.

## 9. Expansion Path

The natural expansion sequence runs from Hardware + API to a subscription coaching layer, then to clinical and healthcare system partnerships, and finally to integration with CGMs and other wearables for a unified metabolic dashboard. The B2B API business is already a scalable path that can grow independently of hardware adoption. Healthcare is the highest-value channel — if the DROP achieves medical device clearance (FDA 510k or De Novo) and demonstrates clinical utility in managing diabetic or obese patients, reimbursement pathways open up dramatically. Geographic expansion to Europe (where founders have academic networks via ETH Zurich) is a natural early international move.

## 10. What Is Missing from Public Data

Key unknowns that would materially change this investment thesis: actual food recognition accuracy rate (what is the precision/recall on macronutrient estimation?), the specific fitness chain API customers and their contract sizes, the gross margin profile of the hardware (BOM cost vs. selling price), month-over-month Kickstarter preorder conversion and refund rates, whether the WhatsApp product has meaningful user engagement, and whether the founders have manufacturing relationships capable of scaling beyond the initial 450-unit batch. The team size of 2 is a significant execution risk — hardware at scale requires supply chain, regulatory, and customer success resources that a two-person team cannot cover alone.

## 11. Founder Interview Questions

1. What is your current food recognition accuracy (precision and recall) across different cuisine types, lighting conditions, and plate presentations — and how does it compare to manual logging accuracy in controlled studies?
2. How much of the hundreds of thousands in yearly API revenue is contracted vs. usage-based, and what are the top three customer names driving that revenue?
3. What is the bill of materials for the DROP at current production volume, and what does the cost curve look like at 10,000 units and 100,000 units?
4. The WhatsApp calorie tracking interface suggests a software-only path — how do you think about the relative priority of hardware vs. software-as-a-service, and which will you scale first with YC funding?
5. What is your regulatory strategy — are you positioning the DROP as a wellness device or pursuing FDA clearance, and what clinical evidence do you plan to generate?
6. How are you thinking about the Apple Watch food-tracking risk, and what is your defensible moat if Apple ships native computer vision food recognition on the wrist?
7. Walk me through your manufacturing supply chain — who is your contract manufacturer, and how did you validate quality control for the computer vision hardware at scale?
8. What does the cohort data look like for B2C users — specifically, what is the Day 30 retention rate compared to traditional manual logging apps you have benchmarked against?
9. Given the team is two people, what are the first three hires you make after funding, and how do you allocate between hardware engineering, software/ML, and go-to-market?
10. The GLP-1 patient population seems like a natural high-value cohort — have you spoken with endocrinologists or bariatric physicians about clinical integration, and is there any physician referral or telehealth partnership in the works?
