# Trainloop AI

**URL:** https://www.trainloop.ai/research/lora
**Description:** Trainloop AI - Post Training Intelligence on Demand

---

Learning GSM8K is Inherently Low-Rank

Hasith Vattikuti along with others at Trainloop

As an effort to work with the garage door up, this is a collection of some interesting discoveries we made while trying to study how new skills are internalized during finetuning. This is not meant to be a full-fledged study, but rather an entry point to ask further questions.

With all the efforts that have been going into developing better post training algorithms for continual learning, we wanted to see if we could improve fine tuning methods by studying the training dynamics of LoRA adapters. On a high level, we were interested in the following questions

1. What are the differences between the internal representations of the model before and after fine tuning?

2. Does the model exhibit distinct "phases" of learning?

3. Are there multiple ways to learn the new skill? What is the geometry of the parameter space where a skill can be said to be "learned"?

Here, we are going to be exploring the third question, while saving the first two for follow-up works. As a minimal model of learning, we chose to study LoRA adapters due to their robustness (Schulman et al.), simplicity to train, and the ability for them to give results with only low-rank updates, which could reveal some interesting things about the parameter updates that are necessary to learn a skill.

Inspired by Morris et al., we used Qwen/Qwen2.5-3B for all our experiments due to it being small enough to quickly iterate on. We focused on very low-rank LoRA adapters with the following configs:

All three ranks converged to an average reward of 0.85-0.87, which matches the performance in Morris et al., and we also trained a shorter, 500-step, r=8 version as a baseline, which also achieved the same score. While they all achieved around the same score, the higher ranks converged to it faster.

The LoRA adapters were applied to all linear layers [1] in the base model excepting embedding and decoding layers: [q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj].

Since each model [2] has a different rank of LoRA adapters on it, each has a different amount of learnable parameters, and so it is difficult to have consistent comparisons between all three ranks. However, we can instead consider the effective update.

Let a rank r LoRA adapter on module

is independent of rank, we can compare them directly across all models,

and a sufficiently good comparison metric should be able to handle the fact that

We denote the effective update as the concatenated collection of flatted adapters throughout the model. Namely, a rank r effective update at training step t is

is essentially just a very high-dimensional vector which contains all the ways that LoRA

will update the base model's linear layers, and

is constant as long as the base model is the

same and we are applying LoRA adapters to the same layers/modules across the runs.
