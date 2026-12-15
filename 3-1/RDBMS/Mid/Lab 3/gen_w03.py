#!/usr/bin/env python3
"""CSE 4508 -- Lab 3 -- SQL and the Relational Model, Revisited

Run this file to build your own copy of the data for this lab:

    python3 gen_w03.py

It writes w03_<seed>.sql next to itself. Load that file into your database:

    createdb cse4508
    psql -d cse4508 -f w03_<seed>.sql

Every run produces different rows, so your data is yours alone. The seed is
printed when the file is written and is also recorded in a comment at the top of
the .sql -- quote it in your submission so your work can be checked against the
same data. Standard library only; nothing to install.
"""

SCRIPT_NAME = "gen_w03.py"
SCRIPT_TITLE = "Lab 3 -- SQL and the Relational Model, Revisited"
FILE_STEM = "w03"

# --------------------------------------------------------------------------
# Standard library only. Nothing here needs to be installed.
# --------------------------------------------------------------------------
import argparse
import random
from datetime import date, timedelta


def parse_args():
    ap = argparse.ArgumentParser(
        description="Generate the SQL setup script for %s." % SCRIPT_TITLE)
    ap.add_argument("--seed", type=int, default=None,
                    help="fix the random seed so the same file is produced again "
                         "(used by the instructor when re-creating your data)")
    ap.add_argument("--out", default=None,
                    help="output file name (default: %s_<seed>.sql)" % FILE_STEM)
    return ap.parse_args()


def q(value):
    """Render a Python value as an SQL literal."""
    if value is None:
        return "NULL"
    if isinstance(value, bool):
        return "TRUE" if value else "FALSE"
    if isinstance(value, (int, float)):
        return repr(value)
    if isinstance(value, date):
        return "DATE '%s'" % value.isoformat()
    return "'" + str(value).replace("'", "''") + "'"


def row(values):
    return "(" + ", ".join(q(v) for v in values) + ")"


def insert(out, table, columns, rows, chunk=50):
    """Write multi-row INSERT statements, split into readable chunks."""
    if not rows:
        return
    for start in range(0, len(rows), chunk):
        block = rows[start:start + chunk]
        out.append("INSERT INTO %s (%s) VALUES" % (table, ", ".join(columns)))
        out.append(",\n".join("    " + row(r) for r in block) + ";")
        out.append("")


def money(rng, low, high, step=50):
    return round(rng.randrange(int(low), int(high), step) + rng.randrange(0, 100) / 100.0, 2)


def day_between(rng, start, end):
    return start + timedelta(days=rng.randrange((end - start).days + 1))


def person_name(rng):
    return "%s %s" % (rng.choice(FIRST_NAMES), rng.choice(LAST_NAMES))


FIRST_NAMES = [
    "Ayesha", "Rafiul", "Tanvir", "Nusrat", "Sadia", "Imran", "Farhana", "Shakib",
    "Mahmud", "Sumaiya", "Arif", "Nabila", "Rakib", "Tasnim", "Jubayer", "Mehjabin",
    "Anika", "Rezwan", "Sabrina", "Hasan", "Ishrat", "Fahim", "Maliha", "Ratul",
    "Naimul", "Zarin", "Shahriar", "Prionti", "Adnan", "Lamia", "Tahmid", "Rubaba",
]

LAST_NAMES = [
    "Rahman", "Islam", "Chowdhury", "Hossain", "Ahmed", "Karim", "Sarker", "Bhuiyan",
    "Talukder", "Mahmood", "Siddique", "Alam", "Haque", "Uddin", "Mia", "Sultana",
]


def write(out, path, seed):
    text = "\n".join(out).rstrip() + "\n"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("Wrote %s" % path)
    print("Seed: %d   (keep this number: write it on your submission)" % seed)


def header(seed):
    return [
        "-- ==========================================================================",
        "-- CSE 4508 :: RDBMS Programming Lab",
        "-- %s" % SCRIPT_TITLE,
        "-- Generated data set. Your data is not the same as anybody else's.",
        "--",
        "-- SEED: %d" % seed,
        "-- Re-create this exact file with:  python3 %s --seed %d" % (SCRIPT_NAME, seed),
        "-- ==========================================================================",
        "",
        "\\set ON_ERROR_STOP on",
        "SET client_min_messages = warning;   -- the DROPs below are expected",
        "",
    ]


