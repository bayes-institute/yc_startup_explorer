
import os
base = "C:/Users/udassag/OneDrive - MSCI Office 365/Desktop/yc/yc_companies"
print("Writer script starting...")
print("base:", base)
for slug in ["shofo","shortbread","shortloop","sid","sieve"]:
    path = os.path.join(base, slug, "analysis.md")
    print(f"Would write to: {path}")
