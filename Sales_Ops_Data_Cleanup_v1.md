# Sales Ops Data Cleanup v1

## 1. Purpose

This document is the first-pass cleanup and governance draft for the current sales/ops data stack.

Current observed data sources:
- HubSpot deals export
- HubSpot companies export
- Excel workbook: Sales Performance Report 2025
  - Summary
  - Derrick
  - Kenneth
  - Steve
  - Qian
  - Jackson
  - Payment
  - Modules

Goal of this phase:
- understand data structure
- identify quality issues
- define normalization rules
- prepare for later reconciliation and automation

---

## 2. Current data-source roles (initial judgment)

### A. HubSpot
Role:
- CRM source system
- stores company records
- stores deal records
- stores sales owners / stages / amounts

Current limitation:
- not clean enough to serve directly as a reliable master source without cleanup

### B. Excel workbook
Role:
- operational consolidation / reporting sheet
- partially acts as manual master view for payment + modules + sales summary

Current limitation:
- contains incomplete fields
- contains formatting inconsistency
- likely includes manually maintained values without stable system keys

---

## 3. Key tabs / data areas

### 3.1 Sales performance area
Sheets:
- Summary
- Derrick
- Kenneth
- Steve
- Qian
- Jackson

Key fields:
- Month
- Leads
- Demo
- Demo Conversion
- Deals
- Deal Conversion
- Total Deal Size
- Software
- Average Deal Size
- Average SW

Use:
- reporting / performance tracking

Risk:
- likely aggregated manually
- hard to reconcile unless linked back to underlying deal IDs

### 3.2 Payment area
Sheet:
- Payment

Key fields:
- Company Name
- Source
- New Accounts
- Salesperson
- Pre Sales
- Referral
- Invoice No
- Amount Collected
- Software Amount
- Payment Date

Use:
- payment / invoice / collection tracking

Risk:
- may not share stable key with HubSpot deals/companies
- date format currently not standardized

### 3.3 Modules area
Sheet:
- Modules

Key fields:
- Customer Name
- Salesperson
- Contract Signed?
- Source
- Live Date
- Outlet ID
- Expiry Date
- No of modules
- Monthly Renewal
- Annual Renewal
- Go Live Date
- module pricing/activation columns (POS / QR / CRM / DELIVERY INT / RESERVATION / SIDE STATION / KDS / MALL INT ...)

Use:
- customer module / deployment / renewal view

Risk:
- many missing values
- no clear stable cross-system key yet

---

## 4. Initial data-quality findings

### 4.1 Common problems across all sources
- duplicate names
- inconsistent casing / whitespace
- inconsistent date format
- missing key fields
- no stable master key across systems
- manual aggregation mixed with operational data

### 4.2 Excel-specific findings
1. Duplicate / near-duplicate customer names exist
   - example observed: same name with trailing spaces
2. Many operational fields are blank in Modules
   - Live Date
   - Outlet ID
   - Expiry Date
   - Renewal fields
   - Go Live Date
3. Excel serial dates are still present
   - examples like 45701 / 45714 / 46041
4. Payment / Modules / sales summary are different business lenses
   - but no stable relationship key is visible yet

### 4.3 HubSpot-specific findings
Observed from exports:
- Deals rows: 886
- Companies rows: 1066
- Empty deal names: 1
- Empty deal amounts: 363
- Empty company names: 33
- Duplicate normalized company names identified: 32 groups

Examples of duplicate company names in HubSpot:
- OK Koufu Pte Ltd
- Shock burger Pte Ltd
- Qin Ji Rougamo
- Penang Culture
- Kith
- Plain Meredith
- Call a Chicken
- Bella Italia

Other HubSpot issues:
1. Deal naming inconsistency
   - many rows use `XXX New Deal`
   - test / placeholder records exist
   - one row is literally `New Deal`
2. Country/Region field is not normalized
   - Singapore / SINGAPORE / singapore / Sinagpore / Singpaore
   - state / city / address values appear in country-like fields
3. Company records include blank names
4. Owner / geography / status quality varies
5. Stage taxonomy is operationally usable but not fully governance-ready

Common deal stages observed include:
- New Lead
- Deployed
- Lost
- Quoted
- Approached
- KIV
- Workorder Submission
- Demo Completed
- Prospect Identified
- Introduction
- Contract Signed
- Onboarding & Deployment
- 100% Payment

Risk:
- stage usage may mix pipeline stage and post-sales operational status in the same object

---

## 5. Root-cause diagnosis (initial)

Current mismatch between Excel and HubSpot is likely caused by a combination of:
1. no unified customer master key
2. customer/deal naming inconsistency
3. manual data entry outside CRM
4. incomplete field discipline
5. inconsistent country/date/owner formatting
6. one customer having multiple deals / outlets / module records without clear hierarchy

---

## 6. Proposed governance model (v1)

### 6.1 Master-object candidates
Need to define these explicitly:

#### Customer master
Recommended future anchor:
- internal Customer Master ID (new)
- plus HubSpot Company Record ID as source-system key

