/**
 * Quota-Safe Gmail Digest & Draft Dispatcher (Google Apps Script V8).
 *
 * - Enforces Google daily recipient quotas (100/day consumer Gmail, 1,500/day Workspace).
 * - Reserves safety buffer via PropertiesService counter reset daily.
 * - Defaults to createDraft() for human review before any external send.
 * - Zero hardcoded email addresses, tokens, or secrets in code!
 *
 * Required Script Properties:
 *   DIGEST_RECIPIENT  - Target inbox address for internal summary digest
 *   DAILY_LIMIT_CAP   - Optional integer override (default: 90 consumer-safe buffer)
 *   DIGEST_QUERY      - Optional Gmail search query (default: "is:unread newer_than:1d -category:promotions")
 */

function runSafeDailyDigest(sendMode) {
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var props = PropertiesService.getScriptProperties();
    var recipient = props.getProperty('DIGEST_RECIPIENT');
    if (!recipient || recipient.indexOf('@') === -1) {
      throw new Error('Set DIGEST_RECIPIENT in Script Properties before running.');
    }

    var query = props.getProperty('DIGEST_QUERY') || 'is:unread newer_than:1d -category:promotions';
    var dailyCap = parseInt(props.getProperty('DAILY_LIMIT_CAP') || '90', 10);
    var remaining = MailApp.getRemainingDailyQuota();
    var usedToday = readTodayCount_(props);

    if (remaining <= 5 || usedToday >= dailyCap) {
      console.warn('Quota guard triggered. remaining=' + remaining + ', usedToday=' + usedToday + ', cap=' + dailyCap);
      return { status: 'THROTTLED', remaining: remaining, usedToday: usedToday };
    }

    var threads = GmailApp.search(query, 0, 25);
    if (!threads.length) {
      return { status: 'EMPTY', count: 0, remaining: remaining };
    }

    var rows = threads.map(function (t, i) {
      var msg = t.getMessages()[t.getMessageCount() - 1];
      return (i + 1) + '. ' + escapeHtml_(msg.getSubject() || '(no subject)') +
        ' — <span style="color:#475569">' + escapeHtml_(msg.getFrom()) + '</span>';
    });

    var dateStamp = Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd');
    var subject = 'Daily Inbox Digest — ' + dateStamp + ' (' + threads.length + ' threads)';
    var htmlBody =
      '<div style="font-family:Segoe UI,Arial,sans-serif;font-size:13px;color:#0F172A">' +
      '<h3 style="margin:0 0 8px 0;color:#1B3A5C">Daily Inbox Digest (' + escapeHtml_(dateStamp) + ')</h3>' +
      '<p style="margin:0 0 8px 0">Matched threads: <b>' + threads.length + '</b> | Remaining daily quota: <b>' + remaining + '</b></p>' +
      '<div style="line-height:1.6">' + rows.join('<br/>') + '</div>' +
      '</div>';

    if (sendMode === true) {
      GmailApp.sendEmail(recipient, subject, 'Open HTML view for formatted digest.', { htmlBody: htmlBody });
      incrementTodayCount_(props, 1);
      return { status: 'SENT', count: threads.length, remainingAfter: MailApp.getRemainingDailyQuota() };
    } else {
      var draft = GmailApp.createDraft(recipient, subject, 'Open HTML view for formatted digest.', { htmlBody: htmlBody });
      return { status: 'DRAFT_CREATED', draftId: draft.getId(), count: threads.length, remaining: remaining };
    }
  } finally {
    lock.releaseLock();
  }
}

function readTodayCount_(props) {
  var todayKey = Utilities.formatDate(new Date(), Session.getScriptTimeZone(), 'yyyy-MM-dd');
  if (props.getProperty('QUOTA_DATE') !== todayKey) {
    props.setProperty('QUOTA_DATE', todayKey);
    props.setProperty('QUOTA_USED', '0');
    return 0;
  }
  return parseInt(props.getProperty('QUOTA_USED') || '0', 10);
}

function incrementTodayCount_(props, delta) {
  var current = readTodayCount_(props);
  props.setProperty('QUOTA_USED', String(current + delta));
}

function escapeHtml_(str) {
  return String(str || '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}
