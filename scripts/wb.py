import os
out = os.path.join("/c/Users/udassag/OneDrive - MSCI Office 365/Desktop/yc/yc_companies/backdrop", "analysis.md")
lines = []
lines.append("# Backdrop \xe2\x80\x94 VC Analyst Investment Memo\n")
lines.append("\n")
lines.append("**YC Batch:** W23 | **Location:** Seattle, WA | **Category:** AI Agents / Developer Productivity / Enterprise Software\n")
lines.append("**Team:** 2 founders (Akanksha Singh, Caitlin Short) | **Founded:** 2023 | **Website:** https://www.backdropagent.com\n")
lines.append("**Data Confidence:** Low-Medium \xe2\x80\x94 the company has minimal public disclosure; no named customers, no funding announced, no ARR signals, and a team that remains at 2 people as of mid-2026. The Crunchbase slug (\"twig-25f4\") and a Michigan Engineering news article about \"finance tech to entertainment\" suggest a possible prior company or product pivot not explained in current public materials. All commercial assessments below are inference unless labeled otherwise.\n")
lines.append("\n---\n\n")
with open(out, "w", encoding="utf-8") as f:
    f.writelines(lines)
print("Header written")
