# Sprint 2 step 4: Lead Private, Franchise Network sharing, role & sample-data audit

Date: 29/12/2026 (Australia/Sydney). Org alias: `tradelink` (Developer Edition). Test/sample data only.

## Decisions implemented (Hemayet, 29/12/2026)
1. **L1 (`Lead` sharing):** Internal and external defaults moved to **Private** (`force-app/main/default/objects/Lead/Lead.object-meta.xml`), with 3 owner-based sharing rules giving `Contact_Centre_Manager` and internal subordinates **Edit** access per brand (`force-app/main/default/sharingRules/Lead.sharingRules-meta.xml`).
2. **Franchise Network Manager:** Added 3 owner-based `Account` sharing rules giving `Franchise_Network_Manager` **Read Only** access across all three brands (`caseAccessLevel`, `contactAccessLevel`, `opportunityAccessLevel` = `None`) in `force-app/main/default/sharingRules/Account.sharingRules-meta.xml`.
3. **O1 (sample records):** Inventory captured read-only; brand mapping proposed before any reassignment.

## Deploys executed (29/12/2026)
Combined dry-run (`0Afbm00000teCKYCA2`) failed 9/12 because `Lead` OWD cannot move to `Private` and receive `Lead` sharing rules in the same transaction (`sharing operation already in progress`). Split into two deploys:

1. **Deploy 1 of 2 (`Lead` OWD Private + 3 `Account` Franchise Network rules):** Succeeded (Deploy ID scrolled off screenshot). Verified via `Organization` query:
   - `DefaultAccountAccess`: `None`
   - `DefaultOpportunityAccess`: `None`
   - `DefaultCaseAccess`: `None`
   - `DefaultLeadAccess`: `None`
2. **Deploy 2 of 2 (`Lead.sharingRules-meta.xml`):**
   - Dry-run `0Afbm00000tft7JCAQ`: `Succeeded` (4/4 components)
   - Live deploy `0Afbm00000tftC9CAI`: `Succeeded` (4/4 components)

## Role-assignment audit (29/12/2026)
- `39` roles total (`18` sample + `21` Sprint 2).
- `User WHERE UserRoleId != null` returned 2 rows, both **inactive** (`Standard User` — deactivated Step 3 test users):
  - `Group_CEO` (`IsActive = false`)
  - `Southerly_Air_Sales_Rep` (`IsActive = false`)
- All **18 sample roles** have **`0` users** (active or inactive).

## Sample-record inventory & approved mapping (O1, 29/12/2026)
- **Accounts (`13`):** 12 standard Developer Edition sample accounts owned by `OrgFarm EPIC` (approved 4 Harbourline / 4 Voltway / 4 Southerly Air), plus 1 system-owned record (`Sample Account for Entitlements`, owned by `Automated Process` — keep unchanged).
- **Leads (`22`):** 22 standard Developer Edition sample leads owned by `OrgFarm EPIC` (approved 8 Harbourline / 7 Voltway / 7 Southerly Air).
- Full approved mapping: [`deliverables/o1-brand-mapping.csv`](../../../deliverables/o1-brand-mapping.csv). Reassignment waits until active brand-role users exist (no active brand users today; only 2 free Salesforce licences).
- Record IDs, usernames, org IDs and Setup URLs are intentionally omitted from this public repo.

## Access tests & remaining steps
- **Executed (29/12/2026):** `scripts/sprint-2/step4_access_tests.py` passed **13 of 13** scenarios (Lead Private/brand/contact-centre/CEO + `Franchise_Network_Manager` Account Read Only across all 3 brands). See [`access-tests-after.md`](access-tests-after.md).
- **Cleanup verified:** `0 test records left, test users inactive`.
- **Remaining:** Delete the 18 empty sample roles (separate approved step) and reassign O1 records once active brand-role users exist.
- **Limit:** Access was read from `UserRecordAccess`; nobody logged in interactively as the test users.
