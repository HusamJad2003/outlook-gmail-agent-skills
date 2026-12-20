# AGENTS.md — `outlook-gmail-agent-skills` (`v1.0.0` Experimental)

Standalone dual-platform skills for **Microsoft Outlook & Gmail / Calendar** (works on BOTH Microsoft 365 & Google Workspace!).

- Rules: Always default to **draft-first (`Display`)** before sending external mail! On multi-account Outlook explicitly bind `SendUsingAccount`/`store_id`. Respect Gmail/MailApp caps (`100` consumer / `1,500` Workspace recipients/day). Store OAuth/tokens strictly in secret stores.
- Full 12-repo ecosystem: `docs/guides/OFFICE_ECOSYSTEM_INDEX.md`
