# DocxNotebook Distilled Playbook — Microsoft Outlook & Gmail / Calendar (`v2.0.0` Production)

Canonical English distillation synthesizing **both** DocxNotebook Studio playbook parts for **Microsoft Outlook** and **Gmail / Google Workspace Calendar**:

- **Part 1:** `Outlook_Gmail_Part_01_of_02_265urls` — `263` sources
- **Part 2:** `Outlook_Gmail_Part_02_of_02_238urls` — `232` sources noted in body (`226` synthesized in header)
- **Combined Playbook Sources:** `495` playbook sources across 2 parts
- **DocxNotebook DB Coverage:** `613 / 621` sources ready (`98.7%`)
- **Verified Local YouTube Catalog:** `118` videos (`72` EN / `46` AR) in [`data/research_catalogs/outlook-gmail-agent-skills_youtube_catalog.csv`](../data/research_catalogs/outlook-gmail-agent-skills_youtube_catalog.csv)

> **Privacy & Safety Note:** All recipes, templates, and prompts in this repository are secret-free, placeholder-only, and **draft-first by default**.

---

## 1. Unified Capability & Parity Matrix (Microsoft vs. Google)

| Capability | Microsoft Outlook / M365 | Google Workspace / Gmail | Key Sources |
| :--- | :--- | :--- | :--- |
| **Inbox Zero & Triage** | 3-Folder system (`Action Items`, `Waiting On`, `Read Later`) + Rules | Labels (`[Follow-Up]`, `[Awaiting Response]`, `[To Read]`) + Multiple Inboxes | `[oLdHnWLbn4A]`, `[MZ945R9-jM4]`, `[62V-cuPqttk]`, `[shcPu2KFVHU]` |
| **Rules & Filters** | Server/client Rules (`Stop processing more rules`) + Quick Steps | Search-based Filters + `Skip Inbox` + Label colors | `[87cqwadac6Y]`, `[Vxg4hgKG14g]`, `[S18SWP-2ZtE]`, `[L0_npJ4JFSA]` |
| **Visual Highlighting** | Conditional Formatting (Mail & Calendar views) | Filter-applied color Labels + Stars | `[Cu10bOyfXBc]`, `[nUy80KmkFek]`, `[Jc23c4y23Fc]` |
| **Text Shortcuts & Templates** | Quick Parts, AutoCorrect, My Templates (`32 KB` cap) | Gmail Templates (Canned Responses) | `[k62D54ytU3A]`, `[gV0KMSxNBe8]`, `[SrsYmfSnBew]`, `[RSlfhjbIoK8]` |
| **Signatures** | Word borderless table (`48px` icons), Cloud-synced Signatures, GIF (`Win + .`) | `Settings > Signature` inline HTML | `[F3SXwapgy1o]`, `[bN_sGE7vOpY]`, `[l-PUiQgG6IA]`, `[ctSkPXTt_fs]` |
| **Send Later / Undo** | `Options > Delay Delivery` (`120 min` rule cap), Recall (same tenant) | `Schedule send`, `Undo Send` (`5–30s`) | `[3YT-caFXNwM]`, `[YmkEQ2eIIRo]`, `[JblXRikRCAM]`, `[U7uuxBjKkCQ]` |
| **Smart Calendar & Bookings** | Outlook Calendar, Focus Time, Copilot Calendar instructions, Bookings, Teams auto-link | Google Calendar, Appointment Schedule, Meet link, Apps Script sync | `[_TPnQwieQfE]`, `[wTm-AOm5Ia8]`, `[nS2h8XczGNg]`, `[LDknW9fVrT0]`, `[2GA0L69i7kI]` |
| **Tasks & Kanban** | Tasks, To-Do, Follow-Up Flags, Planner (`250` task cap), Excel Rolling Kanban | Google Tasks, Sheets Kanban (`FILTER`/`SORT`) | `[JdMMcNMVqwg]`, `[zhzKxgQp8HM]`, `[BFkrzCk0z0g]`, `[bXKdk1ZGimk]`, `[PywuoThsBWU]` |
| **Mail Merge** | Word + Excel + Classic Outlook (`.SendUsingAccount`) or Power Automate + OneDrive | Sheets + Apps Script + Drive (`createDraft` safe default) | `[rGG-In7PAEk]`, `[0XifMrBegS0]`, `[Nl5AoLusNR4]`, `[ku0NM9jhp-A]` |
| **AI Agents & Flows** | Copilot Studio / Power Automate (`When a new email arrives`, attachments loop) | Google Workspace Studio / Gemini AI Flow / Apps Script | `[S8TTOmDlpqw]`, `[RY1NRd-aoyI]`, `[Iz3ul6hSeTs]`, `[_w-jVw8Uhc0]` |
| **Voice / Dictate** | `Message/Home > Voice > Dictate` | Google Docs / OS Voice Typing | `[6xTI3ykudpc]` |
| **Offline & Archiving** | `Work Offline`, AutoArchive `.pst`, Print to PDF (`Memo Style`) | Gmail Offline Mode, Google Takeout, Chrome Print to PDF | `[SSiCJwjos1I]`, `[WRhOl3ELrf0]`, `[yODtOTttDT8]`, `[sfPLvAzs0qw]` |
| **External Account Linking** | IMAP/SMTP + **App Password** (`File > Add Account`) | Add external email / POP/IMAP sync | `[cZ5NP8aH5rU]`, `[6Rx3rAjXZW0]`, `[3FvcfGHjJXw]` |
| **Voting & Out of Office** | `Use Voting Buttons` (`;`-delimited), `Automatic Replies` | Google Forms/Chat Polls, Vacation Responder | `[lQzunvYGXTU]`, `[MUs6mWXTOYk]`, `[BTGy4AV6bBM]` |
| **Notes & Team Hub** | OneNote Meeting Notes (bi-directional), SharePoint `Sync to Outlook`, Sway | Google Keep, Docs, Sites, Slides | `[CPIuf7AeWRw]`, `[gkf36RSjGig]`, `[SCGDISZgJJg]`, `[OrYYQvPilSk]` |

