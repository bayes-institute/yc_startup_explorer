# Apozy — VC Analyst Investment Memo

**YC Batch:** W17 | **Location:** San Francisco, CA | **Category:** Security / Browser Security / Enterprise Cybersecurity
**Team:** 9 | **Founded:** 2017 | **Website:** https://www.apozy.com
**Data Confidence:** Medium — website crawled with product positioning details; no pricing, customer count, or revenue data publicly available

---

## Industry Reality and Underlying Pain

Phishing attacks are the leading cause of data breaches and the primary initial access vector for ransomware. Despite two decades of email security investment, phishing continues to succeed at scale because it exploits human behavior rather than technical vulnerabilities. An employee receives an email that appears legitimate, clicks a link, and lands on a website that either harvests their credentials, downloads malware, or impersonates a trusted brand. Email gateways filter out a large percentage of malicious emails, but attackers have become sophisticated at bypassing these filters — using legitimate hosting infrastructure, freshly registered domains, and zero-day phishing kits that have no signature match at the time of delivery.

The fundamental problem is that email security tools operate at the moment of delivery (blocking known-bad emails before they reach the inbox), while the actual harm occurs at the moment of click — when an employee interacts with a malicious website. The gap between delivery-time filtering and click-time protection is where most phishing attacks succeed. An email that was clean at delivery time can link to a website that was activated as malicious seconds after the filter passed it. A link to a legitimate website can be compromised after the email lands in the inbox.

Secure web gateways (SWGs) and network proxies attempt to address this by inspecting web traffic as it traverses the network. However, these tools suffer from high false positive rates (blocking legitimate sites) and fundamental performance limitations, and they cannot see into encrypted traffic (HTTPS) without performing SSL inspection, which is operationally complex and often resisted by both employees and privacy advocates. URL reputation databases used by SWGs also suffer from the same latency problem as email filters — a newly registered phishing domain has no reputation and passes all filters until it is observed in the wild.

## Why This Problem Deserves a Company Now

Browser isolation technology has become technically mature and computationally feasible in a way that was not true before 2015. The core concept — rendering dangerous websites in an isolated environment so that malicious code cannot reach the user device — previously required sending all web traffic through remote browser instances in the cloud (Remote Browser Isolation, or RBI). Cloud RBI solutions from companies like Menlo Security, Symantec, and Zscaler suffer from latency problems (the remote rendering adds perceptible delay) and cost problems (the compute required to render every browser session in the cloud is substantial).

Apozy Airlock uses what they call "Native Browser Isolation" — a browser extension-based approach that sandboxes dangerous websites within the local browser rather than in a remote cloud instance. This approach eliminates the latency of remote rendering and dramatically reduces infrastructure cost. The advance that makes this possible is the maturation of browser extension APIs and sandboxing primitives that allow a browser extension to intercept and neutralize malicious content within the local browsing environment rather than requiring a separate rendering infrastructure.

The regulatory and cyber insurance environment has also heightened urgency. Companies pursuing cyber insurance now face requirements to demonstrate endpoint protection, email security, and web security controls. A lightweight browser defense tool that deploys in under a minute and eliminates a major class of phishing attacks addresses a real compliance driver for smaller companies that cannot afford enterprise security stacks.

## What Customers Did Before

Security teams defending against web-based phishing and malware previously relied on a combination of: network-level secure web gateways (Zscaler, Cisco Umbrella, Forcepoint) that proxy web traffic and block known-bad URLs; email security tools (Proofpoint, Mimecast) that filter phishing links before delivery; user security awareness training (KnowBe4, Proofpoint Security Awareness) designed to teach employees to recognize and not click phishing links; and endpoint detection and response (EDR) tools (CrowdStrike, SentinelOne) to detect and remediate post-compromise.

None of these approaches provides protection at the moment of click. The SWG blocks known-bad URLs but misses newly registered phishing domains. Training works on average behavior but fails for targeted spear-phishing and for the moments when an employee is fatigued or distracted. EDR detects compromise after it has already occurred. Apozy Airlock positions at the gap: the moment when an employee clicks a link and before malicious content can execute.

## Product Mechanics

Apozy Airlock is a browser defense platform delivered as a browser extension. The extension installs in seconds (Apozy claims deployment in under a minute) and operates transparently during normal browsing. When a user clicks a link that the system identifies as potentially dangerous, Airlock sandboxes the destination website. The sandboxing creates a "read-only" environment where the user can see the page content but the website cannot execute code, harvest credentials, or download malware to the device.

The system also includes a URL API for programmatic malicious URL detection, which allows integration with existing security tools. The "Visual Threat Database" mentioned on the website suggests Apozy uses visual analysis — comparing the visual appearance of web pages against known brand templates — to identify impersonation attacks (sites that look like Chase Bank, Google, Microsoft, etc.) even when the URL has no reputation history.

The automatic takedown capability for phishing sites impersonating customer brands suggests Apozy provides not just employee protection but brand protection — a second use case that may be served by a different buyer (a brand protection or fraud team rather than an IT security team).

## Key Wedge and Differentiation

