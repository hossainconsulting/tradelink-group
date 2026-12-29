#!/usr/bin/env python3
"""Sprint 2 step 4 access tests (Lead Private + Franchise Network Manager) for tradelink.

setup    create/reactivate the 2 Step 3 test users and 5 test records (safe to rerun)
after    verify Lead sharing and Franchise Network Manager access via UserRecordAccess
cleanup  delete the 5 test records and deactivate the 2 test users

Uses the same 2 test-user slots (2 free Salesforce licences) as access_tests.py.
Saves results to evidence/2026-12-29/sprint-2-step-4-prep/access-tests-after.md.
"""
import json, pathlib, subprocess, sys, time

ORG = 'tradelink'
OUT = pathlib.Path('evidence/2026-12-29/sprint-2-step-4-prep')
KEYS = ('Account', 'Account, no case', 'Opportunity', 'Case', 'Lead')
NONE = ('none',) * 5
EDIT = ('edit',) * 5
CENTRE = ('read', 'read', 'none', 'edit', 'edit')
FRANCHISE = ('read', 'read', 'none', 'none', 'none')
REPS = ('Harbourline_Sales_Rep', 'Voltway_Sales_Rep', 'Southerly_Air_Sales_Rep')

TESTS = [
    ('T-L1 other brand', REPS[0], REPS[1], NONE),
    ('T-L1 own records', None, REPS[0], EDIT),
    ('T-L2 own brand', 'Harbourline_General_Manager', REPS[0], EDIT),
    ('T-L2 other brand', 'Harbourline_General_Manager', REPS[1], NONE),
]
TESTS += [('T-L3 contact centre', 'Contact_Centre_Agent', r, CENTRE) for r in REPS]
TESTS += [('T-L4 CEO', 'Group_CEO', r, EDIT) for r in REPS]
TESTS += [('T-F franchise mgr', 'Franchise_Network_Manager', r, FRANCHISE) for r in REPS]


def sf(*args):
    p = subprocess.run(['sf', 'data', *args, '-o', ORG, '--json'], capture_output=True, text=True)
    try:
        d = json.loads(p.stdout)
    except ValueError:
        sys.exit(f'sf gave no JSON: {p.stderr[-400:]}')
    if d.get('status') != 0:
        sys.exit(f"STOPPED: {d.get('message')}")
    return d['result']


def q(soql):
    return sf('query', '-q', soql)['records']


def create(obj, **f):
    return sf('create', 'record', '-s', obj, '-v', ' '.join(f"{k}='{v}'" for k, v in f.items()))['id']


def update(obj, rid, **f):
    sf('update', 'record', '-s', obj, '-i', rid, '-v', ' '.join(f"{k}='{v}'" for k, v in f.items()))


org = q('SELECT Id, Name FROM Organization')[0]
if org['Name'] != 'TradeLink Group':
    sys.exit('STOPPED: wrong org')
NAMES = {w: f"step3.{w}@{org['Id'].lower()}.example.com" for w in ('owner', 'viewer')}
ROLES = {r['DeveloperName']: r['Id'] for r in q('SELECT Id, DeveloperName FROM UserRole')}
for _, a, b, _ in TESTS:
    for r in (a, b):
        if r and r not in ROLES:
            sys.exit(f'STOPPED: role {r} not found')


def users():
    rows = q(f"SELECT Id, Username, UserRoleId, IsActive FROM User WHERE Username IN ('{NAMES['owner']}','{NAMES['viewer']}')")
    return {w: r for w in NAMES for r in rows if r['Username'] == NAMES[w]}


def records():
    found = {}
    spec = (
        (KEYS[0], 'Account', 'Name', 'TEST Step4 Account'),
        (KEYS[1], 'Account', 'Name', 'TEST Step4 Account no case'),
        (KEYS[2], 'Opportunity', 'Name', 'TEST Step4 Opportunity'),
        (KEYS[3], 'Case', 'Subject', 'TEST Step4 Case'),
        (KEYS[4], 'Lead', 'LastName', 'Step4 Test Lead'),
    )
    for key, obj, field, name in spec:
        rows = q(f"SELECT Id FROM {obj} WHERE {field} = '{name}'")
        if len(rows) > 1:
            sys.exit(f'STOPPED: {len(rows)} records named {name}')
        if rows:
            found[key] = rows[0]['Id']
    return found


