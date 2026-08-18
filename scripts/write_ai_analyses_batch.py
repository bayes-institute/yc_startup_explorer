#!/usr/bin/env python3
"""
Generate VC analyst investment memos for YC AI companies that lack analysis.md.
Uses Anthropic Batch API for 50% cost savings. Reads local crawled content.

Usage:
    python write_ai_analyses_batch.py           # Submit batch + poll until done
    python write_ai_analyses_batch.py --submit  # Submit only, print batch ID
    python write_ai_analyses_batch.py --poll <batch_id>  # Poll existing batch
    python write_ai_analyses_batch.py --write <batch_id> # Write results from completed batch
"""

import os
import sys
import json
import time
import yaml
import glob
import argparse
from pathlib import Path

try:
    import anthropic
    from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
    from anthropic.types.messages.batch_create_params import Request
except ImportError:
    print("ERROR: anthropic library not installed. Run: pip install anthropic")
    sys.exit(1)

# ─── Configuration ────────────────────────────────────────────────────────────
YC_DIR        = Path(__file__).parent / "yc_companies"
PROGRESS_FILE = Path(__file__).parent / "ai_batch_progress.json"
LOG_FILE      = Path(__file__).parent / "ai_analysis_log.txt"
MODEL         = "claude-sonnet-5"      # Change to "claude-haiku-4-5" to reduce cost
MAX_TOKENS    = 8000                   # Per-analysis token budget
BATCH_SIZE    = 100_000               # Anthropic max (we have 1,310)
POLL_INTERVAL = 60                     # Seconds between poll checks
# ──────────────────────────────────────────────────────────────────────────────

ANALYSIS_PROMPT = """You are a sharp VC analyst and founder-interviewer. Write a comprehensive investment memo for this YC company based ONLY on the public information provided below (website, product pages, company profile, etc.). Do not guess or hallucinate. If information is missing, say so explicitly.

Your goal: explain this company the way a thoughtful founder would explain it to a smart business graduate—specific, grounded, and analytical. Start with the industry reality, then explain the product as the answer to that pain, then explain the business model and strategy.

FORMAT YOUR ANALYSIS EXACTLY AS FOLLOWS (use these exact markdown headings):

# {COMPANY_NAME} — VC Analyst Investment Memo

**YC Batch:** {BATCH} | **Location:** {LOCATION} | **Category:** {CATEGORY}
**Team:** {TEAM_INFO} | **Founded:** {FOUNDED} | **Website:** {WEBSITE}
**Data Confidence:** {HIGH/MEDIUM/LOW} — {brief reason}

---

## Industry Reality and Underlying Pain

[3-5 paragraphs. Explain the market and what is structurally broken. What is the underlying pain? How frequent or painful is it? What makes it worse in this geography/market? Why does this problem deserve a company?]

## Why This Problem Deserves a Company Now

[1-2 paragraphs. What has changed recently (technology, regulation, behavior shift) that makes this the right time to build this? Why wasn't this solved before?]

## What Customers Did Before

[1-2 paragraphs. What workarounds, legacy tools, or manual processes did customers use before this product existed? What were the costs and failure modes of those approaches?]

## Product Mechanics

[2-4 paragraphs. How does the product actually work, in practical terms? What workflow does it replace or improve? What is the product insight? Be specific about features, integrations, and how a customer actually uses it day-to-day.]

## Key Wedge and Differentiation

[2-3 paragraphs. What is the key insight, feature, or wedge that makes this product meaningfully different? What makes it hard to copy? What is the defensible moat or initial advantage?]

## Customer Profile

[1-2 paragraphs. Who is the target customer? Who is the buyer, and who is the user (may differ)? What size company, what role, what pain intensity?]

## Business Model and Pricing

[1-2 paragraphs. How does the company make money? Is it B2B, B2C, or hybrid? What is the pricing model (SaaS, usage-based, per-seat, marketplace fee)? If pricing is public, state it. If inferred, label it as inference.]

## Competitive Landscape

[1-2 paragraphs. Who are the main competitors (incumbents, alternatives, other startups)? How does this product position against them? What category does it sit in?]

## Expansion Path

[1 paragraph. What is the natural expansion from the initial wedge? What adjacent markets or products could this company move into over time?]

## What Is Missing from Public Data

[1 paragraph. List specifically what information is not available publicly—ARR, customer count, pricing, technical details—so a reader knows what due diligence questions remain.]

## Founder Interview Questions

[Write 8-10 sharp, specific questions you would ask the founders if interviewing them publicly. After each question, write a realistic founder answer based on what is known publicly. Format as:

1. [QUESTION]

*Founder answer:* [ANSWER based on public info, or "Insufficient public data to simulate a credible answer" if data is too thin]*

Use this format for all 8-10 questions.]

---

COMPANY DATA:
{COMPANY_DATA}
"""