The key technical wedge is Native Browser Isolation versus Remote Browser Isolation. By sandboxing within the browser rather than in a cloud rendering farm, Apozy eliminates the latency problem that has limited enterprise adoption of browser isolation broadly. The deployment simplicity — a browser extension versus network proxy configurations or endpoint agents — dramatically lowers the operational bar.

Near-zero false positive rates, cited in the context of academic and analyst recognition, is the most commercially important claim. Security tools that block legitimate sites erode user trust and create help desk overhead that eventually causes organizations to disable the tool. A browser defense layer with near-zero false positives can run at maximum protection without degrading user productivity.

## Customer Profile

The primary buyer is a Chief Information Security Officer, IT Security Manager, or Head of IT at a mid-size company (50-2,000 employees) that faces phishing risk and wants additional protection beyond their email gateway and network security stack. The user is every employee in the organization who browses the web. The brand protection use case may involve a different buyer — a VP of Brand or VP of Fraud at a company whose brand is regularly impersonated in phishing campaigns (banks, retailers, software companies).

At a team size of 9, Apozy is serving a relatively small customer base. The positioning as protecting "the most targeted companies around the world" suggests some enterprise customers but the deployment model (browser extension) is accessible to companies without dedicated security operations teams.

## Business Model and Pricing

Pricing is not publicly disclosed. Browser security tools typically price on a per-seat (per user) annual subscription basis. Enterprise pricing would likely be negotiated based on employee count, with volume discounts. The URL API likely has a separate usage-based pricing model for programmatic integration. Competitive reference pricing from Remote Browser Isolation vendors like Menlo Security suggests the category typically commands $5-15 per user per month for enterprise deployments — Apozy likely prices below this range given the lighter-weight architecture.

## Competitive Landscape

In the browser isolation and web security space, primary competitors include: Menlo Security (cloud Remote Browser Isolation, enterprise-focused, well-funded), Authentic8 Silo (cloud-based isolation, compliance-focused), Island (enterprise browser, more comprehensive endpoint replacement), and Talon Cyber Security (acquired by Palo Alto Networks, enterprise browser approach). Each of these competes on isolation but requires more infrastructure investment and suffers from greater latency than a browser extension approach.

In the URL filtering and web security space, Cisco Umbrella, Zscaler Internet Access, and Cloudflare Gateway compete at the network level. Anti-phishing extensions like Netcraft and PhishTank provide URL reputation checks but lack isolation capability.

The brand protection and phishing takedown market has its own competitors: Bolster (AI-powered brand protection), Memcyco, and PhishLabs address the brand impersonation problem from a detection and takedown angle.

## Expansion Path

The natural expansion from browser extension security is toward a more comprehensive enterprise browser strategy — moving from sandboxing dangerous external sites to providing broader browser security controls: DLP for browser-based data access, session recording for compliance, policy enforcement for approved SaaS applications. This is the direction Island and Talon were pursuing before Talon was acquired. Apozy could expand from a point solution (phishing protection) toward a platform (browser security layer).

The URL API positions Apozy to become a malicious URL intelligence provider consumed by other security tools — similar to how VirusTotal and URLhaus are consumed programmatically by security orchestration platforms. This would create a B2B API revenue stream alongside the direct enterprise SaaS business.

## What Is Missing from Public Data

Pricing is entirely absent. Customer count and revenue figures are not available. The specific browser support (Chrome only, or cross-browser) is not stated on the website. How Native Browser Isolation works technically at the browser extension API level — what browser primitives are used for sandboxing — is not explained publicly. The academic and analyst recognition mentioned is not sourced with specific publication names or dates. Whether Apozy has sought or received SOC 2 certification, which enterprise buyers typically require, is not stated. The team composition at 9 people is not broken down by function.

## Founder Interview Questions

1. What is the specific technical mechanism of Native Browser Isolation — what browser APIs are you using to sandbox malicious content within the browser extension, and how does this differ from Remote Browser Isolation architecturally?
2. How many enterprise customers are you currently serving and what is your ARR, given the 9-person team size and the time since founding in 2017?
3. The "near-zero false positive rate" claim is critically important for enterprise adoption — what is the actual measured false positive rate, and how do you benchmark it against competitors?
4. What browsers and operating systems does Airlock support, and what is your deployment strategy for organizations with diverse device environments including mobile?
5. You mention brand protection and automatic phishing site takedowns — is this a significant second revenue line or primarily a feature that supports the employee protection core product?
6. How do you compare your approach against Island or Talon (pre-acquisition) — the enterprise browser approach is more comprehensive but also more disruptive to deploy. Where do you win and where does the enterprise browser win?
7. Zscaler and Cloudflare Gateway both do URL filtering at the network level — how do you articulate the specific gap they leave that Airlock fills, and do enterprise customers with existing SWG deployments see Apozy as additive or redundant?
8. What is the most common reason a prospect evaluates Airlock but does not buy, and what objection do you hear most frequently?
9. Given that you were founded in 2017 and have 9 employees, what has the growth trajectory looked like and what has constrained faster scaling?
10. The URL API enables programmatic malicious URL detection — who are your API customers and how do you monetize that use case differently from the browser extension product?