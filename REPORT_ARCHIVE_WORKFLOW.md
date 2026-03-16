# REPORT_ARCHIVE_WORKFLOW.md

## Daily 21:00 SGT (13:00 UTC) Reporting Rule

1. At 21:00 SGT (13:00 UTC), send HUBERT a concise daily report (completed / in-progress / blockers / next actions).
2. Ask for confirmation to archive.
3. Only after HUBERT confirms, save/update:
   - `/root/.openclaw/workspace/daily-summaries/YYYY-MM-DD.md`
   - `/root/.openclaw/workspace/daily-summaries/INDEX.md`
4. If no confirmation yet, keep it as pending and remind in next suitable heartbeat.

## Team-wide Requirement
- Bob and Benedict must also maintain daily summaries in their own workspaces:
  - `/root/.openclaw/workspace-builder/daily-summaries/`
  - `/root/.openclaw/workspace-benedict/daily-summaries/`


## Consolidated Team Mail Rule (mandatory)
- Send ONE consolidated PDF email to HUBERT at 21:00 SGT.
- Do not send separate per-agent mails unless HUBERT asks.
- The consolidated mail must contain detailed content for each agent, not only links or file paths.
- Nova is accountable for final aggregation and send execution.
