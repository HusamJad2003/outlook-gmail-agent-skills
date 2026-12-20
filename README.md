# outlook-gmail-orchestrator — Parity, Quotas & Safety Playbook (`v1.1.0` Experimental)

Reference architecture for routing **Microsoft Outlook** and **Gmail / Google Calendar** safely across personal, executive, and enterprise mailboxes — with zero accidental wrong-account sends and zero quota bans.

---

## 1. Platform Comparison: Outlook vs. Gmail

| Criterion | Microsoft Outlook (Classic / M365) | Gmail / Google Workspace | Best Fit |
| :--- | :--- | :--- | :--- |
| **Desktop VBA / COM Automation** | Classic Outlook YES · **New Outlook NO!** | No local COM (browser/API only) | Classic Outlook / Graph |
| **Cloud REST API** | Microsoft Graph (`Mail.Send`, `Mail.ReadWrite`) | Gmail API + Apps Script `GmailApp` | Both |
| **Organization Model** | Nested folders + Categories + Flags | Flat **Labels** (1 message can hold many!) | Gmail for multi-tag triage |
| **Rules Engine** | Server/client Rules + Quick Steps | Search-based Filters + `Skip Inbox` | Both |
| **Shared Team Mailboxes** | Native Shared Mailboxes + Send As | Collaborative Inbox (Google Groups) / Delegation | Outlook for classic roles |
| **AI Assistant** | Copilot in Outlook (summarize, draft, coach) | Gemini in Gmail (`Help me write`, thread summary) | Match ecosystem |

---

## 2. Official Sending Quotas & Anti-Spam Ceilings

| Platform / Tier | Daily Recipient / Message Cap | Practical Safe Ceiling | Throttling Rule |
| :--- | :--- | :--- | :--- |
| **Consumer Gmail (`@gmail.com`)** | `100` recipients/day (Apps Script) / `500` web UI | **`<= 90`/day** | Draft-first + buffer |
| **Google Workspace (Paid)** | `1,500` recipients/day (Apps Script) / `2,000` SMTP | **`<= 1,400`/day** | Chunk across hours |
| **Exchange Online / M365** | `10,000` recipients/day · `30` msg/min burst | **`<= 20` msg/min** | Never blast >50 at once |
| **Word + Outlook Mail Merge** | Governed by Exchange `30/min` cap | **50–100 batch test** | Use bulk ESP for marketing! |

> **Deliverability Golden Rule:** Never use Outlook VBA or Gmail Apps Script for cold marketing blasts! Domain blacklisting hits transactional invoices and executive emails. Use dedicated ESPs (Resend/Postmark/SES) with **SPF + DKIM + DMARC** aligned.

---

## 3. Outlook ↔ Gmail Feature Parity Table

| Feature | Microsoft Outlook | Gmail | Migration Caveat |
| :--- | :--- | :--- | :--- |
| Multi-tag organization | Categories (keep in Inbox) | Labels (`Apply label`) | Nested Outlook folders flatten to `/` labels |
| One-click triage | Quick Steps | Keyboard shortcuts (`e` archive, `l` label) + Stars | Enable Shortcuts in Gmail Settings |
| Send Later / Schedule | `Options > Delay Delivery` / Schedule Send | `Schedule send` dropdown | Classic Delay Delivery needs app open (Exchange online differs) |
| Server Auto-Responder | Automatic Replies (Out of Office) | Vacation responder | Verify internal vs external copy separately |
| Calendar Invites | `.ics` / Teams meeting link | `.ics` / Google Meet link | Check timezone (`UTC+3` vs DST shifts!) |
| Arabic RTL HTML Email | `<div dir="rtl" style="text-align:right;font-family:Segoe UI,Arial">` | Same inline CSS (stripped `<style>` tags!) | Always inline CSS — never rely on `<head>` styles |

---

## 4. Sender-Separation & Draft-First Safety Policy