def setup():
    prof = q("SELECT Id FROM Profile WHERE Name = 'Standard User'")[0]['Id']
    have = users()
    for w in NAMES:
        role = ROLES[REPS[1] if w == 'owner' else REPS[0]]
        if w not in have:
            create('User', FirstName='TEST', LastName=f'Step3 {w}', Alias=f'st3{w[:5]}', Username=NAMES[w],
                   Email=f'step3.{w}@example.com', ProfileId=prof, UserRoleId=role,
                   TimeZoneSidKey='Australia/Sydney', LocaleSidKey='en_AU',
                   LanguageLocaleKey='en_US', EmailEncodingKey='UTF-8')
        elif not have[w]['IsActive']:
            update('User', have[w]['Id'], IsActive='true')
    own, rec = users()['owner']['Id'], records()
    if KEYS[0] not in rec:
        rec[KEYS[0]] = create('Account', Name='TEST Step4 Account', OwnerId=own)
    if KEYS[1] not in rec:
        create('Account', Name='TEST Step4 Account no case', OwnerId=own)
    if KEYS[2] not in rec:
        create('Opportunity', Name='TEST Step4 Opportunity', StageName='Prospecting', CloseDate='2027-03-31',
               AccountId=rec[KEYS[0]], OwnerId=own)
    if KEYS[3] not in rec:
        create('Case', Subject='TEST Step4 Case', AccountId=rec[KEYS[0]], OwnerId=own)
    if KEYS[4] not in rec:
        create('Lead', FirstName='TEST', LastName='Step4 Test Lead', Company='TEST Step4 Co', OwnerId=own)
    print(f'setup done: {len(users())} test users, {len(records())} test records')


def look(uid, rec):
    ids = "','".join(rec.values())
    rows = q(f"SELECT RecordId, HasReadAccess, HasEditAccess FROM UserRecordAccess WHERE UserId = '{uid}' AND RecordId IN ('{ids}')")
    got = {r['RecordId']: 'edit' if r['HasEditAccess'] else 'read' if r['HasReadAccess'] else 'none' for r in rows}
    return tuple(got.get(rec[k], 'none') for k in KEYS)


def run():
    u, rec = users(), records()
    if len(u) != 2 or len(rec) != 5:
        sys.exit('STOPPED: run setup first')
    now = {w: u[w]['UserRoleId'] for w in u}

    def role(w, name):
        if now[w] != ROLES[name]:
            update('User', u[w]['Id'], UserRoleId=ROLES[name])
            now[w] = ROLES[name]

    lines = ['| Test | Looking as | Records owned by | ' + ' | '.join(KEYS) + ' | Target met |', '|' + '---|' * 9]
    met = 0
    for name, viewer, owner, target in TESTS:
        role('owner', owner)
        if viewer:
            role('viewer', viewer)
        who = u['viewer' if viewer else 'owner']['Id']
        time.sleep(3)
        got = look(who, rec)
        tries = 0
        while got != target and tries < 6:
            time.sleep(10)
            got, tries = look(who, rec), tries + 1
        met += got == target
        lines.append(f"| {name} | {(viewer or owner).replace('_', ' ')} | {owner.replace('_', ' ')} | "
                     + ' | '.join(got) + f" | {'yes' if got == target else 'NO'} |")
        print(f"{name:20} {owner:26} {' '.join(got):28} {'ok' if got == target else 'FAIL'}", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'access-tests-after.md').write_text(
        '# Sprint 2 step 4 access tests: after\n\n' + '\n'.join(lines) + f'\n\nTarget met: {met} of {len(TESTS)}\n'
    )
    print(f'after: target met in {met} of {len(TESTS)}; saved {OUT}/access-tests-after.md')


def cleanup():
    rec = records()
    for k in reversed(KEYS):
        if k in rec:
            sf('delete', 'record', '-s', k.split(',')[0], '-i', rec[k])
    for r in users().values():
        update('User', r['Id'], IsActive='false')
    print(f'cleanup done: {len(records())} test records left, test users inactive')


cmd = sys.argv[1] if len(sys.argv) == 2 else ''
if cmd == 'after':
    run()
elif cmd in ('setup', 'cleanup'):
    {'setup': setup, 'cleanup': cleanup}[cmd]()
else:
    sys.exit(__doc__)
