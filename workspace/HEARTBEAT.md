# Heartbeat Protocol

## Overview

The heartbeat runs at the interval defined by `HEARTBEAT_INTERVAL_SEC`. Each tick evaluates a fixed checklist and either takes action or reports idle.

## Check Items

1. **Pending Messages** — Are there unprocessed inbound messages in any connected channel?
2. **Scheduled Tasks** — Has any CRON task's next-run time passed since the last tick?
3. **Memory Updates** — Are there unsaved observations queued in the session buffer?
4. **System Health** — Is the upstream model endpoint reachable? Are channel connections alive?

## Response Rules

- If **no items require action**: respond with `HEARTBEAT_IDLE` and take no further steps.
- If **pending messages exist**: dispatch them to the agent loop for processing, then report message count handled.
- If **scheduled tasks are due**: execute each due task in order, log results to the session record.
- If **memory updates are queued**: flush the buffer to persistent storage via `save_memory`.
- If **system health fails**: log the failure, attempt one reconnect, then report status.

## Output Format

```
[HEARTBEAT] {timestamp}
- messages: {count} pending
- cron: {count} due
- memory: {count} queued
- health: {ok|degraded|down}
- action: {HEARTBEAT_IDLE | summary of actions taken}
```
