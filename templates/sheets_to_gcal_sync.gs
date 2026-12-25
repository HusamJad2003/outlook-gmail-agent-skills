/**
 * Idempotent Google Sheets -> Google Calendar Sync (Google Apps Script V8).
 *
 * - Adds a custom "Calendar Actions" menu via onOpen().
 * - Tracks created event IDs in the "Event ID" column so re-runs never duplicate events.
 * - Validates required fields and Date instances before calling CalendarApp.
 * - Guards concurrent runs with LockService and optional dry-run preview mode.
 * - Defaults sendInvites to false so human reviewers approve guest notifications first.
 * - Zero hardcoded personal emails, calendar IDs, tokens, or secrets.
 *
 * Expected sheet name (override via Script Property CALENDAR_SHEET_NAME):
 *   "Calendar Events Data"
 *
 * Expected header columns (row 1):
 *   Event Title | Event Description | Start Time | End Time | Attendees | Status | Event ID
 *
 * Optional Script Properties:
 *   CALENDAR_SHEET_NAME  - Target tab name (default: "Calendar Events Data")
 *   TARGET_CALENDAR_ID   - Specific calendar ID (default: user's primary calendar)
 *   CALENDAR_TIMEZONE    - Explicit IANA timezone, e.g. "Asia/Riyadh" (logged for audit)
 *   SEND_INVITES         - "true" to email guests on create (default: "false" safe mode)
 *   DRY_RUN              - "true" to validate rows without creating events (default: "false")
 */

function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu('Calendar Actions')
    .addItem('Dry-Run Validate Rows', 'dryRunValidateEvents')
    .addItem('Create Calendar Events', 'createEventsFromSheet')
    .addToUi();
}

function dryRunValidateEvents() {
  return syncEventsFromSheet_({ dryRun: true, interactive: true });
}

function createEventsFromSheet() {
  var props = PropertiesService.getScriptProperties();
  var dryRun = String(props.getProperty('DRY_RUN') || 'false').toLowerCase() === 'true';
  return syncEventsFromSheet_({ dryRun: dryRun, interactive: true });
}

