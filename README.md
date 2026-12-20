# Microsoft Outlook & Gmail / Calendar — Agent Skills (`v1.1.0` Experimental)

> **Dual-Platform Standalone Repo (`v1.1.0` — Experimental / Preview):** Draft-first email automation, explicit sender-account binding, quota safety, Classic vs. New Outlook migration, inbox Rules/Filters, and Arabic RTL HTML across **Microsoft Outlook** and **Gmail / Google Calendar** — distilled from **`118` verified YouTube videos (`72` EN / `46` AR)**.

> **Guide PDF (EN + AR RTL):** [`docs/outlook-gmail-agent-skills_Guide.pdf`](docs/outlook-gmail-agent-skills_Guide.pdf)

## What's New in `v1.1.0`
- Added **STOP & ASK 6-Dimension Discovery Gate** inside `outlook-gmail-orchestrator`.
- Expanded all 3 `references/playbook-and-videos.md` guides (`4.9–5.5 KB` each) with Classic vs. New Outlook break matrix, official sending quotas, Graph API patterns, Gmail operators, Arabic RTL HTML table layout, and troubleshooting tables.
- Added 2 syntax-verified, secret-free starter templates under `templates/`.

## Skills (`3`)
| # | Skill | Purpose |
| :-: | :--- | :--- |
| 1 | [`outlook-gmail-orchestrator`](skills/outlook-gmail-orchestrator/SKILL.md) | Router + 6-Dim Discovery Gate + sender-safety governance. |
| 2 | [`outlook-com-graph-and-rules`](skills/outlook-com-graph-and-rules/SKILL.md) | Classic COM VBA (`SendUsingAccount`), Graph API, Rules & Quick Steps. |
| 3 | [`gmail-filters-gcal-and-apps-script`](skills/gmail-filters-gcal-and-apps-script/SKILL.md) | Gmail search filters, Google Calendar sync & quota-safe Apps Script digests. |

## Starter Templates (`templates/`)
| Template | Runtime | Verified Check | Purpose |
| :--- | :--- | :--- | :--- |
| [`templates/modOutlookDraftSafe.bas`](templates/modOutlookDraftSafe.bas) | Outlook Classic VBA | Pure ASCII (`non_ascii=0`) | Draft-first `Display`, explicit `SendUsingAccount` lookup, throttle warning & CSV dispatch log. |
| [`templates/gmail_digest_safe.gs`](templates/gmail_digest_safe.gs) | Google Apps Script V8 | `node` `vm.Script` | `100/1500` quota guard, `PropertiesService` daily counter, `LockService`, HTML escaping & `createDraft`. |

## Core Rules & OSS References
Draft-first by default (`Display` / `createDraft`). Always bind explicit sender accounts, obey `100`/`1,500` Gmail quotas & Exchange `30 msg/min` limits, never store secrets or personal addresses in templates, and use inline-CSS `<table dir="rtl">` for Arabic HTML emails.

**OSS & Official:** `microsoftgraph/msgraph-sdk-python` · `googleworkspace/apps-script-samples`

## Connected 12-Repo Office Ecosystem
See [`docs/guides/OFFICE_ECOSYSTEM_INDEX.md`](docs/guides/OFFICE_ECOSYSTEM_INDEX.md) — links to **Excel/Sheets (`28`)**, **PowerPoint/Slides (`27`)**, **Access/SharePoint (`12`)**, plus all 9 standalone dual-platform repos.

## Install (`-Lean`)
```powershell
git clone https://github.com/HusamJad2003/outlook-gmail-agent-skills.git
cd outlook-gmail-agent-skills
.\scripts\install-skills.ps1 -Lean -Force
```

## Research Catalog
- [`data/research_catalogs/outlook-gmail-agent-skills_youtube_catalog.csv`](data/research_catalogs/outlook-gmail-agent-skills_youtube_catalog.csv) (`118` videos)

MIT License © 2026 **Husam Jad** · `husam.jad@outlook.com`
