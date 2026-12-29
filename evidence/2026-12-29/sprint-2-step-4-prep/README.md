# Sprint 2 step 4 prep: Lead sharing, Franchise Network rules, role & sample-data audit

Date: 29/12/2026 (Australia/Sydney). Org alias: `tradelink` (Developer Edition). **Draft prep only — no org changes or deployments executed yet.**

## Decisions recorded (Hemayet, 29/12/2026)
1. **L1 (`Lead` sharing):** Move internal and external defaults to **Private** (`force-app/main/default/objects/Lead/Lead.object-meta.xml`), with 3 owner-based sharing rules giving `Contact_Centre_Manager` and internal subordinates **Edit** access per brand (`force-app/main/default/sharingRules/Lead.sharingRules-meta.xml`).
2. **Franchise Network Manager:** Add 3 owner-based `Account` sharing rules giving `Franchise_Network_Manager` **Read Only** access across all three brands (`caseAccessLevel`, `contactAccessLevel`, `opportunityAccessLevel` = `None`) in `force-app/main/default/sharingRules/Account.sharingRules-meta.xml`.
3. **O1 (sample records):** Map existing sample records to the three brands after inspecting their names/industries (read-only first; no reassignment until mapping is approved).

## Baseline verified on 29/12/2026 (from terminal/Setup screenshots)
- **Org settings:** Developer Edition (`USA876`), `en_AU`, `Australia/Sydney` (AEDT), `AUD` (multi-currency off), Fiscal Year July, Data **344 KB (7%)**, File **17 KB (0%)**, Salesforce licences **2 / 4 used (2 remaining)**.
- **Leads (`22` total):** `OrgFarm EPIC`: `22`.
- **Accounts (`13` total):** `OrgFarm EPIC`: `12`, `Automated Process`: `1`.
- **Roles (`39` total):** `18` sample + `21` Sprint 2 roles.
- **Role assignments (users with `UserRoleId != null`):** `Group_CEO`: `1`, `Southerly_Air_Sales_Rep`: `1`. **All 18 sample roles have `0` assigned users.**

> **Check before any role/data change:** Confirm *who* holds `Group_CEO` and `Southerly_Air_Sales_Rep` (note: deactivated test users from Step 3 still appear in `WHERE UserRoleId != null` unless filtered by `IsActive = true`).

## Deployment & verification steps (run only after approval)

1. **Read-only inspection of the two role holders + sample records (for O1 mapping):**
   ```bash
   sf data query --target-org tradelink -q "SELECT Username, IsActive, Profile.Name, UserRole.DeveloperName FROM User WHERE UserRoleId != null"
   sf data query --target-org tradelink -q "SELECT Id, Name, Industry, Owner.Name FROM Account ORDER BY Name"
   sf data query --target-org tradelink -q "SELECT Id, Name, Company, Industry, Owner.Name FROM Lead ORDER BY Company, Name"
   ```
2. **Validate-only deploy (dry run, no org change):**
   ```bash
   cd ~/projects/tradelink-group && sf project deploy start --dry-run --target-org tradelink --source-dir force-app/main/default/objects/Lead --source-dir force-app/main/default/sharingRules/Lead.sharingRules-meta.xml --source-dir force-app/main/default/sharingRules/Account.sharingRules-meta.xml
   ```
3. **Actual deploy (after dry-run passes and CEO approves):** repeat step 2 without `--dry-run`, wait for sharing recalculation, then extend/run `scripts/sprint-2/access_tests.py` to cover:
   - `Lead`: same-brand edit, cross-brand none, Contact Centre Agent edit, Group CEO edit.
   - `Franchise_Network_Manager`: Account read-only across all 3 brands; Opportunity/Case/Lead none.
4. **Cleanup 18 sample roles (optional separate step):** delete only after double-checking `0` users (active or inactive) and keeping a list of deleted DeveloperNames.

## Limits & privacy
- No Org IDs, Setup URLs, usernames, tokens or raw screenshots included.
- Metadata files are prepared locally on a draft PR and validated for XML well-formedness; **not** dry-run deployed to Salesforce yet.
