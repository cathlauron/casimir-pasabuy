/**
 * Casimir Pasa"buy" — new-order hook (Google Apps Script, bound to the "Casimir Pasabuy Orders" Google Sheet)
 * The order website sends every placed order here. This script:
 *   1) adds a row to the "Orders" tab of this Sheet
 *   2) emails the new-order alert to ALERT_TO
 * Deploy: Deploy → New deployment → Web app · Execute as: Me · Who has access: Anyone.
 */
const ALERT_TO = 'angelitapunzalan1999@gmail.com';
const SHEET = 'Orders';

function doPost(e) {
  try {
    const d = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    const oid = String(d.oid || '');
    const msg = String(d.msg || '');
    // only accept real order messages
    if (!/^CSB-[A-Z0-9]{5}$/.test(oid) || msg.indexOf('CASIMIR PASA"BUY" ORDER ' + oid) !== 0 || msg.length > 8000) {
      return out('ignored');
    }
    const lock = LockService.getScriptLock(); lock.waitLock(10000);
    try {
      const ss = SpreadsheetApp.getActiveSpreadsheet();
      let sh = ss.getSheetByName(SHEET);
      if (!sh) {
        sh = ss.insertSheet(SHEET);
        sh.appendRow(['Received (PH time)', 'Order ID', 'Buyer', 'IG / TikTok', 'Mobile', 'Items', 'Item total', 'Ship to', 'Saved in tracker?', 'Full order message']);
        sh.setFrozenRows(1);
      }
      // skip duplicates (same order sent twice)
      const ids = sh.getLastRow() > 1 ? sh.getRange(2, 2, sh.getLastRow() - 1, 1).getValues().map(r => r[0]) : [];
      if (ids.indexOf(oid) !== -1) return out('duplicate');
      const pick = re => ((msg.match(re) || [])[1] || '').trim();
      const items = ((msg.split('\nITEMS\n')[1] || '').split('\nITEM TOTAL')[0] || '').trim();
      const shipTo = ((msg.split('\nSHIP TO\n')[1] || '').split('\nCourier:')[0] || '').trim();
      const when = Utilities.formatDate(new Date(), 'Asia/Manila', 'yyyy-MM-dd HH:mm');
      sh.appendRow([when, oid, pick(/^Name: (.*)$/m), pick(/^IG\/TikTok: (.*)$/m), "'" + pick(/^Mobile: (.*)$/m),
        items, pick(/^ITEM TOTAL: (\S+)/m), shipTo, d.saved ? 'Yes' : 'NO – add it from this message', msg]);
      MailApp.sendEmail({
        to: ALERT_TO,
        subject: '🛍️ New order ' + oid + ' · ' + (pick(/^Name: (.*)$/m) || 'buyer') + ' · ' + (pick(/^ITEM TOTAL: (\S+)/m) || ''),
        body: (d.saved ? 'Saved in the tracker automatically.' : '⚠️ Not saved in the tracker. Paste this message there: https://cathlauron.github.io/casimir-pasabuy/tracker/') +
          '\n\nWait for the buyer to DM the code, then confirm slots.\n\n' + msg
      });
    } finally { lock.releaseLock(); }
    return out('ok');
  } catch (err) {
    return out('error');
  }
}

function doGet() { return out('Casimir order hook is running'); }
function out(t) { return ContentService.createTextOutput(t); }

/** Run this once from the editor (▶ Run) to approve permissions and send yourself a test email. */
function testAlert() {
  doPost({ postData: { contents: JSON.stringify({ oid: 'CSB-TEST1', saved: true,
    msg: 'CASIMIR PASA"BUY" ORDER CSB-TEST1\n\nITEMS\n- 1 x Test item @ ₱100 = ₱100\nITEM TOTAL: ₱100 (shipping billed separately)\n\nBUYER\nName: Test Buyer\nIG/TikTok: @test\nMobile: 09170000000\n\nSHIP TO\nTest St., Brgy. Test, General Trias, Cavite 4107\nCourier: J&T' }) } });
}
