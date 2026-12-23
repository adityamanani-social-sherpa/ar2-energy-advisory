// Central email settings for every website form.
// Values come from environment variables (set in Vercel → Settings → Environment Variables).
// Never put the real App Password in this file or anywhere in Git.
'use strict';

const env = (name, fallback = '') => (process.env[name] ?? fallback).toString().trim();

const config = {
  host: env('SMTP_HOST', 'smtp.gmail.com'),
  port: Number(env('SMTP_PORT', '587')),
  encryption: env('SMTP_ENCRYPTION', 'tls').toLowerCase(), // tls = STARTTLS on 587 · ssl = 465 · none = local testing only
  username: env('SMTP_USERNAME', 'ar2.website@gmail.com'),
  password: env('SMTP_PASSWORD').replace(/\s+/g, ''),      // Google shows App Passwords with spaces; they are not part of it
  fromEmail: env('MAIL_FROM_EMAIL', 'ar2.website@gmail.com'),
  fromName: env('MAIL_FROM_NAME', 'AR2 Energy Advisory'),
  receiver: env('MAIL_RECEIVER', 'info@ar2energyadvisory.com'),
};

// Lists missing settings by NAME only — never their values.
config.missing = () => ['SMTP_PASSWORD'].filter(k => !process.env[k] || !process.env[k].trim());

module.exports = config;
