# Voice Code Bench | Besimple AI

**URL:** https://besimple.ai/blogs/voice-code-bench
**Description:** A benchmark report on how speech-to-text systems handle exact structured values such as emails, command-line flags, file paths, URLs, account IDs, dates, and measurements.

---

## Voice Code Bench: Exact Tokens in Speech-to-Text

A report on how speech-to-text systems handle exact structured values in English workplace speech, from emails and URLs to command-line flags, file paths, account identifiers, dates, and measurements.

View Benchmark Page
Open Hugging Face

### Structured tokens are easy to corrupt.

WER measures transcript similarity. Production voice interfaces need something stricter: the exact email, command, account identifier, URL, date, file path, dollar amount, product code, or measurement a downstream system must act on.

### WER does not measure exact-token success.

Traditional WER treats all words as part of the same transcript surface. Production systems do not. A single wrong character in an email, CLI flag, file path, URL, account identifier, product code, or measurement can route the wrong ticket, fail an account lookup, or trigger the wrong command.

### What Voice Code Bench measures

Voice Code Bench is intentionally narrower than universal audio suites. It asks one product-critical question: did the transcript preserve every structured entity a downstream workflow needs?

### Main findings

Deepgram Nova-3 leads TSR. AssemblyAI Universal-3 Pro has the lowest WER. ElevenLabs Scribe v2 leads CTEM, which is the benchmark's core point: general transcript quality, entity-level recovery, and complete task success are related but not interchangeable.

### How to read TSR, CTEM, and WER

TSR is strict because real workflows are strict: one missed entity can invalidate the recording. CTEM shows the global exact-match rate across entities, while WER remains a supporting diagnostic for transcript quality.

### Why this benchmark exists

Broad voice benchmarks measure general capability. Voice Code Bench is narrower on purpose: it isolates exact structured-token recovery, the failure mode that matters when speech becomes software input.

### Common transcription failures

The purpose is not only to rank STT providers. It is to make the recurring failure patterns visible enough for product and research teams to fix.

### Dataset documentation requirements

Good benchmark documentation is not decorative. It should make scale, schema, metadata, risks, and scoring rules obvious before someone downloads the data or cites the result.

### Where exact token recovery matters

Voice coding, support operations, CRM dictation, technical education, finance, healthcare, and legal workflows all depend on exact structured speech.

### Current limitations

### Planned extensions

The benchmark should grow in entity types, model coverage, speaker/environment diversity, and auditable slice reporting while preserving the exact-token focus.

### Benchmark dashboard

The benchmark page carries the full leaderboard, heatmap, dataset composition, speaker metadata, audio quality, scoring protocol, and reproducibility details.

View Benchmark Dashboard
Open Hugging Face
