# Needle: We Distilled Gemini Tool Calling into a 26M Model | Cactus

**URL:** https://www.cactuscompute.com/blog/needle
**Description:** An open-source 26M parameter function-calling model that runs at 6000 tok/s prefill and 1200 tok/s decode on consumer devices.

---

## Needle: We Distilled Gemini Tool Calling into a 26M Model

An open-source 26M parameter function-calling model that runs at 6000 tok/s prefill and 1200 tok/s decode on consumer devices.

HN

Henry Ndubuaku

|
May 12, 2026
|
3 min read

### Simple Attention Networks

The entire model is just attention and gating, no MLPs anywhere. Needle is an experimental run for single-shot function calling for consumer devices (phones, watches, glasses...).

We found that the "no FFN" finding generalizes beyond function calling to any task where the model has access to external structured knowledge (RAG, tool use, retrieval-augmented generation). The model doesn't need to memorize facts in FFN weights if the facts are provided in the input.

Full architecture writeup: docs/simple_attention_networks.md.

### Training

Pretrained on 200B tokens across 16 TPU v6e (27 hours)
Post-trained on 2B tokens of synthesized function-calling data (45 minutes)
Dataset synthesized via Gemini with 15 tool categories (timers, messaging, navigation, smart home, etc.)

### Performance

While it beats FunctionGemma-270M, Qwen-0.6B, Granite-350M, LFM2.5-350M on single-shot function calling, those models have more scope/capacity and excel in conversational settings. Small models can be finicky — we encourage you to test on your own tools via the playground and finetune accordingly.

### Quickstart

git clone https://github.com/cactus-compute/needle.git
cd needle && source ./setup
needle playground

Opens a web UI at http://127.0.0.1:7860 where you can test and finetune on your own tools. Weights are auto-downloaded.

### Usage (Python)

from needle import SimpleAttentionNetwork, load_checkpoint, generate, get_tokenizer
params, config = load_checkpoint("checkpoints/needle.pkl")
model = SimpleAttentionNetwork(config)
tokenizer = get_tokenizer()
result = generate(
    model, params, tokenizer,
    query="What's the weather in San Francisco?",
    tools='[{"name":"get_weather","description":"Get current weather for a city.","parameters":{"location":{"type":"string","description":"City name.","required":true}}}]',
    stream=False,
)
print(result)
# [{"name":"get_weather","arguments":{"location":"San Francisco"}}]

### Get the model

Needle is part of our broader work on Cactus, an inference engine built from scratch for mobile, wearables and custom hardware. Everything is MIT licensed.

Weights: huggingface.co/Cactus-Compute/needle
GitHub: github.com/cactus-compute/needle

##### Product

Features
Compare
Pricing
Changelog

##### Company
