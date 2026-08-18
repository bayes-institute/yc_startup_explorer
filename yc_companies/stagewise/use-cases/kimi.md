# An Open-Source IDE & Coding Agent with First-Class Kimi Support · stagewise

**URL:** https://stagewise.io/use-cases/kimi
**Description:** stagewise is an open-source IDE and coding agent with first-class support for Kimi K3, K2.7 Code, K2.6, and K2.5 from Moonshot AI. Kimi K3 is Moonshot's most capable flagship model, with 2.8T parameters, a 1M-token context, native visual understanding, and thinking mode always enabled. Run via stagewise Cloud Inference, your own Moonshot API key, or local inference.

---

## An Open-Source IDE and Coding Agent Built for Kimi

Kimi K3 is Moonshot's most capable flagship model, with 2.8T parameters, a 1M-token context, native visual understanding, and thinking mode always enabled. It handles long-horizon coding tasks, large codebases, and sustained debugging. stagewise gives it a local IDE with a coding agent built for long-running work.

### Why Kimi K3 stands out right now

Kimi K3 is the world's first open-source model in the 3-trillion-parameter class, with 2.8T parameters built on Kimi Delta Attention and Attention Residuals. It combines frontier intelligence with a 1M-token context, native visual understanding, and always-on thinking.

It is designed for long-horizon coding, knowledge work, and reasoning. For complex multi-file refactors, deep debugging, or problems that require sustained reasoning across a large codebase, it is built to handle tasks that need frontier-grade intelligence.

#### 2.8T parameters with a 1M-token context

Kimi K3 is the first open-source model to reach 2.8 trillion parameters. It also offers a 1M-token context window — enough to load large codebases, documentation, and conversation history into a single request. That reduces the need for aggressive context pruning on all but the longest tasks, and lets the model work with a more complete picture of the project.

#### Always-on thinking mode

K3 always has thinking mode enabled. Thinking effort currently runs at max level, with additional effort levels coming soon. In stagewise, the runtime surfaces the thinking output so you can follow the model's reasoning as it works.

#### Native visual understanding — text and images

Unlike GLM or DeepSeek, Kimi K3 has native visual understanding — it accepts both text and images. It can see and reason about screenshots, design files, and UI layouts directly. That makes it suited for frontend work, UI debugging, and tasks that depend on visual appearance.

### Keeping long-running Kimi tasks practical

Kimi K3 is strong enough that the bottleneck quickly becomes runtime efficiency rather than raw model quality. Once a task runs for dozens of turns, the agent runtime is what keeps things working.

The stagewise agent keeps the early part of the conversation stable across multiple turns, so the prefix stays the same from one request to the next. That improves cache hit rates and often lowers both latency and cost.

When the environment changes (files were changed, skills were enabled/disabled, etc.), the system does not resend the full context. If you rename a file, open a tab, or move a selection, it appends a compact state delta to the model context instead of rebuilding everything. The model still gets an up-to-date view of the workspace, but with far fewer tokens.

The runtime also automatically compresses context as tasks grow. Older turns are summarized and pruned so the model keeps a focused working set. That makes longer jobs feasible: multi-file features, long refactors, and extended debugging sessions.

### Use Kimi through a stagewise Account, your Moonshot API key, or local inference

The default stagewise Cloud Inference is the easiest way to get started: with a stagewise Account, you get preconfigured access to Kimi models alongside a wide range of other models, all without managing a separate API key.

If you want to use Kimi with your own setup, you can supply your Moonshot API key directly. You can set it up during onboarding, or later in the settings.

If you already have Kimi access elsewhere, you can point the IDE at that setup instead. Existing API subscriptions, third-party endpoints, and local inference all work with the same runtime. See the custom providers docs for the setup details.

You choose the billing and hosting model that fits your setup.

### How stagewise uses Kimi's visual understanding

stagewise agents can take screenshots of the website you are working on and send them to Kimi K3. The model sees what is on screen, checks visual output, and makes design corrections or resolves layout issues directly from the screenshot.

### Frequently Asked Questions

Is stagewise just an IDE, or does it come with its own coding agent?

Both. stagewise is a coding agent orchestrator: it ships its own first-class, model-independent agent harness — the runtime that handles tooling, context management, file access, and multi-agent orchestration — alongside the user interface you use to control that harness.

The harness is model-agnostic, so it works with any capable model, including Kimi. You get the IDE and the agent in one product.

How can I use Kimi in stagewise?

