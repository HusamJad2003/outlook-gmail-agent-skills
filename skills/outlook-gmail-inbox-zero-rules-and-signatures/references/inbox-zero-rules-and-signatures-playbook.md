# Inbox Zero, Rules, Quick Steps, Templates & `48px` Signatures (`v2.0.0` Production)

Distilled from DocxNotebook Parts 1 & 2 (`495` sources). Companion starter: [`templates/outlook_signature_table.html`](../../../templates/outlook_signature_table.html).

---

## 1. Gmail Multiple Inboxes (`Inbox Zero`) `[oLdHnWLbn4A]`

1. Create three top-pinned bracketed labels: **`[Follow-Up]`**, **`[Awaiting Response]`**, **`[To Read]`** (brackets sort above alphabetical labels).
2. Open `Settings > Quick settings > Multiple Inboxes > Customize`.
3. Add search queries:
   - Section 1: `label:[Follow-Up]`
   - Section 2: `label:[Awaiting Response]`
   - Section 3: `label:[To Read]`
4. Set pane placement to **`Right of the inbox`** and click `Save Changes`.
5. **Daily flow:** Reply in `<2 min`, OR apply one of the 3 labels and hit **`Archive`** (`e`) so the primary Inbox empties to zero.

---

## 2. Outlook 3-Folder Triage, Inbox Rules & Quick Steps

