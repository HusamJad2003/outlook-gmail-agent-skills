---
name: outlook-gmail-calendar-and-task-automation
description: Smart Scheduling, Focus Time, Copilot Calendar, idempotent Sheets-to-GCal Event ID sync, Hijri calendar, To-Do, and Kanban trackers.
---

# outlook-gmail-calendar-and-task-automation *(v2.0.0 — Production)*

Automate **Smart Scheduling**, **Focus Time**, **Bookings / Calendly sync**, **idempotent Google Sheets ↔ Google Calendar sync**, **Arabic Hijri calendars**, and **Tasks / To-Do / Kanban trackers**.

## When to Use
- Preventing duplicate events in Calendar scripts, configuring Teams/Meet auto-links, setting MENA `Sun–Thu` working weeks, connecting OneNote meeting notes, or building Excel/Sheets Kanban trackers.

## Hard Rules & Standards
- **Idempotent `Event ID` Guard:** ALWAYS store `event.getId()` in Sheets and skip rows with an existing ID — NEVER spam duplicate invites on re-run!
- **Validate Dates & Lock:** Check `instanceof Date` before `calendar.createEvent()`, wrap Apps Script in `LockService`, pass explicit IANA timezone (e.g., `Asia/Riyadh`), and default `sendInvites = false`.
- **Bookings Conflict Protection:** Sync external Outlook/Google calendars with Calendly or Bookings to block double bookings.
- **Excel Kanban Rule:** Never put `FILTER()` spill formulas inside structured Tables — convert to normal range first!
- **Planner & To-Do Limits:** Microsoft Planner caps **`250`** assigned/active tasks; To Do `Planned` requires a **`Due date`**.

## Verify
- Run `Dry-Run Validate Rows` menu action, verify 1 live test row writes `Event ID`, and confirm re-run skips duplicates.

## References & Template
- [calendar-and-task-playbook.md](./references/calendar-and-task-playbook.md)
- Starter: [`sheets_to_gcal_sync.gs`](../../templates/sheets_to_gcal_sync.gs)