You can run Kimi in stagewise using three options:

stagewise Cloud Inference: With a stagewise Account, you get preconfigured access to a wide variety of models including Kimi K3, Kimi K2.7 Code, Kimi K2.6, and Kimi K2.5 — no keys, configuration, or external subscriptions required.
Your API Key: Supply your own Moonshot API key, or use an API aggregator (like OpenRouter or fireworks.ai) to route your queries.
Custom Endpoint: Connect stagewise to any custom endpoint — including local servers (Ollama, Llama.cpp), on-premise deployments (vLLM), or enterprise inference providers.
What Kimi models are supported?

The models listed on the stagewise home page — Kimi K3, Kimi K2.7 Code, Kimi K2.6, and Kimi K2.5 — are available out of the box. Beyond those, you can connect any additional Kimi model that has agentic capabilities through your own API key or inference provider.

Can I use my Moonshot API key with stagewise?

Yes. You can use your existing Moonshot API key with stagewise.

You can set it up during onboarding, or later in the settings at any time.

You can also switch between providers whenever you like — stagewise Cloud Inference, your own Moonshot API key, or local inference — without losing your work or configuration.

Can I use fine-tuned or quantized variants of Kimi models with stagewise?

Yes. You can connect models from any model provider API, including your custom model variants — whether fine-tuned, quantized, or otherwise specialized. See the custom models docs for details.

Can I use a locally hosted Kimi model?

Yes. You can configure stagewise Agents to use models from any source, including a local setup using Ollama or an on-premise deployment in your own datacenter with setups like vLLM.

stagewise supports any inference provider option that serves models via one of the popular model access APIs like OpenAI Chat Completions API, OpenResponses API, or Anthropic Messages API.

The minimum recommended context size is 150k tokens.

Can I connect an enterprise inference provider to use Kimi models?

Yes. stagewise offers the option to connect Azure Foundry, AWS Bedrock, and Google Vertex endpoints for enterprise-grade inference. See the enterprise page for more.

#### Is stagewise just an IDE, or does it come with its own coding agent?

Both. stagewise is a coding agent orchestrator: it ships its own first-class, model-independent agent harness — the runtime that handles tooling, context management, file access, and multi-agent orchestration — alongside the user interface you use to control that harness.

The harness is model-agnostic, so it works with any capable model, including Kimi. You get the IDE and the agent in one product.

#### How can I use Kimi in stagewise?

You can run Kimi in stagewise using three options:

stagewise Cloud Inference: With a stagewise Account, you get preconfigured access to a wide variety of models including Kimi K3, Kimi K2.7 Code, Kimi K2.6, and Kimi K2.5 — no keys, configuration, or external subscriptions required.
Your API Key: Supply your own Moonshot API key, or use an API aggregator (like OpenRouter or fireworks.ai) to route your queries.
Custom Endpoint: Connect stagewise to any custom endpoint — including local servers (Ollama, Llama.cpp), on-premise deployments (vLLM), or enterprise inference providers.

#### What Kimi models are supported?

The models listed on the stagewise home page — Kimi K3, Kimi K2.7 Code, Kimi K2.6, and Kimi K2.5 — are available out of the box. Beyond those, you can connect any additional Kimi model that has agentic capabilities through your own API key or inference provider.

#### Can I use my Moonshot API key with stagewise?

Yes. You can use your existing Moonshot API key with stagewise.

You can set it up during onboarding, or later in the settings at any time.

You can also switch between providers whenever you like — stagewise Cloud Inference, your own Moonshot API key, or local inference — without losing your work or configuration.

#### Can I use fine-tuned or quantized variants of Kimi models with stagewise?

Yes. You can connect models from any model provider API, including your custom model variants — whether fine-tuned, quantized, or otherwise specialized. See the custom models docs for details.

#### Can I use a locally hosted Kimi model?

Yes. You can configure stagewise Agents to use models from any source, including a local setup using Ollama or an on-premise deployment in your own datacenter with setups like vLLM.

stagewise supports any inference provider option that serves models via one of the popular model access APIs like OpenAI Chat Completions API, OpenResponses API, or Anthropic Messages API.

The minimum recommended context size is 150k tokens.

#### Can I connect an enterprise inference provider to use Kimi models?

Yes. stagewise offers the option to connect Azure Foundry, AWS Bedrock, and Google Vertex endpoints for enterprise-grade inference. See the enterprise page for more.

### An Open-Source IDE and Coding Agent Built for Kimi
