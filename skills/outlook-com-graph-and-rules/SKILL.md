---
name: outlook-com-graph-and-rules
description: Classic Outlook COM VBA, explicit SendUsingAccount, Graph API, IMAP/App Passwords, Mail Merge, and .pst archive.
---

# outlook-com-graph-and-rules *(v2.0.0 — Production)*

Automate **Microsoft Outlook** safely across **Classic COM VBA**, **Microsoft Graph REST API**, **IMAP/SMTP accounts**, **Word Mail Merge**, **`.pst` backups**, and **Arabic RTL HTML** email bodies.

## When to Use
- Multi-account Outlook drafting, `UnifiedInbox` VBA search, Graph API integrations, Gmail/Yahoo IMAP linking, Mail Merge with Word+Excel, Voting Buttons, or `401` login fixes.

## Hard Engineering & Safety Guards
- **Explicit Sender Binding:** ALWAYS resolve `SendUsingAccount` (COM) or `/users/{mailbox}` (Graph) — fail loudly if missing; NEVER fall back to default store.
- **Draft-First & ASCII VBA:** Default to `.Save` + `.Display False`, verify attachments before `.Attachments.Add`, keep `.bas` pure ASCII (`non_ascii=0`), log dispatch rows to CSV.
- **Classic vs. New Outlook:** *New Outlook for Windows* has NO COM/VBA server and breaks classic Word Mail Merge — switch to **Microsoft Graph API** or **Power Automate** instead.
- **External Accounts:** Always enable IMAP and use an **App Password** (never primary password).
- **Zero Secrets:** Never hardcode emails, passwords, or OAuth tokens in scripts.

## Verify & Cross-Links
- Run 1-message draft test confirming `From:`, `To:`, `HTMLBody` RTL rendering, and CSV log.
- Inbox Zero/Signatures -> `outlook-gmail-inbox-zero-rules-and-signatures` · AI/Flows -> `outlook-gmail-ai-agents-and-workflows`.

## References & Template
- [playbook-and-videos.md](./references/playbook-and-videos.md)
- Starter: [`modOutlookDraftSafe.bas`](../../templates/modOutlookDraftSafe.bas)
