# Microsoft Outlook & Gmail / Calendar — Agent Skills (`v1.0.0` Experimental)

> **Dual-Platform Standalone Repo (`v1.0.0` — Experimental / Preview):** Built to work seamlessly across **BOTH Microsoft 365 AND Google Workspace** — distilled from **`118` verified YouTube videos (`72` EN / `46` AR)** via `YouTube Data API v3` (metadata & chapters only).

## Skills (`3`)
| # | Skill | Purpose |
| :-: | :--- | :--- |
| 1 | [`outlook-gmail-orchestrator`](skills/outlook-gmail-orchestrator/SKILL.md) | Router & security gate for Microsoft Outlook / Graph API and Gmail / Google Calendar / Apps Script. |
| 2 | [`outlook-com-graph-and-rules`](skills/outlook-com-graph-and-rules/SKILL.md) | Outlook Rules, Calendar, Power Query Exchange import, multi-account SendUsingAccount guard & draft-first COM. |
| 3 | [`gmail-filters-gcal-and-apps-script`](skills/gmail-filters-gcal-and-apps-script/SKILL.md) | Gmail labels/filters, Google Calendar API, MailApp/GmailApp batching (100/1,500 daily quotas) & Apps Script. |

## Core Rules & OSS References
Always default to **draft-first (`Display`)** before sending external mail! On multi-account Outlook explicitly bind `SendUsingAccount`/`store_id`. Respect Gmail/MailApp caps (`100` consumer / `1,500` Workspace recipients/day). Store OAuth/tokens strictly in secret stores.

**OSS & Official:** `microsoftgraph/msgraph-sdk-for-python` · `googleworkspace/python-samples`

## Connected 12-Repo Office Ecosystem
See [`docs/guides/OFFICE_ECOSYSTEM_INDEX.md`](docs/guides/OFFICE_ECOSYSTEM_INDEX.md) — links to **Excel/Sheets (`28`)**, **PowerPoint/Slides (`27`)**, **Access/SharePoint (`12`)**, plus all 9 standalone dual-platform repos!

## Install (`-Lean`)
```powershell
git clone https://github.com/HusamJad2003/outlook-gmail-agent-skills.git
cd outlook-gmail-agent-skills
.\scripts\install-skills.ps1 -Lean -Force
```

## Research Catalog
- [`data/research_catalogs/outlook-gmail-agent-skills_youtube_catalog.csv`](data/research_catalogs/outlook-gmail-agent-skills_youtube_catalog.csv) (`118` videos)

MIT License © 2026 **Husam Jad** · `husam.jad@outlook.com`

> **Guide PDF (EN + AR RTL):** [`docs/outlook-gmail-agent-skills_Guide.pdf`](docs/outlook-gmail-agent-skills_Guide.pdf)