# --------------------------------------------------------------------------
# Table and column names.
# --------------------------------------------------------------------------
ORG = {'table': 'department',
 'pk': 'dept_id',
 'name': 'dept_name',
 'loc': 'building',
 'budget': 'budget',
 'parent': 'parent_dept_id'}

STAFF = {'table': 'instructor',
 'pk': 'instructor_id',
 'name': 'instructor_name',
 'org': 'dept_id',
 'salary': 'salary',
 'hired': 'hire_date',
 'grade': 'designation'}

MEMBER = {'table': 'student',
 'pk': 'student_id',
 'name': 'student_name',
 'org': 'dept_id',
 'score': 'cgpa',
 'joined': 'admitted_on',
 'status': 'status',
 'balance': 'balance',
 'profile': 'profile'}

ITEM = {'table': 'course',
 'pk': 'course_id',
 'title': 'course_title',
 'org': 'dept_id',
 'weight': 'credit_hours',
 'level': 'course_level',
 'tags': 'tags'}

EVENT = {'table': 'section',
 'pk': 'section_id',
 'item': 'course_id',
 'staff': 'instructor_id',
 'term': 'semester',
 'year': 'session_year',
 'venue': 'room',
 'capacity': 'capacity'}

LINK = {'table': 'enrollment',
 'pk': 'enrollment_id',
 'member': 'student_id',
 'event': 'section_id',
 'result': 'grade_point',
 'on': 'enrolled_on'}

PAYMENT = {'table': 'fee_payment',
 'pk': 'payment_id',
 'member': 'student_id',
 'amount': 'amount',
 'on': 'paid_on',
 'method': 'method'}

AUDIT = {'table': 'audit_log', 'pk': 'audit_id'}

POOLS = {'orgs': ['Computer Science and Engineering',
          'Electrical and Electronic Engineering',
          'Mechanical and Production Engineering',
          'Civil and Environmental Engineering',
          'Business and Technology Management',
          'Mathematics',
          'Physics',
          'Chemistry',
          'Technical and Vocational Education'],
 'locations': ['Academic Building', 'South Block', 'North Block', 'Annex'],
 'grades': ['Professor',
            'Associate Professor',
            'Assistant Professor',
            'Lecturer'],
 'statuses': ['active', 'on leave', 'withdrawn'],
 'items': ['Data Structures',
           'Operating Systems',
           'Computer Networks',
           'Database Management Systems',
           'Software Engineering',
           'Digital Logic Design',
           'Numerical Methods',
           'Linear Algebra',
           'Thermodynamics',
           'Structural Analysis',
           'Microprocessors',
           'Machine Learning',
           'Compiler Design',
           'Discrete Mathematics',
           'Signals and Systems',
           'Engineering Ethics'],
 'levels': ['core', 'elective', 'advanced'],
 'terms': ['Winter', 'Summer'],
 'venues': ['CDS', 'LT', 'LAB'],
 'methods': ['bank draft', 'online', 'cash', 'card'],
 'tags': ['theory', 'laboratory', 'project', 'seminar', 'capstone'],
 'cities': ['Dhaka', 'Gazipur', 'Chattogram', 'Sylhet', 'Khulna']}

# --------------------------------------------------------------------------
# What this week's data set has to contain.
# --------------------------------------------------------------------------
F = {'audit': False,
 'balance': False,
 'hierarchy': False,
 'jsonb': False,
 'arrays': False,
 'long_history': False,
 'members': 220,
 'events': 90,
 'links': 900,
 'payments': 500,
 'invariants': ['org_no_staff',
                'unassigned_event',
                'member_no_link',
                'item_no_link',
                'null_result',
                'dup_surname',
                'no_payment_member',
                'big_org']}

EXTRA_SQL = []


