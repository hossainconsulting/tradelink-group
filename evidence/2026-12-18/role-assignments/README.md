# TradeLink role assignments baseline

Date: 18 December 2026, Australia/Sydney. Target: Developer Edition, alias tradelink (Organization query returned TradeLink Group). Run from salesforce-dev. Read-only SOQL; nothing changed.

## Findings
- 18 roles exist (role-tree.txt). Top: CEO; under it CFO, COO, SVP Customer Service & Support, SVP Human Resources, SVP Sales & Marketing; then VP, Director and team roles for North American and International sales and support. This matches the standard Developer Edition sample hierarchy, not an approved TradeLink design.
- 0 active users hold any role (active-users-per-role.txt).
- Standard users (users-by-role-profile.txt): 2 active System Administrator (Salesforce licence), 1 Analytics Cloud Integration User, 1 Analytics Cloud Security User. All have no role.
- Matches Company Information: Salesforce licences 4 total, 2 used, 2 remaining.

## What this means
No user's record access depends on the current role tree, so the Sprint 2 security reset can replace it without moving existing users. No usernames or emails are recorded here.

## Not done
No role, profile, permission set or sharing change. No access tests.
