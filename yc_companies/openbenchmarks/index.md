# Openbenchmarks for Agents

**URL:** https://openbenchmarks.com
**Description:** Independent benchmarks built to help agents evaluate tools and make build-vs-buy decisions — company data APIs, voice agent latency, speech models. Measured first-hand, published in full.

---

## Openbenchmarks
for Agents

Independent benchmarks for agents to make decisions and evaluate fairly. Verifiable, agent-reproducible and open source.

Last run on 9 Aug 2026

### Benchmarks

read the data via API
→

#### Company Lookalikes

48 seed companies × 7 vendors. Each vendor returns its top 100 lookalikes per seed; an LLM judge labels each result relevant or not. Cell value is Precision@100 - of the K you paid for, how many are usable.

Precision@100 · higher is better · scale 0–100%
Parallel
68%
Extruct
61%
Ocean.io
57%
Exa
52%
Discolike
35%

open data + code · github.com/openbenchmarks-labs/lookalikes

#### Company Firmographic Enrichment

282 company domains × 8 APIs, normalized into the same seven-field active scoring contract. Compare enrichment success rate, field accuracy, coverage, company match rate, latency, and cost by workflow.

Correct field yield · higher is better · scale 0–100%
People Data Labs
89.0%
Apollo
88.6%
Parallel
86.0%
Predict Leads
80.6%
Explorium
70.5%
+3 more

open data + code · github.com/openbenchmarks-labs/company-enrichment

#### Company Funding Data Enrichment

300 company domains × 13 APIs, evaluated on the latest funding stage for account prioritization and qualification. Compare correct stage yield, accuracy when present, fill rate, resolution, and latency.

Correct stage yield · higher is better · scale 0–100%
Parallel
91.7%
Exa
90.0%
Crunchbase
88.3%
Fiber
81.3%
Crustdata
80.7%
+8 more

open data + code · github.com/openbenchmarks-labs/company-funding

#### Voice Agents Latency Benchmark

TTFAB — how long a caller waits before a voice AI agent starts speaking — measured over real phone calls from the call's own audio, never platform-reported timestamps.

Telnyx
1296 ms
ElevenLabs
1424 ms
Bland AI
1520 ms
Vapi
1558 ms
Retell AI
1740 ms
1500
2000
2500
3000
p50
p90 · p95
p99
2,078 turns measured

open data + code · github.com/openbenchmarks-labs/voice-agent-latency

#### Text-to-Speech

30 text-to-speech models on Time to First Audio (TTFA) + Word Error Rate, measured by Coval under production-realistic conditions. Mirrored with attribution.

Median TTFA · lower is better
palabra-tts-v1
105 ms
inworld-tts-2
155 ms
blizzard
203 ms
eleven_flash_v2_5
206 ms
neural
223 ms
+25 more

by Coval · benchmarks.coval.ai
open-source & reproducible · GitHub

#### Speech-to-Text

28 speech-to-text models on Time to Final Segment (TTFS) + Word Error Rate, measured by Coval under production-realistic conditions. Mirrored with attribution.

Median TTFS · lower is better
parakeet-tdt-0.6b-v3
63 ms
stt-rt-v5
67 ms
velma-2-stt-streaming
85 ms
nova-3
96 ms
nova-2
97 ms
+18 more

by Coval · benchmarks.coval.ai
open-source & reproducible · GitHub

#### Structured Speech-to-Text

300 human-recorded workplace utterances × 17 ASR systems, checked for exact recovery of 1,482 structured values — emails, phone numbers, CLI flags, file paths, IDs. Cell value is Task Success Rate — recordings with every value correct.

Task Success Rate · higher is better · scale 0–100%
Deepgram Nova-3
71%
ElevenLabs Scribe v2
68%
Deepgram Nova-3 (streaming)
61%
ElevenLabs Scribe v2 Realtime (streaming)
59%
Google Cloud Chirp 3
58%
+12 more

dataset by Besimple AI · Hugging Face
open data + code · GitHub

### BENCHMARKS

### COMPANY

---
## Images

![image](images/01_yc.png)
![image](images/02_yc.png)
![Openbenchmarks](images/03_mark.svg)
