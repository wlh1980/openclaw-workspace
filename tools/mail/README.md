# Mail Tool (Reusable)

## Install
```bash
npm install nodemailer
```

## Required env
- `SMTP_HOST`
- `SMTP_PORT`
- `SMTP_SECURE`
- `SMTP_USER`
- `SMTP_PASS` (Gmail App Password)
- `SMTP_FROM`
- `MAIL_TO`
- `MAIL_SUBJECT`
- `MAIL_TEXT`
- `MAIL_ATTACHMENT` (optional)

## Run
```bash
node tools/mail/send-mail.js
```

## Notes
- Includes dedupe window (`MAIL_DEDUPE_WINDOW_MS`, default 10 min)
- Keeps send state in `tools/mail/.mail-send-state.json`
