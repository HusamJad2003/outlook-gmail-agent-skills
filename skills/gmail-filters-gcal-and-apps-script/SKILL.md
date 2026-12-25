---
name: gmail-filters-gcal-and-apps-script
description: Gmail search filters, labels, IMAP/SMTP, and quota-safe Apps Script digest automation.
---

# gmail-filters-gcal-and-apps-script *(v2.0.0 — Production)*

Organize **Gmail** with precision search filters, labels, IMAP/App Password setup, and **quota-safe Apps Script** digests (`MailApp` / `GmailApp`).

## When to Use
- High-signal Gmail label filters, scheduled daily digest scripts, HTML-escaped email templating, or Sheet-triggered Gmail drafts.

## Hard Engineering & Safety Guards
- **Quota & Concurrency:** ALWAYS check `MailApp.getRemainingDailyQuota()`, enforce daily buffer (`<=90` consumer / `<=1,400` Workspace) in `PropertiesService`, and wrap triggers in `LockService`.
- **Draft-First Default:** Use `GmailApp.createDraft()` until human-approved for internal digests.
- **Injection & Loop Safety:** Escape external subjects/senders with `escapeHtml_()`, exclude `-from:noreply -from:mailer-daemon -list:*`, and tag processed threads.
- **Zero Secrets & RTL:** Read recipients/queries from `ScriptProperties` only; wrap Arabic HTML in `<div dir="rtl" style="text-align:right">` (inline CSS only — `<style>` is stripped!).

## Verify & Cross-Links
- Dry-run draft test, inspect `remaining` quota, verify Arabic RTL alignment & mobile layout.
- Multiple Inboxes/Signatures -> `outlook-gmail-inbox-zero-rules-and-signatures` · GCal Sync -> `outlook-gmail-calendar-and-task-automation`.

## References & Template
- [playbook-and-videos.md](./references/playbook-and-videos.md)
- Starter: [`gmail_digest_safe.gs`](../../templates/gmail_digest_safe.gs)
