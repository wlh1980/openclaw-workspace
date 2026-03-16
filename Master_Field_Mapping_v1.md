# Master Field Mapping v1

## Objective

Map the core fields across the four-layer data stack:
- Lark current operations tables
- HubSpot Companies
- HubSpot Deals
- HubSpot Tickets (`SG-Workorder Management`)
- 2025 manual workbook (reference/audit)

Primary operating rule:
- **Lark-first** for current operations truth

---

## 1. Master object mapping

### A. Customer / Group level
Primary source: **Lark**
Supporting source: HubSpot Companies
Reference source: 2025 manual workbook

| Business meaning | Preferred field | Lark | HubSpot Companies | Manual workbook | Notes |
|---|---|---|---|---|---|
| Customer master key | `customer_master_id` | new | new | new | Internal key to create |
| Group / parent key | `group_id` | Group ID / 集团ID | none | none/partial | Strong candidate for group-level identity |
| Customer name | `customer_name` | Company Name / 公司名称 / Project Name | Company name | Company Name / Customer Name | Keep raw + normalized versions |
| Country | `country` | Country / 国家 | Country/Region | Source / country-like fields | Must standardize |
| Sales owner | `sales_owner` | Salesperson / 销售负责人 | Company owner | Salesperson | Canonical owner map needed |

### B. Outlet / Project level
Primary source: **Lark**
Supporting sources: Tickets, manual workbook

| Business meaning | Preferred field | Lark | Tickets | Manual workbook | Notes |
|---|---|---|---|---|---|
| Outlet/project key | `uid` | UID 识别编码 | none | none | Strong candidate at outlet/project level |
| Outlet ID | `outlet_id` | Outlet ID | none | Outlet ID | Often missing now, needs cleanup |
| Project name | `project_name` | Project Name 项目名称 | inferred from Ticket name | partial | Useful for grouping |
| Outlet name | `outlet_name` | Outlet Name / 门店名称 | embedded in Ticket name | 门店/Customer Name | Keep raw + normalized |
| Outlet address | `outlet_address` | 门店地址 / 地址 | none | partial | Lark should be primary |
| Live date | `live_date` | Est Live Date / Live Date / Go Live | inferred via ticket status timeline | Live Date / Go Live Date | Lark first, tickets as history reference |
| Live progress | `live_progress` | Live Progress 上线进度 | Ticket status | Contract Signed?/status-like columns | Split progress vs status |

### C. Sales / Deal level
Primary source: **HubSpot Deals**
Supporting source: Lark CRM / manual workbook

| Business meaning | Preferred field | HubSpot Deals | Lark | Manual workbook | Notes |
|---|---|---|---|---|---|
| Deal key | `hubspot_deal_record_id` | Record ID | none | none | Sales-side stable key |
| Deal name | `deal_name` | Deal Name | partial / project name | none | Naming cleanup needed |
| Deal stage | `deal_stage` | Deal Stage | Sales Progress | partial | HubSpot first |
| Close date | `close_date` | Close Date | none | partial | Normalize date |
| Deal owner | `deal_owner` | Deal owner | Salesperson | Salesperson | Owner mapping needed |
| Deal amount | `deal_amount` | Amount | partial renewal/MRR/ARR only | Total Deal Size / Software | Not always complete in HubSpot |

### D. Workorder / deployment level
Primary source: **HubSpot Tickets** (historical)
Supporting source: Lark

| Business meaning | Preferred field | HubSpot Tickets | Lark | Notes |
|---|---|---|---|---|
| Ticket key | `hubspot_ticket_id` | Ticket ID | none | Stable historical execution key |
| Workorder name | `ticket_name` | Ticket name | none | Parse into customer/outlet |
| Workorder pipeline | `ticket_pipeline` | Pipeline | none | Only focus `SG-Workorder Management` |
| Workorder status | `ticket_status` | Ticket status | Live Progress | Historical deployment timeline |
| Workorder owner | `ticket_owner` | Ticket owner | PM / IO / SA / Backup | Role mapping needed |
| Workorder created date | `ticket_create_date` | Create date | none | Useful for deployment start timeline |
| Workorder last activity | `ticket_last_activity_date` | Last activity date | none | Useful for milestone reference |

