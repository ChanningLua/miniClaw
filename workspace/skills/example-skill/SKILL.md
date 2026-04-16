---
name: summarize
trigger: /summarize
description: Summarize the current conversation or a given text
parameters:
  - name: target
    type: string
    default: conversation
    description: What to summarize — "conversation" for the current session, or a text string to summarize directly
  - name: max_length
    type: integer
    default: 200
    description: Approximate maximum word count for the summary
---

# Summarize Skill

## Behavior

When triggered, this skill produces a concise summary of the specified target.

### If target is "conversation"

1. Collect all messages in the current session.
2. Identify the main topics discussed, decisions made, and open questions.
3. Produce a structured summary with sections: **Topics**, **Decisions**, **Open Items**.

### If target is a text string

1. Treat the provided string as the input document.
2. Extract key points, preserving factual claims and action items.
3. Return a single paragraph summary within the `max_length` word limit.

## Output Format

```
## Summary
- **Topics**: [list of main subjects]
- **Decisions**: [list of conclusions reached]
- **Open Items**: [list of unresolved questions]
```

## Constraints

- Do not introduce information not present in the source material.
- If the conversation is too short to summarize meaningfully, respond with: "Session too brief to summarize — fewer than 3 exchanges."
