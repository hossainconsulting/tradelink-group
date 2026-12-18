# Sprint 2: role hierarchy design (draft v0.1)

Status: Draft v0.1, 18/12/2026. Not approved. Nothing in the org has changed.
Inputs: [6 Dec setup baseline](../evidence/2026-12-06/setup-baseline/README.md), [18 Dec role assignments](../evidence/2026-12-18/role-assignments/README.md), README brief (national home-services franchise network, 450 staff, three brands, six years of organic growth).

## Starting point
- 18 roles exist. They are the Developer Edition sample hierarchy (North American and International sales and support), not TradeLink's structure.
- 0 users hold a role. Replacing the tree moves nobody's access today.
- Sharing defaults are wide open: Account, Opportunity and Case are Public Read/Write. While that stays, the role tree changes forecasting and reporting, not who can see records.

## Assumptions (to confirm)
- A1. The three brands are run as separate businesses with their own sales and service teams. Names are placeholders: Brand A, Brand B, Brand C.
- A2. One shared contact centre answers calls for all three brands.
- A3. Finance and operations are group functions.
- A4. Franchisee staff are not internal users in this sprint. If they need access later, that is an Experience Cloud partner design, not more internal roles.

## Proposed hierarchy (21 roles, 4 levels)

~~~
Group CEO
├── Group CFO
├── Group COO
│   ├── Contact Centre Manager
│   │   └── Contact Centre Agent
│   └── Franchise Network Manager
├── Brand A General Manager
│   ├── Brand A Sales Manager
│   │   └── Brand A Sales Rep
│   └── Brand A Service Manager
│       └── Brand A Field Service
├── Brand B General Manager   (same four roles as Brand A)
└── Brand C General Manager   (same four roles as Brand A)
~~~

Why this shape:
- Brand sits directly under the CEO, so each General Manager sees their own brand's pipeline and cases, and forecasts roll up cleanly per brand.
- Sales and service are separate branches inside a brand, so a sales manager does not inherit every service case and the other way round.
- The contact centre sits under the COO, outside the brands. Because it serves all three, it needs a sharing rule rather than a place in any brand's branch.
- Four levels only. Each extra level adds sharing recalculation cost and makes access harder to reason about.

## Decisions needed before any build
1. Brand names, to replace Brand A/B/C.
2. Brand separation: should Brand A staff be blocked from Brand B customers? If yes, Account, Opportunity and Case defaults move from Public Read/Write to Private, plus sharing rules. That is the larger half of the security reset and needs its own access tests.
3. Contact centre access: read only, or read/write on Cases across all brands?
4. The 18 sample roles: delete them (none are in use), or keep them until the new tree is tested?
5. Franchisee access: confirm it stays out of Sprint 2.

## Build order once approved
1. Create the new roles in a changeset-sized batch; check with a UserRole query against this tree.
2. Assign the two admin users only if needed for testing; create test users on the 2 free Salesforce licences.
3. Decide on sharing defaults (decision 2) as a separate step with before/after access tests.
4. Remove unused sample roles last, after a query shows 0 users in each.
5. Record evidence and a build-log row at each step.

## Out of scope
Profiles and permission sets (separate Sprint 2 design), territory management, Experience Cloud.
