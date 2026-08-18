# nCompass Docs

**URL:** https://docs.ncompass.tech/
**Description:** nCompass docs — profile, view and optimize GPU workloads from inside your editor.

---

## AI agents built for GPU performance optimization

A coding agent that pulls GPU profilers, trace data and your codebase into one loop — automatically surfacing bottlenecks from systems-level traces down to a single kernel's block size, the kind Claude Code, Codex & Cursor miss by default.

Coding Agent Quick Start →
CLI & Trace Sharing

### What is it?

Our agents run as an OpenCode plugin, so they live inside a coding agent you drive from the terminal and work with your own AI subscription. Plugins for Claude Code or GitHub Copilot will be released soon. Most coding agents can write GPU code; they can't see how it runs. This one can.

Once installed, the agent:

Runs the right profiler for the job — nsys, ncu, torch.profile and pyspy — without you wiring anything up.
Analyzes the resulting traces at every level, from system-wide timelines down to individual CUDA kernels and their SASS assembly.
Cross-references a curated knowledge base of GPU optimizations, so its suggestions reflect real-world expert practice instead of guesswork.
Plans, implements and verifies optimizations against your actual codebase — then re-profiles to confirm the win.

New here? The Coding Agent Quick Start walks through install, configuration and a real ~20-minute analysis of a 450MB trace with 13.5M kernels.

### Beyond the agent

Two companion surfaces sit alongside the agent:

NCProf Analyzer — a VSCode / Cursor extension for viewing and collaborating on traces by hand. Group kernels, analyze their performance trace-wide, and add NVTX / Torch Record profiling markers without editing your code. Built for developers who want to drive the analysis themselves.
Trace storage & sharing CLI — store, organize and share trace files from the terminal. See CLI Storage & Sharing.

### Get in touch

If there are features you'd find useful, reach out:

Join our Discord
Contribute to our Discourse
Follow us on LinkedIn and X