def log(msg: str) -> None:
    print(msg)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(msg + "\n")


def get_companies_needing_analysis() -> list[str]:
    slugs = []
    for dir_path in sorted(YC_DIR.iterdir()):
        if not dir_path.is_dir():
            continue
        yaml_path = dir_path / "company.yaml"
        analysis_path = dir_path / "analysis.md"
        if not yaml_path.exists() or analysis_path.exists():
            continue
        try:
            with open(yaml_path, encoding="utf-8") as f:
                data = yaml.safe_load(f)
            if not isinstance(data, dict):
                continue
            industries = [str(i).lower() for i in (data.get("industries") or [])]
            if any(i in ("ai", "artificial intelligence") for i in industries):
                slugs.append(dir_path.name)
        except Exception:
            continue
    return slugs


def read_company_content(slug: str) -> str:
    """Read all available scraped content for a company."""
    dir_path = YC_DIR / slug
    parts = []

    # company.yaml always first
    yaml_path = dir_path / "company.yaml"
    if yaml_path.exists():
        with open(yaml_path, encoding="utf-8", errors="replace") as f:
            parts.append(f"=== COMPANY PROFILE (company.yaml) ===\n{f.read()}")

    # Priority order for markdown files
    priority_files = [
        "index.md", "about.md", "pricing.md", "products.md",
        "blog.md", "docs.md", "careers.md", "news.md", "showcase.md",
    ]
    seen = set(priority_files)

    for fname in priority_files:
        fpath = dir_path / fname
        if fpath.exists():
            try:
                with open(fpath, encoding="utf-8", errors="replace") as f:
                    text = f.read().strip()
                if text:
                    # Cap each file to avoid token overflow
                    parts.append(f"=== {fname.upper()} ===\n{text[:6000]}")
            except Exception:
                pass

    # Any other .md files not in priority list
    for fpath in sorted(dir_path.glob("*.md")):
        if fpath.name not in seen and fpath.name not in ("analysis.md", "crawl_summary.yaml"):
            seen.add(fpath.name)
            try:
                with open(fpath, encoding="utf-8", errors="replace") as f:
                    text = f.read().strip()
                if text:
                    parts.append(f"=== {fpath.name.upper()} ===\n{text[:4000]}")
            except Exception:
                pass

    return "\n\n".join(parts)[:30000]  # global cap per company


def build_prompt(slug: str, content: str) -> str:
    """Build the analysis prompt for a company."""
    return ANALYSIS_PROMPT.replace("{COMPANY_DATA}", content).replace(
        "\n{COMPANY_NAME}", f"\n{slug}"  # fallback if model needs to fill
    )


def submit_batch(client: anthropic.Anthropic, slugs: list[str]) -> str:
    """Submit all companies to the Batch API. Returns batch ID."""
    log(f"Building {len(slugs)} batch requests...")
    requests = []

    for slug in slugs:
        content = read_company_content(slug)
        if not content.strip():
            log(f"  SKIP {slug}: no content available")
            continue
        prompt = build_prompt(slug, content)
        requests.append(
            Request(
                custom_id=slug,
                params=MessageCreateParamsNonStreaming(
                    model=MODEL,
                    max_tokens=MAX_TOKENS,
                    messages=[{"role": "user", "content": prompt}],
                    system=(
                        "You are a senior VC analyst at a top-tier firm. "
                        "Write detailed, specific, evidence-based investment memos. "
                        "Use only the public data provided. Label inferences clearly. "
                        "Be analytical, not promotional."
                    ),
                ),
            )
        )

    log(f"Submitting batch of {len(requests)} requests to Anthropic...")
    batch = client.messages.batches.create(requests=requests)
    log(f"Batch submitted: {batch.id}")
    log(f"Status: {batch.processing_status}")

    # Save progress
    progress = {"batch_id": batch.id, "slugs": slugs, "submitted_at": time.time()}
    with open(PROGRESS_FILE, "w") as f:
        json.dump(progress, f, indent=2)
    log(f"Progress saved to {PROGRESS_FILE}")

    return batch.id


