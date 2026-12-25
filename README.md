# Microsoft Outlook & Gmail / Calendar — Agent Skills (`v2.1.0` Production)

> **Dual-Platform Standalone Repo (`v2.1.0` — Production):** Brand-DNA dark-mode-safe email signatures, **5 High-Impact Discovery Questions**, Anti-AI-Slop communication craft, draft-first automation, explicit sender-account binding, quota & anti-ban safety, Inbox Zero triage, idempotent Calendar sync, and AI Email Agents across **Microsoft Outlook** and **Gmail / Google Calendar** — distilled from **`495` DocxNotebook playbook sources** (`263` Part 1 + `232` Part 2; `613 / 621` ready in DB = `98.7%`) and **`118` verified YouTube catalog videos (`72` EN / `46` AR)**.

> **Master Playbook:** [`docs/DOCXNOTEBOOK_DISTILLED_PLAYBOOK.md`](docs/DOCXNOTEBOOK_DISTILLED_PLAYBOOK.md) · **Guide PDF (EN + AR RTL):** [`docs/outlook-gmail-agent-skills_Guide.pdf`](docs/outlook-gmail-agent-skills_Guide.pdf)

## What's New in `v2.1.0` Production (Brand Signature DNA & Human Craft)
- Added **[`templates/brand_signature_builder.py`](templates/brand_signature_builder.py)**: extracts dominant brand accent from any client logo (`--logo`) or explicit `--primary-hex` (pure stdlib fallback), enforces **WCAG 2.2 AA (`>= 4.5:1`)** ink contrast in both light (`#FFFFFF`) and dark (`#0F172A`) modes, and generates borderless Outlook/Gmail-safe LTR or Arabic `dir="rtl"` HTML signatures with `48px` icon slots and zero PII.
- Replaced rote technical intake checklists with **1-line Auto-Inference + 5 High-Impact Communication & Ops Questions**, a **Context Tone & Structure Matrix** (Executive Brief / Cold Outreach / Tender-Legal / Ops Digest), and an **Anti-AI-Slop Email Craft Gate** inside `outlook-gmail-orchestrator`.
- Retains all **6 ultra-lean Production skills**, **495 DocxNotebook sources**, and verified Apps Script / VBA starters from `v2.0.0`.

## Skills (`6`)
| # | Skill | Purpose |
| :-: | :--- | :--- |
| 1 | [`outlook-gmail-orchestrator`](skills/outlook-gmail-orchestrator/SKILL.md) | 5 High-Impact Questions, Brand Signature DNA, Context Matrix & 6-skill router. |
| 2 | [`outlook-com-graph-and-rules`](skills/outlook-com-graph-and-rules/SKILL.md) | Classic COM VBA (`SendUsingAccount`), Graph API, IMAP/App Passwords, Mail Merge & `.pst` archive. |
| 3 | [`gmail-filters-gcal-and-apps-script`](skills/gmail-filters-gcal-and-apps-script/SKILL.md) | Gmail search filters, labels, IMAP/SMTP & quota-safe Apps Script digests. |
| 4 | [`outlook-gmail-inbox-zero-rules-and-signatures`](skills/outlook-gmail-inbox-zero-rules-and-signatures/SKILL.md) | Gmail Multiple Inboxes, 3-folder triage, Rules, Quick Steps, Quick Parts, Brand DNA `48px` signatures & Delay Send. |
| 5 | [`outlook-gmail-calendar-and-task-automation`](skills/outlook-gmail-calendar-and-task-automation/SKILL.md) | Smart Scheduling, Focus Time, Copilot Calendar, idempotent Sheets→GCal sync, Hijri calendar, To-Do & Kanban. |
| 6 | [`outlook-gmail-ai-agents-and-workflows`](skills/outlook-gmail-ai-agents-and-workflows/SKILL.md) | Copilot Studio / Power Automate attachment→Calendar loops, Gemini AI Flows, n8n/Zapier, Dictate & anti-ban guards. |

## Starter Templates (`templates/`)
| Template | Runtime | Verified Check | Purpose |
| :--- | :--- | :--- | :--- |
| [`templates/brand_signature_builder.py`](templates/brand_signature_builder.py) | Python 3.14 (Pillow opt.) | `py_compile` + LTR/RTL + WCAG AA | Logo/hex → Brand-DNA dark-mode-safe borderless HTML signature (`48px` icons, `dir="rtl"` option, zero PII). |
| [`templates/outlook_signature_table.html`](templates/outlook_signature_table.html) | Outlook / Gmail HTML | Python HTML table parser | Static borderless table signature (`48px` icon slots, commented Arabic `dir="rtl"` variant, placeholder-only). |
| [`templates/modOutlookDraftSafe.bas`](templates/modOutlookDraftSafe.bas) | Outlook Classic VBA | Pure ASCII (`non_ascii=0`) | Draft-first `Display`, explicit `SendUsingAccount` lookup, throttle warning & CSV dispatch log. |
| [`templates/gmail_digest_safe.gs`](templates/gmail_digest_safe.gs) | Google Apps Script V8 | `node` `vm.Script` | `100/1500` quota guard, `PropertiesService` daily counter, `LockService`, HTML escaping & `createDraft`. |
| [`templates/sheets_to_gcal_sync.gs`](templates/sheets_to_gcal_sync.gs) | Google Apps Script V8 | `node` `vm.Script` + mock test | Idempotent Sheets→Google Calendar sync (`Event ID`, `onOpen` menu, `LockService`, `sendInvites=false` default). |

## Core Rules & OSS References
Draft-first by default (`Display` / `createDraft`). Always bind explicit sender accounts, respect `100`/`1,500` Gmail quotas, Exchange `30 msg/min` burst caps, and conservative `3–5`/day outreach velocity with `2–3h` spacing and circuit breakers. Prevent AI agent infinite loops via excluded sent-mail folders. Ban robotic AI email openers; lead with a 1-line above-the-fold CTA. Never store secrets or personal addresses in templates.

**OSS & Official:** `microsoftgraph/msgraph-sdk-python` · `googleworkspace/apps-script-samples`

## Connected 12-Repo Office Ecosystem
See [`docs/guides/OFFICE_ECOSYSTEM_INDEX.md`](docs/guides/OFFICE_ECOSYSTEM_INDEX.md) — cross-links all 12 Microsoft + Google standalone agent-skill repos.

## Install (`-Lean` or Full)
```powershell
git clone https://github.com/HusamJad2003/outlook-gmail-agent-skills.git
cd outlook-gmail-agent-skills
.\scripts\install-skills.ps1 -DryRun
.\scripts\install-skills.ps1 -Lean -Force
```

## Research Catalog
- [`data/research_catalogs/outlook-gmail-agent-skills_youtube_catalog.csv`](data/research_catalogs/outlook-gmail-agent-skills_youtube_catalog.csv) (`118` videos: `72` EN / `46` AR)

MIT License © 2026 **Husam Jad** · [GitHub](https://github.com/HusamJad2003/outlook-gmail-agent-skills)
