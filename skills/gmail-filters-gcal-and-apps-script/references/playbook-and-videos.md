# Gmail Filters, Quotas, IMAP & Apps Script Digests (`v2.0.0` Production)

Deep implementation guide combining repo best practices with DocxNotebook playbook parts (`495` sources). Companion starter: [`templates/gmail_digest_safe.gs`](../../../templates/gmail_digest_safe.gs).

---

## 1. High-Leverage Gmail Search Operators

| Operator Query | Exact Purpose |
| :--- | :--- |
| `has:attachment larger:5M` | Locate storage hogs toward the `15 GB` free quota `[rtezYp9Kzvk]` |
| `is:unread newer_than:1d -category:promotions -category:social` | High-signal daily digest query |
| `from:(@vendor.example) (invoice OR receipt OR فاتورة)` | Auto-label AP invoices in EN + AR |
| `list:(*)` OR `unsubscribe` | Route bulk newsletters away from primary inbox |
| `to:me -cc:me` | Direct action-required threads only |
| `label:[Awaiting Response] older_than:5d` | Follow-up SLA nudges |
| `after:2026/01/01 before:2026/07/01` | Date-window audit export (`YYYY/MM/DD`) |

**Filter Rule:** Pair `Skip the Inbox (Archive it)` + `Apply the label` + `Never send it to Spam` (for trusted invoices/alerts). Always run the search query first to confirm zero false positives before saving.

---

## 2. Apps Script Quota Guard, Trigger & Security Architecture

1. **Daily Recipient Caps:**
   - Consumer `@gmail.com`: `100` recipients/day (`GmailApp`/`MailApp`) → set `DAILY_LIMIT_CAP = 90`.
   - Paid Google Workspace: `1,500` recipients/day → set `DAILY_LIMIT_CAP = 1400`.
2. **Pre-Loop Check:** Call `MailApp.getRemainingDailyQuota()` and maintain a daily-reset counter (`QUOTA_DATE` + `QUOTA_USED`) in `PropertiesService.getScriptProperties()`.
3. **Concurrency Lock:** Wrap time-driven triggers in `LockService.getScriptLock().waitLock(20000)` with `finally { lock.releaseLock(); }`.
4. **HTML Escaping:** Escape `<`, `>`, `&`, `"` (`escapeHtml_()`) on all untrusted subjects/senders before injecting into `htmlBody`.
5. **Auto-Reply Loop Guard:** Exclude `-from:noreply -from:mailer-daemon -list:*`, skip threads tagged `PROCESSED_BOT`, and route agent-sent mail away from trigger queries `[_w-jVw8Uhc0]`, `[4s7Qa_cYZyQ]`.
6. **Draft-First Safety:** Default `sendMode = false` (`GmailApp.createDraft`), verifying rendering before promoting to automated internal daily digests.
7. **Always Run `Test run` Manually:** Trigger OAuth consent flow once inside the Apps Script editor `[wRITR7hBOWo]`, `[2GA0L69i7kI]`.

---

## 3. Gmail IMAP / SMTP, Offline & Takeout Archiving

- **IMAP / POP / SMTP (use App Password, never primary password!):** `[6Rx3rAjXZW0]`, `[3FvcfGHjJXw]`
  - IMAP: `imap.gmail.com` · Port `993` · SSL
  - POP3: `pop.gmail.com` · Port `995` · SSL
  - SMTP: `smtp.gmail.com` · Port `587` (TLS) or `465` (SSL)
- **Offline Access:** Gmail Offline Mode (Chrome) mirrors Outlook's `Work Offline` `[SSiCJwjos1I]`.
- **Full Backup:** Use **Google Takeout** (equivalent to Outlook `.pst` export) `[yODtOTttDT8]`, `[aEuKlsl3AsI]`.
- **Save Thread as PDF:** Chrome `Ctrl + P` → `Save as PDF` `[sfPLvAzs0qw]`.
- **Vacation Responder:** Pair with clear start/end dates and separate external audience toggle (equivalent to Outlook `Automatic Replies`) `[VClXUdyQ7WM]`, `[BQSbJV3RMok]`.

---

## 4. Inline CSS & Arabic RTL Rules for Gmail

Gmail strips `<style>` blocks in many contexts and drops flexbox/grid across clients:
```html
<div dir="rtl" style="font-family:Segoe UI,Tahoma,Arial,sans-serif;font-size:13px;line-height:1.6;text-align:right;color:#0F172A">
  <p style="margin:0 0 8px 0">ملخص البريد اليومي (<span dir="ltr">2026-01-15</span>)</p>
</div>
```
Wrap Latin dates, emails, URLs, and IDs inside `<span dir="ltr">` so BiDi punctuation renders accurately.

---

## 5. Troubleshooting Table

| Symptom | Root Cause | Exact Fix |
| :--- | :--- | :--- |
| `Service invoked too many times for one day: email` | Hit `100` / `1,500` daily recipient cap | Enforce `getRemainingDailyQuota()` + `DAILY_LIMIT_CAP` buffer |
| Digest fires twice at 08:00 | Duplicate time-driven triggers installed | Remove duplicates in `Triggers` panel + wrap with `LockService` |
| Arabic text left-aligned or scrambled | Missing `dir="rtl"` wrapper | Wrap content in `<div dir="rtl" style="text-align:right">` + `<span dir="ltr">` tokens |
| Broken layout / injected markup in digest | Raw subject appended to HTML | Escape all external strings with `escapeHtml_()` |
| `Authorization is required` error | New OAuth scope added | Run function manually once inside editor to re-authorize |
| Attachment fails (`>25 MB`) | Gmail attachment limit | Upload to Google Drive and send view-only link |
| IMAP login rejected in Outlook | Regular password used | Enable 2FA + generate **App Password** `[6Rx3rAjXZW0]`, `[3FvcfGHjJXw]` |

---

## 6. Key Verified Video References
- `[oLdHnWLbn4A]` BEST Way to Organize Gmail Inbox — *Kevin Stratvert* (`1,074,528`v, EN)
- `[tWiJA8-mJuQ]` 7 Essential Copilot AI Tips for Outlook — *Teacher's Tech* (`256,696`v, EN)
- `[wTm-AOm5Ia8]` M365 Copilot in Outlook (2026) — *Mike Tholfsen* (`211,022`v, EN)
- `[2GA0L69i7kI]` Google Sheets ↔ Calendar Apps Script pattern
- `[rtezYp9Kzvk]` Google `15 GB` Drive & `100` Meet participant limits

**Cross-Repo Links:** Pair with `word-docs-agent-skills` for PDF attachments and `teams-meet-chat-agent-skills` for low-noise chat alerts.
