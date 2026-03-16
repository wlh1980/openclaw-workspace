#!/usr/bin/env node
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
let nodemailer;
try {
  nodemailer = require('nodemailer');
} catch {
  nodemailer = require('/root/.openclaw/workspace/tools/pdf-qr-gen/node_modules/nodemailer');
}

const defaultsPath = path.join(__dirname, 'smtp.defaults.json');
let defaults = {};
try {
  defaults = JSON.parse(fs.readFileSync(defaultsPath, 'utf8'));
} catch {
  defaults = {};
}

function env(name, required = true, fallback = undefined) {
  const fromDefaults = defaults[name];
  const v = process.env[name] ?? fromDefaults ?? fallback;
  if (required && (!v || String(v).trim() === '')) {
    throw new Error(`Missing env: ${name}`);
  }
  return v;
}

const to = env('MAIL_TO');
const subject = env('MAIL_SUBJECT');
const text = env('MAIL_TEXT');
const attachmentPath = process.env.MAIL_ATTACHMENT || '';

const smtpHost = env('SMTP_HOST', true, 'smtp.gmail.com');
const smtpPort = Number(env('SMTP_PORT', true, '587'));
const smtpSecure = String(env('SMTP_SECURE', true, 'false')) === 'true';
const smtpUser = env('SMTP_USER');
const smtpPass = env('SMTP_PASS');
const smtpFrom = env('SMTP_FROM', true, smtpUser);

const stateFile = path.join(__dirname, '.mail-send-state.json');
const cooldownMs = Number(process.env.MAIL_DEDUPE_WINDOW_MS || 10 * 60 * 1000);

function loadState() {
  try { return JSON.parse(fs.readFileSync(stateFile, 'utf8')); }
  catch { return { sends: [] }; }
}

function saveState(state) {
  fs.mkdirSync(path.dirname(stateFile), { recursive: true });
  fs.writeFileSync(stateFile, JSON.stringify(state, null, 2), 'utf8');
}

function fingerprint() {
  const basis = [to, subject, path.basename(attachmentPath || ''), text.slice(0, 120)].join('|');
  return crypto.createHash('sha256').update(basis).digest('hex');
}

(async () => {
  const fp = fingerprint();
  const now = Date.now();
  const state = loadState();
  state.sends = (state.sends || []).filter(x => now - x.ts < 7 * 24 * 60 * 60 * 1000);

  const recent = state.sends.find(x => x.fp === fp && now - x.ts < cooldownMs);
  if (recent) {
    console.log(`SKIP_DEDUPE fp=${fp} recentMessageId=${recent.messageId || 'N/A'}`);
    process.exit(0);
  }

  const transporter = nodemailer.createTransport({
    host: smtpHost,
    port: smtpPort,
    secure: smtpSecure,
    requireTLS: !smtpSecure,
    auth: { user: smtpUser, pass: smtpPass },
    connectionTimeout: 30000,
    greetingTimeout: 30000,
    socketTimeout: 30000,
  });

  await transporter.verify();

  const mail = {
    from: smtpFrom,
    to,
    subject,
    text,
  };

  if (attachmentPath) {
    mail.attachments = [{ filename: path.basename(attachmentPath), path: attachmentPath }];
  }

  const info = await transporter.sendMail(mail);
  state.sends.push({ ts: now, fp, to, subject, messageId: info.messageId });
  saveState(state);

  console.log('VERIFY_OK');
  console.log('SENT', info.messageId);
})();