### A. 3-Folder Triage System `[MZ945R9-jM4]`, `[62V-cuPqttk]`
Hover next to Folders → `...` → `Create new folder`:
- **`Action Items`** (red — requires response/action)
- **`Waiting On`** (dark green — awaiting someone else's reply)
- **`Read Later`** (gold — newsletters & reference reading)

### B. Automated Inbox Rules `[87cqwadac6Y]`, `[ION2Z2xURT0]`, `[Vxg4hgKG14g]`, `[S18SWP-2ZtE]`
1. Right-click message → `Rules > Create Rule...` (or `Home > Move > Rules > Manage Rules` → `Advanced Options...`).
2. Conditions: `From [Sender/Domain]`, `Subject contains [Keyword]`, or `Where my name is NOT in the To box` (CC noise filter).
3. Action: `Move the item to folder` → select/create folder.
4. Enable **`Stop processing more rules`** `[IWt3IqDjHqA]` to prevent double-moving by lower rules.
5. Check **`Run this rule now on messages already in 'Inbox'`** and verify immediately.

### C. Quick Steps (One-Click Multi-Action Chains) `[L0_npJ4JFSA]`, `[3W7kM3dhwqA]`
- Path: `Home > Quick Steps > Create New`.
- Recommended macro-free chain: `Mark as Read` + `Flag Complete` + `Move to Archive` + hotkey (`Ctrl+Shift+1`).
- **Color Categories Sorting Trick:** Prefix names with numbers (`01 Urgent`, `02 Client`, `03 Internal`) so alphabetical lists stay ordered by priority `[GzLsPx4sLPQ]`.

---

## 3. Conditional Formatting (Visual Mail Triage) `[Cu10bOyfXBc]`, `[Y1tdmC7DiE8]`, `[nUy80KmkFek]`

1. Path: `View > Current View > View Settings > Conditional Formatting`.
2. Click `Add` → name the rule (e.g., `Executive / Manager`).
3. Click `Font` → set color, size, and `Bold`.
4. Click `Condition` → specify sender address, domain, or subject keywords.
5. Confirm `OK` across dialogs → `Yes`. Order conflicting rules with `Move Up` / `Move Down`.
- **Gmail equivalent:** Filter → `Apply label` + pick label color chip.

---

## 4. Text Automations: Quick Parts, AutoCorrect & Templates

| Tool | Platform | UI Path | Limit / Caveat |
| :--- | :--- | :--- | :--- |
| **Quick Parts** | Classic Outlook | `Insert > Text > Quick Parts > Save Selection to Quick Part Gallery` `[SrsYmfSnBew]` | Rich text + tables supported |
| **AutoCorrect** | Outlook Desktop | `File > Options > Mail > Spelling and Autocorrect` `[k62D54ytU3A]` | Instant keyword expansion (e.g., `;sig`, `;addr`) |
| **My Templates** | Outlook Web / M365 | `Add-ins > My Templates` | **`32 KB` combined cap!** `[RSlfhjbIoK8]` |
| **Gmail Templates** | Gmail | `Settings > Advanced > Templates > Enable` `[gV0KMSxNBe8]` | Pair with Filters for auto-canned replies |

---

## 5. Borderless Word-Table Signatures (`48px` Icons & Arabic RTL)

Outlook Desktop renders email via **Word's HTML engine** (flexbox/CSS grid break). Follow the table recipe `[F3SXwapgy1o]`, `[ctSkPXTt_fs]`:
1. Open **Microsoft Word** → `Insert > Table` (2 columns: logo/avatar | details + icon row).
2. Insert logo/headshot: right-click → `Change Picture > From a File`.
3. Set social/brand icons strictly to **`48px × 48px`** (prevents distortion across DPI scales) `[F3SXwapgy1o]`.
4. Remove borders: `Table Design > Borders > No Border`.
5. Copy (`Ctrl + C`) → Outlook `Message > Include > Signature > Signatures...` (or `File > Options > Mail > Signatures`) → `New` → paste (`Ctrl + V`) → bind to both **New messages** and **Replies/forwards**.
6. **Animated GIF Signature:** Inside the signature editor, press **`Windows + .`** (Period) to insert GIF/emoji `[l-PUiQgG6IA]`.
7. **Cloud Signature Migration Fix:** If signatures disappear after an Outlook update, copy the old local signature (`Ctrl + C`), create a new signature under your **cloud account**, and paste (`Ctrl + V`) `[bN_sGE7vOpY]`.
8. **Arabic RTL Variant:** Wrap the entire signature table with `dir="rtl"`, mirror border/padding (`border-left` instead of `border-right`), and wrap Latin emails/phones/URLs inside `<span dir="ltr">`. Use [`templates/outlook_signature_table.html`](../../../templates/outlook_signature_table.html).

---

## 6. Delay Delivery, Schedule Send, Undo Send & Shortcuts

- **Outlook Delay Delivery:** `Options > More Options > Delay Delivery` `[3YT-caFXNwM]`, `[x1oXKhipxuA]` (Classic desktop must stay open unless using server-side Schedule Send / M365 rule; rule max delay = **`120 minutes`** `[YmkEQ2eIIRo]`, `[XCo2cxgxK0M]`).
- **Gmail Schedule Send:** Dropdown arrow next to `Send` → `Schedule send` `[3YT-caFXNwM]`.
- **Undo Send Buffer:** Gmail `Settings > General > Undo Send` (`5–30s`; configure at least `10s`) `[U7uuxBjKkCQ]`, `[JblXRikRCAM]`.
- **Block Senders:** `Home > Delete > Junk > Block Sender` `[iKthM2JbOtQ]`.
- **Core Productivity Shortcuts:** `Ctrl+N` New Mail · `Ctrl+Enter` Send · `Ctrl+Shift+R` Reply All · `Ctrl+Shift+I` Inbox · `Ctrl+E` / `F3` Search · `Ctrl+A` Select All `[z4TvOM9KLic]`, `[AEL7tLAtgt0]`, `[hYaDiAFmyCg]`.

---

## 7. Troubleshooting Table

| Symptom | Root Cause | Exact Fix |
| :--- | :--- | :--- |
| Old signature disappeared after update | Roaming cloud signatures active | Copy local signature → recreate under cloud account `[bN_sGE7vOpY]` |
| `"This template is too large to save"` | `My Templates` > `32 KB` combined | Trim copy / remove images / delete unused templates `[RSlfhjbIoK8]` |
| Conditional formatting does not trigger | Keyword mismatch or rule order | Check `Condition` text & adjust `Move Up` / `Move Down` `[nUy80KmkFek]` |
| Delay Delivery email stuck in Outbox | Classic Outlook closed before send time | Keep app open or use Outlook Web `Schedule send` |
| Arabic signature shifts left / scrambles phone | Missing `dir="rtl"` / `<span dir="ltr">` | Apply mirrored RTL block in `outlook_signature_table.html` |

---

## 8. Key Verified Video References
- `[oLdHnWLbn4A]` BEST Way to Organize Gmail Inbox (`1,074,528`v, EN)
- `[87cqwadac6Y]` How to Create Rules in Outlook (`390,958`v, EN)
- `[ION2Z2xURT0]` Auto-folder per sender in Outlook (`141,418`v, AR)
- `[O7WmEfuFVho]` Schedule emails in Outlook (`62,411`v, AR)
- `[F3SXwapgy1o]` Professional Word-table `48px` signature · `[bN_sGE7vOpY]` Cloud signature recovery · `[l-PUiQgG6IA]` GIF signature
- `[MZ945R9-jM4]` `[62V-cuPqttk]` 3-folder system · `[L0_npJ4JFSA]` Quick Steps · `[nUy80KmkFek]` `[Cu10bOyfXBc]` Conditional Formatting · `[SrsYmfSnBew]` `[RSlfhjbIoK8]` Quick Parts & `32 KB` cap
