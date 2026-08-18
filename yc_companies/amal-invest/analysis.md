# Amal Invest — VC Analyst Investment Memo

**YC Batch:** W22 | **Location:** Manama, Bahrain | **Category:** Fintech / Investing / Islamic Finance
**Team:** 3 | **Founded:** 2021 | **Website:** https://amalinvest.com/
**Data Confidence:** Medium-High — Website crawled with substantive content including detailed ETF comparisons, educational resources, and product descriptions; blog content provides market intelligence depth.

---

## Industry Reality and Underlying Pain

There are approximately 1.8 billion Muslims in the world, roughly 25% of the global population. Islamic finance prohibits riba (interest), gharar (excessive uncertainty), and investment in businesses considered haram (forbidden) — including alcohol, gambling, tobacco, pornography, and conventional banking (which derives revenue from interest). This creates a fundamental challenge for Muslim investors who want to participate in capital markets: the default financial products — stock index funds, ETFs, bonds, conventional savings accounts — are either directly prohibited or require significant screening to determine compliance. Determining whether a specific stock is halal is not intuitive. It depends on complex financial metrics — specifically the percentage of revenue from prohibited activities, the debt-to-equity ratio (companies with excessive interest-bearing debt are non-compliant), and the ratio of interest income to total income. These metrics change quarterly as companies report earnings, meaning a stock that was halal six months ago may not be halal today.

The result is that the majority of Muslim investors either: (a) avoid equity markets entirely and hold cash or real estate, forfeiting compounding returns over a lifetime, (b) invest in conventional markets while feeling guilt or uncertainty about compliance, (c) rely on expensive financial advisors who specialize in Islamic finance (a small and geographically concentrated profession), or (d) attempt manual compliance checking, which is time-consuming, error-prone, and unsustainable for a diversified portfolio. There is no other major demographic group of comparable size for whom investing is so systematically complicated by belief systems.

## Why This Problem Deserves a Company Now

Three enabling conditions converge in 2021-2022. First, the rise of commission-free retail investing (Robinhood, Trading 212, Alpaca) has put equity markets within reach of a generation of Muslim investors who have smartphones and disposable income but lack the institutional access or knowledge to navigate Shariah compliance. Second, the information infrastructure for compliance checking has improved: financial data APIs (like Alpha Vantage, IEX Cloud) make it possible to pull real-time financial metrics programmatically and run compliance calculations at scale, rather than requiring manual research per stock. Third, the Muslim millennial demographic in the US, UK, Canada, and Gulf countries is increasingly financially literate and demanding purpose-built financial products, not adaptations of products designed for other communities.

Founder Yazin Alirhayim's serial fintech background — White (Stripe for the Middle East, acquired 2015), Verify (Plaid for the Middle East) — provides both domain expertise in building financial infrastructure for underserved markets and a track record of execution that is highly relevant. Building financial tools for the Middle East and Muslim-majority markets is not his first attempt.

## What Customers Did Before

Muslim investors before Amal relied on inadequate workarounds. Established Islamic investment tools were primarily regional and institutional: Gulf-based Islamic banks offered Shariah-compliant mutual funds, but these were expensive (high management fees), limited in available investment options, and inaccessible to diaspora Muslims in the US, UK, or Canada. A handful of halal ETFs existed (SPUS, HLAL, ISDU) but were not available on most consumer trading platforms and had limited educational infrastructure to help investors choose among them. Manual screening services existed (Islamicly, Zoya) that would check whether a specific stock is halal, but did not extend to fund-level compliance or provide portfolio management tools. Most Muslim retail investors either used financial advisors who charged premium fees for Shariah compliance expertise, or simply avoided equity markets altogether.

## Product Mechanics

Based on the crawled website and educational content, Amal offers an investing platform specifically designed for Muslim investors with two core capabilities. First, automated compliance screening: Amal filters both individual stocks and funds for Shariah compliance based on the relevant financial metrics (revenue from prohibited activities below threshold, debt ratios within Islamic finance guidelines, interest income within permitted limits). The company describes this as "filter stocks but also, remarkably, funds" — the fund screening capability is specifically highlighted because most screening tools work at the individual stock level and cannot evaluate composite investment products like ETFs for compliance. Second, a curated investment universe: users can set their specific compliance filters once and access a pre-screened universe of compliant investments, eliminating the need for ongoing manual checking.

The halal-investing educational section on the website is substantive: it includes a detailed, independently researched comparison of all available halal ETFs (SPUS, MNZL, HLAL, ISDU, and others) with fee analysis, performance data, holdings breakdowns, and recommendations. It also covers gold investing, real estate, dividend stocks, compliance checkers, and a genocide filter feature (allowing investors to exclude companies involved in specific geopolitical contexts that conflict with their values). This content marketing approach is consistent with a company trying to capture organic search traffic from a community with intense informational needs.

The platform connects to Alpaca and Trading 212 as underlying brokerage infrastructure (mentioned in the educational content), suggesting Amal is built as a compliance and curation layer on top of existing brokerage rails rather than a standalone brokerage.

## Key Wedge and Differentiation

The primary wedge is fund-level Shariah compliance screening. Individual stock screening is available from competitors (Islamicly, Zoya), but screening composite financial products like ETFs requires looking through the fund to evaluate each constituent holding, then aggregating the compliance calculation to the fund level. This is technically more complex and valuable because most retail investors do not want to hold individual stocks — they want diversified funds. Enabling a Muslim investor to evaluate whether SPUS or MNZL or a hybrid portfolio of halal ETFs meets their specific compliance requirements is a meaningfully more useful product than individual stock screening.

