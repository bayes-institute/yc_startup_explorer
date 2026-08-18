# Investment Memo: Melder

**Batch:** F24 | **Stage:** Active | **Location:** New York City, NY | **Team:** 2 | **Founded:** 2024

---

## 1. Industry Reality and Underlying Pain

Microsoft Excel is used by an estimated 750 million to 1.2 billion people globally, making it arguably the most widely deployed business software application in history. Despite its ubiquity, Excel remains fundamentally a tool for people who can write formulas, understand data structures, and know how to build models. For the hundreds of millions of business users who are not power users, Excel is a source of daily friction: they cannot write VLOOKUP without Googling it, they struggle to clean inconsistent data, and they cannot extract information from documents without manual copy-paste.

At the same time, the explosion of unstructured data in business workflows, including PDFs, contracts, research reports, sales call transcripts, and competitor websites, has created a new category of problem that Excel was never designed to solve. Analysts spending hours extracting data from documents into spreadsheets, finance teams manually processing data room documents, procurement teams reviewing contract terms one by one: these are high-value business workflows that are essentially manual data transformation problems, and they sit squarely in the Excel-adjacent space where knowledge workers already live.

The pain is acute and specific: businesses have unstructured data and they have Excel; they lack a bridge between the two that does not require custom engineering.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge to make 2024 the right moment for an AI Excel add-in:

First, LLM APIs are now capable enough and cheap enough to run document understanding, extraction, and text generation inside a spreadsheet cell economically. Two years ago, the economics of running GPT-class inference per formula cell would have been prohibitive for enterprise use.

Second, Microsoft has moved slowly. Copilot for Microsoft 365 is a general-purpose AI overlay, not a deep Excel-native product. It does not allow users to write custom AI formulas, drop documents into cells, or build automation workflows inside Excel. The gap between what Copilot promises and what Excel power users actually need is where Melder operates.

Third, the distribution path is clear and proven. Excel add-ins distribute through the Microsoft Office Add-ins marketplace, have an established procurement pattern in enterprise IT, and face lower trust barriers than standalone AI tools because they operate inside software the organization already uses and controls.

---

## 3. What Customers Did Before

Before Melder, Excel users dealing with unstructured data and complex analysis had several unsatisfying options:

- Manual extraction: Analysts read PDFs, copy relevant data, paste into spreadsheets. Standard practice for diligence, contract review, and research. Extremely time-consuming and error-prone.
- Python/Pandas scripts: Capable but requires programming skills most business users do not have, and produces outputs that disconnect from the Excel workflow.
- Standalone AI tools (ChatGPT, Claude): Users switch applications, paste document content, get text output, then manually bring data back into Excel. High friction, no traceability.
- RPA tools (UiPath, Automation Anywhere): Expensive, complex to configure, built for IT departments not individual analysts.
- Power Query: Powerful for structured data transformation, but does not handle unstructured text extraction from documents.

None of these approaches put AI directly in the cell, in the formula, in the workflow.

---

## 4. Product Mechanics

Melder is an Excel add-in with three core capabilities:

File-to-Sheet: Users drop PDFs and other documents directly into cells. The document becomes a referenceable object within the spreadsheet.

AI-Powered Functions: Custom formula syntax like =GEN() and =EXTRACT() that run LLM inference on cell contents or referenced documents. A user can write =EXTRACT(A2, "key contract terms") to pull specific information from a PDF loaded in cell A2.

Chat Assistant: A sidebar AI assistant that helps build formulas, answer questions about data, and automate tasks within the workbook context.

The product creates a direct bridge between unstructured data and the structured grid logic of a spreadsheet, without requiring any coding. The formula interface is the key UX insight: Excel users already think in formulas, so =GEN() and =EXTRACT() are immediately intuitive as a paradigm.

Use cases highlighted: investment diligence (extracting insights from data rooms), contract review (identifying key terms), market research (pulling information from competitor websites), and transcript synthesis.

---

## 5. Key Wedge and Differentiation

The wedge is native Excel integration for a category (AI document analysis) that currently forces users out of their workflow. When the alternative to Melder is copying and pasting into ChatGPT and then copying results back into Excel, the friction differential is immediately tangible.

The formula paradigm is the key design decision. Rather than building a separate AI product with an Excel export, Melder puts AI inside the formula language that 750 million people already use. This means no learning curve for the core interaction, and it means Melder outputs are natively embeddable in Excel models, charts, and other formulas.

Founder fit: Ashwin Dharne (ex-Google security and cloud conversational AI) provides technical credibility; Philip Brewer (ex-Bain consultant) brings direct insight into the analyst workflow that is Melder primary use case.

---

## 6. Customer Profile

Primary customer: business analysts, finance professionals, consultants, and operations teams who work in Excel daily and regularly need to process documents, extract data, or handle unstructured inputs. These are not necessarily technical users; they are knowledge workers for whom Excel is the primary data workspace.

