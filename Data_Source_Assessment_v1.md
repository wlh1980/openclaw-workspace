# Data Source Assessment v1

## Decision

**Primary operating base: Lark**

Reason:
- Lark is the current actively used operations-management layer.
- It contains outlet / renewal / live-progress / team-assignment information closer to current business reality.
- HubSpot project/ticket management is no longer the active operations system.

---

## Four-layer data architecture

### 1. Lark (Primary operations layer)
Current role:
- current operations management
- customer / outlet / live progress tracking
- renewal-related fields
- onboarding / payment / outlet / CRM operational records

Important sheets observed:
- `CRM信息表`
- `Outlet Information`
- `开户信息表`
- `支付信息表`
- `Performance`

Best use:
- current customer / outlet / renewal control layer
- future renewal management baseline
- current operations source of truth candidate

Risks:
- contains highly sensitive fields
- mixed sheet purposes
- date formatting still inconsistent
- some IDs / keys may still need normalization

### 2. HubSpot Companies + Deals (Sales layer)
Current role:
- CRM source data for company and deal records
- sales owner / stage / amount / close-date history

Best use:
- sales funnel view
- deal master candidate
- source for sales-side reconciliation

Risks:
- duplicate company names
- empty / placeholder company names
- inconsistent country values
- deal naming not standardized
- amount missing on many records

### 3. HubSpot Tickets / `SG-Workorder Management` (Historical deployment timeline layer)
Current role:
- historical workorder / implementation status timeline
- onboarding / training / UAT / live / aborted traces

Best use:
- historical go-live reference
- historical deployment progression
- later renewal-cycle reference support

Not recommended use:
- current active project-management source of truth

### 4. 2025 manual summary workbook (Reference / audit layer)
Current role:
- historical hand-maintained consolidation
- performance + payment + modules + customer view

Best use:
- audit/reference layer
- difference analysis
- historical business lens
- identify fields the business actually cared about operationally

Not recommended use:
- current master source
- direct automation input

---

## Recommended system-of-record ownership

### Customer / outlet operations truth
**Primary: Lark**

### Sales funnel truth
**Primary: HubSpot Deals + Companies**

### Historical implementation / go-live truth
**Primary reference: HubSpot Tickets (`SG-Workorder Management`)**

### Historical benchmark / audit comparison
**Primary reference: 2025 manual summary workbook**

---

## Sensitive-data warning

Lark exports contain highly sensitive data, including examples of:
- login information
- passwords
- bank account details
- onboarding / KYC / payment-submission materials
- identity documents / business-registration references

### Rule
These fields must **not** be brought into ordinary reconciliation tables by default.

Use two layers instead:
1. business-governance layer
2. sensitive-vault/reference layer

---

## Recommended next-step data model

### A. `customer_master`
Use primarily Lark, supported by HubSpot Companies.

### B. `deal_master`
Use HubSpot Deals.

### C. `deployment_history`
Use HubSpot Tickets + selected Lark live-progress fields.

### D. `renewal_master`
Use Lark CRM / Outlet sheets.

### E. `reference_audit`
Use 2025 manual workbook.

---

## Immediate recommendation

Do not automate yet.

First do:
1. source-role locking
2. key-field mapping
3. reconciliation structure
4. sensitive-field separation
5. only then cleanup and automation
