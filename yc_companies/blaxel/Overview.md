# Blaxel overview: perpetual sandboxes and agent hosting - Documentation

**URL:** https://docs.blaxel.ai/Overview
**Description:** Introduction to Blaxel core building blocks: perpetual sandboxes, serverless Agents Hosting, MCP servers, batch jobs, model APIs, Volumes, and Agent Drive.

---

### On this page

Essential concepts
The building blocks
A cloud built for agents
Which component should I use?
The Blaxel powerhouse
Documentation structure

## Blaxel overview: perpetual sandboxes and agent hosting

### ​
Essential concepts

Blaxel is a perpetual sandbox platform designed for agentic AI. It doesn’t force you into any kind of workflow or shaped box. While we encourage you to exploit architecture designs that we consider are more reliable, our toolkit gives you all the pieces you need to build reliable agentic systems exactly the way you want.

Blaxel consists of modular services that are engineered to work seamlessly together, but you can also just use any one of them independently. Think of it as a purpose-built set of building blocks that you can use to power agents.

#### ​
The building blocks

At the heart of Blaxel is our flagship perpetual sandbox service. Sandboxes are secure, instant-launching compute environments that you can use for running AI code. Blaxel lets you keep sandboxes on automatic standby with optimized agent hosting for near instant latency.

With Blaxel sandboxes, you get:

Automatic scale-to-zero after 5s inactivity, resume from standby under 25ms even after weeks.
microVMs with full access to file system, processes and logs — and native support for Zero Data Retention (ZDR).
Preview URLs with your own custom domain.

You can co-locate agent APIs, MCP servers, and batch tasks directly alongside your sandboxes to eliminate network hops and ensure the lowest possible end-to-end latency. For this, Blaxel also offers:

Agents Hosting - Deploy your AI agents as serverless auto-scalable endpoints. Completely framework agnostic: just bring your code, Blaxel builds it and runs it for you.
Batch Jobs - Scalable compute engine designed for agents to schedule and execute many AI processing tasks in parallel in the background.
MCP Servers Hosting - Deploy custom tool servers on a fast-starting infrastructure to extend your agents’ capabilities.
Model Gateway - Intelligent routing layer to LLM providers with built-in telemetry, token cost control, and fallback capabilities.
Full observability - out-of-the-box.

#### ​
A cloud built for agents

Agents will transform how we work in the coming years. Traditional cloud providers weren’t designed to handle them and their one-size-fits-all architecture holds them back. We built Blaxel to fix that.

Blaxel is a cloud where AI agents themselves are the primary users. All products are accessible through MCP servers, allowing agents to create and manage resources via tool calls. Blaxel provides agents with all the compute they need to scale and perform optimally: products like Sandboxes give them their own dedicated personal computer(s) / computing environments, while Batch Jobs enable them to schedule background tasks at scale.

Building effectively on this cloud means embracing a few operational practices unique to how Blaxel works:

Blaxel sandboxes automatically scale up and down at near-instant speeds, unlike traditional sandbox providers. Let sandboxes suspend automatically when idle instead of deleting them. Resuming from standby is near-instant, even after long periods away. Learn more about the sandbox lifecycle, including session length and the standby-storage cost tradeoff in detail.
For guaranteed long-term data persistence beyond a sandbox’s own lifecycle, use Volumes or Agent Drive. If you persist data this way, you can delete the sandbox itself; to resume, re-create the sandbox (~2–4 seconds) and restart processes to restore state.
TTLs and lifecycle policies let you automatically clean up sandboxes you no longer need.
When you delete a sandbox, all data is immediately erased. If the sandbox was never put into standby mode, Blaxel guarantees ZDR (zero data retention).
Break down and distribute your agents whenever possible. A single monolithic agent handling all tool calls, LLM calls, and task workflows can be deployed to Blaxel Agents Hosting - but it will be harder to maintain, monitor, and will use resources inefficiently. Blaxel SDKs allow builders to split services and connect them from your code.
Similarly, while direct tool calls are possible, deploying separate MCP servers improves reusability, optimizes resources, and simplifies monitoring. Blaxel also optimizes placement globally when your serverless tool server needs to make multiple backend calls.

#### ​
Which component should I use?

When building your agentic system, you’ll need to make architecture design choices. Blaxel offers several high-performance compute options, summarized below in order of latency performance, alongside two storage products (Volumes and Agent Drive) for long-term persistence:

Sandboxes: Perfect for maximum workload flexibility. These microVMs provide full access to filesystem, network, and processes, booting from standby in under 25ms.
Agents Hosting (sync mode): Ideal for running HTTP API services that process requests within a few seconds.
Agents Hosting (async mode): Best for running HTTP API services handling longer requests without maintaining an open connection.
Batch Jobs: Designed for asynchronous tasks that may run for extended periods where boot latency is less critical. These jobs are triggered by providing specific input parameters, unlike Agents that are a fully hosted API.

Product	Typical use	Typical workload duration	Boot time	Input type
Sandboxes	Giving an agent its own compute runtime	seconds to hours	~25ms (from standby)	Fully custom
Agents Hosting (sync mode)	Agent API that answers fast	a few seconds (maximum 100 s)	~25ms	Custom API endpoints
Agents Hosting (async mode)	Agent API that processes data for a while	a few minutes (maximum 10 mins)	~25ms	Custom API endpoints
Batch Jobs	Sub-tasks scheduled in an agentic workflow	minutes to hours (maximum 24 h)	~30s	Specific input parameters
MCP Servers Hosting	Running an MCP server API	seconds to minutes (maximum 10 mins)	~25ms	API following MCP
Volumes	Long-term persistent block storage attached to a sandbox or agent	Persists independently of any sandbox/agent lifecycle	N/A (attaches near-instantly)	Block storage (POSIX)
Agent Drive	Shared distributed filesystem across sandboxes and agents	Persists independently of any sandbox/agent lifecycle	N/A (attaches near-instantly)	Distributed filesystem (POSIX + S3)

Volumes and Agent Drive are storage products, so “boot time” and “workload duration” don’t apply.

### ​
The Blaxel powerhouse

Blaxel is a fully managed cloud platform. For regulated or enterprise customers who require “self-hosted” options: private network connectivity and bring-your-own-server arrangements are available; contact us to discuss your requirements.

When you deploy workloads to Blaxel, they run on a technical backbone called the Global Agentics Network. Its natively serverless architecture automatically scales computing resources without any server management on your part.

Global Agentics Network serves as the powerhouse for the entire Blaxel platform, from Agents Hosting to Sandboxes. It is natively distributed in order to optimize for low-latency or other strategies. It allows for multi-region deployment, enabling AI workloads (such as an AI agent processing inference requests) to run across multiple geographic areas or cloud providers. This is accomplished by decoupling this execution layer from a data layer made of a smart distributed network that federates all those execution locations.

Finally, the platform implements advanced security measures, including fine-grained authentication and authorization through Blaxel IAM, ensuring that your AI infrastructure remains protected. It can be interacted with through various methods, including APIs, CLI, web console, and MCP servers.

### ​
Documentation structure

You might want to start with any of the following articles:

Get started: Deploy your first workload on Blaxel in just 3 minutes.
Agent Skill & MCP: Let your coding agent (Cursor, Claude Code, Windsurf…) create and manage Blaxel resources using natural language.
Product Documentation
Sandboxes: Equip your agents with fast & secure virtual machines to run AI code.
Agents Hosting: Host and run AI agents as serverless auto-scalable endpoints.
Batch Jobs: Background tasks for your AI workflows that run in batches.
MCP Servers Hosting: Expose capabilities and execute tool calls using MCP.
Model APIs: Learn about supported model types on our global AI gateway.
Agent Drive: Share files across sandboxes and agents with a distributed filesystem.
Volumes: Persist files long-term by attaching volumes to your resources.
Integrations: Discover how Blaxel works with other tools, frameworks, and platforms.
Observability: Monitor logs, traces and metrics for your agent runs.
Governance: Manage your AI deployment strategies with policies and environments.
Security: Implement robust security measures for your AI infrastructure.
Regions: Discover where Blaxel is available in the world.
Troubleshooting: Resolve common issues with Blaxel deployments.
Tutorials & Examples
Sandbox tutorials: Run web applications in sandboxes with Astro, Expo, and Next.js.
Agent tutorials: Deploy agents using popular frameworks like Claude Agent SDK, LangChain, CrewAI, and more.
References
API reference: Comprehensive guide to Blaxel’s APIs.
SDK reference: Manage Blaxel resources programmatically using TypeScript, Python, or Go SDKs.
CLI reference: Learn how to use Blaxel’s command-line interface.
Deployment reference: Complete reference for the blaxel.toml configuration file.