### E. Renewal / revenue level
Primary source: **Lark**
Supporting source: manual workbook

| Business meaning | Preferred field | Lark | Manual workbook | HubSpot Deals | Notes |
|---|---|---|---|---|---|
| Monthly renewal | `monthly_renewal` | Monthly Renewal / MRR | Monthly Renewal | none | Lark first |
| Annual renewal | `annual_renewal` | Annual Renewal / ARR | Annual Renewal | none | Lark first |
| POS renewal | `pos_renewal` | POS / POS Renewal | POS | none | Module-level price |
| QR renewal | `qr_renewal` | QR / QR Renewal | QR | none | Module-level price |
| CRM renewal | `crm_renewal` | CRM / CRM Renewal | CRM | none | Module-level price |
| Delivery integration | `delivery_integration_fee` | Delivery Integration | DELIVERY INT | none | Module-level price |
| Reservation | `reservation_fee` | Reservation | RESERVATION | none | Module-level price |
| Side station | `side_station_fee` | Side Station | SIDE STATION | none | Module-level price |

### F. Payment / invoice level
Primary source: Lark payment-related sheet + manual workbook
Supporting source: HubSpot only where relevant

| Business meaning | Preferred field | Lark 支付信息表 | Manual workbook Payment | HubSpot | Notes |
|---|---|---|---|---|---|
| Invoice no | `invoice_no` | partial / maybe absent | Invoice No | none/partial | Important billing link |
| Payment date | `payment_date` | partial | Payment Date | none | Normalize dates |
| Amount collected | `amount_collected` | partial | Amount Collected | none | Manual workbook currently important |
| Software amount | `software_amount` | partial | Software Amount | none | Manual workbook important |
| Payment gateway | `payment_gateway` | Payment Gateway | none | none | Lark primary |

---

## 2. Sensitive fields (do not place in normal reconciliation sheet)

These should be isolated into a sensitive reference layer only:
- login URL / username / password
- bank account number
- owner identity documents
- company registration uploads
- payment onboarding files
- personal address / identity fields beyond operational need

Recommended handling:
- keep only a `sensitive_record_present` flag in normal sheets
- if needed, keep a secure pointer/reference, not raw values

---

## 3. Canonical field list for the first unified table

Recommended first unified business table columns:
- customer_master_id
- group_id
- uid
- outlet_id
- raw_company_name
- normalized_company_name
- project_name
- raw_outlet_name
- normalized_outlet_name
- country
- sales_owner
- hubspot_company_record_id
- hubspot_deal_record_id
- hubspot_ticket_id
- deal_stage
- live_progress
- live_date
- monthly_renewal
- annual_renewal
- pos_renewal
- qr_renewal
- crm_renewal
- delivery_integration_fee
- reservation_fee
- side_station_fee
- invoice_no
- payment_date
- amount_collected
- exact_match_flag
- duplicate_suspected_flag
- missing_critical_fields_flag
- manual_review_required
- notes

---

## 4. Mapping priority order

When conflicts happen, use this order by domain:

### Operations / renewal / outlet truth
1. Lark
2. manual workbook
3. HubSpot Tickets
4. HubSpot Companies/Deals

### Sales / pipeline truth
1. HubSpot Deals
2. HubSpot Companies
3. manual workbook
4. Lark

### Historical go-live reference
1. Lark live fields
2. HubSpot Tickets
3. manual workbook

---

## 5. Immediate next practical use

This field map can now drive:
1. a CSV reconciliation sheet
2. duplicate detection
3. missing-field analysis
4. later automation planning
