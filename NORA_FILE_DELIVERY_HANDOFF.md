# NORA FILE DELIVERY HANDOFF

## Goal
Enable this Telegram workflow to send downloadable files directly back to HUBERT from the current assistant session.

## User need
HUBERT wants the assistant to be able to:
- generate a file
- send it back directly in chat
- let HUBERT download it immediately

Target file types requested:
- PDF
- Excel file (`.xlsx`)
- CSV as fallback / interim option

## Current blocker observed
In the current session/tooling:
- files can be generated in the workspace
- but there is no exposed file-attachment delivery tool available to send those files back into Telegram as downloadable attachments
- therefore generated files exist, but HUBERT cannot see a download button in chat

## Desired capability
A first-class file-delivery path for Telegram that can:
1. take a workspace-relative file path
2. upload/send the file into the current chat
3. preserve filename
4. optionally include a short caption

## Minimum acceptance criteria
- Send `.csv` attachment to Telegram
- Send `.xlsx` attachment to Telegram
- Send `.pdf` attachment to Telegram
- File appears in chat with a visible download action
- No need for HUBERT to access server filesystem manually

## Preferred usage shape
Examples of desired behavior:
- generate `Reconciliation_Template_v1.csv` -> send as attachment
- generate `Reconciliation_Sample_10.xlsx` -> send as attachment
- generate analysis PDF -> send as attachment

## Security expectations
- Only send files explicitly requested by HUBERT
- Do not expose absolute server paths in user-facing output unless necessary
- Respect current text-first / TTS-off preference in this chat
- Avoid automatically sending sensitive raw exports unless explicitly requested

## Current relevant files already generated
- `Reconciliation_Template_v1.csv`
- `Reconciliation_Template_v1_README.md`
- `Data_Source_Assessment_v1.md`
- `Master_Field_Mapping_v1.md`
- `Sales_Ops_Data_Cleanup_v1.md`

## Next step for Nora
Implement or expose a file-delivery capability in this environment so generated files can be sent back to Telegram directly as downloadable attachments.