---

## 2. Core Step-by-Step Recipes

### 2.1 Gmail Multiple Inboxes (`Inbox Zero`) `[oLdHnWLbn4A]`
1. Create bracketed labels so they sort to the top: `[Follow-Up]`, `[Awaiting Response]`, `[To Read]`.
2. Navigate to `Settings > Quick settings > Multiple Inboxes > Customize`.
3. Map pane search queries: `label:[Follow-Up]`, `label:[Awaiting Response]`, `label:[To Read]`.
4. Set pane position to **`Right of the inbox`** and archive handled threads immediately to keep primary Inbox at zero.

### 2.2 Outlook 3-Folder Triage + Rules + Quick Steps `[87cqwadac6Y]`, `[ION2Z2xURT0]`, `[MZ945R9-jM4]`, `[62V-cuPqttk]`
1. Create 3 top-level action folders: `Action Items` (red — `< 2 min` replies/actions), `Waiting On` (dark green — awaiting external response), `Read Later` (gold — newsletters/reference).
2. Right-click a message → `Rules > Create Rule...` (or `Home > Move > Rules > Manage Rules`).
3. Match `From` / `Subject contains` / `Where my name is NOT in the To box` → `Move the item to folder` → enable **`Stop processing more rules`** → check **`Run this rule now on messages already in 'Inbox'`**.
4. Combine repetitive multi-step actions (`Mark as Read` + `Flag Complete` + `Move to Archive`) in `Home > Quick Steps` `[L0_npJ4JFSA]`.

