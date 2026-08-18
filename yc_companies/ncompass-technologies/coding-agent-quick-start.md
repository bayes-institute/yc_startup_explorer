# nCompass Docs

**URL:** https://docs.ncompass.tech/coding-agent-quick-start
**Description:** nCompass docs — profile, view and optimize GPU workloads from inside your editor.

---

## Coding Agent Quick Start

Our agents run as an OpenCode plugin and bring profilers, trace data and your codebase into one loop — automatically surfacing bottlenecks that Claude Code, Codex and Cursor miss by default.

### Dependencies

Nsight Systems — to analyze .nsys-rep files, you need nsys installed on your system.
Nsight Compute — to analyze .ncu-rep files, you need ncu installed on your system.

### Installing the agents

STEP 1
Install OpenCode

Our agents work as an OpenCode plugin. You can use your own API keys for LLMs — i.e. it works with a ChatGPT Pro subscription. Install instructions are at opencode.ai/download.

STEP 2
Generate an API key

Create an API key at platform.ncompass.tech.

STEP 3
Configure OpenCode

Update ~/.config/opencode/opencode.json with the following:

#### Install OpenCode

#### Generate an API key

#### Configure OpenCode

#### Start OpenCode

### How the modes work

The agent automatically runs the appropriate profilers, analyzes the resulting artifacts, and suggests bottlenecks and optimizations. We currently support nsys, ncu, torch.profile and pyspy.

Nc-Ask
Nc-Plan
Nc-Build

#### Nc-Ask

An almost fully restricted mode that asks permission before running anything. Mainly used to query our curated knowledge dataset with the context of your code, to plan how to optimize it.

#### Nc-Plan

A more permissive mode — still asks for exec permissions, but automatically analyzes resulting artifacts and produces a ranking of the most impactful directions for optimization. Iterate with it to build a plan, then switch to Nc-Build for the best implementation.

#### Nc-Build

A fully autonomous mode that doesn't ask for permissions and sets off on a loop to plan, implement, test and optimize your system.

### Demo

The walkthrough below analyzes a 450MB .nsys-rep with 13.5 million kernels. Within ~20 minutes, the agents identify key bottlenecks — from systems-level issues down to specific kernel-level problems.

In this example, the agent finds that for the given use case the MoE Marlin kernels run with a block size that wastes 70% of compute as zeros, due to very low tokens / expert. This level of insight is missed by other coding agents and takes a human expert much longer than 20 minutes to find.

Hit a snag? Raise an issue on our Discord or Discourse.