# --------------------------------------------------------------------------
# Schema
# --------------------------------------------------------------------------
def ddl():
    o, s, m, i, e, l, p = ORG, STAFF, MEMBER, ITEM, EVENT, LINK, PAYMENT
    parts = []

    parts.append("DROP TABLE IF EXISTS %s, %s, %s, %s, %s, %s, %s%s CASCADE;"
                 % (l["table"], p["table"], e["table"], i["table"], m["table"],
                    s["table"], o["table"],
                    ", " + AUDIT["table"] if F["audit"] else ""))
    parts.append("")

    org_extra = ",\n    %s INTEGER REFERENCES %s(%s)" % (
        o["parent"], o["table"], o["pk"]) if F["hierarchy"] else ""
    parts.append("""CREATE TABLE {t} (
    {pk} INTEGER PRIMARY KEY,
    {name} TEXT NOT NULL UNIQUE,
    {loc} TEXT NOT NULL,
    {budget} NUMERIC(12,2) NOT NULL CHECK ({budget} >= 0){extra}
);""".format(t=o["table"], pk=o["pk"], name=o["name"], loc=o["loc"],
             budget=o["budget"], extra=org_extra))
    parts.append("")

    parts.append("""CREATE TABLE {t} (
    {pk} INTEGER PRIMARY KEY,
    {name} TEXT NOT NULL,
    {org} INTEGER NOT NULL REFERENCES {ot}({opk}),
    {salary} NUMERIC(10,2) NOT NULL CHECK ({salary} > 0),
    {hired} DATE NOT NULL,
    {grade} TEXT NOT NULL
);""".format(t=s["table"], pk=s["pk"], name=s["name"], org=s["org"],
             ot=o["table"], opk=o["pk"], salary=s["salary"], hired=s["hired"],
             grade=s["grade"]))
    parts.append("")

    member_extra = ""
    if F["balance"]:
        member_extra += ",\n    %s NUMERIC(10,2) NOT NULL DEFAULT 0" % m["balance"]
    if F["jsonb"]:
        member_extra += ",\n    %s JSONB" % m["profile"]
    parts.append("""CREATE TABLE {t} (
    {pk} INTEGER PRIMARY KEY,
    {name} TEXT NOT NULL,
    {org} INTEGER REFERENCES {ot}({opk}),
    {score} NUMERIC(4,2) CHECK ({score} BETWEEN 0 AND 4),
    {joined} DATE NOT NULL,
    {status} TEXT NOT NULL{extra}
);""".format(t=m["table"], pk=m["pk"], name=m["name"], org=m["org"],
             ot=o["table"], opk=o["pk"], score=m["score"], joined=m["joined"],
             status=m["status"], extra=member_extra))
    parts.append("")

    item_extra = ",\n    %s TEXT[]" % i["tags"] if F["arrays"] else ""
    parts.append("""CREATE TABLE {t} (
    {pk} INTEGER PRIMARY KEY,
    {title} TEXT NOT NULL,
    {org} INTEGER NOT NULL REFERENCES {ot}({opk}),
    {weight} INTEGER NOT NULL CHECK ({weight} > 0),
    {level} TEXT NOT NULL{extra}
);""".format(t=i["table"], pk=i["pk"], title=i["title"], org=i["org"],
             ot=o["table"], opk=o["pk"], weight=i["weight"], level=i["level"],
             extra=item_extra))
    parts.append("")

    parts.append("""CREATE TABLE {t} (
    {pk} INTEGER PRIMARY KEY,
    {item} INTEGER NOT NULL REFERENCES {it}({ipk}),
    {staff} INTEGER REFERENCES {st}({spk}),
    {term} TEXT NOT NULL,
    {year} INTEGER NOT NULL,
    {venue} TEXT NOT NULL,
    {capacity} INTEGER NOT NULL CHECK ({capacity} > 0)
);""".format(t=e["table"], pk=e["pk"], item=e["item"], it=i["table"],
             ipk=i["pk"], staff=e["staff"], st=s["table"], spk=s["pk"],
             term=e["term"], year=e["year"], venue=e["venue"],
             capacity=e["capacity"]))
    parts.append("")

    parts.append("""CREATE TABLE {t} (
    {pk} INTEGER PRIMARY KEY,
    {member} INTEGER NOT NULL REFERENCES {mt}({mpk}),
    {event} INTEGER NOT NULL REFERENCES {et}({epk}),
    {result} NUMERIC(4,2),
    {on} DATE NOT NULL,
    UNIQUE ({member}, {event})
);""".format(t=l["table"], pk=l["pk"], member=l["member"], mt=m["table"],
             mpk=m["pk"], event=l["event"], et=e["table"], epk=e["pk"],
             result=l["result"], on=l["on"]))
    parts.append("")

    parts.append("""CREATE TABLE {t} (
    {pk} INTEGER PRIMARY KEY,
    {member} INTEGER NOT NULL REFERENCES {mt}({mpk}),
    {amount} NUMERIC(10,2) NOT NULL CHECK ({amount} > 0),
    {on} DATE NOT NULL,
    {method} TEXT NOT NULL
);""".format(t=p["table"], pk=p["pk"], member=p["member"], mt=m["table"],
             mpk=m["pk"], amount=p["amount"], on=p["on"], method=p["method"]))
    parts.append("")

    if F["audit"]:
        parts.append("""CREATE TABLE {t} (
    {pk} INTEGER GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    table_name TEXT NOT NULL,
    action TEXT NOT NULL,
    changed_by TEXT NOT NULL DEFAULT current_user,
    changed_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    details TEXT
);""".format(t=AUDIT["table"], pk=AUDIT["pk"]))
        parts.append("")

    return parts


