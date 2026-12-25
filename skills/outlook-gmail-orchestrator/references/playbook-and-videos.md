# outlook-gmail-orchestrator — Brand DNA, Context Matrix, Quotas & Video Index (`v2.1.0` Production)

Master routing reference distilled from **495 DocxNotebook playbook sources** (`263` Part 1 + `232` Part 2; `613 / 621` ready in DB = `98.7%`) and **`118` verified YouTube catalog videos** (`72` EN / `46` AR). Full synthesis: [`docs/DOCXNOTEBOOK_DISTILLED_PLAYBOOK.md`](../../../docs/DOCXNOTEBOOK_DISTILLED_PLAYBOOK.md).

---

## 1. Silent Auto-Inference + 5 High-Impact Communication & Ops Questions

Before asking anything, infer what is obvious from the prompt/files (language, LTR/RTL direction, inline-CSS Word HTML safety, client version cues, timezone clues) and confirm in **one single line**. Never waste turns on rote technical checklists.

| # | High-Impact Question | Why It Changes the Output |
| :-: | :--- | :--- |
| **1** | **Outcome & Power Dynamic:** Is this a Board Escalation, Cold Pitch, Vendor Chase, Client Proposal, or Automated Ops Digest? | Sets authority tone, urgency, subject-line formula, and escalation proof. |
| **2** | **Brand Voice & Logo Inspection (Signature DNA):** Provide the logo or brand hex so we inspect visually (`read_file`) and run [`brand_signature_builder.py`](../../../templates/brand_signature_builder.py). | Eliminates generic `#1B3A5C` stock colors; generates AA-contrast LTR/RTL dark-mode-safe signatures. |
| **3** | **Explicit Sender & Draft-First Governance:** Which exact mailbox sends (`SendUsingAccount` / Graph UPN), and confirm Draft-First (`Display` / `createDraft`)? | Prevents #1 corporate incident (sending from the wrong default account). |
| **4** | **Volume, Cooldown & Trigger:** Expected messages/day, spacing (`2–3h` cold cap), and manual vs event/schedule trigger? | Selects safe architecture (`createDraft`, `LockService`, `3–5`/day outreach cap vs ESP). |
| **5** | **Audience Locale & Reading Context:** Mobile 10-second skim vs desktop formal? EN, Arabic RTL, or bilingual? `Sun–Thu` or `Mon–Fri`? | Controls email length, above-the-fold CTA, `<span dir="ltr">` BiDi tokens, and calendar week. |

---

## 2. Context Tone & Structure Matrix

| Context | Subject Formula | Opening & Structure | Max Length | Visual / Signature Cue |
| :--- | :--- | :--- | :--- | :--- |
| **Executive Brief / Board Escalation** | `[Action/Decision] Topic — Deadline (Date)` | Lead with **1-line verdict + exact ask**, 3 quantified bullets, single owner/date. | `<= 120` words | Brand-matched AA text + minimalist executive signature. |
| **Sales / Partner Outreach (Cold)** | `Specific Outcome for {Org} (1 line)` | Concrete observation about recipient + 1 proof metric + low-friction yes/no CTA. | `<= 90` words | Light, fast signature (`48px` icons, 1 booking link). Zero attachments! |
| **Tender / Legal / Formal Notice** | `Ref: {ID} — Formal Notice / Submission` | Formal salutation, numbered clauses, exact dates/amounts, explicit attachment manifest. | Structured | Mirrored Arabic/EN bilingual header + official title/company signature. |
| **Automated Ops Digest** | `{System} Digest — YYYY-MM-DD (N items)` | KPI summary bar first, severity-sorted compact table, escaped HTML, direct action links. | Scannable table | Compact branded accent bar + `No-reply / Internal` footer tag. |

### Anti-AI-Slop Email Craft Gate
- **Banned robotic openers:** Never write *"I hope this email finds you well"*, *"I am writing to inform you"*, *"Please don't hesitate to reach out"*, or *"Let's synergize"*.
- **1-Line Above-the-Fold CTA:** State the exact decision, question, or next step in the first 2 lines (visible on mobile lock screen!).
- **Dark-Mode Signature Safety:** Use [`templates/brand_signature_builder.py`](../../../templates/brand_signature_builder.py) to verify `>= 4.5:1` contrast on both `#FFFFFF` and `#0F172A`.
- **Zero-Duplicate & Velocity Check:** Cross-check `Sent Items` + log before queuing; cap cold outreach at **`3–5`/day** spaced **`2–3h` apart**.

---

## 3. Skill Routing Matrix (6 Skills)