The genocide filter feature, which allows investors to exclude companies associated with specific geopolitical controversies, is also distinctive — it addresses a values dimension beyond traditional Shariah compliance that is particularly salient for Muslim investors following events in Gaza and other conflict zones.

## Customer Profile

The target customer is Muslim retail investors, primarily in the US, UK, Canada, and Gulf countries (Bahrain headquarters suggests Gulf access; the educational content depth in English suggests diaspora Muslim focus). The typical user is a 25-45 year old Muslim professional who is financially literate (comfortable with ETFs and index investing as concepts) but uncertain about compliance and frustrated by the lack of purpose-built tools. The platform targets self-directed investors rather than those seeking advisor-mediated wealth management. The buyer and user are the same person in this retail context. The genocide filter content suggests the platform is also attracting politically engaged Muslim users who want more fine-grained ethical screening.

## Business Model and Pricing

Pricing details are not explicitly laid out in a pricing page. The educational content mentions an "Amal Standard price" as a comparison point for ETF expense ratio calculations, suggesting the platform charges a one-time or subscription fee for access to its compliance tools (inference). Given the brokerage-layer-on-top architecture (using Alpaca or Trading 212), Amal likely earns revenue through a combination of: subscription fees for access to the compliance screening and curated investment universe, possible referral fees from brokerage integrations, and potentially take-rates on transactions executed through the platform. A subscription model at $10-30/month would be consistent with the product's value proposition — cheaper than a financial advisor, more valuable than a free screening tool.

## Competitive Landscape

Key competitors include: Islamicly (UK-based, stock and ETF screening, larger established user base), Zoya (US-based, stock screening app, strong design and community), Wahed Invest (US-based, fully managed halal investment portfolios, regulated as a robo-advisor), and for ETF-level exposure, the funds themselves (SPUS managed by SP Funds, HLAL by Wahed). The distinction between Amal and Zoya/Islamicly is the fund-level screening capability and the curated investment universe. The distinction from Wahed Invest is self-directed investing versus managed portfolios — Wahed makes investment decisions for the customer; Amal gives the customer tools to make their own informed decisions. Both approaches serve different user preferences and both can coexist. The genocide filter is a differentiator from all established competitors.

The Bahrain-based headquarters gives Amal potential regulatory access to Gulf Cooperation Council markets where Islamic finance is mainstream and the target customer base is concentrated — a geographic advantage that US-based competitors lack.

## Expansion Path

The natural expansion from retail stock and ETF screening is into more complex asset classes: halal real estate (REITs, direct property investment), sukuk (Islamic bonds), and halal private equity. The educational content already covers gold and real estate, suggesting the team sees these as natural adjacent products. A second expansion is geographic: Gulf markets represent a massive addressable market where Islamic investing is not niche but mainstream, and where average investable assets per capita are significantly higher than the diaspora Muslim demographic in the US and UK. Expanding into certified Shariah advisory services (providing fatwas for institutional clients on new financial products) is a higher-margin professional services business that Amal's content authority in Islamic finance would position it well for.

## What Is Missing from Public Data

Customer count, ARR, and growth trajectory are not publicly disclosed. The specific compliance methodology — which Shariah advisory board or scholarly consensus does Amal rely on for its compliance determinations, and how does it handle differences in scholarly opinion between Hanafi, Maliki, and other madhabs — is not detailed publicly. This matters because the target customer base includes Muslims from different scholarly traditions who may have different compliance thresholds. Regulatory status across different jurisdictions (SEC registration in the US, FCA in the UK, Gulf regulatory frameworks) is not detailed publicly. The specific brokerage integration depth (is Amal just a screening layer, or does it handle order routing and custody?) is not clear from public data.

## Founder Interview Questions

1. What Shariah advisory board or scholarly sources do you rely on for your compliance determinations? How do you handle different scholarly opinions on specific metrics (e.g., different thresholds for permissible debt ratios)?
2. The genocide filter feature is distinctive and politically sensitive. Has it generated any controversy with your user base or potential investors, and do you plan to expand the scope of ethical filters beyond Shariah compliance?
3. You describe fund-level compliance screening as a key differentiator. How do you technically implement this — do you hold the full holdings database of every ETF and run compliance calculations on the constituent stocks?
4. What is your current user count, ARR, and primary customer acquisition channel? Is growth driven by SEO (the educational content), community referrals, or paid acquisition?
5. You are based in Bahrain. What does that mean for your regulatory path — are you licensed as a financial advisor or investment platform in Bahrain, the UK, or the US?
6. Zoya and Islamicly are well-established in the stock screening space. How do you compete for the same user base, and what is your retention advantage?
7. Your educational content is very detailed and high quality. Is this a deliberate SEO strategy, or a community-building strategy, or both — and what is the conversion rate from educational content to registered user?
8. Wahed Invest offers managed halal portfolios as a full robo-advisor. Do you see Wahed as a competitor, a potential partner, or a different market segment?
9. The Gulf markets (Saudi Arabia, UAE, Kuwait) represent a large concentration of Muslim investors with significant assets. What does expansion into GCC look like, and what regulatory requirements do you need to meet?
10. What is the most common objection in the user experience — what do Muslim investors find confusing or frustrating about the compliance screening results, and how do you address that?
