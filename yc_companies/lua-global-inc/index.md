# Lua - Build AI Agents That Do Anything - Lua CLI

**URL:** https://docs.heylua.ai/
**Description:** Create AI agents with custom capabilities by connecting to any API using TypeScript

---

### On this page

Get started in 5 minutes
1. Install the CLI
2. Authenticate (one-time)
3. Create your project
4. Run it locally
5. Deploy & chat
Add your first business-logic tool
Add chat to your website (1 line)
Focus on Business Logic, Not Infrastructure
Integrate With ANY API
What You Can Build
Advanced Features
Production-Ready Examples
Why Developers Choose Lua
Helpful Resources
Join the Community

## Lua - Build AI Agents That Do Anything

### ​
Get started in 5 minutes

Lua is the Agent OS that abstracts the technical complexities and helps engineers focus on business logic. Ship your first agent without touching infra—just write TypeScript tools and go live.

#### ​
1. Install the CLI

npm
yarn
pnpm
npm install -g lua-cli

Node 16+ recommended. Installation Guide →

#### ​
2. Authenticate (one-time)

Enter your email, confirm the 6-digit code, and we’ll securely store your API key for you. Auth Guide →

#### ​
3. Create your project

mkdir my-agent && cd my-agent
lua init

Pick Create new agent and follow the prompts. The template includes ready-to-run examples. Quick Start Guide →

#### ​
4. Run it locally

Select a tool and try different inputs. The starter includes 30+ working tools (e.g., a no-API-key weather tool) so you can see the pattern right away. Template Overview →

#### ​
5. Deploy & chat

lua push && lua deploy   # ship to production
lua chat                 # chat in sandbox or production

Use lua chat for an interactive CLI session; sandbox chat auto-bundles your local skills after a quick push. Chat Command →

✨ Test on Real Channels Instantly
Test your agent on WhatsApp, Facebook, Instagram, Email, or Slack without setting up channels

### ✨ Test on Real Channels Instantly

Test your agent on WhatsApp, Facebook, Instagram, Email, or Slack without setting up channels

### ​
Add your first business-logic tool

Here’s all the code you need to add a custom capability:

src/tools/SayHello.ts
src/index.ts
import { LuaTool } from 'lua-cli';
import { z } from 'zod';

export class SayHello implements LuaTool {
  name = 'say_hello';
  description = 'Greets a user by name';
  inputSchema = z.object({ name: z.string() });
  
  async execute(input: { name: string }) {
    return { message: `Hello, ${input.name}!` };
  }
}

That’s it. This mirrors the agent/skill/tool pattern—focus purely on your domain logic. Build Your First Skill →

### ​
Add chat to your website (1 line)

<script src="https://lua-ai-global.github.io/lua-pop/lua-pop.umd.js"></script>
<script>
  window.LuaPop.init({ 
    agentId: "your-agent-id", 
    position: "bottom-right"
  });
</script>

Drop this on any page to embed AI chat instantly. LuaPop Widget Guide →

### ​
Focus on Business Logic, Not Infrastructure

Lua abstracts away all the complexity so you can ship faster:

Infrastructure
We handle: Hosting, auto-scaling, load balancing, CDN delivery, uptime monitoring
You focus on: Writing functions that solve business problems
LLM Complexity & Cost
We handle: Model selection, prompt engineering, token optimization, API rate limits, cost management
You focus on: What your agent should do, not how AI models work
Multi-Channel Orchestration
We handle: Web, mobile, WhatsApp, Slack, Instagram, Facebook Messenger—all channels managed
You focus on: Building capabilities once, deploy everywhere instantly
Agent Orchestration
We handle: Tool calling logic, context management, conversation flow, error recovery, retries
You focus on: Simple functions that fetch and return data

Build in hours, not months. Skip the months of infrastructure work, LLM integration complexity, and channel management. Just write TypeScript functions that connect to your APIs, and we handle everything else.

### Infrastructure

We handle: Hosting, auto-scaling, load balancing, CDN delivery, uptime monitoring
You focus on: Writing functions that solve business problems

### LLM Complexity & Cost

We handle: Model selection, prompt engineering, token optimization, API rate limits, cost management
You focus on: What your agent should do, not how AI models work

### Multi-Channel Orchestration

We handle: Web, mobile, WhatsApp, Slack, Instagram, Facebook Messenger—all channels managed
You focus on: Building capabilities once, deploy everywhere instantly

### Agent Orchestration

We handle: Tool calling logic, context management, conversation flow, error recovery, retries
You focus on: Simple functions that fetch and return data

### ​
Integrate With ANY API

Connect to your existing systems or any third-party service:

Your APIs
Platform APIs
External Services
100% Custom Integration
class YourCustomTool implements LuaTool {
  async execute(input) {
    const response = await fetch('https://your-backend.com/api/endpoint', {
      headers: { 'X-API-Key': env('YOUR_API_KEY') }
    });
    return processYourData(await response.json());
  }
}

