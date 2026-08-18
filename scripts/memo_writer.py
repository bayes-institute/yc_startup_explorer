import os

base = r"C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies"

memos = {}

# vibeflow placeholder
memos["vibeflow"] = "VIBEFLOW_PLACEHOLDER"

for slug, content in memos.items():
    path = os.path.join(base, slug, "analysis.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Written: {path}")

print("Done")
