---
name: outlook-gmail-orchestrator
description: Router and 6-Dim Discovery Gate for Microsoft Outlook and Gmail/Calendar automation.
---

# outlook-gmail-orchestrator *(v1.1.0 — Experimental)*

Intake, sender-safety governance, and routing hub for **Microsoft Outlook (Classic COM / Graph)** and **Gmail / Google Calendar (Filters / Apps Script)**.

> **12-Repo Index:** [`OFFICE_ECOSYSTEM_INDEX.md`](../../docs/guides/OFFICE_ECOSYSTEM_INDEX.md)

## STOP & ASK — 6-Dimension Discovery Gate
STOP before drafting rules, macros, or email scripts. Confirm in one concise message (skip ONLY on *"use defaults"*):
1. **Platform & Client:** Classic Outlook Desktop (COM/VBA), New Outlook / M365 Graph, Gmail, or Dual-Platform?
2. **Sender Account & Policy:** Which explicit `SendUsingAccount` / sender mailbox is authorized (never rely on default store!)?
3. **Mode (Draft vs Send):** Always default to **Draft-First (`Display` / `createDraft`)**, or approved automated internal digest?
4. **Volume & Quotas:** Messages/day (consumer Gmail `100` vs Workspace `1,500`; Exchange bursts) and throttling cadence?
5. **Language, RTL & Signatures:** EN LTR, Arabic RTL (`dir="rtl"` HTML), or bilingual; attachment format (PDF/CSV)?
6. **Automation Stack:** Outlook Rules / Quick Steps, VBA COM, Microsoft Graph, Power Automate, or Gmail Apps Script?

## Routing & Core Guards
- **Outlook Desktop / COM / Graph / Rules** -> `outlook-com-graph-and-rules`.
- **Gmail Filters / Google Calendar / Apps Script** -> `gmail-filters-gcal-and-apps-script`.
- **ALWAYS** draft-first by default, bind sender account explicitly, obey daily quotas, and store IDs/tokens in `ScriptProperties` / env vars.
- **Verify:** Inspect draft `From:` + `To:` + attachments + RTL HTML rendering before sending.

## References & Templates
- [playbook-and-videos.md](./references/playbook-and-videos.md) — Parity, quotas, deliverability rules & verified videos.
- Starters: [`modOutlookDraftSafe.bas`](../../templates/modOutlookDraftSafe.bas) · [`gmail_digest_safe.gs`](../../templates/gmail_digest_safe.gs)
