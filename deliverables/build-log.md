# Build log — TradeLink Group Engagement

Every change, with the reason and the requirement it traces to. This is the
artefact that survives the project and the one an auditor or a successor reads.

| Date | Component | Type | Change | Why / requirement |
|---|---|---|---|---|
| 06/12/2026 | Org and Account/security baseline | Inspection | Recorded supplied CLI identity output, organisation settings, Account fields/layouts, sharing defaults and visible role hierarchy; no configuration changes or access tests | Establish an evidence-backed starting point for the planned security model work. See [baseline evidence](../evidence/2026-12-06/setup-baseline/README.md) |
| 18/12/2026 | Users and roles | Inspection | Counted users by role, profile and licence; 18 sample roles, 0 users assigned; 2 active admins | Input to the Sprint 2 security reset. See [evidence](../evidence/2026-12-18/role-assignments/README.md) |
| 18/12/2026 | Role hierarchy | Design (draft) | Drafted Sprint 2 role design v0.1: 21 roles, 4 levels, brand-first; 5 open decisions; no org change | Sprint 2 security reset. See [design](sprint-2-role-design.md) |
| 18/12/2026 | Role hierarchy and sharing | Design (draft) | v0.2: brands kept separate; proposed Private defaults for Account, Opportunity, Case; contact centre sharing rules; tests T1-T4 | Sprint 2 security reset. See [design](sprint-2-role-design.md) |
| 18/12/2026 | Role hierarchy | Design (draft) | Decision 1: brand names set to Harbourline Plumbing, Voltway Electrical, Southerly Air (fictional); placeholders replaced | Sprint 2 security reset. See [design](sprint-2-role-design.md) |
| 24/12/2026 | Role hierarchy | Design | v0.3: decisions 3-5 settled (contact centre read/write on Cases across brands and read-only Accounts; sample roles kept until the new tree is tested; franchisees out of Sprint 2) | Sprint 2 security reset. See [design](sprint-2-role-design.md) |
| 24/12/2026 | Role hierarchy | Metadata deploy | Created 21 roles (Group, Contact Centre, Franchise Network, 5 per brand); 39 roles in org; every parent checked; 0 users assigned; sample roles kept | Sprint 2 build order step 1. See [evidence](../evidence/2026-12-24/role-tree-deploy/README.md) |
| 28/12/2026 | Sharing defaults | Metadata deploy | Account, Opportunity and Case defaults set to Private; Contact follows its account; Lead unchanged | Sprint 2 build order step 3, brands kept separate. See [evidence](../evidence/2026-12-28/private-defaults/README.md) |
| 28/12/2026 | Sharing rules | Metadata deploy | 6 owner-based rules: contact centre gets Account Read and Case Edit for each brand; access tests 5 of 10 before, 10 of 10 after; test data removed | Decision 3. See [evidence](../evidence/2026-12-28/private-defaults/README.md) |
| 29/12/2026 | Lead sharing, Franchise Network rules, role & data audit | Design & prep (draft) | Recorded decisions L1 (Lead Private + 3 contact-centre Edit rules), Franchise Network Manager (3 Account Read Only rules) and O1 (map sample records to brands). Verified 0 users in 18 sample roles (`Group_CEO`: 1, `Southerly_Air_Sales_Rep`: 1); 22 Leads (`OrgFarm EPIC`), 13 Accounts (`OrgFarm EPIC`: 12, `Automated Process`: 1). Draft metadata prepared, not deployed yet | Sprint 2 step 4 prep. See [evidence](../evidence/2026-12-29/sprint-2-step-4-prep/README.md) |