| User Intent | Route To Skill | Starter Template |
| :--- | :--- | :--- |
| Classic Outlook COM VBA, `SendUsingAccount`, Graph API, IMAP/SMTP, Word Mail Merge, `.pst` backup | `outlook-com-graph-and-rules` | [`modOutlookDraftSafe.bas`](../../../templates/modOutlookDraftSafe.bas) |
| Gmail search filters, quota-safe daily digest Apps Script, `LockService`, `escapeHtml_()` | `gmail-filters-gcal-and-apps-script` | [`gmail_digest_safe.gs`](../../../templates/gmail_digest_safe.gs) |
| Inbox Zero, Gmail Multiple Inboxes, 3-folder Outlook triage, Quick Steps, Conditional Formatting, Quick Parts/Templates, Brand Signature DNA (`48px` HTML), Delay Delivery | `outlook-gmail-inbox-zero-rules-and-signatures` | [`outlook_signature_table.html`](../../../templates/outlook_signature_table.html) · [`brand_signature_builder.py`](../../../templates/brand_signature_builder.py) |
| Smart Scheduling, Focus Time, Copilot Calendar instructions, Bookings/Calendly, Sheets→GCal `Event ID` sync, Hijri calendar, To-Do/Tasks/Kanban | `outlook-gmail-calendar-and-task-automation` | [`sheets_to_gcal_sync.gs`](../../../templates/sheets_to_gcal_sync.gs) |
| Copilot Studio / Power Automate attachment→Calendar loops, Gemini AI Flows, n8n/Zapier, Dictate/Voice, infinite-loop prevention, anti-ban velocity caps | `outlook-gmail-ai-agents-and-workflows` | — |

---

## 4. Platform Comparison & Official Quotas

| Criterion | Microsoft Outlook (Classic / M365) | Gmail / Google Workspace |
| :--- | :--- | :--- |
| **Desktop VBA / COM** | Classic YES · **New Outlook NO!** | Browser / REST API only |
| **Cloud REST API** | Microsoft Graph (`Mail.Send`, `Mail.ReadWrite`) | Gmail API + Apps Script `GmailApp` |
| **Organization Model** | Nested folders + Categories + Flags | Flat **Labels** + Multiple Inboxes |
| **AI Assistant** | Copilot in Outlook & Copilot Studio | Gemini in Gmail & Workspace Studio |
| **Offline & Archive** | `Work Offline`, AutoArchive `.pst`, Print to PDF | Gmail Offline Mode, Google Takeout |

| Platform / Tier | Official Cap | Safe Ceiling | Guardrail |
| :--- | :--- | :--- | :--- |
| **Consumer Gmail** | `100` recipients/day (Apps Script) | **`<= 90`/day** | Draft-first + counter buffer |
| **Google Workspace** | `1,500` recipients/day (Apps Script) | **`<= 1,400`/day** | Chunk across business hours |
| **Exchange Online / M365** | `10,000`/day · `30` msg/min burst | **`<= 20` msg/min** | Never burst >50 at once |
| **Cold / External Outreach** | Reputation-sensitive | **`3–5`/day max** | `2–3h` spacing, immediate circuit breaker |

**DocxNotebook Key Limits:** `2.5h/day` email overhead (`110–150` msgs/day) `[NOc_p6wKSAg]` · `100 GB` mailbox `[MX01vWOGfv8]` · `32 KB` `My Templates` `[RSlfhjbIoK8]` · `120 min` Delay rule `[YmkEQ2eIIRo]` · `5–30s` Undo Send `[U7uuxBjKkCQ]` · `30d` Deleted Items `[P5_syyuOdPk]` · `15 GB` Drive / `100` Meet `[rtezYp9Kzvk]`.

---

## 5. Key Verified YouTube Videos (`118` catalog: `72` EN / `46` AR)
- `[oLdHnWLbn4A]` BEST Way to Organize Gmail Inbox (`1,074,528`v, EN)
- `[RY1NRd-aoyI]` Microsoft Copilot in Outlook & Teams (`788,170`v, EN)
- `[Iz3ul6hSeTs]` Build an AI Agent with M365 Copilot (`655,189`v, EN)
- `[xkSWoo_-OgY]` Copilot Executive Assistant (`456,573`v, EN)
- `[87cqwadac6Y]` How to Create Rules in Outlook (`390,958`v, EN)
- `[4eD46dpxf2w]` دليلك لتعلم برنامج اوت لوك بالتفصيل (`854,617`v, AR)
- `[shcPu2KFVHU]` شرح برنامج الآوتلوك بالكامل (`663,217`v, AR)
- `[ION2Z2xURT0]` Auto-folder per sender in Outlook (`141,418`v, AR)
- `[O7WmEfuFVho]` Schedule emails in Outlook (`62,411`v, AR)
