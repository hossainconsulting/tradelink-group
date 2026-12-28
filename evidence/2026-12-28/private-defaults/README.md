# Sprint 2 step 3: private defaults and contact centre sharing

Date: 28/12/2026 (Australia/Sydney). Org alias: tradelink (Developer Edition). Test data only.

## What changed
- Account (with Contract), Opportunity and Case defaults moved to Private, internal and external. Before: Public Read/Write for Account and Opportunity, Public Read/Write/Transfer for Case. Deploy 0Afbm00000tYsRJCA0, Succeeded.
- Contact was already Controlled by Parent (Organization.DefaultContactAccess), so contacts follow their account.
- 6 owner-based sharing rules, one Account (Read) and one Case (Edit) rule per brand: from the brand General Manager and internal subordinates to the Contact Centre Manager and internal subordinates. Deploy 0Afbm00000tYwLFCA0, Succeeded.
- Both deploys passed a validation-only run first.

## Access tests
Run with scripts/sprint-2/access_tests.py: 2 test users on the Standard User profile, 4 TEST records, roles switched between tests, access read from UserRecordAccess.
- Before: 5 of 10 met the target; every user could edit every test record. See [before](before.md).
- After: 10 of 10. See [after](after.md).
- Cleanup: test records deleted, test users deactivated. See [cleanup](cleanup.txt).

## Note
The new defaults showed in the org a few minutes after the deploy reported Succeeded, while sharing recalculated.

## To undo
Delete the 6 sharing rules, then deploy the old defaults.

## Limits and open points
- Access was read from UserRecordAccess. Nobody logged in as the test users.
- Lead is unchanged at Public Read/Write/Transfer, so brands can still see each other's leads (open question L1).
- The Franchise Network Manager role has no sharing rule yet and sees no brand records.
- Existing sample records stay with the admin, so no role sees them.
