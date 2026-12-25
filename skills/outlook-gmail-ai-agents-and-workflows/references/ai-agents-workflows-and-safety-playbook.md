# AI Email Agents, Cloud Workflows, Dictate & Anti-Ban Guardrails (`v2.0.0` Production)

Distilled from DocxNotebook Parts 1 & 2 (`495` sources) + production email safety engineering.

---

## 1. Copilot Studio / Power Automate: Email Attachment → Calendar Loop `[S8TTOmDlpqw]`

Automate turning incoming schedule images/PDFs into structured Calendar events:
1. **Trigger:** `Copilot Studio > Workflows > Connector > Office 365 Outlook > When a new email arrives`.
   - `Include attachments` = `true`
   - `Subject filter` = exact target pattern (e.g., `Schedule - Fall 2026`)
2. **Fetch First Attachment:** Action `Get attachment` using expression:
   ```text
   first(triggerBody()?['attachments'])?['id']
   ```
3. **Structured Extraction:** Pass attachment to an AI extraction step outputting a JSON array (e.g., `events[]` with `title`, `datetime`, `location`).
4. **Loop Creation:** Iterate `Loop` → `Create event (V4)` using end-time offset expression:
   ```text
   addHours(items('Loop')?['datetime'], 3)
   ```
5. **Copilot Studio Agent Icon Limit:** Upload icons **`<= 1 MB`** `[Iz3ul6hSeTs]`.
6. **Mandatory Test:** Run **`Test run`** on 1 single sample message before enabling production triggers `[dQcNCfS-ewo]`, `[VGclqi_cNCw]`.

---

## 2. Power Automate: HTML Parsing & Excel/OneDrive Mail Merge

### A. HTML-to-Text Field Extraction Expressions `[OrCs36S3w3w]`
```text
first(skip(split(first(body('Html_to_text')), 'Quantity: '), 1))
first(skip(split(first(body('Html_to_text')), 'Delivery Method: '), 1))
```

### B. Automated Individual-Attachment Mail Merge `[Nl5AoLusNR4]`, `[ku0NM9jhp-A]`, `[vm29DZRO7Bc]`
1. Store client/invoice table in **Excel Online** (OneDrive/SharePoint) and individual PDFs in a OneDrive folder mapped by ID/filename.
2. Trigger: `For a selected row` (safe human-initiated batch) or `Recurrence` (scheduled digest).
3. Fetch matching file content via `Get file content using path`.
4. Send via `Send an email (V2)` **or save draft via Graph API** (preferred first pass).
5. Note: Use Power Automate whenever **New Outlook** breaks classic Word+Excel Mail Merge `[rGG-In7PAEk]`.

---

## 3. n8n AI Email Agent (Strict JSON Output Contract) `[Sj4HGByVK3M]`

Constrain AI agents so replies are parseable and deterministic rather than free-form hallucinations:
```text
You are an AI email assistant that can help users manage emails.
You have access to a list of recent emails formatted as:
- summary: recent emails
The user may ask you to:
- summarize recent emails
- search for emails by keyword or subject
- forward an email to someone else
- create a new email
The email list is: {{ $json["email"] }}
User input: {{ $json["chatInput"] }}
If the user asks you to send or reply to an email, respond with:
{"email_subject": the email subject, "email_body": the email body}
Only return valid JSON with an "email_subject" and "email_body" field.
```
Also integrate **Outlook / Gmail triggers** with **Zapier / n8n → Airtable / Sheets** for CRM logging while filtering out spam/newsletters `[63GxgsNWITc]`, `[94awUc5nC4c]`.

---

## 4. Google Workspace Studio / Gemini AI Flows & Voice Dictate

- **Google Workspace Studio / Gemini AI Flows:** Build label-triggered summarization, draft-reply coaching, and action-item extraction into Google Tasks / Sheets `[wRITR7hBOWo]`, `[jzIxYmlboMA]`. Always review Gemini/Copilot drafts before sending `[j5dcr7F6kxQ]`.
- **Voice Dictate (Draft Faster):**
  - Outlook: **`Message / Home > Voice > Dictate`** `[6xTI3ykudpc]` (supports multilingual dictation — check Arabic punctuation!).
  - Google Workspace: **Google Docs Voice Typing** / OS dictation (`Win + H` on Windows).

