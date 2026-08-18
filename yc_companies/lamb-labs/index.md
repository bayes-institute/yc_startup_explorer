# Lamb Labs, the World's Fastest A.I.

**URL:** https://lamb-labs.com/#about
**Description:** We make custom chips for AI inference. We post-train any model into a diffusion architecture that decodes in parallel, then build the silicon to match, targeting 20,000+ tokens per second.

---

## The World’s
Fastest A.I.

We make custom chips for AI inference. We post-train any model into a diffusion architecture that decodes in parallel, then build the silicon to match, targeting 20,000+ tokens per second.

Get in touch
Learn more

### Intelligence Per Watt

AI's new bottleneck isn't smarter models, it's compute and power. The core question now is how do we maximise intelligence per watt. Data centers are being built slower than the demand for AI. Neoclouds and enterprises want lower costs, trading firms want to optimise for latency, and at the edge it's worse: robots, AI cameras, wearables and smart homes all want to run bigger models than their power budgets allow. The models keep growing; the power budgets don't. And the hardware and software are not designed for each other.

### The Model And The Chip

Autoregressive models emit one token at a time, so a chip built for them spends most of its energy waiting on memory. We change the model first, then build hardware that matches how it actually computes.

The model

Our post-training technique converts an existing model into a diffusion architecture that decodes tokens in parallel instead of one by one. It runs 2× faster on GPUs you already own, with no loss in quality, and it works on any transformer model, LLMs and VLMs alike.

Available on Hugging Face soon

The chip

We hardcode that architecture into the compute and memory layout, so parallel decoding gets silicon built for it. Target: 20,000+ tokens per second and 63× higher intelligence per watt than a GPU (RTX 6000 Ada).

#### The model

Our post-training technique converts an existing model into a diffusion architecture that decodes tokens in parallel instead of one by one. It runs 2× faster on GPUs you already own, with no loss in quality, and it works on any transformer model, LLMs and VLMs alike.

Available on Hugging Face soon

#### The chip

We hardcode that architecture into the compute and memory layout, so parallel decoding gets silicon built for it. Target: 20,000+ tokens per second and 63× higher intelligence per watt than a GPU (RTX 6000 Ada).

### Four Stages

STAGE 01 · SHIPPED
Diffusion post-training

We convert an existing autoregressive model into a diffusion-based architecture, so it decodes many tokens in parallel rather than one at a time. No new pretraining run, no loss in quality, and 2× faster inference on existing GPUs, before any custom hardware is involved. The method is architecture agnostic: the same conversion applies to vision language models, not just text.

Same model, same GPU: autoregressive decoding on the left, our diffusion conversion on the right.
STAGE 02 · SHIPPED
FPGA accelerator

We compile the model into custom accelerator logic. Our first prototype runs today on an off-the-shelf Kria KV260 board: an 8B-parameter model under 10 W, less power than a lightbulb. This board is the proof that the architecture maps to hardware.

▶
Watch the demo on a Kria KV260 ↗
STAGE 03 · IN PROGRESS
Merino, our own board

Our own accelerator board pairs the FPGA with the extra memory large models actually need. In bring-up now.

Work in progress, currently in production
STAGE 04 · THE ENDGAME
Custom ASICs

Custom silicon for each model, its architecture hard-coded on-chip. Our target: tape out a chip that reaches 20,000+ tokens per second at 63× higher intelligence per watt than today's best AI accelerators. Our RL environment searches chip designs for the best speed and energy per token.

#### Diffusion post-training

We convert an existing autoregressive model into a diffusion-based architecture, so it decodes many tokens in parallel rather than one at a time. No new pretraining run, no loss in quality, and 2× faster inference on existing GPUs, before any custom hardware is involved. The method is architecture agnostic: the same conversion applies to vision language models, not just text.

Same model, same GPU: autoregressive decoding on the left, our diffusion conversion on the right.

#### FPGA accelerator

We compile the model into custom accelerator logic. Our first prototype runs today on an off-the-shelf Kria KV260 board: an 8B-parameter model under 10 W, less power than a lightbulb. This board is the proof that the architecture maps to hardware.

▶
Watch the demo on a Kria KV260 ↗

#### Merino, our own board

Our own accelerator board pairs the FPGA with the extra memory large models actually need. In bring-up now.

Work in progress, currently in production

#### Custom ASICs

Custom silicon for each model, its architecture hard-coded on-chip. Our target: tape out a chip that reaches 20,000+ tokens per second at 63× higher intelligence per watt than today's best AI accelerators. Our RL environment searches chip designs for the best speed and energy per token.

---
## Images

![Lamb Labs accelerator PCB, top view](images/04_board-top.jpg)
![Lamb Labs](images/05_logo.png)
![Lamb Labs](images/06_logo.png)
