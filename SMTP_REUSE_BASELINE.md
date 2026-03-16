# SMTP_REUSE_BASELINE.md

## Purpose
Reusable SMTP baseline for new OpenClaw environments.

## Env Variables
Use environment variables instead of hardcoding credentials:

- `SMTP_HOST` (e.g. `smtp.gmail.com`)
- `SMTP_PORT` (usually `587` for TLS)
- `SMTP_SECURE` (`false` for 587, `true` for 465)
- `SMTP_USER`
- `SMTP_PASS` (Gmail App Password)
- `SMTP_FROM`

## Gmail Requirements
1. Enable 2FA on Google account
2. Generate App Password
3. Use App Password for SMTP auth (not normal login password)

## Recommended Defaults
- Host: `smtp.gmail.com`
- Port: `587`
- TLS: `requireTLS=true`
- Timeout: 30s

## Send Flow (Safe)
1. `verify()` SMTP first
2. Send with attachment
3. Record `messageId`
4. Store send fingerprint for dedupe

## Duplicate-Risk Control
For high-load messaging environments:
- Create fingerprint from `to + subject + attachmentName`
- Reject resend in a short cooldown window (e.g. 10 minutes)
- Keep messageId log for audit

## Reuse Checklist
- [ ] SMTP env configured
- [ ] App Password tested
- [ ] test email to owner inbox succeeds
- [ ] attachment send succeeds
- [ ] dedupe logic enabled
- [ ] operational log retained
