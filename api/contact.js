// POST /api/contact — the Contact page inquiry form.
// Flow: form → this function → Nodemailer → Gmail SMTP (ar2.website@gmail.com) → info@ar2energyadvisory.com
'use strict';
const { sendMail } = require('./_lib/mailer');

const TOPICS = {
  board: 'Board opportunity',
  advisory: 'Advisory engagement',
  interim: 'Interim executive leadership',
  'cross-border': 'Cross-border expansion (US, Spain, Europe, Latin America)',
  transactions: 'Transactions & deal brokering',
  speaking: 'Speaking or media',
  other: 'Other',
};
const LIMITS = { name: 120, org: 160, phone: 40, email: 254, message: 5000 };
const EMAIL_RE = /^[^\s@<>()[\]\\,;:"]+@[^\s@<>()[\]\\,;:"]+\.[^\s@<>()[\]\\,;:"]{2,}$/;

// One-line fields: strip line breaks and control characters (blocks header injection), collapse spaces, cap length.
const line = (v, max) => String(v ?? '').replace(/[\r\n\t\u0000-\u001f\u007f]+/g, ' ').replace(/\s{2,}/g, ' ').trim().slice(0, max);
// The message keeps its line breaks but loses other control characters.
const block = (v, max) => String(v ?? '').replace(/\r\n?/g, '\n').replace(/[\u0000-\u0008\u000b-\u001f\u007f]/g, '').trim().slice(0, max);
const esc = s => s.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

function readBody(req) {
  if (req.body && typeof req.body === 'object') return req.body;
  if (typeof req.body === 'string') { try { return JSON.parse(req.body); } catch { return null; } }
  return null;
}

function buildEmail(d) {
  const rows = [
    ['Name', d.name], ['Email', d.email], ['Organization', d.org || '—'], ['Phone', d.phone], ['Inquiring about', d.topic],
  ];
  const text = [
    'New inquiry from the AR2 Energy Advisory website', '',
    ...rows.map(([k, v]) => `${k}: ${v}`), '', 'Message:', d.message || '—', '',
    'Reply to this email to answer the visitor directly.',
  ].join('\n');
  const html = `<!doctype html><html><body style="margin:0;padding:24px;background:#f3f5f9;font-family:Helvetica,Arial,sans-serif;color:#141414">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;margin:0 auto;background:#ffffff;border-radius:8px;overflow:hidden">
<tr><td style="background:#0b1f3a;padding:20px 28px;color:#ffffff;font-size:18px;font-weight:bold">New website inquiry</td></tr>
<tr><td style="padding:24px 28px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="font-size:15px;line-height:1.5">
${rows.map(([k, v]) => `<tr><td style="padding:6px 16px 6px 0;color:#666666;white-space:nowrap;vertical-align:top">${esc(k)}</td><td style="padding:6px 0">${k === 'Email' ? `<a href="mailto:${esc(v)}" style="color:#0b1f3a">${esc(v)}</a>` : esc(v)}</td></tr>`).join('')}
</table>
<p style="margin:20px 0 6px;color:#666666;font-size:14px">Message</p>
<div style="font-size:15px;line-height:1.6;white-space:pre-wrap;border-left:3px solid #9fc3e8;padding-left:12px">${esc(d.message || '—')}</div>
<p style="margin:24px 0 0;color:#888888;font-size:13px">Reply to this email to answer ${esc(d.name)} directly.</p>
</td></tr></table></body></html>`;
  return { html, text };
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return res.status(405).json({ ok: false, error: 'method_not_allowed' });
  }
  const body = readBody(req);
  if (!body) return res.status(400).json({ ok: false, error: 'invalid_request' });

  // Spam traps: hidden honeypot filled, or the form was sent too fast to be human → pretend success, send nothing.
  const elapsed = Number(body._elapsed);
  if (line(body._honey, 200) || (Number.isFinite(elapsed) && elapsed < 3000)) {
    return res.status(200).json({ ok: true });
  }

  const d = {
    name: line(body.name, LIMITS.name),
    email: line(body.email, LIMITS.email).toLowerCase(),
    org: line(body.org, LIMITS.org),
    phone: line(body.phone, LIMITS.phone),
    type: line(body.type, 40),
    message: block(body.message, LIMITS.message),
  };
  const fields = {};
  if (!d.name) fields.name = 'required';
  if (!EMAIL_RE.test(d.email)) fields.email = 'invalid';
  if (!TOPICS[d.type]) fields.type = 'required';
  if (!/^\+?[\d\s().-]{7,}$/.test(d.phone) || d.phone.replace(/\D/g, '').length < 7) fields.phone = 'invalid';
  if (!d.message) fields.message = 'required';
  if (Object.keys(fields).length) return res.status(422).json({ ok: false, error: 'validation', fields });
  d.topic = TOPICS[d.type];

  const { html, text } = buildEmail(d);
  const result = await sendMail({
    replyTo: { name: d.name, address: d.email }, // the visitor goes in Reply-To only, never in From
    subject: `Website inquiry — ${d.topic} — ${d.name}`,
    html,
    text,
  });
  if (!result.ok) return res.status(502).json({ ok: false, error: 'send_failed' });
  return res.status(200).json({ ok: true });
};
