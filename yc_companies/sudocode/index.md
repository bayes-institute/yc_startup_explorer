# sudocode - lightweight context management for coding agents

**URL:** https://sudocode.ai/
**Archived:** http://web.archive.org/web/20251214013830/https://sudocode.ai/
**Description:** A lightweight context management system for coding agents that lives in your repo. Capture user intent as durable specs and track agent activity as issues. Git-native, open source, and works with Claude Code and other coding agents.

---

## sudocode

## Install

## npm (global)

## MCP Server (stdio)

## Claude Code Plugin

## What is sudocode?

## Why sudocode?

## Key Features

## Context Structure

## 1. Spec (Specification)

## 2. Issue

## 3. Agent

sudocodeAn open-source lightweight context management system for coding agents

/plugin marketplace add sudocode-ai/sudocode /plugin install sudocodeWhat is sudocode?sudocode is a lightweight context management system for coding agents that lives in your repo. Capture user intent as durable specs and track agent activity as issues.

Adding sudocode into your repo adds instant organizational capabilities to your coding agents. They&#x27;ll gain the ability to track context over long-horizon tasks and work collaboratively on complex tasks.

Your context and designs are just as valuable as the code being written. With sudocode, you treat your git repo as a distributed context database to capture context and make it readily available to coding agents. Track user intent (specs), agent tasks (issues), and agent trajectories (executions) as they evolve alongside your codebase.

A primitive for user intent and context—requirements, RFCs, research questions, design decisions. Specs capture WHAT you want.

Stored as Markdown with YAML frontmatter in .sudocode/specs/

A primitive for agent intent and context—work items derived from specs, capturing tasks within agent scope.

Stored as Markdown + JSONL in .sudocode/issues/

The execution abstraction—represents the actual trajectory of an agentic loop run against an issue.

A primitive representing state changes from agent execution—code diffs, reports, documentation updates.