function syncEventsFromSheet_(options) {
  var opts = options || {};
  var dryRun = Boolean(opts.dryRun);
  var interactive = opts.interactive !== false;
  var lock = LockService.getScriptLock();

  if (!lock.tryLock(20000)) {
    notify_(interactive, 'Another calendar sync is already running. Try again shortly.');
    return { status: 'LOCKED', created: 0, skipped: 0, errors: 0 };
  }

  try {
    var props = PropertiesService.getScriptProperties();
    var sheetName = props.getProperty('CALENDAR_SHEET_NAME') || 'Calendar Events Data';
    var calendarId = (props.getProperty('TARGET_CALENDAR_ID') || '').trim();
    var sendInvites = String(props.getProperty('SEND_INVITES') || 'false').toLowerCase() === 'true';
    var tz = props.getProperty('CALENDAR_TIMEZONE') || Session.getScriptTimeZone();

    var ss = SpreadsheetApp.getActive();
    var sheet = ss.getSheetByName(sheetName);
    if (!sheet) {
      throw new Error('Sheet "' + sheetName + '" not found. Verify tab name or CALENDAR_SHEET_NAME.');
    }

    var values = sheet.getDataRange().getValues();
    if (values.length < 2) {
      notify_(interactive, 'No event rows found below header row.');
      return { status: 'EMPTY', created: 0, skipped: 0, errors: 0, timezone: tz };
    }

    var headers = values[0].map(function (h) { return String(h || '').trim(); });
    var rows = values.slice(1);

    var titleCol = requireColumnIndex_(headers, 'Event Title');
    var descCol = requireColumnIndex_(headers, 'Event Description');
    var startCol = requireColumnIndex_(headers, 'Start Time');
    var endCol = requireColumnIndex_(headers, 'End Time');
    var attendeesCol = requireColumnIndex_(headers, 'Attendees');
    var statusCol = requireColumnIndex_(headers, 'Status');
    var idCol = requireColumnIndex_(headers, 'Event ID');

    var calendar = null;
    if (!dryRun) {
      calendar = calendarId ? CalendarApp.getCalendarById(calendarId) : CalendarApp.getDefaultCalendar();
      if (!calendar) {
        throw new Error('Target calendar not found or inaccessible for TARGET_CALENDAR_ID.');
      }
    }

    var statusUpdates = [];
    var idUpdates = [];
    var created = 0;
    var skipped = 0;
    var errors = 0;

    rows.forEach(function (row) {
      var title = String(row[titleCol] || '').trim();
      var description = String(row[descCol] || '').trim();
      var startTime = row[startCol];
      var endTime = row[endCol];
      var rawAttendees = String(row[attendeesCol] || '').trim();
      var existingId = String(row[idCol] || '').trim();

      var statusText = '';
      var outEventId = existingId;

      if (existingId) {
        statusText = 'Skipped: Event already exists (' + tz + ')';
        skipped++;
      } else if (!title || !startTime || !endTime) {
        statusText = 'Error: Missing Event Title, Start Time, or End Time';
        errors++;
      } else if (!isValidDate_(startTime) || !isValidDate_(endTime)) {
        statusText = 'Error: Invalid Date object in Start/End Time';
        errors++;
      } else if (endTime.getTime() <= startTime.getTime()) {
        statusText = 'Error: End Time must be after Start Time';
        errors++;
      } else if (dryRun) {
        statusText = 'Dry-Run OK: Ready to create (' + tz + ')';
      } else {
        var guests = sanitizeGuestList_(rawAttendees);
        var eventOptions = {
          description: description,
          sendInvites: sendInvites
        };
        if (guests) {
          eventOptions.guests = guests;
        }
        try {
          var createdEvent = calendar.createEvent(title, startTime, endTime, eventOptions);
          outEventId = createdEvent.getId();
          statusText = 'Created (' + tz + ', sendInvites=' + sendInvites + ')';
          created++;
        } catch (createErr) {
          statusText = 'Error: ' + String(createErr && createErr.message ? createErr.message : createErr);
          errors++;
        }
      }

      statusUpdates.push([statusText]);
      idUpdates.push([outEventId]);
    });

    sheet.getRange(2, statusCol + 1, statusUpdates.length, 1).setValues(statusUpdates);
    sheet.getRange(2, idCol + 1, idUpdates.length, 1).setValues(idUpdates);

    var summary = 'Done (' + (dryRun ? 'DRY-RUN' : 'LIVE') + '): ' +
      created + ' created, ' + skipped + ' skipped, ' + errors + ' errors.';
    notify_(interactive, summary);

    return {
      status: 'OK',
      dryRun: dryRun,
      created: created,
      skipped: skipped,
      errors: errors,
      timezone: tz
    };
  } catch (err) {
    var msg = err && err.message ? err.message : String(err);
    console.error('Calendar sync failed: ' + msg);
    notify_(interactive, 'Calendar sync failed: ' + msg);
    return { status: 'FAILED', error: msg };
  } finally {
    lock.releaseLock();
  }
}

function isValidDate_(value) {
  return Object.prototype.toString.call(value) === '[object Date]' && !isNaN(value.getTime());
}

function requireColumnIndex_(headers, columnName) {
  var idx = headers.indexOf(columnName);
  if (idx === -1) {
    throw new Error('Required column "' + columnName + '" not found in row 1.');
  }
  return idx;
}

function sanitizeGuestList_(raw) {
  if (!raw) {
    return '';
  }
  var seen = {};
  return raw.split(/[;,]+/)
    .map(function (entry) { return entry.trim(); })
    .filter(function (email) {
      if (!email || email.indexOf('@') === -1) {
        return false;
      }
      var key = email.toLowerCase();
      if (seen[key]) {
        return false;
      }
      seen[key] = true;
      return true;
    })
    .join(',');
}

function notify_(interactive, message) {
  console.log(message);
  if (!interactive) {
    return;
  }
  try {
    SpreadsheetApp.getUi().alert('Calendar Actions', message, SpreadsheetApp.getUi().ButtonSet.OK);
  } catch (uiErr) {
    // Non-UI trigger execution context; console.log already captured message.
  }
}
