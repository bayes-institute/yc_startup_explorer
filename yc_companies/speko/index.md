# The router for voice models | Speko

**URL:** https://speko.ai/
**Description:** One API key for speech-to-text, LLM and text-to-speech. Measured language by language, then routed on the result. 46 of 50 models routable today.

---

## Hero

Backed by Y Combinator
OpenRouter for Voice

We measure the models language by language, then route on the result.

Get API key
Explore models
Latency
Balanced
Quality
Cost
English
Arabic
French
German
Hindi
Norwegian
Spanish
Tamil
Telugu
Benchmarks
STT	
Universal-3.5 Pro
AssemblyAI
	2.0%	66ms
LLM	
Claude Haiku 4.5
Anthropic
	100%	532ms
TTS	
aura-2
Deepgram
	1584	125ms
50+
Providers
150+
Models
10

## OpenRouter for Voice

## Point an agent at it

## Agents Platform

## Describe it

## Talk to it

## Ship it

We measure the models language by language, then route on the result.

The route is decided when your session opens, not while you speak. Auth runs once at the socket upgrade, upstream HTTP connections come pre-warmed from a pool, and usage is recorded after the response - no routing, auth, or metering work rides the stream.

Word Error Rate on FLEURS read English (n=50), batch API. Read speech, not studio-clean audio. Lower is better. Measured and published at https://benchmarks.speko.ai/stt.

End-of-speech to final transcript, p50 (us-east4, n=30). Whisker spans p50->p90. Measured and published at https://benchmarks.speko.ai/stt.

Weighted, speed-first: TTFT 50%, task 25%, dead-air 15%, fabrication 10%. Higher is better. Measured and published at https://benchmarks.speko.ai/llm.

Time-to-first-token, p50 (us-east4). Whisker spans p50->p90. Measured and published at https://benchmarks.speko.ai/llm.

Arena Elo from blind human A/B votes on phone-agent lines; field mean 1500, higher = preferred. Measured and published at https://benchmarks.speko.ai/tts.

Time to first audio, p50 (n=30, us-east4, sequential). Lower is better. Row caption spans p50-p90. Measured and published at https://benchmarks.speko.ai/tts.

Completion x capability (action weighted), mean over 6 concierge scenarios, n=3. Measured and published at https://benchmarks.speko.ai/s2s.

End-of-speech to first audio, p50, us-east4 (reused from 2026-07-08). Measured and published at https://benchmarks.speko.ai/s2s.

How the router, runtime, and model providers fit together

Say what the agent should do in plain English, and pick a voice.

Call it in the browser from the console, before it answers anyone else.

Give it a phone number, and every call comes back with its transcript.

Compare voice agent platforms, runtimes and model routers, or trace your stack with the voice agent latency measurement framework.
