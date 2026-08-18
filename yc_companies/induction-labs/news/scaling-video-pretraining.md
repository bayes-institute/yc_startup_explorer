# Scaling Video Pretraining with Imagination Models — Induction Labs

**URL:** https://www.inductionlabs.com/news/scaling-video-pretraining
**Description:** We introduce imagination models, a foundation model architecture that unlocks scalable learning from internet video. These models learn to imagine the future in a learned representation space. During pretraining, imagination models implicitly learn to act despite seeing no action labels. Afterwards, reinforcement learning can be scaled to consistently improve their competence.

---

## Scaling Video Pretraining with Imagination Models

David Li & Jonathan Li  ·  Jul 23, 2026

### Learning from observation

Humans can learn by watching other people. What we learn from is often not the raw actions a person takes, but higher level concepts of what the person is doing.

Video contains an enormous amount of this observational data, which imagination models can learn from. Our key result is that predicting future states can teach models to complete tasks despite never seeing actions during pretraining, allowing them to learn broadly from video through observation alone.

Photon-1 is our initial test of imagination models, trained on only computer use videos. We use computer environments as a testbed because they are open-ended, cheap to run at scale, and provide access to a large share of humanity's knowledge and work.

### Training imagination models

Imagination models predict future frames autoregressively using a next-latent-token-prediction objective. They do not generate pixels during pretraining; everything is modeled in representation space.

Our encoder converts each frame into a set of latent tokens which capture its semantic meaning. The imagination model predicts the next latent token autoregressively. After predicting enough tokens, the model will have predicted the latent for the next video state.

Our approach is made possible by our vision encoder, which uses finite scalar quantization (FSQ) to compress each frame into 960 discrete tokens. Each token is an 8‑dimensional vector, where each dimension takes one of five values {−1, −1/2, 0, 1/2, 1}, yielding a vocabulary of 5⁸ possible codes. The encoding totals just 2.2KB
log
⁡
2
(
5
8
)
×
960
log
2
	​

(5
8
)×960 bits
, providing 100× better compression compared to existing OCR and multimodal-model representations, while preserving the text, layout, and state changes needed to understand video.

Our vision encoder achieves over 100x compression in size of state representation, and maintains competitive performance in text and temporal difference tracking.

To achieve this rate of compression, Photon-1 uses a differential latent encoder, which encodes video frames as pairs to allow the latents to describe differences between frames.

Our differential latent encoder encodes the differences between frames rather than the contents of the frames themselves.

### Acting from imagination

We show that imagination models learn implicit policies. We finetuned Photon-1 on small amounts of computer use data (<35k trajectories) to teach it the correct action and instruction format. Under our computer use setup, Photon-1 imagines what should happen first, then generates the action to get to that state.

Finetuning Photon-1 for computer use. This process teaches the model to follow instructions and use the correct action output format. We add special computer use tokens to allow Photon-1 to emit actions for computer use. At inference, it predicts the state of the next frame first, then outputs the action to get from the current state to the predicted next state.

We applied online reinforcement learning to the resulting finetuned model. Our online reinforcement learning engine performs real-time rollouts on virtual machines at scale, and programmatically verifies the outcomes on the machines to provide a reward signal. On Linux virtual machines, we augment OS functionality with different desktop environments (LXQt, Xfce, MATE, GNOME, and Plasma). Each environment has a unique Google account sign-in for login-restricted web applications and contains an internal clone of ChatGPT without rate limits.
We implemented features making our ChatGPT clone more useful for computer use models. We gave gpt-5.4-mini access to a screenshot tool returning the last 5 actions taken. It can also use a code interpreter, use web search, and generate downloadable artifact files.

Our preliminary results below show that scaling reinforcement learning brings Photon-1's computer use capability beyond a production LLM (Gemini 3.1 Flash-Lite) on internal benchmarks, while using less compute.

Photon-1 surpasses Gemini 3.1 Flash-Lite on our internal computer use benchmark during RL training.

We compare against LLMs to show that imagination models can be competitive, despite being trained on at least 30× less compute and being 3× cheaper to run, compared to Gemini 3.1 Flash-Lite:

### Simulating the desktop

After a small amount of action-conditioned finetuning, Photon-1 can simulate the consequences of actions in desktop environments. In the examples below, we provide an initial state and an action, then Photon-1 generates the latent representation of the resulting state.

