# Introduction - Omnara

**URL:** https://docs.omnara.com/
**Description:** The API for Production-Grade Agents

---

### On this page

Define, launch, converse
What you get
How it fits together
Start here

## Introduction

### ​
Define, launch, converse

Most workflows follow three steps:

Define — use the console or write a small YAML config: an instruction, a model, and the tools the agent may use.
Launch — create an agent from that config. The agent starts working immediately.
Converse — stream its events live, send follow-up input, and resolve the approvals and questions it raises.

### ​
What you get

Durable agents
Agents keep their full history and live state across restarts, disconnects, and provider hiccups.
Humans in the loop
Agents pause for approvals and questions. Tool permissions decide what runs freely and what waits for a person.
Flexible compute
Bring your own machines or let Omnara allocate cloud machines from pools. Offline machines leave and rejoin seamlessly.
Open source, model-agnostic
Start with hosted Omnara or self-host the same control plane and API. Use OpenAI, Anthropic, OpenRouter, or any OpenAI-compatible endpoint.

### Durable agents

Agents keep their full history and live state across restarts, disconnects, and provider hiccups.

### Humans in the loop

Agents pause for approvals and questions. Tool permissions decide what runs freely and what waits for a person.

### Flexible compute

Bring your own machines or let Omnara allocate cloud machines from pools. Offline machines leave and rejoin seamlessly.

### Open source, model-agnostic

Start with hosted Omnara or self-host the same control plane and API. Use OpenAI, Anthropic, OpenRouter, or any OpenAI-compatible endpoint.

### ​
How it fits together

An organization owns the shared resources: projects, secrets, model providers, machines.
A project scopes agents and the grants that decide which shared resources they may use.
An agent is one durable conversation with its config, tool calls, and history.
You send inputs, stream events, and resolve interactions when the agent needs you.

How Omnara works walks through this object model in detail.

### ​
Start here

Quickstart
Launch an agent and stream its first reply in about ten minutes
How Omnara works
The object model, the agent loop, and how access control fits together
Repo Slack agent
The flagship example: a Slack bot doing engineering work on a real repository, on its own cloud machine
API reference
Conventions, authentication, errors, and every endpoint

### Quickstart

Launch an agent and stream its first reply in about ten minutes

### How Omnara works

The object model, the agent loop, and how access control fits together

### Repo Slack agent

The flagship example: a Slack bot doing engineering work on a real repository, on its own cloud machine

### API reference

Conventions, authentication, errors, and every endpoint
