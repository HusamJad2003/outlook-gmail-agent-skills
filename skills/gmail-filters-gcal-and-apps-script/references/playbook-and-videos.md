# Gmail Filters, Google Calendar & Quota-Safe Apps Script (`v1.1.0` Experimental)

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
- [7 Essential Copilot AI Tips for Microsoft Outlook Users](https://www.youtube.com/watch?v=tWiJA8-mJuQ) — *Teacher's Tech* (`256,696`v, EN)
- [Microsoft 365 Copilot in Outlook: Your AI Chief of Staff (2026)](https://www.youtube.com/watch?v=wTm-AOm5Ia8) — *Mike Tholfsen* (`211,022`v, EN)
- [دليلك لتعلم برنامج اوت لوك بالتفصيل - Outlook](https://www.youtube.com/watch?v=4eD46dpxf2w) — *Nology - نولوجي* (`854,617`v, AR)

**Cross-Repo Links:** Use `word-docs-agent-skills` to generate PDF attachments and `teams-meet-chat-agent-skills` for instant chat alerts instead of noisy email threads.