VS Code
ChatGPT

Summary: Create a Python file in VS Code and write a hello world script.

 Desktop sessions fully imagined by Photon-1. Starting from a single seed screenshot, every subsequent frame is generated by the imagination model conditioned on the action shown.

### Generalizing beyond the desktop

We show that Photon-1’s representations transfer beyond computer use, despite only being pretrained on computer demonstration video. To test whether imagination pretraining provides useful priors for learning new dynamics, we finetuned the model on games and physical simulations not present during pretraining. We compared Photon-1 against a strongly initialized baseline using the same vision encoder
This model shares the same transformer architecture and size as Photon-1, but without imagination pretraining. For a fair comparison, it is initialized through image-text alignment, not from random weights.
, and a pretrained LLM with similar size to Photon-1
Inclusion AI's Ling-flash-2.0. It was pretrained on 20T tokens.
.

We finetuned all three models on 20,000 tournament checkers games
Open Checkers Archive 2.0
 and evaluated them on two axes: world simulation (predicting how the board evolves) and skill (the quality of the moves they choose). Photon-1 outperforms both baselines on both axes.

Checkers modeling performance of all models.

We then repeated the comparison on physical dynamics, finetuning on 10,000 synthetically generated billiard games to simulate positions of balls at 5 frames per second. Photon-1 again outperformed both baselines in simulation accuracy.

MODEL	MEAN ABSOLUTE ERROR (↓)
Photon-1	0.47
Vision Encoder Baseline	1.44
LLM Baseline	1.15
 Mean absolute error of ball positions in the billiards simulation compared to the ground-truth physics engine. Lower is better.
 An additional billiard simulation example generated by the finetuned Photon-1.

### Imitating human behavior

Photon-1 learns human priors present in our pretraining data, such as using AI tools to complete tedious tasks. For example, after reinforcement learning, our model learns to use our internal ChatGPT clone to generate documents and answer knowledge-related questions.

Factual Knowledge
Artifact Generation

Task: Two rocky planets have the same composition as Earth. One is about five times Earth's mass, while the other is half Earth's mass. Which planet should have the higher average density and why?

 Photon-1 uses our internal version of ChatGPT to build artifact drafts and answer knowledge-based questions.

Pretraining on human interactions with AI tools teaches our models how to use, guide, and correct LLMs as tools.

### Related work

We think that imagination models solve some core problems with existing approaches that use video to learn a policy.

The standard method to learn from video demonstrations is to infer the actions taken in a video using an inverse dynamics model (IDM), then train a model to predict the next inferred action
Baker et al., Video PreTraining, NeurIPS 2022
. However, this makes internet-scale pretraining dependent on the capabilities of the IDM, since a video is only useful when the IDM can describe its actions accurately. Improving that coverage requires specialized labeled data for each application, weakening the core advantage of internet-scale pretraining. More fundamentally, IDMs require actions you can infer and write down. Much of what video can teach has no simple action representation at all.

Compared to existing world models and video diffusion models, we show that imagination models can complete complex tasks that require planning and an understanding of text and layout, such as computer use. This is a hard bar that diffusion models struggle to cross. Our method is able to complete these tasks while being simple and easy to scale.

### Towards observational learning

Photon-1 is our initial test of imagination models. We expect both pretraining and reinforcement learning to continue improving with scale.

In principle, imagination models are not limited to learning from just computer use video or demonstrations with easily identifiable actions. We plan to extend pretraining to broader observational data, such as physical dynamics, skilled labor, and social interaction.

Scaling imagination models opens a path to intelligence that learns generally by observing the world directly, without a human first translating it into text. We see this as the foundation for agents that can learn autonomously by interacting with the world.

We’re a team of two based in San Francisco. We’re always looking for exceptional thinkers, engineers, and researchers. If our work sounds interesting to you, leave us a note at team@inductionlabs.com.

---
## Images

![Vision encoder](images/04_image-compression_3f9mu8f8etc57.svg)
![Computer imagination model pretraining](images/05_cwm_pretrain_2loyxfl32qk81.svg)
![Reinforcement learning results](images/06_induction-world-chart_1lyzwp-vkr-vh.svg)
![Computer imagination model finetuning](images/07_cwm_finetuning_3hpi6j4tp-s0_.svg)
![Checkers Performance](images/08_checkers_34_x9w-kgut78.svg)
