# Bootstrap: Workspace Loading Sequence

## Purpose

This file documents the structure of the `workspace/` directory and the order in which configuration files are loaded when an agent session starts.

## Directory Layout

```
workspace/
  SOUL.md          — Agent personality definition (tone, values, behavioral rules)
  IDENTITY.md      — Role positioning and capability boundaries
  TOOLS.md         — Available tool definitions with parameters and types
  HEARTBEAT.md     — Heartbeat check protocol and response rules
  MEMORY.md        — Persistent memory entries from prior sessions
  BOOTSTRAP.md     — This file. Explains structure and loading order
  USER.md          — Current user context (name, preferences, project goals)
  AGENTS.md        — Multi-agent isolation and coordination rules
  CRON.json        — Scheduled task definitions in cron format
  skills/          — Auto-discovered skill modules (one directory per skill)
```

## Loading Order

The workspace uses a layered loading sequence. Each layer builds on the previous:

```
Session Start
     │
     ▼
┌──────────┐   Sets personality foundation
│ SOUL.md  │   (tone, values, behavioral rules)
└────┬─────┘
     ▼
┌────────────┐   Scopes role and capabilities
│IDENTITY.md │   (what the agent can/cannot do)
└────┬───────┘
     ▼
┌──────────┐   Registers available tools
│ TOOLS.md │   (definitions, parameters, types)
└────┬─────┘
     ▼
┌─────────────┐   Structural self-awareness
│BOOTSTRAP.md │   (this file)
└────┬────────┘
     ▼
┌──────────┐   User-specific overrides
│ USER.md  │   (name, preferences, goals)
└────┬─────┘
     ▼
  Supplementary
     │
     ├─→ AGENTS.md     (if multi-agent mode active)
     ├─→ HEARTBEAT.md  (if HEARTBEAT_ENABLED=true)
     ├─→ CRON.json     (parsed → scheduler)
     ├─→ MEMORY.md     (loaded → memory index)
     └─→ skills/*/     (auto-discovered)
```

Files are loaded in a specific sequence to establish context layers:

1. **SOUL.md** — Loaded first. Sets the foundational personality that colors all subsequent behavior.
2. **IDENTITY.md** — Loaded second. Scopes what the agent is and what it cannot do.
3. **TOOLS.md** — Loaded third. Registers the tool set available for the session.
4. **BOOTSTRAP.md** — Loaded fourth. Provides structural awareness of the workspace itself.
5. **USER.md** — Loaded fifth. Applies user-specific overrides and context.

After the core files, the system loads supplementary configuration:

6. **AGENTS.md** — Coordination rules (loaded if multi-agent mode is active).
7. **HEARTBEAT.md** — Heartbeat protocol (loaded if `HEARTBEAT_ENABLED=true`).
8. **CRON.json** — Scheduled tasks (parsed and registered with the scheduler).
9. **MEMORY.md** — Memory entries (loaded into the memory index for retrieval).

## Skill Discovery

The `skills/` directory is scanned automatically at startup. Each subdirectory containing a `SKILL.md` file is registered as an available skill. Skills are matched by their `trigger` field and invoked when the user issues the corresponding command.
