---
name: gmail-filters-gcal-and-apps-script
description: Gmail filters, labels, Google Calendar sync, and quota-safe Apps Script email automation.
---

# gmail-filters-gcal-and-apps-script *(v1.1.0 — Experimental)*

Organize **Gmail** and **Google Calendar** with high-signal filters/labels, **Apps Script** digests (`MailApp`/`GmailApp`), and **daily quota safety guards**.

## When to Use
- Zero-inbox Gmail label pipelines, scheduled daily digests, Calendar invite workflows, or Sheet-triggered Gmail drafts.

## Hard Engineering & Safety Guards
- **ALWAYS** check `MailApp.getRemainingDailyQuota()` and enforce a safety cap (`<=90` consumer / `<=1,400` Workspace) via `PropertiesService` before loops, wrap triggers in `LockService`, and default to **`GmailApp.createDraft()`** before sending externally!
- **ALWAYS** escape untrusted subject/sender strings before inserting into `htmlBody`, read recipient/query configs from `ScriptProperties` (zero hardcoded emails/secrets), and wrap Arabic emails in `<div dir="rtl" style="text-align:right">`.
- **NEVER** blindly auto-reply to bulk newsletters (`-from:noreply -list:*`) or run duplicate overlapping time-driven triggers.
- **Verify:** Execute dry-run draft test, check `remaining` quota, verify Arabic RTL alignment & mobile readability.

## References & Template
- [playbook-and-videos.md](./references/playbook-and-videos.md) — Gmail quotas, filter operators, Calendar invites, troubleshooting & verified videos.
- Starter: [`gmail_digest_safe.gs`](../../templates/gmail_digest_safe.gs)
