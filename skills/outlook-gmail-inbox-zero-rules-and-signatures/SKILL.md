---
name: outlook-gmail-inbox-zero-rules-and-signatures
description: Inbox Zero, Multiple Inboxes, Rules/Quick Steps, Quick Parts, Brand DNA 48px signatures, dark-mode contrast, and Delay Send.
---

# outlook-gmail-inbox-zero-rules-and-signatures *(v2.1.0 — Production)*

Eliminate inbox overload with **Gmail Multiple Inboxes**, **Outlook 3-folder triage + Rules**, **Quick Steps**, **Conditional Formatting**, **Quick Parts / Templates**, **Brand-DNA `48px` dark-mode-safe signatures**, and **Delay Delivery / Schedule Send**.

## When to Use
- Designing an Inbox Zero system, migrating folders to labels, building reusable reply templates, extracting client logo colors into Outlook/Gmail HTML signatures, or scheduling sends.

## Hard Rules & Standards
- **Gmail Multiple Inboxes:** Pin `[Follow-Up]`, `[Awaiting Response]`, `[To Read]` at top with position **`Right of the inbox`**.
- **Outlook 3-Folder Triage:** `Action Items` (red), `Waiting On` (dark green), `Read Later` (gold); always check **`Stop processing more rules`**.
- **Brand Signature DNA:** Run [`brand_signature_builder.py`](../../templates/brand_signature_builder.py) on client logo (or `--primary-hex`) to enforce **borderless Word tables**, **`48px` icons**, **WCAG AA `>=4.5:1`** contrast in light & dark modes, mirrored `dir="rtl"` for Arabic, and **cloud-account sync** so updates never wipe signatures.
- **Caps & Zero PII:** `My Templates` max **`32 KB`**; Delay rule max **`120 min`**; `Undo Send` **`5–30s`**; use `{{PLACEHOLDER}}` tokens only.

## Verify
- Test rule on Inbox, run signature contrast & HTML table check in LTR/RTL, verify delayed send.

## References & Templates
- [inbox-zero-rules-and-signatures-playbook.md](./references/inbox-zero-rules-and-signatures-playbook.md)
- Starters: [`brand_signature_builder.py`](../../templates/brand_signature_builder.py) · [`outlook_signature_table.html`](../../templates/outlook_signature_table.html)
