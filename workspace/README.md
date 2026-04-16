# Workspace — Agent Configuration Architecture

This directory is a complete, production-inspired Agent workspace configuration template. It demonstrates how to structure the "system prompt" layer of an AI Agent using composable Markdown files.

## Architecture Overview

```
workspace/
├── README.md        ← You are here: architecture guide
│
│  ── Core Loading Chain (ordered) ──────────────────
├── SOUL.md          — 1st: Agent personality (tone, values, behavioral rules)
├── IDENTITY.md      — 2nd: Role boundaries and capability scope
├── TOOLS.md         — 3rd: Available tool registry with parameter types
├── BOOTSTRAP.md     — 4th: Startup loading sequence (this structure)
├── USER.md          — 5th: User context template (filled per session)
│
│  ── Supplementary Modules ─────────────────────────
├── AGENTS.md        — Multi-agent coordination rules
├── HEARTBEAT.md     — Heartbeat check protocol
├── MEMORY.md        — Persistent memory store (cross-session)
├── CRON.json        — Scheduled task definitions
│
│  ── Extensions ────────────────────────────────────
└── skills/
    └── example-skill/
        └── SKILL.md — Skill extension example
```

## Loading Order

The workspace uses a 5-layer core loading chain, followed by supplementary modules:

```
┌─────────────────────────────────────────────┐
│  Layer 1: SOUL.md                           │
│  Personality foundation — colors everything │
├─────────────────────────────────────────────┤
│  Layer 2: IDENTITY.md                       │
│  Role scope — what the agent can/cannot do  │
├─────────────────────────────────────────────┤
│  Layer 3: TOOLS.md                          │
│  Tool registry — available capabilities     │
├─────────────────────────────────────────────┤
│  Layer 4: BOOTSTRAP.md                      │
│  Structural self-awareness                  │
├─────────────────────────────────────────────┤
│  Layer 5: USER.md                           │
│  User-specific overrides and context        │
└─────────────────────────────────────────────┘
         ↓ then supplementary modules ↓
   AGENTS.md · HEARTBEAT.md · MEMORY.md · CRON.json
         ↓ then auto-discovered ↓
       skills/*/SKILL.md
```

## Design Principles

- **Separation of concerns**: Each file owns one aspect of agent behavior
- **Layered override**: Later layers can override earlier ones (USER > SOUL)
- **Template-ready**: USER.md uses `{{PLACEHOLDER}}` syntax for per-session customization
- **Extensible**: Drop a new `skills/<name>/SKILL.md` to add capabilities

## Related

- See [BOOTSTRAP.md](BOOTSTRAP.md) for the detailed loading sequence specification
- See the main [README](../README.md) for the full project overview
