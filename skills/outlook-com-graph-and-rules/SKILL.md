---
name: outlook-com-graph-and-rules
description: Outlook Classic COM VBA, explicit SendUsingAccount, Graph API, Rules, and Quick Steps.
---

# outlook-com-graph-and-rules *(v1.1.0 — Experimental)*

Automate **Microsoft Outlook** safely across **Classic COM VBA**, **Microsoft Graph REST API**, inbox **Rules**, **Quick Steps**, and **Copilot triage**.

## When to Use
- Multi-account Outlook drafting, automatic folder routing rules, scheduled emails, or Graph API mailbox integrations.

## Hard Engineering & Safety Guards
- **ALWAYS** resolve and bind **explicit `SendUsingAccount`** (COM) or `/users/{mailbox}/sendMail` (Graph) — **NEVER** rely on Outlook's default store on multi-account machines!
- **ALWAYS** default to `.Save` + `.Display False` (human review draft-first), verify attachment existence before `.Attachments.Add`, keep `.bas` pure ASCII (`non_ascii=0`), and log dispatch actions to CSV.
- **ALWAYS** note the **Classic vs. New Outlook** break: *New Outlook for Windows* does **not** expose desktop COM/VBA automation (`CreateObject("Outlook.Application")`) — use **Microsoft Graph API** or **Power Automate** instead!
- **NEVER** hardcode real addresses, passwords, or OAuth client secrets inside scripts, or bypass SPF/DKIM/DMARC deliverability hygiene.
- **Verify:** Run 1-message draft test confirming `From:`, `To:`, `HTMLBody` RTL rendering, and audit log row.

## References & Template
- [playbook-and-videos.md](./references/playbook-and-videos.md) — Classic vs New Outlook matrix, Graph API scopes, Rules, Arabic RTL HTML & troubleshooting.
- Starter: [`modOutlookDraftSafe.bas`](../../templates/modOutlookDraftSafe.bas)