### 2.3 Word-Table Borderless Signature (`48px` Icons) `[F3SXwapgy1o]`, `[bN_sGE7vOpY]`, `[ctSkPXTt_fs]`
1. Build a 2-column layout table in **Microsoft Word** (`Insert > Table`) to lock alignment inside Outlook's Word HTML rendering engine.
2. Insert logo/headshot (`Right-click > Change Picture > From a File`); size social icons to **`48px`** (`width="48" height="48"`).
3. Remove borders via `Table Design > Borders > No Border`, then copy (`Ctrl + C`).
4. Paste (`Ctrl + V`) inside `Message > Include > Signature > Signatures...` (or `File > Options > Mail > Signatures`), bind to **New messages** and **Replies/forwards**.
5. For **animated GIF** signatures, open the Windows picker with `Windows + .` inside the signature editor `[l-PUiQgG6IA]`.
6. Use the clean starter template: [`templates/outlook_signature_table.html`](../templates/outlook_signature_table.html) (includes commented Arabic `dir="rtl"` mirrored layout).

### 2.4 IMAP/SMTP External Accounts & App Passwords `[cZ5NP8aH5rU]`, `[6Rx3rAjXZW0]`, `[3FvcfGHjJXw]`
Always enable IMAP on the provider web console and use a generated **App Password** (never the primary account password):
- **Gmail:** IMAP `imap.gmail.com` (`993`, SSL) · POP3 `pop.gmail.com` (`995`, SSL) · SMTP `smtp.gmail.com` (`587` TLS or `465` SSL).
- **Yahoo:** IMAP `imap.mail.yahoo.com` (`993`, SSL/TLS) · SMTP `smtp.mail.yahoo.com` (`465`, SSL/TLS).

### 2.5 Auto-Add Teams Links, Conditional Calendar Colors & Alternate Hijri Calendar
- **Teams on all meetings:** OWA `Settings > View all Outlook settings > Calendar > Events and invitations` → check **`Add online meeting to all meetings`** → select `Microsoft Teams` → `Save` `[nS2h8XczGNg]`.
- **Calendar Conditional Formatting:** `View > View Settings > Conditional Formatting > Add` → set keyword (e.g., `Staff`) in `Condition` + pick color `[Jc23c4y23Fc]`.
- **Hijri Alternate Calendar:** `File > Options > Calendar > Enable an alternate calendar` → choose `Arabic / Hijri` `[x5PKwMFj_JA]`.

### 2.6 Word → Excel → Outlook Mail Merge `[rGG-In7PAEk]`, `[0XifMrBegS0]`
1. Clean Excel header row (`First_Name`, `Email_Address`, `Amount`) with **no blank separator rows**.
2. Word: `Mailings > Start Mail Merge > E-mail Messages` → `Select Recipients > Use an Existing List...`.
3. Format currency merge fields with switch: `{ MERGEFIELD Amount \# "€#,##0.00" }` `[0XifMrBegS0]`.
4. `Finish & Merge > Send Email Messages...` (`HTML` format) — requires **Classic Outlook Desktop**!

### 2.7 Copilot Studio Attachment Extraction → Calendar Loop `[S8TTOmDlpqw]`
1. Trigger: `Office 365 Outlook > When a new email arrives` (`Include attachments = true`, subject filter).
2. Action `Get attachment` using expression: `first(triggerBody()?['attachments'])?['id']`.
3. Extract structured array via AI model step, then iterate `Loop` to create calendar events with end time expression: `addHours(items('Loop')?['datetime'], 3)`.

### 2.8 Google Sheets ↔ Google Calendar Idempotent Sync `[2GA0L69i7kI]`
Production starter: [`templates/sheets_to_gcal_sync.gs`](../templates/sheets_to_gcal_sync.gs) — adds `onOpen()` menu, checks `Event ID` to prevent duplicate events, validates `Date` objects, wraps writes with `LockService`, defaults `sendInvites` to `false`, and supports dry-run preview.

---

## 3. Formulas, Expressions & Code Reference

- **Power Automate HTML-to-Text Parsing** `[OrCs36S3w3w]`:
  - `first(skip(split(first(body('Html_to_text')), 'Quantity: '), 1))`
  - `first(skip(split(first(body('Html_to_text')), 'Delivery Method: '), 1))`
