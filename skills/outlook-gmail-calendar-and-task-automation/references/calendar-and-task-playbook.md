# Calendar, Focus Time, Idempotent GCal Sync, Hijri & Task Automation (`v2.0.0` Production)

Distilled from DocxNotebook Parts 1 & 2 (`495` sources). Companion starter: [`templates/sheets_to_gcal_sync.gs`](../../../templates/sheets_to_gcal_sync.gs).

---

## 1. Smart Scheduling, Focus Time & Auto-Meeting Links

- **Copilot Calendar Instructions & Focus Time:** Block recurring deep-work windows, apply priority instructions with Copilot in Outlook (`[_TPnQwieQfE]`, `[wTm-AOm5Ia8]`, `[Auume650ZW4]`).
- **Auto-Add Microsoft Teams to Every Meeting `[nS2h8XczGNg]`:**
  1. Outlook Web → `Settings` (gear) → `View all Outlook settings`.
  2. `Calendar > Events and invitations` → under `Events you create`, check **`Add online meeting to all meetings`**.
  3. Select **`Microsoft Teams`** → `Save`.
- **Reply with Meeting:** Highlight any email thread and press **`Ctrl + Alt + R`** (`Reply with Meeting`) `[Gqwn_KUQqaU]`.
- **Calendar Conditional Formatting `[Jc23c4y23Fc]`:** `View > View Settings > Conditional Formatting > Add` (e.g., `Staff Meetings`) → `Condition` keyword → pick distinct color → `OK`.
- **Booking Pages & Double-Booking Prevention:** Use **Microsoft Bookings** / Google Calendar **Appointment Schedule** `[LDknW9fVrT0]`, or link Outlook/Exchange with **Calendly** to check real-time busy slots `[Bd9wSRg2CUw]`, `[SN5dVpRllTc]`.
- **Two-Way Calendar Sync:** Power Automate / native APIs / Sync2 / CompanionLink `[ae3YqqdMVRc]`, `[Hzz2mOUdv68]`, `[w2gewOWqecU]`.

---

## 2. Arabic / Hijri Alternate Calendar & Timezone Hygiene

- **Enable Hijri Calendar in Outlook `[x5PKwMFj_JA]`:** `File > Options > Calendar > Enable an alternate calendar` → select **`Arabic / Hijri`**.
- **MENA Working Week:** Set working days to **`Sun–Thu`** (weekend `Fri–Sat`) for Saudi/Egypt/Gulf teams vs `Mon–Fri` global teams.
- **Explicit IANA Timezones:** Always store and pass explicit timezones (e.g., `Asia/Riyadh`, `Africa/Cairo`, `Europe/London`, `America/New_York`) — never assume UTC or host DST defaults.
- **Google Meet Participant Limit:** Free tier allows **`100`** participants `[rtezYp9Kzvk]`.

---

## 3. Idempotent Google Sheets → Google Calendar Sync `[2GA0L69i7kI]`

Use [`templates/sheets_to_gcal_sync.gs`](../../../templates/sheets_to_gcal_sync.gs) — production improvements over raw snippet:
- **Required sheet headers:** `Event Title | Event Description | Start Time | End Time | Attendees | Status | Event ID`
- **Custom Menu (`onOpen`):** `Calendar Actions > Dry-Run Validate Rows` & `Create Calendar Events`.
- **Idempotency:** If `Event ID` is already populated, logs `Skipped: Event already exists` instead of creating duplicates.
- **Safe Defaults:** `sendInvites` defaults to **`false`** (opt-in via Script Property `SEND_INVITES="true"`), `LockService` guards concurrent runs, and `startTime instanceof Date && endTime instanceof Date` prevents text-date crashes.
- **Guest Deduplication:** Splits `;`/`,` lists and strips blanks/duplicates before calling `CalendarApp`.
- **Manual Auth:** Execute one manual `Test run` inside the Apps Script editor to approve Calendar OAuth scopes.

---

## 4. Tasks, To-Do, Follow-Up Flags, Planner & OneNote Integration

