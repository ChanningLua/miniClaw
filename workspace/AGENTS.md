# Multi-Agent Rules

## Lane Isolation

Each agent operates in its own lane. A lane is an independent execution context with private state. No agent may read or mutate another agent's lane state directly.

- Agent state includes: conversation history, tool call results, and session-scoped variables.
- Cross-lane data sharing is prohibited without going through the shared memory layer.

## Shared Memory

All persistent information that must be visible across agents flows through the **MemoryIndex**.

- To share a fact: call `save_memory` with the appropriate category.
- To read shared facts: call `search_memory` or `list_memories`.
- Agents must never assume another agent's memory writes have occurred — always query.

## Naming Convention

Agents follow the pattern: `{role}-{id}`

- `assistant-01` — primary user-facing agent
- `scheduler-01` — heartbeat and cron task executor
- `reviewer-01` — code review specialist

The role prefix determines which tools and permissions the agent receives.

## Coordination

- Agents coordinate via a **message bus**, not direct function calls.
- A message contains: `from`, `to`, `type`, and `payload`.
- Supported message types: `request`, `response`, `event`, `error`.
- If an agent needs another agent's output, it sends a `request` and waits for a `response`. It does not invoke the other agent's tools.