- **Unified Inbox / Sent (Classic Outlook VBA)** `[NpFSsovHgVo]`:
  - `myApp.AdvancedSearch("Inbox (this week)", "folder:inbox received:(this week)")`
  - `myApp.AdvancedSearch("Sent Mail (this week)", "folder:""Sent Items"" received:(this week)")`
- **Excel Dynamic Task & Kanban Formulas** `[bXKdk1ZGimk]`, `[PywuoThsBWU]`, `[x7hqX1VJiuA]`, `[AH0sPUKg6-4]`:
  - Days elapsed: `=IF(ISBLANK(I2), "", TODAY() - I2)`
  - Deadline status: `=IF(ISBLANK(E2), "", IF(ROUNDDOWN(K2, 0) <= ROUNDDOWN(E2, 0), "On Time", "Overdue"))`
  - Merged active + archive view: `=FILTER(VSTACK('Task List'!A3:G9956, 'Done List'!A2:G9998), (VSTACK('Task List'!A3:A9956, 'Done List'!A2:A9998) <> ""))`
  - Kanban Overdue counter: `="Overdue - " & COUNTA(FILTER(A3:A50, A3:A50 <> ""))`
  - Kanban Overdue spill (use regular range, **not** Excel Table!): `=IFERROR(SORT(FILTER(CHOOSECOLS('Task List'!$B$3:$E$9945,1,3,4), ('Task List'!$E$3:$E$9945 < TODAY()) * ('Task List'!$E$3:$E$9945 > 0), ""), {3,2}, {1,1}), "")`
  - Recurring due flag: `=IF(ISBLANK([@Task]), "No", IF(TODAY() - [@"[Last Added]"] >= [@Day], "Yes", "No"))`
  - Next month start: `=EOMONTH(Start_Date, 0) + 1`
- **n8n AI Email Agent Strict JSON Contract** `[Sj4HGByVK3M]`:
  - Require reply/send outputs to return strictly `{"email_subject": "...", "email_body": "..."}` only.
- **Custom Voting Buttons** `[lQzunvYGXTU]`, `[Mx-D8k5yAqU]`: semicolon-delimited strings (e.g., `Approve;Reject;Needs Info`).

---

## 4. Operational Limits, Benchmarks & Quotas

| Metric / Platform Limit | Value | Source |
| :--- | :--- | :--- |
| Daily email time overhead (knowledge worker benchmark) | ~`2.5 hours/day` (`28%` of workday); `110–150` msgs/day | `[NOc_p6wKSAg]` |
| Consumer Gmail Apps Script daily recipient cap | `100`/day (enforce safe cap `<= 90`) | Official + repo policy |
| Google Workspace Apps Script daily recipient cap | `1,500`/day (enforce safe cap `<= 1,400`) | Official + repo policy |
| Exchange Online / M365 burst limit | `10,000` recipients/day · `30` msg/min | Official |
| M365 Business Mailbox size | Up to `100 GB` | `[MX01vWOGfv8]` |
| Outlook `My Templates` total size cap | `32 KB` | `[RSlfhjbIoK8]`, `[SrsYmfSnBew]` |
| Outlook Delay Delivery rule max | `120 minutes` (2 hours) | `[YmkEQ2eIIRo]`, `[XCo2cxgxK0M]` |
| Deleted Items / Trash retention | `30 days` | `[P5_syyuOdPk]`, `[28kvDDtj-1o]` |
| Undo Send window | `5–30 seconds` (Part 1 notes `10s` default config) | `[U7uuxBjKkCQ]`, `[JblXRikRCAM]` |
| Copilot Studio agent icon max | `1 MB` | `[Iz3ul6hSeTs]` |
| Microsoft Planner limits | `250` assigned tasks/user · `250` active tasks/plan | `[BFkrzCk0z0g]` |
| Google Meet / Drive free limits | `100` Meet participants · `15 GB` free Drive | `[rtezYp9Kzvk]` |
| Microsoft cloud storage tiers | `5 GB` free · `1 TB` Personal · `6 TB` Family | `[_6KyULrQS-k]` |

