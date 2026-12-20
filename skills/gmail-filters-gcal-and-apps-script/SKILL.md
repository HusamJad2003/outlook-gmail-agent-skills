---
name: gmail-filters-gcal-and-apps-script
description: Gmail labels/filters, Google Calendar API, MailApp/GmailApp batching (100/1,500 daily quotas) & Apps Script.
---

# gmail-filters-gcal-and-apps-script *(v1.0.0 — Experimental)*

Gmail labels/filters, Google Calendar API, MailApp/GmailApp batching (100/1,500 daily quotas) & Apps Script.

## Core Dual-Platform Rules (Microsoft ↔ Google)
Always default to **draft-first (`Display`)** before sending external mail! On multi-account Outlook explicitly bind `SendUsingAccount`/`store_id`. Respect Gmail/MailApp caps (`100` consumer / `1,500` Workspace recipients/day). Store OAuth/tokens strictly in secret stores.

## Official References & Siblings
- [playbook-and-videos.md](./references/playbook-and-videos.md)
- Ecosystem Index: [`../../docs/guides/OFFICE_ECOSYSTEM_INDEX.md`](../../docs/guides/OFFICE_ECOSYSTEM_INDEX.md)