Perfect for existing infrastructure, custom business requirements, or any industry

Platform APIs are completely optional! They’re convenience helpers for common e-commerce and data tasks. You can build agents that integrate with ANY system using standard HTTP/REST/GraphQL calls.

### ​
What You Can Build

E-commerce
Shopping assistants that integrate with Shopify, WooCommerce, or your custom store
Customer Support
24/7 AI support agents connected to your ticketing system and knowledge base
SaaS Products
In-app assistants that access your product APIs and user management
Internal Tools
AI-powered operations connecting to your ERP, CRM, and databases
Finance & Banking
Account management, transactions, and reporting with your banking systems
Healthcare
Patient portals integrated with your EMR and appointment systems

### E-commerce

Shopping assistants that integrate with Shopify, WooCommerce, or your custom store

### Customer Support

24/7 AI support agents connected to your ticketing system and knowledge base

### SaaS Products

In-app assistants that access your product APIs and user management

### Internal Tools

AI-powered operations connecting to your ERP, CRM, and databases

### Finance & Banking

Account management, transactions, and reporting with your banking systems

### Healthcare

Patient portals integrated with your EMR and appointment systems

### ​
Advanced Features

Beyond basic tools and skills, Lua provides enterprise-grade automation:

Webhooks
HTTP endpoints for external events
Stripe payments, Shopify orders, GitHub deployments—react to events in real-time
Learn More →
Scheduled Jobs
Automated tasks with cron patterns
Daily reports, cleanup tasks, monitoring—automate recurring operations
Learn More →
PreProcessors
Message filtering before your agent
Spam detection, profanity filters, routing, validation—control what reaches your agent
Learn More →
PostProcessors
Response formatting after generation
Disclaimers, branding, translation—enhance every response automatically
Learn More →

### Webhooks

HTTP endpoints for external events
Stripe payments, Shopify orders, GitHub deployments—react to events in real-time
Learn More →

### Scheduled Jobs

Automated tasks with cron patterns
Daily reports, cleanup tasks, monitoring—automate recurring operations
Learn More →

### PreProcessors

Message filtering before your agent
Spam detection, profanity filters, routing, validation—control what reaches your agent
Learn More →

### PostProcessors

Response formatting after generation
Disclaimers, branding, translation—enhance every response automatically
Learn More →

### ​
Production-Ready Examples

See complete implementations across business, healthcare, and IoT/edge computing:

E-commerce Assistant
Shopping experience with cart and checkout using Platform APIs
Customer Support
Zendesk integration with AI knowledge base + webhooks + jobs
Financial Onboarding
KYC verification with Stripe Identity + webhooks + processors
HR Assistant
Employee management with BambooHR + scheduled reports
IoT Smart Light
Control GPIO relays on Raspberry Pi via chat + automation
View All 15 Demos
Business, healthcare, logistics, and IoT/edge computing

### E-commerce Assistant

Shopping experience with cart and checkout using Platform APIs

### Customer Support

Zendesk integration with AI knowledge base + webhooks + jobs

### Financial Onboarding

KYC verification with Stripe Identity + webhooks + processors

### HR Assistant

Employee management with BambooHR + scheduled reports

### IoT Smart Light

Control GPIO relays on Raspberry Pi via chat + automation

### View All 15 Demos

Business, healthcare, logistics, and IoT/edge computing

### ​
Why Developers Choose Lua

🔓 No Vendor Lock-In

⚡ Ship in Hours, Not Months

🎯 Full Control

🚀 Production Ready from Day One

### ​
Helpful Resources

Quick Start Guide
Complete tutorial—install to deploy in 5 minutes
Key Concepts
Understand agents, skills, tools, webhooks, and jobs
API Reference
Complete API documentation with examples
30+ Examples
Working code for external APIs, Platform APIs, and hybrid
CLI Commands
Complete command reference
Chat Widget
Add AI chat to your website

### Quick Start Guide

Complete tutorial—install to deploy in 5 minutes

### Key Concepts

Understand agents, skills, tools, webhooks, and jobs

### API Reference

Complete API documentation with examples

### 30+ Examples

Working code for external APIs, Platform APIs, and hybrid

### CLI Commands

Complete command reference

### Chat Widget

Add AI chat to your website

### ​
Join the Community

Discord Community
Connect with other Lua builders! Get help, share your projects, report bugs, and stay up to date with announcements.

Ready to Build Your First Agent?
Complete tutorial with step-by-step instructions →

### Discord Community

Connect with other Lua builders! Get help, share your projects, report bugs, and stay up to date with announcements.

### Ready to Build Your First Agent?

Complete tutorial with step-by-step instructions →