---

## 5. Core Troubleshooting Table

| Symptom | Root Cause | Exact Fix |
| :--- | :--- | :--- |
| AI agent sends infinite self-replies | Agent triggers on its own sent/replied messages | Add Rule moving agent-sent mail to dedicated folder `[_w-jVw8Uhc0]`, `[4s7Qa_cYZyQ]` |
| Old signatures vanish after update | Roaming cloud signatures replaced local files | Copy old signature (`Ctrl+C`), create new under cloud account, paste (`Ctrl+V`) `[bN_sGE7vOpY]` |
| `Error Code: 401` / login loop in Outlook | Stale cached Windows credentials | Close Outlook → `Control Panel > Credential Manager > Windows Credentials` → remove Microsoft/Outlook entries → sign in again `[WmIZGYFTn_Y]` |
| `"Something went wrong"` linking Gmail/Yahoo | Normal password used or IMAP disabled | Enable IMAP in web settings + generate **App Password** `[cZ5NP8aH5rU]`, `[6Rx3rAjXZW0]` |
| `"This template is too large to save"` | `My Templates` exceeds `32 KB` combined | Shorten text / remove embedded images / delete unused templates `[RSlfhjbIoK8]` |
| Recall Message fails | Recipient outside M365 tenant or already read | Works only inside same tenant, unread, Desktop Classic `[JblXRikRCAM]` |
| Task missing from To Do `Planned` list | No `Due date` assigned | Open task and set a Due Date `[zhzKxgQp8HM]` |
| `FILTER` spill breaks inside Excel Table | Dynamic arrays cannot spill inside structured Tables | `Table Design > Convert to Range` → `Yes` `[PywuoThsBWU]` |
| VBA `Type Mismatch` in task sheet | Editing/deleting multiple cells at once | Click `End`, save/reopen, edit single rows sequentially `[x7hqX1VJiuA]`, `[AH0sPUKg6-4]` |
| Word Mail Merge won't send | New Outlook / Web client active (no COM) | Switch default mail client to **Classic Outlook Desktop** `[rGG-In7PAEk]` |
| CSV Contact import fails | Source `.csv` still locked open in Excel | Close Excel completely before clicking `Finish` `[4MIHs4fRFp4]` |
| Apps Script date parsing crashes | Plain text strings instead of `Date` objects | Enforce `startTime instanceof Date` check `[2GA0L69i7kI]` |

---

## 6. Arabic RTL, Dark Mode, Shortcuts & Visual Standards

- **Arabic RTL HTML Emails:** Wrap full content inside `<table role="presentation" dir="rtl" style="font-family:Segoe UI,Tahoma,Arial,sans-serif;text-align:right">` — inline CSS only! Wrap Latin emails/phones/URLs inside `<span dir="ltr">` so punctuation does not scramble.
- **Hijri Alternate Calendar:** `File > Options > Calendar > Enable an alternate calendar` → `Arabic / Hijri` `[x5PKwMFj_JA]`. Align GCC/MENA recurring invites to **`Sun–Thu`**.
- **Dark Mode & Layout:** `File > Office Account > Office Theme` (`Black`/`Dark Gray`) `[GHvObxlpb9k]` or New Outlook `Settings > General > Appearance > Dark` `[Auume650ZW4]`; `View > Reading Pane` (`Right`/`Bottom`/`Off`), `View > Density` (`Roomy`/`Cozy`/`Compact`) `[9up1B0HYYKM]`.
- **High-Value Outlook Shortcuts:** `Ctrl+N` New Mail · `Ctrl+Enter` Send · `Ctrl+Shift+R` Reply All · `Ctrl+Shift+I` Inbox · `Ctrl+E` / `F3` Search · `Ctrl+Alt+R` Reply with Meeting · `Ctrl+A` Select All · `Ctrl+P` Print to PDF (`Memo Style`) `[z4TvOM9KLic]`, `[AEL7tLAtgt0]`, `[Gqwn_KUQqaU]`, `[sfPLvAzs0qw]`.

