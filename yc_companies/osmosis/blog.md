# Osmosis Blog | News, Releases & RL Insights for Agentic AI

**URL:** https://osmosis.ai/blog
**Description:** Read the latest from the Osmosis team—reinforcement learning research, tool-use with MCP, small-model fine-tuning, case studies, and product releases to help you build better agentic AI.

---

## Latest News and Insights

All PostsAnnouncementsCase StudiesInsightsNewsThank you! Your submission has been received!Oops! Something went wrong while submitting the form.

ALL POSTS
WRITING
RELEASE

### WRITING

#### Cutting Memory in Long-Context RL with Fused Logprobs

Long-context RL training has become increasingly popular as open source models have continued improving, and companies have adopted more agentic use cases that require multi-turn tool use.

### Writing

#### Cutting Memory in Long-Context RL with Fused Logprobs

Long-context RL training has become increasingly popular as open source models have continued improving, and companies have adopted more agentic use cases that require multi-turn tool use.

### WRITING

#### Training Thousands of LoRA Adapters at Once

What if we could share the same base model between policies, and just fine-tune different LoRA adapters in a single batch? This is cleaner and solves scalability: we can keep one base model, route tokens to different LoRA adapters, and have the training/inference stack treat LoRA adapters as cheap concurrent policies rather than separate model replicas.

### Writing

#### Training Thousands of LoRA Adapters at Once

What if we could share the same base model between policies, and just fine-tune different LoRA adapters in a single batch? This is cleaner and solves scalability: we can keep one base model, route tokens to different LoRA adapters, and have the training/inference stack treat LoRA adapters as cheap concurrent policies rather than separate model replicas.

### WRITING

#### Testing Data Overlap Between SFT and GRPO on Autoformalization

SFT followed by GRPO is the standard post-training recipe for reasoning models. You collect labeled data, fine-tune, then run reinforcement learning with a reward signal. But there's a design decision that's unexplored: how much of your GRPO data should overlap with your SFT data?

### Writing

#### Testing Data Overlap Between SFT and GRPO on Autoformalization

SFT followed by GRPO is the standard post-training recipe for reasoning models. You collect labeled data, fine-tune, then run reinforcement learning with a reward signal. But there's a design decision that's unexplored: how much of your GRPO data should overlap with your SFT data?

### WRITING

#### Unlocking LoRA MoE RL for Qwen3.5

In order to train large MoE models with RL, you need two systems: a training cluster and an inference cluster. Our stack pairs Megatron-LM with SGLang for this purpose. We wanted to share the process of how we added support for LoRA within our training stack - specifically for the Qwen3.5 MoE models.

### Writing

#### Unlocking LoRA MoE RL for Qwen3.5

In order to train large MoE models with RL, you need two systems: a training cluster and an inference cluster. Our stack pairs Megatron-LM with SGLang for this purpose. We wanted to share the process of how we added support for LoRA within our training stack - specifically for the Qwen3.5 MoE models.

### WRITING

#### Exploring Foundation Models' Tool-Use Efficacy

Model Context Protocol (MCP) is an open protocol launched by Anthropic to standardize the way LLMs use external tools. AI agents use MCP to enable multi-turn workflows, where an LLM (via products like [Claude Desktop](https://claude.ai/download) or [Cursor](https://docs.cursor.com/en/tools/mcp)) can select and coordinate between tools in multiple MCP servers. Since its introduction, MCP has quickly become the de facto standard for tool integrations with LLMs.

### Writing

#### Exploring Foundation Models' Tool-Use Efficacy

Model Context Protocol (MCP) is an open protocol launched by Anthropic to standardize the way LLMs use external tools. AI agents use MCP to enable multi-turn workflows, where an LLM (via products like [Claude Desktop](https://claude.ai/download) or [Cursor](https://docs.cursor.com/en/tools/mcp)) can select and coordinate between tools in multiple MCP servers. Since its introduction, MCP has quickly become the de facto standard for tool integrations with LLMs.

### WRITING

#### Applying RL: Improving Code Merging

While foundation models have continued to improve at coding capabilities, using foundation models for high specificity, low complexity tasks like code merging can be overkill. With that in mind, we saw an opportunity to use reinforcement learning to fine-tune a model (Qwen3-1.7B) for code merge - the result is a small model that’s better and faster than foundation models, while also able to run locally.

### Writing

#### Applying RL: Improving Code Merging

While foundation models have continued to improve at coding capabilities, using foundation models for high specificity, low complexity tasks like code merging can be overkill. With that in mind, we saw an opportunity to use reinforcement learning to fine-tune a model (Qwen3-1.7B) for code merge - the result is a small model that’s better and faster than foundation models, while also able to run locally.

### RELEASE

#### Applying RL: Fixing Structured Outputs

A significant portion of AI use cases revolve around structured outputs - i.e. using the model to ingest unstructured textual data to generate a structured output, typically in JSON format. However, this leads to a performance decrease in tasks that are not strictly just formatting changes since structured output mode enforces a schema and stops the model from thinking ‘freely’.

### Release

#### Applying RL: Fixing Structured Outputs

A significant portion of AI use cases revolve around structured outputs - i.e. using the model to ingest unstructured textual data to generate a structured output, typically in JSON format. However, this leads to a performance decrease in tasks that are not strictly just formatting changes since structured output mode enforces a schema and stops the model from thinking ‘freely’.

### RELEASE

#### Applying RL: Open Source SLM Trained for MCP

MCP is quickly becoming the open standard for AI agents, and for good reason! It’s well designed and easy to use — however, MCP implementations are limited since: 1. The best models are large and closed-source (3.7 Sonnet, Gemini 2.5 Pro) 2. It introduces tool sprawl (numerous MCP clients, MCP servers to integrate)

### Release

#### Applying RL: Open Source SLM Trained for MCP

MCP is quickly becoming the open standard for AI agents, and for good reason!
It’s well designed and easy to use — however, MCP implementations are limited
since:
1. The best models are large and closed-source (3.7 Sonnet, Gemini 2.5 Pro)
2. It introduces tool sprawl (numerous MCP clients, MCP servers to integrate)

### WRITING

#### Responsive Software

Software has changed a lot since its infancy in the 1950s. However – from early mainframes and monolithic architectures to modern unstructured databases and distributed architectures – the fundamental pattern has remained the same: moving data to a central location for processing. The technology has changed from mainframes to SQL databases to cloud data warehouses & lakehouses, but the core pattern of data centralization persists.

### Writing

#### Responsive Software

Software has changed a lot since its infancy in the 1950s. However – from early
mainframes and monolithic architectures to modern unstructured databases and
distributed architectures – the fundamental pattern has remained the same:
moving data to a central location for processing. The technology has changed
from mainframes to SQL databases to cloud data warehouses & lakehouses, but the
core pattern of data centralization persists.

### Release

#### Teach AI Agents How to Learn in Real-Time

### RELEASE

#### Teach AI Agents How to Learn in Real-Time

### News

### Featured

#### [Blog Post Title]

### Announcements

#### [Blog Post Title]

### Announcements

#### [Blog Post Title]

### Case Studies

#### [Blog Post Title]

### Case Studies

#### [Blog Post Title]

### Insights

#### [Blog Post Title]

### Insights

#### [Blog Post Title]

### News

#### [Blog Post Title]

### News

#### [Blog Post Title]

### News

#### [Blog Post Title]

### News

#### [Blog Post Title]
