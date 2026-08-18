import json
import sys

# Read taxonomy
with open('outputs/market_cartography/manufacturing/cartography.json', 'r', encoding='utf-8') as f:
    taxonomy = json.load(f)

# Read corpus
with open('outputs/market_cartography/corpus/manufacturing.json', 'r', encoding='utf-8') as f:
    corpus = json.load(f)

# Extract depth and build taxonomy lookup
depth = taxonomy['depth']  # L1/L2
tax_lookup = {}
for item in taxonomy['taxonomy']:
    l1 = item['l1']
    tax_lookup[l1] = {'definition': item['definition'], 'children': []}
    for child in item.get('children', []):
        l2 = child['l2']
        tax_lookup[l1]['children'].append(l2)

print(f"Taxonomy depth: {depth}")
print(f"L1 categories: {list(tax_lookup.keys())}")
print(f"\nTotal corpus items: {len(corpus)}")
print(f"Processing indices 80-159 (80 companies)")

# Extract batch 1 (indices 80-159)
batch = corpus[80:160]
print(f"Batch size: {len(batch)}")

# Show first few entries
print("\nFirst few entries in batch:")
for i, company in enumerate(batch[:5], start=80):
    print(f"  {i}: {company['slug']}")
    
print("\nLast few entries in batch:")
for i, company in enumerate(batch[-5:], start=155):
    print(f"  {i}: {company['slug']}")