def poll_batch(client: anthropic.Anthropic, batch_id: str) -> bool:
    """Poll until batch completes. Returns True when done."""
    log(f"Polling batch {batch_id}...")
    while True:
        batch = client.messages.batches.retrieve(batch_id)
        counts = batch.request_counts
        log(
            f"  [{time.strftime('%H:%M:%S')}] {batch.processing_status} — "
            f"processing={counts.processing} succeeded={counts.succeeded} "
            f"errored={counts.errored} canceled={counts.canceled} expired={counts.expired}"
        )
        if batch.processing_status == "ended":
            return True
        time.sleep(POLL_INTERVAL)


def write_results(client: anthropic.Anthropic, batch_id: str) -> tuple[int, int]:
    """Fetch batch results and write analysis.md files. Returns (written, errors)."""
    log(f"Fetching results for batch {batch_id}...")
    written = 0
    errors = 0

    for result in client.messages.batches.results(batch_id):
        slug = result.custom_id
        dir_path = YC_DIR / slug

        if not dir_path.exists():
            log(f"  SKIP {slug}: directory not found")
            continue

        if result.result.type == "succeeded":
            msg = result.result.message
            text = next((b.text for b in msg.content if b.type == "text"), "")
            if text.strip():
                out_path = dir_path / "analysis.md"
                with open(out_path, "w", encoding="utf-8") as f:
                    f.write(text.strip() + "\n")
                written += 1
                if written % 50 == 0:
                    log(f"  Written {written} analyses so far...")
            else:
                log(f"  WARN {slug}: succeeded but empty response")
                errors += 1
        elif result.result.type == "errored":
            err = result.result.error
            log(f"  ERROR {slug}: {err.type} — retryable={getattr(err, 'is_retryable', '?')}")
            errors += 1
        elif result.result.type in ("canceled", "expired"):
            log(f"  {result.result.type.upper()} {slug}")
            errors += 1

    return written, errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--submit", action="store_true", help="Submit batch only")
    parser.add_argument("--poll", metavar="BATCH_ID", help="Poll existing batch")
    parser.add_argument("--write", metavar="BATCH_ID", help="Write results from completed batch")
    args = parser.parse_args()

    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env

    if args.write:
        written, errors = write_results(client, args.write)
        log(f"\nDone. Written={written} Errors={errors}")
        return

    if args.poll:
        poll_batch(client, args.poll)
        written, errors = write_results(client, args.poll)
        log(f"\nDone. Written={written} Errors={errors}")
        return

    # Default: submit + poll + write
    log(f"\n{'='*60}")
    log(f"YC AI Company Analysis Batch — {time.strftime('%Y-%m-%d %H:%M:%S')}")
    log(f"Model: {MODEL} | Max tokens per analysis: {MAX_TOKENS}")
    log(f"{'='*60}\n")

    # Check for existing progress
    if PROGRESS_FILE.exists() and not args.submit:
        with open(PROGRESS_FILE) as f:
            progress = json.load(f)
        batch_id = progress.get("batch_id")
        log(f"Found existing batch: {batch_id}")
        log("Resuming poll... (delete ai_batch_progress.json to start fresh)")
    else:
        slugs = get_companies_needing_analysis()
        log(f"Found {len(slugs)} AI companies needing analysis")
        if not slugs:
            log("Nothing to do!")
            return
        batch_id = submit_batch(client, slugs)

    if not args.submit:
        poll_batch(client, batch_id)
        written, errors = write_results(client, batch_id)
        log(f"\n{'='*60}")
        log(f"COMPLETE — Written: {written} | Errors: {errors}")
        log(f"{'='*60}")

        # Clean up progress file on success
        if errors == 0 and PROGRESS_FILE.exists():
            PROGRESS_FILE.unlink()


if __name__ == "__main__":
    main()