# --------------------------------------------------------------------------
# Data
# --------------------------------------------------------------------------
def build(rng):
    d = {}
    today = date(2026, 1, 15)

    # -- organisational units ----------------------------------------------
    org_names = list(POOLS["orgs"])
    rng.shuffle(org_names)
    n_org = min(len(org_names), 8 + rng.randrange(0, 3))
    orgs = []
    for k in range(n_org):
        orgs.append({
            "id": 10 + k,
            "name": org_names[k],
            "loc": "%s-%d" % (rng.choice(POOLS["locations"]), rng.randrange(1, 9)),
            "budget": money(rng, 400000, 4000000, 1000),
            "parent": None,
        })
    if F["hierarchy"]:
        # A tree at least four levels deep, so a recursive query has work to do.
        for k in range(1, len(orgs)):
            orgs[k]["parent"] = orgs[max(0, k - 1 - rng.randrange(0, 2))]["id"] \
                if k > 3 else orgs[k - 1]["id"]
    d["orgs"] = orgs

    # -- staff --------------------------------------------------------------
    staff = []
    sid = 100
    for org in orgs:
        for _ in range(rng.randrange(2, 7)):
            staff.append({
                "id": sid,
                "name": person_name(rng),
                "org": org["id"],
                "salary": money(rng, 45000, 160000, 500),
                "hired": day_between(rng, date(2009, 1, 1), date(2025, 6, 30)),
                "grade": rng.choice(POOLS["grades"]),
            })
            sid += 1
    d["staff"] = staff

    # -- members ------------------------------------------------------------
    members = []
    mid = 1000
    for _ in range(F["members"]):
        members.append({
            "id": mid,
            "name": person_name(rng),
            "org": rng.choice(orgs)["id"],
            "score": round(rng.uniform(1.9, 4.0), 2),
            "joined": day_between(rng, date(2021, 1, 1), date(2025, 9, 30)),
            "status": rng.choices(POOLS["statuses"], weights=[70, 22, 8])[0],
            "balance": money(rng, 0, 90000, 100) if F["balance"] else None,
            "profile": None,
        })
        mid += 1
    d["members"] = members

    # -- items --------------------------------------------------------------
    titles = list(POOLS["items"])
    rng.shuffle(titles)
    items = []
    for k, title in enumerate(titles):
        items.append({
            "id": 200 + k,
            "title": title,
            "org": rng.choice(orgs)["id"],
            "weight": rng.choice([1, 2, 3, 3, 4]),
            "level": rng.choice(POOLS["levels"]),
            "tags": rng.sample(POOLS["tags"], rng.randrange(1, 4)) if F["arrays"] else None,
        })
    d["items"] = items

    # -- events -------------------------------------------------------------
    events = []
    eid = 3000
    for _ in range(F["events"]):
        events.append({
            "id": eid,
            "item": rng.choice(items)["id"],
            "staff": rng.choice(staff)["id"] if rng.random() > 0.08 else None,
            "term": rng.choice(POOLS["terms"]),
            "year": rng.choice([2024, 2025, 2025, 2026]),
            "venue": "%s-%03d" % (rng.choice(POOLS["venues"]), rng.randrange(1, 400)),
            "capacity": rng.choice([12, 15, 20, 24, 30, 40]),
        })
        eid += 1
    d["events"] = events

    # -- links --------------------------------------------------------------
    links = []
    seen = set()
    lid = 50000
    while len(links) < F["links"]:
        member = rng.choice(members)
        event = rng.choice(events)
        key = (member["id"], event["id"])
        if key in seen:
            continue
        seen.add(key)
        links.append({
            "id": lid,
            "member": member["id"],
            "event": event["id"],
            "result": None if rng.random() < 0.09 else round(rng.uniform(0.0, 4.0), 2),
            "on": day_between(rng, member["joined"], today),
        })
        lid += 1
    d["links"] = links
    d["link_keys"] = seen

    # -- payments -----------------------------------------------------------
    payments = []
    pid = 70000
    span_start = date(2024, 1, 5) if F["long_history"] else date(2025, 1, 5)
    for _ in range(F["payments"]):
        member = rng.choice(members)
        payments.append({
            "id": pid,
            "member": member["id"],
            "amount": money(rng, 500, 60000, 100),
            "on": day_between(rng, span_start, today),
            "method": rng.choice(POOLS["methods"]),
        })
        pid += 1
    d["payments"] = payments

    apply_invariants(d, rng, today)
    return d


