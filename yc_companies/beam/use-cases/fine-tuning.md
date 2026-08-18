# Fine-tune LLMs on Serverless GPUs | Beam

**URL:** https://www.beam.cloud/use-cases/fine-tuning
**Description:** Run LoRA and QLoRA fine-tuning jobs on H100s. Per-second billing, persistent volumes for weights, and zero infrastructure to manage.

---

## Fine-tune models on GPUs

Fine-tune LLMs and diffusion models on serverless H100s without touching infrastructure. Decorate your training function, run the file, and Beam handles the GPUs, storage, and scaling.

Get started
Read the docs ⟶

### Fine-tuning without wrangling GPUs

Beam runs the compute, just bring your code. LoRA, QLoRA, and more with zero infrastructure to manage.

#### GPUs on-demand

Grab a B300 the moment you kick off a run and release it the second training ends.

#### Runs like local Python

Decorate your training function and call .remote(). Beam syncs your working directory and streams logs back to your shell.

#### Volumes for weights & datasets

Persistent storage volumes hold model weights, datasets, and checkpoints between runs. Storage is included, free of charge.

#### Secrets for gated models

Store your Hugging Face token once and pull gated models like Llama and Gemma directly inside the container.

#### No timeouts

Run tasks as long as you need to.

#### Train and deploy, all in one platform

Serve your fine-tuned weights on a managed inference endpoint.

### Launch a training job

#### Upload weights and data to a volume

Create a volume and download your base model and dataset.

#### Run training with one decorator

Wrap your training loop in @function, declare the GPU inline, and run the file. Beam streams logs to your terminal.

#### Serve the result

Point an endpoint at the fine-tuned weights in the same volume and deploy it as an autoscaling API.

### Frequently asked questions

### Related use cases

TRAINING & FINE-TUNING
Run GPU training jobs on-demand

Start training runs on cloud GPUs from Python — pay only while they run.

INFERENCE
Deploy open-source LLMs

Serve open-source LLMs behind an autoscaling, OpenAI-compatible API.

INFERENCE
Run Stable Diffusion and Flux as an API

Host SDXL, Flux, and custom checkpoints behind an autoscaling API.

#### Run GPU training jobs on-demand

Start training runs on cloud GPUs from Python — pay only while they run.

#### Deploy open-source LLMs

Serve open-source LLMs behind an autoscaling, OpenAI-compatible API.

#### Run Stable Diffusion and Flux as an API

Host SDXL, Flux, and custom checkpoints behind an autoscaling API.

### Start shipping on infra
you won’t outgrow.

Run sandboxes and GPU workloads on your cloud, and scale out to ours when you need to. No infra to manage.

Start Building
Read the docs
