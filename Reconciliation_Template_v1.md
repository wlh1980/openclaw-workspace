# Reconciliation Template v1

## Purpose

Standard template for reconciling the current four-layer sales/ops data stack.

Primary operating principle:
- **Lark first** for current operations truth
- HubSpot for sales and historical deployment support
- 2025 manual workbook for audit/reference

---

## 1. Master key strategy

## Recommended keys

### Customer level
- `customer_master_id` (new internal key)
- `group_id` (if stable in Lark)
- `hubspot_company_record_id`

### Outlet / project level
- `uid`
- `outlet_id`
- `project_name`
- `outlet_name`

### Deal level
- `hubspot_deal_record_id`

### Ticket / deployment level
- `hubspot_ticket_id`

### Billing level
- `invoice_no`

---

## 2. Working reconciliation columns

### Identity block
- customer_master_id
- group_id
- uid
- outlet_id
- raw_company_name
- normalized_company_name
- raw_outlet_name
- normalized_outlet_name

### Lark block
- lark_sheet_source
- lark_group_id
- lark_uid
- lark_project_name
- lark_outlet_name
- lark_live_date
- lark_live_progress
- lark_salesperson
- lark_assigned_pm
- lark_assigned_io
- lark_assigned_backup
- lark_assigned_sa
- lark_monthly_renewal
- lark_annual_renewal
- lark_pos_renewal
- lark_qr_renewal
- lark_crm_renewal
- lark_delivery_integration
- lark_reservation
- lark_side_station

### HubSpot company block
- hubspot_company_record_id
- hubspot_company_name
- hubspot_company_owner
- hubspot_company_create_date
- hubspot_country_region
- hubspot_phone
- hubspot_first_deal_created_date

### HubSpot deal block
- hubspot_deal_record_id
- hubspot_deal_name
- hubspot_deal_stage
- hubspot_deal_owner
- hubspot_deal_amount
- hubspot_close_date

### HubSpot ticket block
- hubspot_ticket_id
- hubspot_ticket_name
- hubspot_ticket_pipeline
- hubspot_ticket_status
- hubspot_ticket_owner
- hubspot_ticket_create_date
- hubspot_ticket_last_activity_date

### Payment / reference block
- invoice_no
- payment_date
- amount_collected
- software_amount
- payment_salesperson
- manual_ref_source
- manual_module_source

### Quality block
- exact_match_flag
- fuzzy_match_flag
- duplicate_suspected_flag
- missing_critical_fields_flag
- sensitive_field_present_flag
- manual_review_required
- notes

---

## 3. Matching logic (recommended order)

### Level 1 — Exact key match
Use in order of trust:
1. `uid`
2. `group_id`
3. `hubspot_company_record_id`
4. `hubspot_deal_record_id`
5. `invoice_no`

### Level 2 — Exact normalized name match
- normalized company name
- normalized outlet/project name

### Level 3 — Assisted fuzzy review
Use when names are close but not identical:
- whitespace differences
- punctuation differences
- `Pte Ltd` / legal-entity variants
- outlet naming suffix differences
- different romanization / formatting variants

---

## 4. Standard normalization rules

### Names
- trim whitespace
- collapse repeated spaces
- lowercase for machine matching
- preserve raw name separately

### Dates
- convert Excel serial dates to ISO format (`YYYY-MM-DD`)
- preserve original raw date in a backup/raw field if needed

### Country / region
- standardize vocabulary:
  - Singapore
  - Malaysia
  - Indonesia
  - Canada
  - United States
  - United Kingdom

### Owner names
- create canonical owner mapping table

---

## 5. Review buckets

Every reconciled row should land in one of these buckets:

### A. Clean match
Data aligns across Lark / HubSpot / reference.

### B. Match with warning
Same customer/outlet likely matched, but fields differ.

### C. Duplicate suspected
Multiple companies / outlets / deals likely represent the same entity.

### D. Missing core data
Critical fields missing (live date / owner / ID / renewal / invoice / etc.).

### E. Sensitive-data isolation required
Row includes data that should be moved out of normal ops reconciliation.

### F. Manual review required
Needs human decision.

---

## 6. First implementation priorities

### Priority 1
Create customer/outlet identity map.

### Priority 2
Reconcile Lark vs HubSpot company/deal names.

### Priority 3
Extract historical go-live candidates from HubSpot Tickets.

### Priority 4
Use 2025 manual workbook only as comparison/reference.

### Priority 5
Split sensitive onboarding/payment fields away from the business reconciliation layer.

---

## 7. Practical execution sequence

1. build canonical owner mapping
2. normalize names
3. normalize dates
4. mark duplicate companies in HubSpot
5. mark duplicate outlet/project names in Lark/manual sheets
6. map Lark `group_id` and `uid`
7. link HubSpot deals to Lark customers/outlets where possible
8. extract go-live timeline from tickets
9. build renewal base table from Lark
10. review unresolved rows manually

---

## 8. Important policy

Until reconciliation is stable:
- do not use high-sensitivity fields in normal cleanup tables
- do not automate bidirectional sync
- do not assume HubSpot or manual Excel alone is the full truth

Current working truth model:
- **Lark = operations truth**
- **HubSpot = sales + historical support**
- **manual workbook = audit/reference**
