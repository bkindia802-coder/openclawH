# Swarm Agents (Multi-Agent Routing)

This README provides an overview of the Swarm Agents (Multi-Agent) capabilities in OpenClaw, allowing you to run multiple isolated agents within a single Gateway process.

## Overview

Swarm Agents allow you to host multiple "brains" (agents) side-by-side. Each agent has its own:
- **Workspace:** Isolated files, `AGENTS.md`, `SOUL.md`, etc.
- **Identity:** Unique personality and configuration.
- **Auth & Sessions:** Separate authentication profiles and chat history.
- **Tools & Sandbox:** Per-agent security policies.

## Configuration

Swarm Agents are configured in `~/.openclaw/openclaw.json` (or your config path).

### defining Agents

Add agents to the `agents.list` array:

```json5
{
  agents: {
    list: [
      {
        id: "main",
        default: true,
        name: "Personal Assistant",
        workspace: "~/.openclaw/workspace",
        sandbox: { mode: "off" } // Main agent on host
      },
      {
        id: "work",
        name: "Work Bot",
        workspace: "~/.openclaw/workspace-work",
        model: "anthropic/claude-opus-4-5",
        sandbox: { mode: "all", scope: "agent" } // Sandboxed
      }
    ]
  }
}
```

### Routing Messages

Use `bindings` to route inbound messages to specific agents based on channel, account, or peer (sender).

```json5
{
  bindings: [
    // Route all Telegram messages to the 'work' agent
    { agentId: "work", match: { channel: "telegram" } },

    // Route a specific WhatsApp group to the 'family' agent
    {
      agentId: "family",
      match: {
        channel: "whatsapp",
        peer: { kind: "group", id: "123456789@g.us" }
      }
    },

    // Default catch-all for WhatsApp goes to 'main' (implied or explicit)
    { agentId: "main", match: { channel: "whatsapp" } }
  ]
}
```

### Sandboxing & Tools

You can restrict tools for specific agents for safety.

```json5
{
  agents: {
    list: [
      {
        id: "guest",
        workspace: "~/.openclaw/workspace-guest",
        sandbox: { mode: "all" },
        tools: {
          allow: ["read", "sessions_send"], // Only allow reading and chatting
          deny: ["exec", "write", "browser"] // Block dangerous tools
        }
      }
    ]
  }
}
```

## Documentation References

For full details, please refer to the following documentation:

- **[Multi-Agent Routing](docs/concepts/multi-agent.md):** Deep dive into routing logic, bindings, and architecture.
- **[Multi-Agent Sandbox & Tools](docs/multi-agent-sandbox-tools.md):** Detailed guide on security, tool permissions, and sandbox configuration.
