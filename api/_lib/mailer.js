// Reusable sender: every form calls sendMail(); SMTP details live only in mail-config.js.
'use strict';
const nodemailer = require('nodemailer');
const config = require('./mail-config');

let transporter;
function getTransporter() {
  if (!transporter) {
    transporter = nodemailer.createTransport({
      host: config.host,
      port: config.port,
      secure: config.encryption === 'ssl',
      requireTLS: config.encryption === 'tls',
      ignoreTLS: config.encryption === 'none',
      auth: { user: config.username, pass: config.password },
      connectionTimeout: 10000,
      greetingTimeout: 10000,
      socketTimeout: 15000,
    });
  }
  return transporter;
}

// Turns a Nodemailer error into a short, safe category for the logs (no credentials).
function classify(err) {
  const code = err && (err.code || '');
  if (code === 'EAUTH' || (err && err.responseCode === 535)) return 'smtp_auth_failed';
  if (['ECONNECTION', 'ESOCKET', 'ETIMEDOUT', 'EDNS', 'ECONNREFUSED', 'ECONNRESET', 'ETLS'].includes(code)) return 'smtp_connection_failed';
  if (code === 'EENVELOPE' || code === 'EMESSAGE') return 'smtp_rejected_message';
  return 'smtp_send_failed';
}

/**
 * Sends one email through the configured account.
 * @param {{to?:string, replyTo?:string, subject:string, html:string, text:string}} msg
 * @returns {Promise<{ok:true, id:string} | {ok:false, reason:string}>}
 */
async function sendMail({ to = config.receiver, replyTo, subject, html, text }) {
  const missing = config.missing();
  if (missing.length) {
    console.error(`[mail] not configured: missing ${missing.join(', ')}`);
    return { ok: false, reason: 'not_configured' };
  }
  try {
    const info = await getTransporter().sendMail({
      from: { name: config.fromName, address: config.fromEmail }, // always the website account, never the visitor
      to,
      replyTo,
      subject,
      html,
      text,
    });
    return { ok: true, id: info.messageId };
  } catch (err) {
    const reason = classify(err);
    // Log the category and the server's response code/text only; Nodemailer never includes the password here.
    console.error(`[mail] ${reason}: code=${err.code || '-'} response=${err.responseCode || '-'} ${String(err.response || err.message || '').slice(0, 200)}`);
    transporter = null; // rebuild the connection on the next attempt
    return { ok: false, reason };
  }
}

module.exports = { sendMail, config };
