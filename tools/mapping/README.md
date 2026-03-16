# Company/Outlet Mapping System

Purpose: Use **Lark as master** and reconcile against HubSpot exports with clear flags.

## Run

```bash
node tools/mapping/run-mapping.js
```

## Inputs (default)
- Lark master workbook:
  - `/root/.openclaw/media/inbound/新加坡客户管理CRM---790b492e-9b5c-47eb-bdea-8d22e91d82f8.xlsx`
- HubSpot companies CSV
- HubSpot deals CSV

Edit paths/rules in `tools/mapping/config.json`.

## Outputs
- `artifacts/mapping/Company_Outlet_Mapping_latest.json`
- `artifacts/mapping/Company_Outlet_Mapping_latest.xlsx`
- `artifacts/mapping/Mapping_Summary_latest.json`

## Status model
- `MATCH`: confident mapping
- `PARTIAL`: partial signal, needs quick review
- `MISMATCH`: conflict/no reliable match, needs manual action

## Flagging
Each row includes:
- `Match Status`
- `Highlight` (`OK` or `⚠️ CHECK`)
- `异常Remarks`

## Notes
- Keep Lark as source-of-truth for master keys.
- If upstream fields are missing, system writes explicit reason in `异常Remarks`.
