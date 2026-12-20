# AGENTS.md — `outlook-gmail-agent-skills` (`v1.1.0` Experimental)

Standalone dual-platform skills for **Microsoft Outlook & Gmail / Google Calendar**.

- **STOP & ASK FIRST:** Run the 6-Dim Discovery Gate in `skills/outlook-gmail-orchestrator/SKILL.md` before drafting rules, macros, or scripts (skip only on *"use defaults"*).
- **Safety Rules:** Draft-first by default (`Display` / `createDraft`); explicit `SendUsingAccount` (never default store!); respect Gmail quotas (`100` / `1,500`); zero hardcoded emails/secrets/tokens; pure-ASCII `.bas`.
- **Starters:** `templates/modOutlookDraftSafe.bas` · `templates/gmail_digest_safe.gs`
- **Ecosystem (12 repos):** `docs/guides/OFFICE_ECOSYSTEM_INDEX.md`
