
import os, json

base = r"C:/Users/udassag/OneDrive - MSCI Office 365/Desktop/yc/yc_companies"
data_file = r"C:/Users/udassag/OneDrive - MSCI Office 365/Desktop/yc/memo_data_b.json"

with open(data_file, encoding="utf-8") as f:
    memos = json.load(f)

for slug, content in memos.items():
    p = os.path.join(base, slug, "analysis.md")
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Written: {p} ({len(content)} chars)")

print("Done.")
