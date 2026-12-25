# Outlook Classic COM, Graph API, IMAP, Mail Merge & Arabic HTML (`v2.0.0` Production)

Deep production guide integrating both DocxNotebook playbook parts (`495` sources). Companion starter: [`templates/modOutlookDraftSafe.bas`](../../../templates/modOutlookDraftSafe.bas).

---

## 1. Classic Outlook vs. New Outlook for Windows (Critical Break)

| Capability | Classic Outlook (Win32) | New Outlook for Windows (WebView2) |
| :--- | :--- | :--- |
| VBA / `CreateObject("Outlook.Application")` | **Supported** | **NOT supported** (no COM server!) |
| Word → Outlook Mail Merge | **Supported** `[rGG-In7PAEk]` | **NOT supported** (use Power Automate) |
| `.pst` offline archive / AutoArchive | Supported `[WRhOl3ELrf0]`, `[yODtOTttDT8]` | Limited / migrating |
| Recall This Message (same tenant) | Supported `[JblXRikRCAM]` | Cloud-backed tenant dependent |
| Microsoft Graph REST API / Power Automate | Supported | **Recommended replacement** |
| Web Add-ins (`Office.js`) | Supported | Supported |

> **Check first:** Classic Outlook displays both the `File` menu and `Developer` tab. Otherwise deliver a **Graph API** or **Power Automate** workflow.

---

## 2. Safe Multi-Account COM Binding (`SendUsingAccount`)

1. Iterate `olApp.Session.Accounts` comparing `LCase$(Trim$(acc.SmtpAddress))` against an explicit caller parameter.
2. **Fail loudly (`Err.Raise`)** if the exact SMTP account is absent — never fall back silently to the default mailbox.
3. Default to `.Save` + `.Display False`. Put `.Send` strictly behind explicit opt-in and batch throttle check (`<=50`).
4. Use late binding (`0 = olMailItem`) for cross-version Excel-to-Outlook compatibility.
5. Never instruct users to disable antivirus or Object Model Guard globally.

### Unified Inbox / Sent Search Macros (Classic VBA) `[NpFSsovHgVo]`
```vba
Sub UnifiedInbox()
    Dim myApp As New Outlook.Application
    Dim txtSearch As Outlook.Search
    Set txtSearch = myApp.AdvancedSearch("Inbox (this week)", "folder:inbox received:(this week)")
    Set myApp = Nothing
    Set txtSearch = Nothing
End Sub

Sub UnifiedSent()
    Dim myApp As New Outlook.Application
    Dim txtSearch As Outlook.Search
    Set txtSearch = myApp.AdvancedSearch("Sent Mail (this week)", "folder:""Sent Items"" received:(this week)")
    Set myApp = Nothing
    Set txtSearch = Nothing
End Sub
```
Requires macro settings configured via `File > Options > Trust Center > Macro Settings`.

---

## 3. Microsoft Graph API Pattern

Least-privilege scopes: `Mail.ReadWrite` (drafts) and `Mail.Send` (only with explicit approval).
- **Create Draft (Preferred):** `POST https://graph.microsoft.com/v1.0/users/{sender-upn}/messages`
- **Send Draft:** `POST https://graph.microsoft.com/v1.0/users/{sender-upn}/messages/{id}/send`
- **Large Attachments (`>3 MB`):** Use `createUploadSession` (inline base64 fails above `3–4 MB`).
- **429 Throttling:** Respect `Retry-After` header with exponential backoff (`2s -> 8s -> 30s`).
- **Secrets:** Load OAuth credentials from OS keyring or env vars only.

---

## 4. Linking External Accounts (IMAP / SMTP + App Passwords) `[cZ5NP8aH5rU]`, `[6Rx3rAjXZW0]`, `[3FvcfGHjJXw]`

Path: `File > Account Information > Add Account` → enter address → `Connect` → enter generated **App Password** (never account password!).

| Provider | Protocol | Host | Port | Encryption |
| :--- | :--- | :--- | :-: | :--- |
| **Gmail** | IMAP (In) | `imap.gmail.com` | `993` | SSL |
| **Gmail** | POP3 (In) | `pop.gmail.com` | `995` | SSL |
| **Gmail** | SMTP (Out) | `smtp.gmail.com` | `587` / `465` | TLS / SSL |
| **Yahoo** | IMAP (In) | `imap.mail.yahoo.com` | `993` | SSL/TLS |
| **Yahoo** | SMTP (Out) | `smtp.mail.yahoo.com` | `465` | SSL/TLS |

---

## 5. Word → Excel → Outlook Mail Merge & Contact CSV `[rGG-In7PAEk]`, `[0XifMrBegS0]`, `[4MIHs4fRFp4]`

