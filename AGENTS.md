# AGENTS.md — `outlook-gmail-agent-skills` (`v2.1.0` Production)

Standalone dual-platform skills (**6 skills**) for **Microsoft Outlook & Gmail / Google Calendar** — distilled from **495 DocxNotebook playbook sources** (`613 / 621` ready in DB = `98.7%`) and **118 YouTube catalog videos** (`72` EN / `46` AR).

- **DISCOVERY & BRAND DNA:** Auto-infer language/RTL/inline-CSS in 1 line, then ask the **5 High-Impact Questions** in `skills/outlook-gmail-orchestrator/SKILL.md` (skip only on *"use defaults"*). Inspect client logo and run `templates/brand_signature_builder.py` for AA-contrast dark-mode-safe signatures.
- **ANTI-AI-SLOP CRAFT:** Ban robotic openers (*"I hope this email finds you well"*); concrete subject formula + 1-line above-the-fold CTA + Context Tone Matrix.
- **Skill Routing:** `outlook-gmail-orchestrator` · `outlook-com-graph-and-rules` · `gmail-filters-gcal-and-apps-script` · `outlook-gmail-inbox-zero-rules-and-signatures` · `outlook-gmail-calendar-and-task-automation` · `outlook-gmail-ai-agents-and-workflows`.
- **Safety Rules:** Draft-first (`Display` / `createDraft`); explicit `SendUsingAccount` (never default store!); respect Gmail quotas (`100` / `1,500`), Exchange `30 msg/min`, and outreach caps (`3–5`/day, `2–3h` spacing, immediate circuit breaker); break AI infinite loops via excluded sent-mail folder; zero hardcoded emails/secrets/tokens; pure-ASCII `.bas`; inline-CSS `<table dir="rtl">` for Arabic HTML emails.
- **Starters (`templates/`):** `brand_signature_builder.py` · `outlook_signature_table.html` · `modOutlookDraftSafe.bas` · `gmail_digest_safe.gs` · `sheets_to_gcal_sync.gs`
- **Master Playbook:** `docs/DOCXNOTEBOOK_DISTILLED_PLAYBOOK.md` · **Ecosystem (12 repos):** `docs/guides/OFFICE_ECOSYSTEM_INDEX.md`
