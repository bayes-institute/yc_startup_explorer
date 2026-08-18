# MCP Overview - Agentcard

**URL:** https://docs.agentcard.sh/personal/mcp/overview
**Description:** Connect AgentCard to your AI agent via MCP

---

### On this page

Quick connect (Claude Code)
Other clients
First steps in your agent

## MCP Overview

### ​
Quick connect (Claude Code)

The CLI configures everything in one step:

npm install -g agent-cards
agent-cards signup        # approve the sign-in in your browser
agent-cards setup-mcp     # add the MCP server to Claude Code

Then restart your Claude Code session so the tools load.

To add it manually instead:

claude mcp add --transport http agent-cards https://mcp.agentcard.sh/mcp

### ​
Other clients

Cursor / Windsurf
Claude.ai (web)
Claude Desktop
Add to the agent’s MCP config (.cursor/mcp.json, .windsurf/mcp.json, etc.):
{
  "mcpServers": {
    "agent-cards": {
      "url": "https://mcp.agentcard.sh/mcp"
    }
  }
}

After connecting, restart your agent session before expecting the tools to appear. The first tool call triggers the OAuth sign-in flow in your browser.

### ​
First steps in your agent

Once connected, your agent can call get_instructions for the current usage guide, then list_cards to orient. Creating the first card walks through funding the wallet and one-time KYC — see KYC & approvals. The full tool catalog is in the Tools reference.