---

## 5. Infinite-Loop Prevention & Outreach Velocity / Anti-Ban Guardrails

| Guardrail | Rule / Threshold | Why It Matters |
| :--- | :--- | :--- |
| **Infinite-Loop Breaker** | Route agent-sent mail via Rule/Filter to dedicated folder/label excluded from trigger `[_w-jVw8Uhc0]`, `[4s7Qa_cYZyQ]` | Prevents agents from endlessly replying to themselves |
| **Draft-First Default** | Create Draft (`Display` / `createDraft` / Graph draft) by default | Eliminates accidental wrong-account or hallucinated sends |
| **Conservative Outreach Cap** | **`3–5` external/cold emails/day** max (never burst) | Protects mailbox reputation & prevents account locks |
| **Minimum Spacing** | **`2–3 hours` apart**, business hours only | Avoids spam-velocity heuristics and 429 throttling |
| **Zero-Duplicate Check** | Cross-check `Sent Items` (recipient + subject) + log DB before queuing | Never double-email the same contact or org |
| **Immediate Circuit Breaker** | STOP all automation on ANY block, sign-in challenge, `0x80004005`, `429`, or bounce spike | Prevents permanent suspension; verify alternate email manually |
| **Platform Daily Ceilings** | Consumer Gmail `<= 90/day` (`100` cap) · Workspace `<= 1,400/day` (`1,500` cap) · Exchange `<= 20/min` (`30/min` cap) | Preserves quota headroom for urgent mail |
| **Domain Deliverability** | Align **SPF + DKIM + DMARC**; use ESP (SES/Postmark/Resend) for bulk marketing | Keeps transactional/executive mail out of Spam |
| **Link Sharing vs Big Files** | Cloud link (OneDrive/Drive) for files `>20 MB` (Outlook) / `>25 MB` (Gmail) | Prevents bounce errors and bloated `.pst` files |

---

## 6. Troubleshooting Table

| Symptom | Root Cause | Exact Fix |
| :--- | :--- | :--- |
| Agent replies endlessly to its own emails | Trigger fires on self-sent mail | Add Rule moving agent-sent mail to excluded folder `[_w-jVw8Uhc0]`, `[4s7Qa_cYZyQ]` |
| `first(triggerBody()?['attachments'])` returns null | Trigger `Include attachments` not enabled | Set `Include attachments = true` on trigger `[S8TTOmDlpqw]` |
| Calendar event lands on wrong duration/date | Missing offset or UTC vs local mismatch | Use `addHours(..., N)` + verify explicit IANA timezone |
| Account blocked / bounce spike | Burst outreach velocity or stale list | Trip circuit breaker immediately; pause & audit bounces |
| Invalid JSON from LLM email agent | Unconstrained prompt output | Enforce strict schema + validate JSON before downstream send `[Sj4HGByVK3M]` |

---

## 7. Key Verified Video References
- `[RY1NRd-aoyI]` Microsoft Copilot in Outlook & Teams (`788,170`v, EN)
- `[Iz3ul6hSeTs]` Build an AI Agent with M365 Copilot (`655,189`v, EN — `1 MB` icon cap)
- `[xkSWoo_-OgY]` Copilot Executive Assistant (`456,573`v, EN)
- `[tWiJA8-mJuQ]` 7 Essential Copilot AI Tips (`256,696`v, EN)
- `[wTm-AOm5Ia8]` M365 Copilot in Outlook 2026 (`211,022`v, EN)
- `[S8TTOmDlpqw]` Copilot Studio attachment → Calendar loop · `[Sj4HGByVK3M]` n8n AI email JSON prompt
- `[_w-jVw8Uhc0]` `[4s7Qa_cYZyQ]` Infinite-loop guard · `[6xTI3ykudpc]` Voice Dictate · `[OrCs36S3w3w]` `[ku0NM9jhp-A]` Power Automate