#### Deal master
Recommended future anchor:
- HubSpot Deal Record ID

#### Invoice / payment master
Recommended future anchor:
- Invoice No
- plus internal payment record ID if needed later

#### Deployment / module master
Recommended future anchor:
- Outlet ID or implementation record ID
- if no Outlet ID exists yet, one must be created

### 6.2 Relationship model (target)
- 1 Customer -> many Deals
- 1 Customer -> many Outlets
- 1 Outlet -> many Modules
- 1 Deal -> may produce Contract / Invoice / Deployment records
- 1 Invoice -> belongs to a Customer (and ideally one Deal / one billing event)

---

## 7. Standardization rules (first draft)

### 7.1 Name normalization
Create `normalized_company_name` using rules such as:
- trim leading/trailing spaces
- collapse repeated spaces
- lowercase for machine matching
- normalize punctuation spacing
- preserve raw original name separately

Store both:
- `raw_company_name`
- `normalized_company_name`

### 7.2 Date normalization
Convert all dates into ISO format:
- `YYYY-MM-DD`
- or `YYYY-MM-DD HH:MM` when time matters

Special handling:
- Excel serial dates must be converted before comparison

### 7.3 Country / region normalization
Define a standard country vocabulary, e.g.:
- Singapore
- Malaysia
- Indonesia
- Canada
- United States
- United Kingdom

Separate fields if needed:
- Country
- State/Province
- City
- Address

Do not allow address/city values inside Country field.

### 7.4 Owner normalization
Map owner values to a canonical owner dictionary:
- Hubert / HUBERT WANG -> same owner key if intended
- deactivated users should be tagged but not used as freeform inconsistent text

### 7.5 Stage normalization
Separate pipeline stage from operational fulfillment stage if currently mixed.
Potential split:
- Sales pipeline stage
- Delivery / deployment stage
- Billing / payment stage

---

## 8. Fields that should become mandatory (recommended)

### Customer level
- Customer Master ID (new)
- Company name (raw)
- Normalized company name
- Source country
- Company owner / account owner

### Deal level
- Deal Record ID
- Deal name
- Canonical customer reference
- Deal owner
- Deal stage
- Amount
- Created date
- Close date

### Payment level
- Invoice No
- Invoice date
- Payment date
- Amount collected
- Customer reference
- Deal reference (if possible)

### Module / deployment level
- Customer reference
- Outlet ID
- Module count
- Contract signed?
- Live date
- Expiry date
- Renewal type/value

---

## 9. Immediate cleanup priorities

### Priority 1 — identity cleanup
- detect duplicate customers
- define matching rule between Excel customer names and HubSpot company names
- identify blank or placeholder names

### Priority 2 — format cleanup
- normalize dates
- normalize country field
- normalize owner names
- normalize whitespace / punctuation / capitalization

### Priority 3 — structural cleanup
- identify which fields belong to customer vs deal vs invoice vs module objects
- remove mixed semantics from the same column where possible

### Priority 4 — key mapping
- introduce a reconciliation sheet that maps:
  - HubSpot Company Record ID
  - HubSpot Deal Record ID
  - Excel Payment customer name
  - Excel Modules customer name
  - Invoice No
  - Outlet ID

---

## 10. Suggested working output tables

### Table A — customer_master_working
Suggested columns:
- customer_master_id
- hubspot_company_record_id
- raw_company_name
- normalized_company_name
- owner
- country
- city
- phone
- create_date
- status_flag
- duplicate_group_flag

### Table B — deal_master_working
Suggested columns:
- hubspot_deal_record_id
- deal_name
- normalized_deal_name
- linked_customer_master_id
- deal_owner
- deal_stage
- amount
- close_date
- data_quality_flag

### Table C — payment_working
Suggested columns:
- invoice_no
- linked_customer_master_id
- raw_company_name
- amount_collected
- software_amount
- payment_date
- salesperson
- referral
- data_quality_flag

### Table D — module_working
Suggested columns:
- linked_customer_master_id
- raw_customer_name
- outlet_id
- contract_signed
- live_date
- expiry_date
- no_of_modules
- monthly_renewal
- annual_renewal
- go_live_date
- module_breakdown_json_or_columns
- data_quality_flag

---

## 11. Recommended next actions

### Next step 1
Use this document as the governance baseline.

### Next step 2
Build a first reconciliation sheet between:
- HubSpot companies
- HubSpot deals
- Excel Payment
- Excel Modules

### Next step 3
Run the first matching pass:
- exact normalized match
- fuzzy review list for near-duplicates
- blank / placeholder / suspicious records list

### Next step 4
Mark records into categories:
- matched cleanly
- matched with warning
- duplicate suspected
- missing critical fields
- manual review needed

---

## 12. Bob's current recommendation

Do not jump into automation yet.

The current correct path is:
1. standardize
2. reconcile
3. define master keys
4. clean critical records
5. only then automate sync / validation / reporting

If automation starts before identity + field governance are defined, the system will automate inconsistency rather than solve it.