1. **Explicit Account Binding:** Never assume the default mailbox is the intended company sender. Always require and verify `SendUsingAccount` (Outlook COM) or exact `/users/{sender}` path (Graph).
2. **Draft-First Default:** All generated scripts default to **Save Draft (`Display False` / `createDraft`)**. Automated sending is strictly limited to approved internal digests after dry-run testing.
3. **Zero Hardcoded Addresses or Secrets:** Store recipient/mailbox configs and webhook keys in environment variables or `PropertiesService.getScriptProperties()`.
4. **Human Sign-Off Checklist (Before Sending):** Verify `From:`, `To:/CC:/BCC:`, subject typo check, attachment size (`<20 MB` email limit — link Drive/OneDrive for larger files!), and Arabic RTL rendering.

---

## 5. Top Verified YouTube Videos (`118` total: `72` EN / `46` AR)

*All URLs & integer view counts verified verbatim from `data/research_catalogs/outlook-gmail-agent-skills_youtube_catalog.csv`:*
- [BEST Way to Organize Gmail Inbox](https://www.youtube.com/watch?v=oLdHnWLbn4A) — *Kevin Stratvert* (`1,074,528`v, EN)
- [How to Use Microsoft Copilot in Outlook & Teams](https://www.youtube.com/watch?v=RY1NRd-aoyI) — *Kevin Stratvert* (`788,170`v, EN)
- [This Copilot Trick Turns Outlook Into Your Executive Assistant](https://www.youtube.com/watch?v=xkSWoo_-OgY) — *T-Minus365* (`456,573`v, EN)
- [How to Create Rules in Outlook](https://www.youtube.com/watch?v=87cqwadac6Y) — *Kevin Stratvert* (`390,958`v, EN)
- [دليلك لتعلم برنامج اوت لوك بالتفصيل - Outlook](https://www.youtube.com/watch?v=4eD46dpxf2w) — *Nology - نولوجي* (`854,617`v, AR)
- [شرح برنامج الآوتلوك بالكامل Outlook](https://www.youtube.com/watch?v=shcPu2KFVHU) — *ALMUNTHIR SAFFAN* (`663,217`v, AR)
- [ازاي تستقبل الرسائل في مجلد خاص لكل مرسل تلقائي علي Outlook](https://www.youtube.com/watch?v=ION2Z2xURT0) — *Ahmed Hamada* (`141,418`v, AR)
- [جدولة الرسائل وارسالها في الميعاد المحدد - outlook](https://www.youtube.com/watch?v=O7WmEfuFVho) — *Ahmed Hamada* (`62,411`v, AR)
""", encoding="utf-8")

(O_DIR := pathlib.Path(r"C:\skills projects\skils Outlook\outlook-gmail-agent-skills"))

(O_DIR / "skills/outlook-com-graph-and-rules/references/playbook-and-videos.md").write_text("""# Outlook Classic COM, Graph API, Rules & Arabic HTML (`v1.1.0` Experimental)

Production guide for **Classic Outlook VBA/COM**, **New Outlook migration**, **Microsoft Graph REST API**, inbox **Rules**, **Quick Steps**, and safe **Arabic RTL HTML** email formatting. Companion starter: [`templates/modOutlookDraftSafe.bas`](../../../templates/modOutlookDraftSafe.bas).

---

## 1. Classic Outlook vs. New Outlook for Windows (Critical Break!)

| Capability | Classic Outlook (Win32) | New Outlook for Windows (WebView2) |
| :--- | :--- | :--- |
| VBA / `CreateObject("Outlook.Application")` | **Supported** | **NOT supported** (no COM server!) |
| `.pst` offline archive automation | Supported | Very limited / migrating |
| Microsoft Graph REST API | Supported | **Recommended replacement** |
| Power Automate Cloud Flows | Supported | **Recommended replacement** |
| Web Add-ins (`Office.js`) | Supported | Supported |

> **Rule:** Before writing any Outlook VBA script, confirm the user runs **Classic Outlook** (has `File` menu + `Developer` tab). Otherwise deliver a **Microsoft Graph API** or **Power Automate** workflow!

---

## 2. Safe Multi-Account COM Binding (`SendUsingAccount`)

Omitting `SendUsingAccount` sends email from Outlook's **default store** — the #1 multi-account corporate email incident!
1. Loop `olApp.Session.Accounts` and compare `LCase$(Trim$(acc.SmtpAddress))` against an explicit caller parameter.
2. **Fail loudly (`Err.Raise`)** if the exact SMTP account is missing — **never** silently fall back to the default mailbox!
3. Call `.Save` + `.Display False` (draft-first). Only allow `.Send` behind an explicit boolean opt-in and batch throttle check (`<=50`).
4. Note: In late-bound Excel-to-Outlook VBA, avoid requiring an early-bound `Microsoft Outlook Object Library` reference (`0 = olMailItem`).
5. **Security Prompt Note:** Corporate antivirus updates out of date can trigger the Outlook Object Model Guard prompt — never tell users to disable AV or turn off programmatic access globally!

---

## 3. Microsoft Graph API `sendMail` / Draft Pattern

Use least-privilege delegated or app scopes (`Mail.ReadWrite` for drafts, `Mail.Send` only when auto-sending is approved):
- **Create Draft (Preferred!):** `POST https://graph.microsoft.com/v1.0/users/{sender-upn}/messages`
- **Send Existing Draft:** `POST https://graph.microsoft.com/v1.0/users/{sender-upn}/messages/{id}/send`
- **Attach Large Files (`>3 MB`):** Use `createUploadSession` (standard base64 inline attachments fail above `3–4 MB` in Graph!).
- **Throttling (`429`):** Honor the `Retry-After` HTTP header with exponential backoff (`2s -> 8s -> 30s`).
- **Token Security:** Load OAuth secrets/refresh tokens strictly from OS keyring / env vars — never inside scripts or Git.

---

## 4. High-Signal Outlook Rules & Quick Steps

1. **Sender-to-Folder Rule:** Match `from specific address` or `domain` → `Move to folder` + `Stop processing more rules` (always check `Stop processing` so lower rules don't double-move!).
2. **CC-Only Noise Filter:** Condition `Where my name is NOT in the To box` → `Move to CC_Review` + apply muted Category.
3. **VIP / Urgent Bypass:** Sender in VIP contact group → `Flag for follow up` + `Desktop alert`.
4. **Quick Step "File + Reply + Done":** Combine `Mark as Read` + `Flag Complete` + `Move to Archive` + single hotkey (`Ctrl+Shift+1`).

---

## 5. Arabic RTL HTML Email Pattern & Troubleshooting

Outlook desktop renders email using **Word's HTML engine** (not Chrome!). Inline CSS works; flexbox/CSS grid break!

```html
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" dir="rtl"
       style="font-family:Segoe UI,Tahoma,Arial,sans-serif;color:#0F172A;text-align:right">
  <tr>
    <td style="padding:16px;background:#FFFFFF;border-top:4px solid #1B3A5C">
      <p style="margin:0 0 8px 0;font-size:14px">السلام عليكم ورحمة الله وبركاته،</p>
      <p style="margin:0;font-size:13px;color:#334155">مرفق التقرير التنفيذي المحدّث بصيغة PDF.</p>
    </td>
  </tr>
</table>
```

| Symptom | Root Cause | Exact Fix |
| :--- | :--- | :--- |
| Email went out from wrong account | Omitted `SendUsingAccount` | Look up exact `SmtpAddress` and fail loudly if missing |
| `ActiveX component can't create object` | New Outlook for Windows installed | Switch to Microsoft Graph API or Classic Outlook |
| Arabic signature flips left in Outlook | Missing `dir="rtl"` on outer `<table>` | Wrap full HTML fragment inside `<table dir="rtl">` |
| Attachment `>20 MB` bounces | Mail server size cap | Upload to OneDrive/SharePoint + share view link |
| Graph returns `429 Too Many Requests` | Burst > mailbox concurrency | Respect `Retry-After` header with backoff |

---

## 6. Top Verified YouTube Videos (Outlook & Rules)
- [How to Create Rules in Outlook](https://www.youtube.com/watch?v=87cqwadac6Y) — *Kevin Stratvert* (`390,958`v, EN)
- [How to Use Microsoft Copilot in Outlook & Teams](https://www.youtube.com/watch?v=RY1NRd-aoyI) — *Kevin Stratvert* (`788,170`v, EN)
- [دليلك لتعلم برنامج اوت لوك بالتفصيل - Outlook](https://www.youtube.com/watch?v=4eD46dpxf2w) — *Nology - نولوجي* (`854,617`v, AR)
- [شرح برنامج الآوتلوك بالكامل Outlook](https://www.youtube.com/watch?v=shcPu2KFVHU) — *ALMUNTHIR SAFFAN* (`663,217`v, AR)
- [جدولة الرسائل وارسالها في الميعاد المحدد](https://www.youtube.com/watch?v=O7WmEfuFVho) — *Ahmed Hamada* (`62,411`v, AR)
""", encoding="utf-8")

(O_DIR / "skills/gmail-filters-gcal-and-apps-script/references/playbook-and-videos.md").write_text("""# Gmail Filters, Google Calendar & Quota-Safe Apps Script (`v1.1.0` Experimental)

Deep implementation playbook for **Gmail search-based triage**, **Google Calendar scheduling**, and **quota-safe Apps Script digests** (`MailApp` / `GmailApp` / `PropertiesService`). Companion starter: [`templates/gmail_digest_safe.gs`](../../../templates/gmail_digest_safe.gs).

---

## 1. High-Leverage Gmail Search Operators (Build Filters Directly!)

| Operator Example | Exact Purpose |
| :--- | :--- |
| `has:attachment larger:5M` | Locate storage hogs quickly |
| `is:unread newer_than:1d -category:promotions -category:social` | High-signal daily digest query |
| `from:(@vendor.example) (invoice OR receipt OR فاتورة)` | Auto-label AP invoices in EN + AR |
| `list:(*)` OR `unsubscribe` | Route bulk newsletters away from primary inbox |
| `to:me -cc:me` | Direct action-required threads only |
| `label:waiting-reply older_than:5d` | Follow-up SLA nudges |
| `after:2026/01/01 before:2026/07/01` | Audit date-window export (`YYYY/MM/DD`) |

**Filter Best Practice:** Pair `Skip the Inbox (Archive it)` + `Apply the label` + `Never send it to Spam` (for trusted invoices/alerts!) — test the search query first to verify zero false positives before saving!

---

## 2. Apps Script Quota Guard & Trigger Architecture

1. **Daily Quota Realities:**
   - Consumer `@gmail.com`: **`100` recipients/day** via `GmailApp`/`MailApp` — set `DAILY_LIMIT_CAP = 90`.
   - Paid Google Workspace: **`1,500` recipients/day** — set `DAILY_LIMIT_CAP = 1400`.
2. **Always Check Before Loops:** Call `MailApp.getRemainingDailyQuota()` and read a daily-reset counter in `PropertiesService.getScriptProperties()` (`QUOTA_DATE` + `QUOTA_USED`).
3. **Always Concurrency-Lock:** Wrap time-driven triggers inside `LockService.getScriptLock().waitLock(20000)` with `finally { lock.releaseLock(); }`.
4. **HTML Injection Safety:** Escape `<`, `>`, `&`, `"` in email subjects and sender names (`escapeHtml_()`) before assembling `htmlBody` — untrusted spam subjects can contain raw HTML/phishing markup!
5. **Prevent Auto-Reply Loops:** Exclude `-from:noreply -from:mailer-daemon -list:*` and skip threads already carrying a `PROCESSED_BOT` label!
6. **Draft-First Safety:** Default `sendMode` to `false` (`GmailApp.createDraft`), inspecting output format before promoting to automated internal daily digests.

---

## 3. Google Calendar Sync & Timezone Hygiene

- **Always pass explicit IANA timezones** (e.g., `Asia/Riyadh`, `Europe/London`, `America/New_York`) rather than assuming UTC or script default (`Session.getScriptTimeZone()`).
- **Saudi/Egypt/Gulf Weekend Note:** Align recurring standups with **`Sun–Thu`** (weekend `Fri–Sat`) when scheduling MENA teams vs `Mon–Fri` global teams!
- **Prevent Double Invites:** Store created `event.getId()` in Sheets or `PropertiesService` so re-running a sync updates the existing event instead of spamming guests.
- **Meet Link Option:** Use Calendar Advanced Service (`conferenceDataVersion: 1`) to attach Google Meet links cleanly.

---

## 4. Troubleshooting Table

| Symptom | Root Cause | Exact Fix |
| :--- | :--- | :--- |
| `Service invoked too many times for one day: email` | Hit `100` / `1,500` daily recipient cap | Enforce `getRemainingDailyQuota()` + `DAILY_LIMIT_CAP` buffer |
| Digest sends twice at 08:00 | Two duplicate time-driven triggers installed | Open `Triggers` panel and delete duplicates + add `LockService` |
| Arabic text appears broken or left-aligned | Missing `dir="rtl"` wrapper in HTML body | Wrap inside `<div dir="rtl" style="text-align:right">` |
| Phishing/broken formatting in digest rows | Raw subject injected into HTML | Escape all external strings via `escapeHtml_()` |
| `Authorization is required to perform that action` | Added new scope (`GmailApp`) without re-authorizing | Run function once manually in editor to grant OAuth scope |
| Attachments fail (`>25 MB`) | Gmail attachment size limit | Upload to Drive, share view link instead of raw blob |

---

## 5. Top Verified YouTube Videos (Gmail, Filters & Calendar)
- [BEST Way to Organize Gmail Inbox](https://www.youtube.com/watch?v=oLdHnWLbn4A) — *Kevin Stratvert* (`1,074,528`v, EN)
- [How to use Gemini AI with Google Workspace](https://www.youtube.com/watch?v=VqTjJubt0kE) — *Simpletivity* (`255,962`v, EN)
- [7 Essential Copilot AI Tips for Microsoft Outlook Users](https://www.youtube.com/watch?v=tWiJA8-mJuQ) — *Teacher's Tech* (`256,696`v, EN)
- [دليلك لتعلم برنامج اوت لوك بالتفصيل - Outlook](https://www.youtube.com/watch?v=4eD46dpxf2w) — *Nology - نولوجي* (`854,617`v, AR)

**Cross-Repo Links:** Use `word-docs-agent-skills` to generate PDF attachments and `teams-meet-chat-agent-skills` for instant chat alerts instead of noisy email threads.
""", encoding="utf-8")

(O_DIR / "AGENTS.md").write_text("""# AGENTS.md — `outlook-gmail-agent-skills` (`v1.1.0` Experimental)

Standalone dual-platform skills for **Microsoft Outlook & Gmail / Google Calendar**.

- **STOP & ASK FIRST:** Run the 6-Dim Discovery Gate in `skills/outlook-gmail-orchestrator/SKILL.md` before drafting rules, macros, or scripts (skip only on *"use defaults"*).
- **Safety Rules:** Draft-first by default (`Display` / `createDraft`); explicit `SendUsingAccount` (never default store!); respect Gmail quotas (`100` / `1,500`); zero hardcoded emails/secrets/tokens; pure-ASCII `.bas`.
- **Starters:** `templates/modOutlookDraftSafe.bas` · `templates/gmail_digest_safe.gs`
- **Ecosystem (12 repos):** `docs/guides/OFFICE_ECOSYSTEM_INDEX.md`
""", encoding="utf-8")

(O_DIR / "README.md").write_text("""# Microsoft Outlook & Gmail / Calendar — Agent Skills (`v1.1.0` Experimental)

> **Dual-Platform Standalone Repo (`v1.1.0` — Experimental / Preview):** Draft-first email automation, explicit sender-account binding, quota safety, Classic vs. New Outlook migration, inbox Rules/Filters, and Arabic RTL HTML across **Microsoft Outlook** and **Gmail / Google Calendar** — distilled from **`118` verified YouTube videos (`72` EN / `46` AR)**.

> **Guide PDF (EN + AR RTL):** [`docs/outlook-gmail-agent-skills_Guide.pdf`](docs/outlook-gmail-agent-skills_Guide.pdf)

## What's New in `v1.1.0`
- Added **STOP & ASK 6-Dimension Discovery Gate** inside `outlook-gmail-orchestrator`.
- Expanded all 3 `references/playbook-and-videos.md` guides (`>= 4.8 KB` each) with Classic vs. New Outlook break matrix, official sending quotas, Graph API patterns, Gmail operators, Arabic RTL HTML table layout, and troubleshooting tables.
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
.\\scripts\\install-skills.ps1 -Lean -Force
```

## Research Catalog
- [`data/research_catalogs/outlook-gmail-agent-skills_youtube_catalog.csv`](data/research_catalogs/outlook-gmail-agent-skills_youtube_catalog.csv) (`118` videos)

MIT License © 2026 **Husam Jad** · `husam.jad@outlook.com`
""", encoding="utf-8")
