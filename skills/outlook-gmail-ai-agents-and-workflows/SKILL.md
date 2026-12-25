---
name: outlook-gmail-ai-agents-and-workflows
description: Copilot Studio, Power Automate attachment-to-Calendar loops, Gemini AI Flows, n8n/Zapier, Voice Dictate, and anti-ban safety guards.
---

# outlook-gmail-ai-agents-and-workflows *(v2.0.0 — Production)*

Design safe **AI email agents** and **cloud automation flows** across **Copilot Studio**, **Power Automate**, **Google Workspace Studio / Gemini AI Flows**, **n8n / Zapier**, and **Voice Dictate** — protected by loop-breakers and strict outreach anti-ban guardrails.

## When to Use
- Extracting structured calendar events or invoice data from email attachments, building AI auto-drafting/triage agents, automating Excel-to-OneDrive Mail Merge, or enforcing outreach safety limits.

## Hard Safety & Anti-Ban Guards
- **Infinite-Loop Prevention:** ALWAYS route automated agent-sent mail into a dedicated excluded folder/label so the agent NEVER replies to itself!
- **Human-in-the-Loop:** Default AI outputs (Copilot, Gemini, n8n JSON) to **Draft / approval** before sending externally; always run `Test run` first.
- **Outreach Velocity Caps:** Max **`3–5` cold/external emails/day**, spaced **`2–3 hours` apart** during business hours, zero duplicate recipients/subjects, immediate **circuit breaker** on any block/bounce/429 warning.
- **Domain Hygiene:** Align **SPF + DKIM + DMARC**; use a dedicated ESP for bulk marketing.
- **Zero Secrets:** Store API keys, webhook URLs, and OAuth tokens in vault/env/ScriptProperties only.

## Verify
- Test attachment parser on 1 sample email, confirm loop-breaker rule moves bot mail, verify JSON schema output & throttle counter.

## Reference
- [ai-agents-workflows-and-safety-playbook.md](./references/ai-agents-workflows-and-safety-playbook.md)
