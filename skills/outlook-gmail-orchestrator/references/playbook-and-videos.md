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
| Send Later / Schedule | `Options > Delay Delivery` / Schedule Send | `Schedule send` dropdown | Classic Delay Delivery needs app open |
| Server Auto-Responder | Automatic Replies (Out of Office) | Vacation responder | Verify internal vs external copy separately |
| Calendar Invites | `.ics` / Teams meeting link | `.ics` / Google Meet link | Check timezone (`UTC+3` vs DST shifts!) |
| Arabic RTL HTML Email | `<table dir="rtl" style="text-align:right">` | Inline CSS only (`<style>` stripped!) | Always inline CSS — avoid `<head>` styles |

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
