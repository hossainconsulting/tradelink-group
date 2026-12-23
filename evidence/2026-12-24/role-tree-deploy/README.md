# Sprint 2: new role tree deployed

Date: 24/12/2026 (Australia/Sydney). Org alias: tradelink. Fictional brands only.

## What changed
- 21 roles created from force-app/main/default/roles (deploy ID 0Afbm00000tCsRZCA0, 21/21 components, Succeeded).
- A validation-only deploy passed first.
- The 18 sample roles were left in place (decision 4).

## Checks after the deploy
- UserRole count: 39 (18 sample + 21 new).
- Parent check, 21 rows, all as designed:
  - Group CEO is the top role. Group CFO, Group COO and the three General Managers report to it.
  - Contact Centre Manager and Franchise Network Manager report to Group COO; Contact Centre Agent reports to Contact Centre Manager.
  - In each brand (Harbourline, Voltway, Southerly Air), Sales Manager and Service Manager report to the General Manager, Sales Rep to Sales Manager, Field Service to Service Manager.

## Notes
- Each role copied the access levels of the sample CEO role: Edit on Cases, Contacts and Opportunities. These have no effect while sharing defaults are Public Read/Write; review them when defaults move to Private (build order step 3).
- No users were assigned to any role.
