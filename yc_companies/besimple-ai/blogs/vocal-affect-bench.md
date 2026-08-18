# Vocal Affect Bench | Besimple AI

**URL:** https://besimple.ai/blogs/vocal-affect-bench
**Description:** A public benchmark measuring whether AI audio models can identify expressed vocal emotion from raw speech — without transcripts or metadata. Seven baselines. Seven emotion classes. Average accuracy: 34.7%.

---

## VocalAffectBench: Can AI Hear How You Feel?

A public, test-only benchmark for evaluating whether AI audio models can identify expressed vocal emotion from raw speech — without transcripts or contextual metadata. Seven baselines. Seven emotion classes. One finding: affect recognition remains brittle.

View Benchmark Page
Open Hugging Face

### Transcripts carry the words. Not the delivery.

A customer who says "that's fine" may be conceding, joking, or signaling frustration. Automatic speech recognition preserves the phrase but strips the vocal delivery that makes the exchange interpretable. Voice agents that apply affect analysis only after transcription measure lexical sentiment — a different question from expressed vocal emotion.

### Audio only. No transcripts. No metadata.

Every baseline receives the raw audio file and a fixed instruction listing the allowed labels. No transcript, no speaker context, no domain hint. For provider endpoints that do not accept prompts, the audio is submitted with default settings and the native labels are mapped to the benchmark set before scoring.

### What VocalAffectBench contains

280 human-recorded English clips from 52 speaker accounts, equally distributed across seven emotion classes. All clips are General American accent, 16 kHz mono WAV, with no noise reduction, normalization, or enhancement.

### Main findings

The leading model reaches 44.3% on a seven-way task. The average across all seven baselines is 34.7%. That is above the 14.3% random baseline, but far from reliable emotion recognition for production use.

Inkling is a post-publication baseline. The paper remains a frozen snapshot of the original six-model release.

### Not all emotions are equally hard.

Neutral is the easiest class by recall at 77.5%, but the hardest by precision at 23.4% — because models over-predict it. Fearful and surprised reach only 14.6% and 13.2% recall. A model that looks useful on a neutral-heavy workload can still fail on the high-salience states that matter most for escalation or intervention.

### The dominant error is predicting neutral.

Across all scored decisions, models output neutral 927 times — 47.3% of all outputs. Of the 1,279 incorrect predictions, 710 collapse to neutral. The largest single confusion is fearful → neutral (138 times), followed by disgusted → neutral (133) and sad → neutral (124).

A conservative neutral prediction can make a voice product miss the affective states that should trigger escalation, empathy, or additional caution.

### Coarser signal, still unsolved.

Some applications only need a positive / neutral / negative signal rather than a seven-way label. Mapping the benchmark to three valence buckets (excluding surprised, whose valence is ambiguous) raises aggregate accuracy to 48.9%. The best model reaches 66.2%. Valence is more tractable than discrete emotion — but it is not solved.

### How baselines are evaluated

#### Raw audio input

The model receives the WAV file and a fixed instruction listing the seven allowed labels. No transcript, metadata, or context is provided.

#### Label mapping

Provider-native labels (e.g. calmness → neutral, anxiety → fearful) are mapped to the benchmark set using the released mapping before scoring.

#### Score and report

Accuracy, per-class precision and recall, confusion counts, and valence accuracy are computed from the mapped predictions and stored in predictions.csv.

### What this benchmark cannot claim

### Dataset and paper

The dataset, baseline predictions, evaluation harness, and documentation are released under the MIT License on Hugging Face. The paper describes the benchmark design, evaluation protocol, baseline setup, and full results.

Open Hugging Face
Read Paper