# --------------------------------------------------------------------------
# Invariants
# --------------------------------------------------------------------------
# Random data alone can make a task unanswerable -- an outer join with nothing
# to show, a cursor loop over three rows, a trigger with nothing to reject.
# Each flag below forces one such situation to exist and then checks it.
# --------------------------------------------------------------------------
def apply_invariants(d, rng, today):
    orgs, staff = d["orgs"], d["staff"]
    members, items, events = d["members"], d["items"], d["events"]
    links, payments = d["links"], d["payments"]
    want = F["invariants"]

    if "org_no_staff" in want:
        target = orgs[-1]["id"]
        d["staff"] = staff = [s for s in staff if s["org"] != target]
        alive = {s["id"] for s in staff}
        for e in events:
            # NULL means "nobody assigned yet" and must survive this repair.
            if e["staff"] is not None and e["staff"] not in alive:
                e["staff"] = rng.choice(staff)["id"]

    if "org_no_item" not in want and "org_no_staff" in want:
        # The staffless unit keeps at least one item, so "has items but no
        # staff" is always answerable.
        target = orgs[-1]["id"]
        if not any(i["org"] == target for i in items):
            items[0]["org"] = target

    if "item_no_link" in want:
        # One item runs events that nobody has joined, so "has events but no
        # links" is always answerable. Events 0 and 1 are reserved for the
        # big_event and near_capacity invariants below.
        reserved = {e["item"] for e in events[:2]}
        for it in items:
            if it["id"] in reserved:
                continue
            evs = {e["id"] for e in events if e["item"] == it["id"]}
            if not evs:
                continue
            d["links"] = links = [l for l in links if l["event"] not in evs]
            d["link_keys"] = {(l["member"], l["event"]) for l in links}
            break

    if "unassigned_event" in want:
        # At least two events with nobody assigned, so an outer join has rows
        # to show that an inner join would drop.
        if sum(1 for e in events if e["staff"] is None) < 2:
            for e in events[:2]:
                e["staff"] = None

    if "big_org" in want:
        target = orgs[0]["id"]
        while sum(1 for s in staff if s["org"] == target) < 6:
            staff.append({
                "id": max(s["id"] for s in staff) + 1,
                "name": person_name(rng),
                "org": target,
                "salary": money(rng, 60000, 150000, 500),
                "hired": day_between(rng, date(2012, 1, 1), date(2024, 6, 30)),
                "grade": rng.choice(POOLS["grades"]),
            })

    if "member_no_link" in want:
        lonely = {members[0]["id"], members[1]["id"]}
        d["links"] = links = [l for l in links if l["member"] not in lonely]

    if "no_payment_member" in want:
        broke = {members[2]["id"], members[3]["id"]}
        d["payments"] = payments = [p for p in payments if p["member"] not in broke]

    if "null_result" in want:
        for l in links[:5]:
            l["result"] = None

    if "big_event" in want:
        target = events[0]
        have = [l for l in links if l["event"] == target["id"]]
        pool = [m for m in members if (m["id"], target["id"]) not in d["link_keys"]]
        rng.shuffle(pool)
        nxt = max(l["id"] for l in links) + 1
        while len(have) < 9 and pool:
            m = pool.pop()
            l = {"id": nxt, "member": m["id"], "event": target["id"],
                 "result": round(rng.uniform(2.0, 4.0), 2),
                 "on": day_between(rng, m["joined"], today)}
            links.append(l)
            have.append(l)
            d["link_keys"].add((m["id"], target["id"]))
            nxt += 1
        target["capacity"] = max(target["capacity"], len(have) + 4)

    if "near_capacity" in want:
        # One event is left exactly one seat short of full, so a BEFORE INSERT
        # trigger written in the lab has a boundary to defend.
        target = events[1]
        have = [l for l in links if l["event"] == target["id"]]
        target["capacity"] = len(have) + 1
        if target["capacity"] < 2:
            target["capacity"] = 2

    if "dup_surname" in want:
        surname = LAST_NAMES[0]
        for m in members[4:9]:
            m["name"] = "%s %s" % (rng.choice(FIRST_NAMES), surname)

    if "skewed_status" in want:
        rare = POOLS["statuses"][2]
        for m in members:
            if m["status"] == rare:
                m["status"] = POOLS["statuses"][0]
        for m in rng.sample(members, max(3, len(members) // 40)):
            m["status"] = rare

    if "low_balance" in want and F["balance"]:
        members[5]["balance"] = 0.00
        members[6]["balance"] = round(rng.uniform(50, 400), 2)

    if "json_variety" in want and F["jsonb"]:
        for k, m in enumerate(members):
            profile = {"contact": {"email": "%s@example.com"
                                   % m["name"].split()[0].lower(),
                                   "phone": "+8801%08d" % rng.randrange(10 ** 8)}}
            if k % 3 == 0:
                profile["interests"] = rng.sample(POOLS["tags"], 2)
            if k % 4 == 0:
                profile["address"] = {"city": rng.choice(POOLS["cities"]),
                                      "postcode": str(rng.randrange(1000, 9999))}
            if k % 5 == 0:
                profile["verified"] = bool(rng.getrandbits(1))
            m["profile"] = profile

    if "long_history" in want:
        # At least one payment in every month of the window, so month-by-month
        # window functions have an unbroken series to walk.
        start = date(2024, 1, 1)
        nxt = max(p["id"] for p in payments) + 1
        have = {(p["on"].year, p["on"].month) for p in payments}
        cur = start
        while cur < today:
            if (cur.year, cur.month) not in have:
                m = rng.choice(members)
                payments.append({"id": nxt, "member": m["id"],
                                 "amount": money(rng, 500, 60000, 100),
                                 "on": cur + timedelta(days=rng.randrange(0, 27)),
                                 "method": rng.choice(POOLS["methods"])})
                nxt += 1
            cur = date(cur.year + (cur.month // 12), (cur.month % 12) + 1, 1)

    check(d)


def check(d):
    """Fail loudly rather than hand out a data set a task cannot be solved on."""
    want = F["invariants"]
    orgs = {o["id"] for o in d["orgs"]}
    staffed = {s["org"] for s in d["staff"]}
    linked = {l["member"] for l in d["links"]}
    paid = {p["member"] for p in d["payments"]}

    def need(condition, message):
        if not condition:
            raise SystemExit("generator invariant failed: " + message)

    need(d["staff"], "no staff rows")
    need(d["links"], "no link rows")
    if "org_no_staff" in want:
        need(orgs - staffed, "every unit has staff")
    if "unassigned_event" in want:
        need(sum(1 for e in d["events"] if e["staff"] is None) >= 2,
             "every event has someone assigned")
    if "org_no_staff" in want:
        target = d["orgs"][-1]["id"]
        need(any(i["org"] == target for i in d["items"]),
             "the staffless unit has no items")
    if "item_no_link" in want:
        linked_events = {l["event"] for l in d["links"]}
        with_events = {}
        for e in d["events"]:
            with_events.setdefault(e["item"], []).append(e["id"])
        need(any(evs and not (set(evs) & linked_events)
                 for evs in with_events.values()),
             "every item with events also has links")
    if "big_org" in want:
        counts = {}
        for s in d["staff"]:
            counts[s["org"]] = counts.get(s["org"], 0) + 1
        need(max(counts.values()) >= 6, "no unit has six or more staff")
    if "member_no_link" in want:
        need({m["id"] for m in d["members"]} - linked, "every member is linked")
    if "no_payment_member" in want:
        need({m["id"] for m in d["members"]} - paid, "every member has paid")
    if "null_result" in want:
        need(any(l["result"] is None for l in d["links"]), "no NULL results")
    if "big_event" in want:
        counts = {}
        for l in d["links"]:
            counts[l["event"]] = counts.get(l["event"], 0) + 1
        need(max(counts.values()) >= 9, "no event has nine or more rows")
    if "long_history" in want:
        months = {(p["on"].year, p["on"].month) for p in d["payments"]}
        need(len(months) >= 24, "payment history shorter than 24 months")


# --------------------------------------------------------------------------
# Emit
# --------------------------------------------------------------------------
def emit(d, out):
    o, s, m, i, e, l, p = ORG, STAFF, MEMBER, ITEM, EVENT, LINK, PAYMENT

    cols = [o["pk"], o["name"], o["loc"], o["budget"]]
    vals = [[r["id"], r["name"], r["loc"], r["budget"]] for r in d["orgs"]]
    if F["hierarchy"]:
        cols.append(o["parent"])
        for row_out, r in zip(vals, d["orgs"]):
            row_out.append(r["parent"])
    insert(out, o["table"], cols, vals)

    insert(out, s["table"],
           [s["pk"], s["name"], s["org"], s["salary"], s["hired"], s["grade"]],
           [[r["id"], r["name"], r["org"], r["salary"], r["hired"], r["grade"]]
            for r in d["staff"]])

    cols = [m["pk"], m["name"], m["org"], m["score"], m["joined"], m["status"]]
    vals = [[r["id"], r["name"], r["org"], r["score"], r["joined"], r["status"]]
            for r in d["members"]]
    if F["balance"]:
        cols.append(m["balance"])
        for row_out, r in zip(vals, d["members"]):
            row_out.append(r["balance"])
    if F["jsonb"]:
        cols.append(m["profile"])
        for row_out, r in zip(vals, d["members"]):
            row_out.append(json_text(r["profile"]))
    insert(out, m["table"], cols, vals)

    cols = [i["pk"], i["title"], i["org"], i["weight"], i["level"]]
    vals = [[r["id"], r["title"], r["org"], r["weight"], r["level"]]
            for r in d["items"]]
    if F["arrays"]:
        cols.append(i["tags"])
        for row_out, r in zip(vals, d["items"]):
            row_out.append(array_text(r["tags"]))
    insert(out, i["table"], cols, vals)

    insert(out, e["table"],
           [e["pk"], e["item"], e["staff"], e["term"], e["year"], e["venue"],
            e["capacity"]],
           [[r["id"], r["item"], r["staff"], r["term"], r["year"], r["venue"],
             r["capacity"]] for r in d["events"]])

    insert(out, l["table"],
           [l["pk"], l["member"], l["event"], l["result"], l["on"]],
           [[r["id"], r["member"], r["event"], r["result"], r["on"]]
            for r in d["links"]])

    insert(out, p["table"],
           [p["pk"], p["member"], p["amount"], p["on"], p["method"]],
           [[r["id"], r["member"], r["amount"], r["on"], r["method"]]
            for r in d["payments"]])


def array_text(values):
    if values is None:
        return None
    return "{" + ",".join('"%s"' % v.replace('"', '\\"') for v in values) + "}"


def json_text(value):
    if value is None:
        return None
    return _json(value)


def _json(value):
    if isinstance(value, dict):
        return "{" + ",".join('%s:%s' % (_json(str(k)), _json(v))
                              for k, v in value.items()) + "}"
    if isinstance(value, list):
        return "[" + ",".join(_json(v) for v in value) + "]"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return repr(value)
    return '"%s"' % str(value).replace("\\", "\\\\").replace('"', '\\"')


def closing():
    out = ["-- ------------------------------------------------------------ finishing --",
           ""]
    out.extend(EXTRA_SQL)
    if EXTRA_SQL:
        out.append("")
    out.append("ANALYZE;")
    out.append("")
    out.append("\\echo '%s loaded.'" % SCRIPT_TITLE)
    return out


# --------------------------------------------------------------------------
def main():
    args = parse_args()
    seed = args.seed if args.seed is not None else random.randrange(100000, 999999)
    rng = random.Random(seed)

    out = header(seed)
    out.extend(ddl())
    out.append("-- ---------------------------------------------------------------- data --")
    out.append("")

    data = build(rng)
    emit(data, out)
    out.extend(closing())

    path = args.out or "%s_%d.sql" % (FILE_STEM, seed)
    write(out, path, seed)
    print("Load it with:  psql -d cse4508 -f %s" % path)


if __name__ == "__main__":
    main()
