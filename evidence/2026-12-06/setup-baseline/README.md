# TradeLink setup baseline observations

Date: 6 December 2026, Australia/Sydney.
Target: fictional TradeLink Group Salesforce Developer Edition, CLI alias `tradelink`.
Repository baseline: `21fdb985e985bfc1604d0e141f88a4901b4796d1`.
Requirement: Hemayet requested that today's baseline findings be saved, committed, pushed and presented in a draft PR.

## Source and validation method

Codex reviewed screenshots supplied by Hemayet during a guided session. Hemayet operated Salesforce and the CLI on salesforce-dev. This is a sanitised transcription of visible results, not a direct org inspection, metadata retrieval or access acceptance test by Codex. UI actions have no recorded exit status. Raw screenshots are excluded because they contain account identifiers and unrelated desktop content.

## Identity and organisation settings

The terminal screenshot shows the following query returning one row, TradeLink Group and Developer Edition, followed by Querying Data... done:

```sh
sf data query --target-org tradelink --query "SELECT Name, OrganizationType FROM Organization"
```

A subsequent screenshot shows Salesforce open on the TradeLink domain after the guided `sf org open --target-org tradelink` step. Company Information shows:

- Organisation name: TradeLink Group; edition: Developer Edition.
- Address country: Australia; default locale: English (Australia); default language: English.
- Default time zone: Australia/Sydney (displayed as Australian Eastern Daylight Time).
- Currency locale: English (Australia) - AUD; fiscal year starts in July.
- Activate Multiple Currencies is unchecked.

## Account baseline

- Fields & Relationships shows standard fields and the custom picklists Active (`Active__c`) and Customer Priority (`CustomerPriority__c`). This is not a complete field inventory or proof those fields were built for this project.
- Record Types shows 0 items. No new record type was created.
- Page Layouts shows Account (Marketing) Layout, Account (Sales) Layout, Account (Support) Layout and Account Layout.
- The assignment table shows the custom Marketing, Sales and Support profiles assigned to their corresponding layouts. The System Administrator profile detail shows Account assigned to Account Layout. This does not verify the current user's profile assignment.
- Account Layout includes Account Information, Address Information, Additional Information, System Information and Description Information. Customer Priority, SLA Expiration Date, Number of Locations, Active, SLA, SLA Serial Number and Upsell Opportunity are visible under Additional Information.
- Cases, Open Activities, Activity History, Notes & Attachments and Partners related lists are visible in the supplied layout screenshot. Other lists were not inventoried.
- Layout editor sample text, sample addresses and sample rows are placeholders, not saved customer records or evidence of existing cases or activities.
- Hemayet explicitly reported clicking Cancel without saving. No layout modification is claimed.

## Sharing baseline

The supplied Organisation-Wide Defaults screenshot shows these rows:

| Object | Default internal access | Default external access |
| --- | --- | --- |
| Lead | Public Read/Write/Transfer | Private |
| Account and Contract | Public Read/Write | Private |
| Contact | Controlled by Parent | Controlled by Parent |
| Order | Controlled by Parent | Controlled by Parent |
| Asset | Controlled by Parent | Controlled by Parent |
| Opportunity | Public Read/Write | Private |
| Case | Public Read/Write/Transfer | Private |
| Campaign | Public Full Access | Private |
| Campaign Member | Controlled by Campaign | Controlled by Campaign |
| User | Public Read Only | Private |
| Activity | Private | Private |

These are observed baseline settings, not an approved target design or a finding that any specific user can access a record. Object permissions, field access, sharing rules, role assignments and effective access were not tested. No sharing setting was changed.

## Role hierarchy baseline

After Expand All, the visible hierarchy shows CEO above CFO, COO, SVP Customer Service & Support, SVP Human Resources and SVP Sales & Marketing. Visible descendants include Customer Support International, Customer Support North America, Installation & Repair Services, VP International Sales, VP Marketing, Marketing Team, VP North American Sales, Director Channel Sales, Channel Sales Team, Director Direct Sales, Eastern Sales Team and Western Sales Team.

This records the visible portion only. Role labels alone do not establish an approved TradeLink design, user assignments or effective record access. The next guided request was to open the CEO role detail; no resulting screenshot or assigned-user check was supplied before this evidence task.

## Changes and limitations

This PR changes documentation only: this evidence note, a build-log observation entry and a README progress correction. No settings, records, roles, automation or metadata were created, changed, deployed or activated during this recorded inspection. No Salesforce functional, security or Apex tests were run. Org-to-repository metadata parity remains unverified. The eight-sprint implementation scope remains planned work, not completed delivery.

Hemayet authorised this evidence task in chat. Claude's earlier idle confirmation remains the session coordination source; no live agent monitoring or changes to Claude branches are claimed.

## Documentation checks and next step

Reviewed the transcription against supplied screenshots and omitted usernames, email addresses, record IDs, org IDs, auth information and raw desktop captures. Relative evidence links were checked locally and `git diff --cached --check` passed before commit. No new test suite was added for this documentation-only change.

Next guided inspection: open the CEO role detail and inspect assigned users before proposing a security design. Baseline observations require a separate approved design and meaningful user-access tests before any security reset is represented as implemented.
