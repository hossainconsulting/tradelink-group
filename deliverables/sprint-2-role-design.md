# Sprint 2: role hierarchy design (v0.4)

Status: v0.4, 28/12/2026. The 21 new roles are deployed. Account, Opportunity and Case defaults are Private, with contact centre sharing rules; access tests pass 10 of 10 ([evidence](../evidence/2026-12-28/private-defaults/README.md)).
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
| Lead | Public Read/Write/Transfer | Open question L1 |

How access comes back:
- Inside a brand: the role hierarchy. Each General Manager and manager sees records owned by people below them. Grant Access Using Hierarchies stays on.
- Group roles: CEO, CFO and COO sit above every brand, so they see all brands through the hierarchy.
- Contact centre (proposed, decision 3 still open): owner-based sharing rules, one per brand. Records owned by "each brand General Manager and subordinates" are shared with "Contact Centre Manager and subordinates": Case Read/Write, Account Read Only.
- Franchise Network Manager: not built in step 3, so this role sees no brand records yet. Proposed: same pattern, Account Read Only across brands.

### New open questions
- L1 (still open, Lead unchanged at Public Read/Write/Transfer). Leads: are leads brand-specific from the start, or triaged by the contact centre first? If brand-specific, Lead moves to Private with the same rules.
- O1 (existing sample records stay with the admin for now). Records owned by an admin or a queue sit outside every brand. They need an owner from a brand before the switch, or they become visible only to admins and the group roles.

### Tests to run before and after the switch (with 2 test users on the free licences)
- T1. A Harbourline Sales Rep can see own accounts and cannot see a Voltway account.
- T2. A Harbourline General Manager sees all Harbourline pipeline.
- T3. A Contact Centre Agent can edit a Voltway case and read, not edit, its account.
- T4. The CEO sees all three brands.

### Decision 1: brand names (decided 18/12/2026)
Fictional names for the simulation: Harbourline Plumbing (plumbing and hot water), Voltway Electrical (electrical and solar), Southerly Air (heating and cooling). Role labels use the short names Harbourline, Voltway and Southerly Air.
