---
name: outlook-com-graph-and-rules
description: Outlook Rules, Calendar, Power Query Exchange import, multi-account SendUsingAccount guard & draft-first COM.
---

# outlook-com-graph-and-rules *(v1.0.0 — Experimental)*

Outlook Rules, Calendar, Power Query Exchange import, multi-account SendUsingAccount guard & draft-first COM.

## Core Dual-Platform Rules (Microsoft ↔ Google)
Always default to **draft-first (`Display`)** before sending external mail! On multi-account Outlook explicitly bind `SendUsingAccount`/`store_id`. Respect Gmail/MailApp caps (`100` consumer / `1,500` Workspace recipients/day). Store OAuth/tokens strictly in secret stores.

## Official References & Siblings
- [playbook-and-videos.md](./references/playbook-and-videos.md)
- Ecosystem Index: [`../../docs/guides/OFFICE_ECOSYSTEM_INDEX.md`](../../docs/guides/OFFICE_ECOSYSTEM_INDEX.md)
