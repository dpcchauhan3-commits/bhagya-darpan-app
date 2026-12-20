/**
 * Bhagya Darpan leads -> Google Sheet + email alert.
 * Paste this into the Leads sheet: Extensions > Apps Script, replace everything, Save, then
 * Deploy > New deployment > Web app (Execute as: Me, Who has access: Anyone) and copy the /exec link
 * into Cloudflare as the secret LEAD_HOOK. Free; runs in Dhruv's own Google account.
 */
var SHEET = 'Leads';
var HEAD = ['Time (IST)', 'Source', 'Name', 'Mobile', 'Email', 'DOB', 'Birth time', 'Place', 'Gender', 'Report',
            'Amount (Rs)', 'Payment ID', 'Order ID', 'Lang', 'Details', 'Page', 'WhatsApp', 'Status', 'Follow-up notes'];
// Email alert for these sources. Remove one from the list to stop its emails (rows are still saved).
var ALERT = ['free_summary', 'mobile_check', 'checkout', 'paid', 'report', 'website_enquiry', 'website_order', 'website_paid'];
var LABEL = { free_summary: 'Free summary', mobile_check: 'Mobile check', checkout: 'Opened payment', paid: 'PAID',
              report: 'Report created', website_enquiry: 'Website enquiry', website_order: 'Website order',
              website_paid: 'Website PAID', chat: 'Chat' };

function doPost(e) {
  var d = {};
  try { d = JSON.parse(e.postData.contents); } catch (err) { return out_({ ok: false }); }
  if (!d.source || (!d.mobile && !d.email)) return out_({ ok: false });
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    var sh = sheet_();
    var wa = d.mobile ? 'https://wa.me/91' + d.mobile : '';
    sh.appendRow([Utilities.formatDate(new Date(), 'Asia/Kolkata', 'yyyy-MM-dd HH:mm'), LABEL[d.source] || d.source,
      d.name || '', d.mobile ? "'" + d.mobile : '', d.email || '', d.dob || '', d.time || '', d.place || '', d.gender || '',
      d.kind || '', d.amount || '', d.payment_id || '', d.order_id || '', d.lang || '', d.message || '', d.page || '', wa,
      d.source === 'paid' || d.source === 'website_paid' ? 'Paid' : 'New', '']);
  } finally { lock.releaseLock(); }
  if (ALERT.indexOf(d.source) >= 0) {
    try {
      var who = (d.name || 'Someone') + (d.mobile ? ' · ' + d.mobile : '') + (d.email ? ' · ' + d.email : '');
      var body = [who, 'Source: ' + (LABEL[d.source] || d.source), d.dob ? 'DOB: ' + d.dob + (d.time ? ' ' + d.time : '') : '',
        d.place ? 'Place: ' + d.place : '', d.kind ? 'Report: ' + d.kind : '', d.amount ? 'Amount: Rs ' + d.amount : '',
        d.message ? 'Details: ' + d.message : '', d.mobile ? 'WhatsApp: https://wa.me/91' + d.mobile : '',
        '', 'All leads: ' + SpreadsheetApp.getActiveSpreadsheet().getUrl()].filter(String).join('\n');
      MailApp.sendEmail(Session.getEffectiveUser().getEmail(), 'New lead: ' + (LABEL[d.source] || d.source) + ' - ' + (d.name || d.mobile || d.email), body);
    } catch (err) { /* daily email limit reached: the row is still saved */ }
  }
  return out_({ ok: true });
}

function doGet() { return out_({ ok: true, service: 'bhagya-darpan-leads' }); }

// Run once from the editor (select "setup", press Run) to create the sheet, header and Status dropdown.
function setup() { sheet_(); }

function sheet_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sh = ss.getSheetByName(SHEET) || ss.insertSheet(SHEET);
  if (sh.getLastRow() === 0) {
    sh.appendRow(HEAD); sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, HEAD.length).setFontWeight('bold').setBackground('#2B1660').setFontColor('#FBEBC0');
    var rule = SpreadsheetApp.newDataValidation().requireValueInList(['New', 'Contacted', 'Interested', 'Paid', 'Report sent', 'Not interested'], true).build();
    sh.getRange(2, HEAD.indexOf('Status') + 1, 1000, 1).setDataValidation(rule);
  }
  return sh;
}

function out_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
