# Outlook Classic COM, Graph API, Rules & Arabic HTML (`v1.1.0` Experimental)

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
4. In late-bound Excel-to-Outlook VBA, avoid requiring an early-bound `Microsoft Outlook Object Library` reference (`0 = olMailItem`).
5. **Security Prompt Note:** Outdated antivirus definitions can trigger the Outlook Object Model Guard prompt — never tell users to disable AV or turn off programmatic access globally!

---

## 3. Microsoft Graph API `sendMail` / Draft Pattern

Use least-privilege delegated or app scopes (`Mail.ReadWrite` for drafts, `Mail.Send` only when auto-sending is approved):
- **Create Draft (Preferred):** `POST https://graph.microsoft.com/v1.0/users/{sender-upn}/messages`
- **Send Existing Draft:** `POST https://graph.microsoft.com/v1.0/users/{sender-upn}/messages/{id}/send`
- **Attach Large Files (`>3 MB`):** Use `createUploadSession` (standard base64 inline attachments fail above `3–4 MB` in Graph!).
- **Throttling (`429`):** Honor the `Retry-After` HTTP header with exponential backoff (`2s -> 8s -> 30s`).
- **Token Security:** Load OAuth secrets/refresh tokens strictly from OS keyring / env vars — never inside scripts or Git.

---

## 4. High-Signal Outlook Rules & Quick Steps

1. **Sender-to-Folder Rule:** Match `from specific address` or `domain` → `Move to folder` + `Stop processing more rules` (prevents lower rules from double-moving!).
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