1. Clean Excel headers (`First_Name`, `Email_Address`, `Amount`) with zero blank rows.
2. In Word: `Mailings > Start Mail Merge > E-mail Messages` → `Select Recipients > Use an Existing List...`.
3. Format numeric/currency merge fields with switch:
   ```text
   { MERGEFIELD Amount \# "€#,##0.00" }
   ```
4. `Finish & Merge > Send Email Messages...` (`HTML` format, requires **Classic Outlook Desktop**).
5. **CSV Contact Import/Export:** Close the `.csv` completely in Excel before clicking `Finish` in `Import/Export` + `Map Custom Fields` `[4MIHs4fRFp4]`, `[VrRlk6YOCQU]`.

---

## 6. Operational Features: Voting, AutoArchive, Offline, PDF & Out of Office

- **Custom Voting Buttons** `[lQzunvYGXTU]`, `[Mx-D8k5yAqU]`: `Options > Tracking > Use Voting Buttons`, semicolon-delimited (e.g., `Approve;Reject;Needs Info`).
- **AutoArchive `.pst` Backup** `[WRhOl3ELrf0]`, `[yODtOTttDT8]`: `File > Options > Advanced > AutoArchive Settings` → `Run AutoArchive every [X] days` → `Clean out items older than [X] Months` → `.pst` path → `Apply these settings to all folders now`.
- **Work Offline** `[SSiCJwjos1I]`: `Send / Receive > Work Offline` to compose drafts securely offline.
- **Export Email to PDF** `[sfPLvAzs0qw]`: `Ctrl + P` → `Microsoft Print to PDF` (`Memo Style`).
- **Out of Office / Automatic Replies** `[MUs6mWXTOYk]`, `[BTGy4AV6bBM]`, `[E4i2q_2ZoC8]`: `File > Automatic Replies` (or `Settings > Accounts > Automatic replies`) → time range + separate internal/external copy + optional calendar block/auto-decline.
- **Dark Mode & Layout** `[GHvObxlpb9k]`, `[9up1B0HYYKM]`: `File > Office Account > Office Theme` (`Black`/`Dark Gray`) · `View > Reading Pane` (`Right`/`Bottom`/`Off`) · `View > Density` (`Roomy`/`Cozy`/`Compact`).

---

## 7. Arabic RTL HTML Email Pattern & Troubleshooting

Outlook desktop renders HTML with **Word's HTML engine** (flexbox and CSS grid break; inline CSS on `<table>` works):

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
| Sent from wrong mailbox | Omitted `SendUsingAccount` | Look up exact `SmtpAddress`, fail loudly if missing |
| `ActiveX component can't create object` | New Outlook installed | Switch to Graph API / Power Automate or Classic Outlook |
| `Error Code: 401` login loop | Corrupted Windows credential cache | Close Outlook → `Control Panel > Credential Manager > Windows Credentials` → delete Microsoft/Outlook entries → re-login `[WmIZGYFTn_Y]` |
| `"Something went wrong"` on Gmail/Yahoo | Regular password or IMAP off | Enable IMAP + use generated **App Password** `[cZ5NP8aH5rU]` |
| Recall Message fails | External tenant or already read | Same M365 tenant, unread, Classic Desktop only `[JblXRikRCAM]` |
| CSV contact import error | `.csv` locked open in Excel | Close Excel before completing `Import/Export` `[4MIHs4fRFp4]` |
| Attachment `>20 MB` bounces | Mail server size cap | Upload to OneDrive/SharePoint and share view link |
| Arabic signature aligns left | Missing `dir="rtl"` on outer `<table>` | Wrap fragment in `<table dir="rtl">` + `<span dir="ltr">` around URLs/phones |

---

## 8. Key Verified Video References
- `[87cqwadac6Y]` How to Create Rules in Outlook — *Kevin Stratvert* (`390,958`v, EN)
- `[RY1NRd-aoyI]` Microsoft Copilot in Outlook & Teams — *Kevin Stratvert* (`788,170`v, EN)
- `[4eD46dpxf2w]` دليلك لتعلم برنامج اوت لوك بالتفصيل — *Nology* (`854,617`v, AR)
- `[shcPu2KFVHU]` شرح برنامج الآوتلوك بالكامل — *ALMUNTHIR SAFFAN* (`663,217`v, AR)
- `[cZ5NP8aH5rU]` `[6Rx3rAjXZW0]` `[3FvcfGHjJXw]` IMAP/SMTP & external accounts
- `[rGG-In7PAEk]` `[0XifMrBegS0]` Word→Excel→Outlook Mail Merge & currency switch
- `[NpFSsovHgVo]` Unified Inbox/Sent VBA · `[WRhOl3ELrf0]` `[yODtOTttDT8]` `.pst` AutoArchive · `[WmIZGYFTn_Y]` Error `401` fix