---

## 7. 10-Point Production QA Checklist

1. [ ] Verify automation rules prevent infinite AI/auto-reply loops `[_w-jVw8Uhc0]`, `[4s7Qa_cYZyQ]`.
2. [ ] Confirm explicit sender account separation & least-privilege OAuth scopes `[wEpw20UIfzI]`, `[sJPux4buZN0]`.
3. [ ] Execute `Test run` / dry-run preview in Apps Script & Power Automate before production `[2GA0L69i7kI]`, `[dQcNCfS-ewo]`.
4. [ ] Verify cloud-synced signatures (`48px` icons, Arabic RTL mirrored padding) `[bN_sGE7vOpY]`, `[F3SXwapgy1o]`.
5. [ ] Human-review every AI-drafted message (Copilot/Gemini) before sending `[j5dcr7F6kxQ]`, `[jzIxYmlboMA]`.
6. [ ] Confirm `Automatic Replies` start/end dates and internal vs external copy `[VClXUdyQ7WM]`, `[MUs6mWXTOYk]`.
7. [ ] Connect external calendars (Calendly/Bookings) to eliminate double bookings `[Bd9wSRg2CUw]`, `[SN5dVpRllTc]`.
8. [ ] Validate `Stop processing more rules` ordering and prefix-numbered Categories `[IWt3IqDjHqA]`, `[GzLsPx4sLPQ]`.
9. [ ] Verify `.pst` AutoArchive backups and `.xlsm` macro save format `[WRhOl3ELrf0]`, `[bXKdk1ZGimk]`.
10. [ ] Confirm IMAP/SMTP + App Passwords, CSV closed during import, and outreach velocity caps active `[cZ5NP8aH5rU]`, `[4MIHs4fRFp4]`.

---

## 8. 8 Ready-to-Build Project Blueprints

1. **Inbox Zero Organizer** — Multiple Inboxes / 3-Folder triage + Rules + Quick Steps + Conditional Formatting `[oLdHnWLbn4A]`, `[MZ945R9-jM4]`, `[L0_npJ4JFSA]`.
2. **AI Email Assistant (Grounded Knowledge)** — Copilot Studio / n8n agent citing SharePoint/PDFs with dedicated sent-mail loop-breaker folder `[k4V44dn_TQo]`, `[Sj4HGByVK3M]`.
3. **Attachment-to-Calendar Extractor** — Power Automate / Copilot Studio email attachment parser → Calendar loop + Google Sheets `Event ID` sync `[S8TTOmDlpqw]`, `[2GA0L69i7kI]`.
4. **Automated CRM & Task Pipeline** — Outlook triggers → Zapier / n8n → Airtable / Sheets with spam exclusion `[63GxgsNWITc]`, `[94awUc5nC4c]`.
5. **Corporate Archive & Backup System** — `.Action`/`.Read`/`.Archive` folders + Rules + scheduled `.pst` AutoArchive `[92_uPG38EaY]`, `[WRhOl3ELrf0]`.
6. **Rolling Automated Task Tracker (Kanban)** — Excel `.xlsm` / Sheets (`Dashboard`, `Task List`, `Kanban`, `Recurring`, `Done`) `[gt7LixDXumg]`, `[PywuoThsBWU]`.
7. **Automated Mail Merge & Billing Engine** — Excel data + Word template + OneDrive attachments + Power Automate `For a selected row` `[0XifMrBegS0]`, `[ku0NM9jhp-A]`.
8. **Integrated Meeting & Notes Hub** — Outlook Calendar (`Teams` auto-link) ↔ OneNote `Meeting Notes` ↔ Microsoft To Do `Planned` tasks `[CPIuf7AeWRw]`, `[gkf36RSjGig]`.