| Tool | Best Use | Key Trick / Limit |
| :--- | :--- | :--- |
| **Outlook Follow-Up Flags / To Do** | Personal action queue from emails | Drag email directly onto Calendar/To-Do icon `[GwAjcL9rB2Y]`; `Planned` view **requires a Due Date** `[zhzKxgQp8HM]` |
| **Google Tasks** | Gmail + Calendar sidebar tasks | Mirror flagged email follow-ups with due dates `[JdMMcNMVqwg]`, `[vkmQejcH3o0]` |
| **Microsoft Planner** | Team boards & assignments | Hard cap: **`250`** assigned tasks/user & **`250`** active tasks/plan `[BFkrzCk0z0g]` |
| **OneNote Meeting Notes** | Bi-directional agenda + action items | Click **`Meeting Notes`** on Calendar invite for linked page + `Outlook Tasks` flags `[CPIuf7AeWRw]`, `[gkf36RSjGig]`, `[DYkcl8gYXAE]` |
| **SharePoint Tasks Sync** | Team task lists inside Outlook | `Tasks > LIST > Sync to Outlook` `[SCGDISZgJJg]` |
| **Outlook Notes / Google Keep** | Sticky quick captures | Pin/export quick notes `[QH6FjUE1yc0]` |

---

## 5. Rolling Automated Task Tracker & Kanban Formulas (Excel / Sheets) `[bXKdk1ZGimk]`, `[PywuoThsBWU]`, `[x7hqX1VJiuA]`, `[AH0sPUKg6-4]`

Save macro-enabled Excel trackers as **`.xlsm`**. Tabs: `Dashboard`, `Kanban`, `Task List`, `Recurring`, `Done List`.

- **Days Elapsed Since Added:**
  ```excel
  =IF(ISBLANK(I2), "", TODAY() - I2)
  ```
- **Deadline Check (`On Time` / `Overdue`):**
  ```excel
  =IF(ISBLANK(E2), "", IF(ROUNDDOWN(K2, 0) <= ROUNDDOWN(E2, 0), "On Time", "Overdue"))
  ```
- **Unified Active + Archive View (`VSTACK` + `FILTER`):**
  ```excel
  =FILTER(VSTACK('Task List'!A3:G9956, 'Done List'!A2:G9998), (VSTACK('Task List'!A3:A9956, 'Done List'!A2:A9998) <> ""))
  ```
- **Kanban Overdue Header Counter (`A1`):**
  ```excel
  ="Overdue - " & COUNTA(FILTER(A3:A50, A3:A50 <> ""))
  ```
- **Kanban Overdue Spill (`A3`, convert Table to Range first!):**
  ```excel
  =IFERROR(SORT(FILTER(CHOOSECOLS('Task List'!$B$3:$E$9945,1,3,4), ('Task List'!$E$3:$E$9945 < TODAY()) * ('Task List'!$E$3:$E$9945 > 0), ""), {3,2}, {1,1}), "")
  ```
- **Recurring Due Flag:**
  ```excel
  =IF(ISBLANK([@Task]), "No", IF(TODAY() - [@"[Last Added]"] >= [@Day], "Yes", "No"))
  ```
- **Next Month Start:** `=EOMONTH(Start_Date, 0) + 1`

---

## 6. Troubleshooting Table

| Symptom | Root Cause | Exact Fix |
| :--- | :--- | :--- |
| Duplicate Calendar invites on re-run | Missing `Event ID` tracking | Store `event.getId()` in Sheets and skip populated rows `[2GA0L69i7kI]` |
| Apps Script throws date error | Text string in Start/End Time cell | Enforce real `Date` values + `instanceof Date` check `[2GA0L69i7kI]` |
| Task missing from To Do `Planned` view | No `Due date` assigned | Open task and assign a Due Date `[zhzKxgQp8HM]` |
| `FILTER` fails / repeats inside Excel Table | Dynamic array spill inside Table object | `Table Design > Convert to Range` → `Yes` `[PywuoThsBWU]` |
| VBA `Type Mismatch` in rolling task sheet | Multi-cell edit/delete fired event macro | Click `End`, reopen `.xlsm`, edit rows one at a time `[x7hqX1VJiuA]` |
| Double-booked meetings | External calendar not linked | Connect Exchange/Google calendar in Bookings/Calendly `[Bd9wSRg2CUw]` |

---

## 7. Key Verified Video References
- `[2GA0L69i7kI]` Google Sheets → Calendar Apps Script with `Event ID`
- `[nS2h8XczGNg]` Auto-add Teams link to every Outlook meeting
- `[x5PKwMFj_JA]` Enable Arabic / Hijri alternate calendar in Outlook
- `[Jc23c4y23Fc]` Calendar Conditional Formatting · `[Bd9wSRg2CUw]` `[SN5dVpRllTc]` Calendly sync
- `[bXKdk1ZGimk]` `[PywuoThsBWU]` `[x7hqX1VJiuA]` Rolling Task Tracker & Kanban view
- `[CPIuf7AeWRw]` `[gkf36RSjGig]` OneNote bi-directional Meeting Notes · `[BFkrzCk0z0g]` Planner `250` cap
