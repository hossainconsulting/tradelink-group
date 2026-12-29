# Sprint 2: role hierarchy design (v0.5)

Status: v0.5, 29/12/2026. The 21 new roles are deployed; Account, Opportunity, Case and Lead defaults are **Private**; 6 contact-centre Account/Case rules, 3 contact-centre Lead rules, and 3 Franchise Network Manager Account Read Only rules are **deployed** and verified (**10/10** step 3, **13/13** step 4 — [step 3 evidence](../evidence/2026-12-28/private-defaults/README.md), [step 4 evidence](../evidence/2026-12-29/sprint-2-step-4-prep/README.md)). O1 mapping is approved in [`o1-brand-mapping.csv`](o1-brand-mapping.csv). Pending: deletion of the 18 empty sample roles and O1 reassignment once active brand users exist.
Inputs: [6 Dec setup baseline](../evidence/2026-12-06/setup-baseline/README.md), [18 Dec role assignments](../evidence/2026-12-18/role-assignments/README.md), README brief (national home-services franchise network, 450 staff, three brands, six years of organic growth).

## Starting point
- 18 roles exist. They are the Developer Edition sample hierarchy (North American and International sales and support), not TradeLink's structure.
- 0 users hold a role. Replacing the tree moves nobody's access today.
- Sharing defaults are wide open: Account, Opportunity and Case are Public Read/Write. While that stays, the role tree changes forecasting and reporting, not who can see records.

## Assumptions (to confirm)
- A1. The three brands are run as separate businesses with their own sales and service teams. Names set in decision 1: Harbourline, Voltway, Southerly Air.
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
├── Harbourline General Manager
│   ├── Harbourline Sales Manager
│   │   └── Harbourline Sales Rep
│   └── Harbourline Service Manager
│       └── Harbourline Field Service
├── Voltway General Manager   (same four roles as Harbourline)
└── Southerly Air General Manager   (same four roles as Harbourline)
~~~

Why this shape:
- Brand sits directly under the CEO, so each General Manager sees their own brand's pipeline and cases, and forecasts roll up cleanly per brand.
- Sales and service are separate branches inside a brand, so a sales manager does not inherit every service case and the other way round.
- The contact centre sits under the COO, outside the brands. Because it serves all three, it needs a sharing rule rather than a place in any brand's branch.
- Four levels only. Each extra level adds sharing recalculation cost and makes access harder to reason about.

## Decisions (settled)
1. Brand names: Harbourline Plumbing, Voltway Electrical, Southerly Air (fictional, 18/12/2026).
2. Brand separation: brands are kept separate. Account, Opportunity and Case defaults move to Private, with sharing rules, as its own step with before/after access tests (build order step 3). Done 28/12/2026.
3. Contact centre access: read/write on Cases across all three brands, read-only on Accounts, given through sharing rules in the step 3 work (24/12/2026).
4. Sample roles: keep the 18 sample roles until the new tree is tested, then delete each once a query shows 0 users (24/12/2026).
5. Franchisee access: out of Sprint 2 (24/12/2026).

## Build order once approved
1. Create the new roles in a changeset-sized batch; check with a UserRole query against this tree.
2. Assign the two admin users only if needed for testing; create test users on the 2 free Salesforce licences.
3. Decide on sharing defaults (decision 2) as a separate step with before/after access tests.
4. Remove unused sample roles last, after a query shows 0 users in each.
5. Record evidence and a build-log row at each step.

## Out of scope
Profiles and permission sets (separate Sprint 2 design), territory management, Experience Cloud.

## v0.2 changes (18/12/2026)

### Decision 2: brands kept separate (decided 18/12/2026)
Staff in one brand must not see another brand's customers, pipeline or cases.

### Sharing model this needs (proposed)
| Object | Today | Proposed internal default |
|---|---|---|
| Account (and Contract) | Public Read/Write | Private |
| Contact | Controlled by Parent | Controlled by Parent (no change) |
| Opportunity | Public Read/Write | Private |
| Case | Public Read/Write/Transfer | Private |
| Lead | Public Read/Write/Transfer | Private (deployed & tested 13/13, 29/12/2026) |

How access comes back:
- Inside a brand: the role hierarchy. Each General Manager and manager sees records owned by people below them. Grant Access Using Hierarchies stays on.
- Group roles: CEO, CFO and COO sit above every brand, so they see all brands through the hierarchy.
- Contact centre (proposed, decision 3 still open): owner-based sharing rules, one per brand. Records owned by "each brand General Manager and subordinates" are shared with "Contact Centre Manager and subordinates": Case Read/Write, Account Read Only.
- Franchise Network Manager: Account Read Only across all three brands via owner-based sharing rules (deployed & tested 13/13, 29/12/2026).

### Decisions from 29/12/2026
- **L1 (Lead sharing, deployed):** Private internal and external defaults, plus 3 owner-based sharing rules giving Contact Centre Manager and subordinates Edit access on Leads owned by each brand General Manager and subordinates.
- **Franchise Network Manager (deployed):** 3 owner-based Account sharing rules giving `Franchise_Network_Manager` Read Only access across all three brands (`caseAccessLevel`, `contactAccessLevel`, `opportunityAccessLevel` = `None`).
- **O1 (existing sample records, mapping approved 29/12/2026):** 12 DE sample Accounts (`4/4/4`) and 22 DE sample Leads (`8/7/7`) mapped in [`o1-brand-mapping.csv`](o1-brand-mapping.csv). `Sample Account for Entitlements` stays with `Automated Process`. Actual reassignment waits until active brand-role users exist (currently only the 2 admin users and 2 inactive test users exist).
- **Role cleanup check (29/12/2026):** 39 roles in org (`18` sample + `21` new). Only 2 roles have users assigned — both **inactive** Step 3 test users (`Group_CEO`, `Southerly_Air_Sales_Rep`) — confirming **0 users (active or inactive) in all 18 sample roles**.

### Tests to run before and after the switch (with 2 test users on the free licences)
- T1. A Harbourline Sales Rep can see own accounts and cannot see a Voltway account.
- T2. A Harbourline General Manager sees all Harbourline pipeline.
- T3. A Contact Centre Agent can edit a Voltway case and read, not edit, its account.
- T4. The CEO sees all three brands.

### Decision 1: brand names (decided 18/12/2026)
Fictional names for the simulation: Harbourline Plumbing (plumbing and hot water), Voltway Electrical (electrical and solar), Southerly Air (heating and cooling). Role labels use the short names Harbourline, Voltway and Southerly Air.