More specifically:
- Investment analysts doing diligence on data rooms (private equity, venture, credit)
- Consultants synthesizing research, interview transcripts, and reports
- Sales ops and revenue teams processing CRM data and call summaries
- Procurement and legal teams reviewing contracts at scale

The enterprise decision-maker is IT/finance leadership who controls software procurement. The add-in model is familiar to enterprise IT and avoids the security review friction of standalone SaaS tools because Melder operates within Microsoft existing security envelope.

---

## 7. Business Model and Pricing

Not publicly disclosed in detail. The standard model for Excel add-ins is per-seat subscription, often with tiered pricing based on usage volume (AI inference calls per month or per user). Enterprise plans typically add SSO, admin controls, and volume discounts.

Given that Melder core value is AI inference per formula call, the natural pricing levers are:
- Per-seat license (SaaS subscription)
- Usage-based component (per AI call or per document processed)
- Team/enterprise tier with admin controls

The Microsoft 365 add-in ecosystem provides a built-in distribution and payment mechanism, reducing go-to-market friction for initial adoption. Enterprise procurement typically follows after bottom-up individual adoption.

---

## 8. Competitive Landscape

- Microsoft Copilot for Excel: The most significant potential threat. Microsoft is building AI into Excel natively. However, Copilot currently focuses on general assistance (explaining formulas, creating charts) rather than custom formula syntax, document ingestion, or automation workflows. Melder operates in a more specific and deeper layer than Copilot currently reaches.
- Numerous Excel AI add-ins: The add-in ecosystem has many small competitors adding AI formula capabilities. Differentiation comes from depth of document handling, formula design, and enterprise features.
- Notion AI, Coda AI: Collaborative document platforms with AI built in. Not Excel; target a different workflow preference, though competes for the unstructured-to-structured use case.
- Custom LLM wrappers: Technically sophisticated users can replicate Melder with OpenAI API calls and Python. Melder value is packaging this for non-technical users.

The key risk is Microsoft closing the gap with native Copilot capabilities. The key defense is moving faster, going deeper on document workflows, and building network effects through enterprise adoption before Microsoft catches up in this specific functionality layer.

---

## 9. Expansion Path

Near-term: Deepen enterprise features, add team collaboration (shared formula libraries, shared document ingestion), and expand the formula vocabulary beyond =GEN() and =EXTRACT(). Web scraping integration (pulling from competitor URLs) is already highlighted as a use case.

Medium-term: Industry-specific templates and workflows. PE/VC firms doing diligence have specific extraction patterns; law firms reviewing contracts have specific term libraries. Vertical depth creates stickiness and pricing power.

Long-term: Expand beyond Excel to Google Sheets (the consumer/SMB alternative), and potentially to other Office productivity surfaces (Word, PowerPoint for presentation automation from data).

Platform play: Become the AI formula standard for spreadsheets, enabling third-party developers to build on Melder document-understanding API layer.

---

## 10. What Is Missing from Public Data

- User metrics: No disclosed active users, installs, or enterprise accounts.
- Revenue: No ARR or pricing disclosed publicly.
- Microsoft Copilot competitive positioning: How the founders think about the roadmap risk of Microsoft building the same functionality natively.
- Accuracy and reliability of AI extractions: What is the error rate on document extraction? This is the key quality metric that drives enterprise trust.
- Data privacy architecture: How are customer documents handled? Where does document processing occur? This is the primary enterprise procurement question.
- Usage patterns: Are users using Melder for one-off analysis or building repeatable automation workflows? The latter implies much higher retention.

---

## 11. Founder Interview Questions

1. Microsoft is building Copilot for Excel natively. What specific functionality are you building that Microsoft will not be able to replicate in 12-24 months given their pace of Copilot development?

2. What are your current install numbers, monthly active users, and enterprise account count, and what does week-over-week growth look like?

3. What is the accuracy rate on AI extraction tasks in your current user base, and how are you handling cases where the LLM extracts incorrect or hallucinated values from documents?

4. How does your data privacy and security architecture work? Where does document processing occur, and what is your answer when an enterprise security team asks about PII handling for sensitive documents?

5. Your use cases span diligence, contract review, market research, and transcript synthesis. Which use case has the highest engagement and retention, and which is driving the most word-of-mouth growth?

6. Philip Brewer background as a Bain consultant is directly relevant to your primary use case. Are you seeing strong adoption in consulting, PE, or finance firms specifically? What does the typical sales cycle look like for an enterprise account?

7. What is the average revenue per user today, and what are the unit economics on AI inference costs per active user? At what usage level does a user become unprofitable at current pricing?

8. Are you considering Google Sheets as an expansion target, and what would the technical and go-to-market strategy be for that platform?

9. The formula paradigm (=GEN(), =EXTRACT()) is intuitive for Excel users. What other formula primitives are you building or planning, and how do you decide which LLM capabilities to surface as formulas?

10. Beyond add-in marketplace distribution, what is your enterprise sales motion? Do you have any inbound from IT decision-makers, or is adoption purely bottom-up from individual analysts?
