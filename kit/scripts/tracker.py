"""Job tracker on two CSV files: jobs/applications.csv and jobs/prospects.csv.

Usage:
    python3 kit/scripts/tracker.py summary                      # counts by status
    python3 kit/scripts/tracker.py list [--all]                 # active applications by next-step date
    python3 kit/scripts/tracker.py due                          # next steps due, and silent ones to close
    python3 kit/scripts/tracker.py add --company Acme --role "Senior Engineer" --link URL \\
        [--source LinkedIn] [--contact "Jo (recruiter)"] [--location "Remote EU"] [--comp "EUR 70k"] \\
        [--cv Acme] [--status Applied] [--next "No reply after 2027-01-10"] [--next-date 2027-01-10] [--note ...]
    python3 kit/scripts/tracker.py update --company Acme [--role ...] [--status "First call"] \\
        [--next ...] [--next-date ...] [--note "Call booked with Jo, Tue 10:00"]
    python3 kit/scripts/tracker.py prospect add --company Acme --role ... --link ... [--priority 1] \\
        [--location ...] [--pay ...] [--why ...] [--gaps ...] [--added-by "me (chat)"]
    python3 kit/scripts/tracker.py prospect list [--all]
    python3 kit/scripts/tracker.py prospect set --company Acme [--role ...] --status Applied|Skipped|Closed|Watch|Open

Edit the CSVs by hand or in a spreadsheet app any time; keep the header row.
"""
import argparse
import csv
import datetime as dt
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
JOBS = os.path.join(ROOT, "jobs")
APPS = os.path.join(JOBS, "applications.csv")
PROS = os.path.join(JOBS, "prospects.csv")

APP_COLS = ["date_applied", "company", "role", "link", "source", "contact", "location", "comp_asked", "cv_used",
            "status", "last_update", "next_step", "next_step_date", "notes"]
PRO_COLS = ["added", "priority", "company", "role", "link", "location", "pay", "why", "gaps", "status", "added_by"]

ACTIVE = ["Applied", "First call", "Interviewing", "Offer"]
ENDED = ["Accepted", "Rejected at CV", "Rejected after calls", "No reply", "Closed", "Withdrawn"]
PRO_STATUS = ["Open", "Watch", "Applied", "Skipped", "Closed"]
SILENT_DAYS = 28


def today():
    return dt.date.today().isoformat()


def read(path, cols):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return [{c: r.get(c, "") or "" for c in cols} for r in csv.DictReader(f)]


def write(path, cols, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


def find(rows, company, role=None):
    hits = [r for r in rows if r["company"].lower() == company.lower()
            and (not role or role.lower() in r["role"].lower())]
    if not hits:
        sys.exit(f"No row for {company}" + (f" / {role}" if role else ""))
    if len(hits) > 1:
        sys.exit(f"{len(hits)} rows for {company}: add --role to pick one: " + "; ".join(r["role"] for r in hits))
    return hits[0]


def add_note(row, note):
    if note:
        row["notes"] = (row["notes"] + " | " if row["notes"] else "") + f"{today()}: {note}"


def check_status(s, allowed):
    if s and s not in allowed:
        sys.exit(f'Status "{s}" is not one of: {", ".join(allowed)}')


def show(rows, cols):
    for r in rows:
        print("  " + " | ".join(r[c] for c in cols if r[c]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd")
    ap.add_argument("sub", nargs="?")
    for opt in ["company", "role", "link", "source", "contact", "location", "comp", "cv", "status", "next",
                "next-date", "note", "priority", "pay", "why", "gaps", "added-by"]:
        ap.add_argument(f"--{opt}", default="")
    ap.add_argument("--all", action="store_true")
    a = ap.parse_args()
    apps, pros = read(APPS, APP_COLS), read(PROS, PRO_COLS)

    if a.cmd == "summary":
        for s in ACTIVE + ENDED:
            n = sum(r["status"] == s for r in apps)
            if n:
                print(f"{s:22} {n}")
        print(f"{'Open prospects':22} {sum(r['status'] in ('Open', '') for r in pros)}")

    elif a.cmd == "list":
        rows = apps if a.all else [r for r in apps if r["status"] in ACTIVE]
        rows.sort(key=lambda r: r["next_step_date"] or "9999")
        show(rows, ["status", "company", "role", "next_step", "next_step_date"])

    elif a.cmd == "due":
        t = today()
        due = [r for r in apps if r["status"] in ACTIVE and r["next_step_date"] and r["next_step_date"] <= t]
        print("Next steps due:" if due else "No next steps due.")
        show(due, ["company", "role", "status", "next_step", "next_step_date"])
        cutoff = (dt.date.today() - dt.timedelta(days=SILENT_DAYS)).isoformat()
        silent = [r for r in apps if r["status"] == "Applied" and (r["last_update"] or r["date_applied"]) <= cutoff]
        if silent:
            print(f"Silent {SILENT_DAYS}+ days (suggest status 'No reply'):")
            show(silent, ["company", "role", "date_applied"])

    elif a.cmd == "add":
        if not (a.company and a.role):
            sys.exit("--company and --role are required")
        check_status(a.status, ACTIVE + ENDED)
        dup = [r for r in apps + pros if r["company"].lower() == a.company.lower() and r["role"].lower() == a.role.lower()]
        if dup and dup[0] in apps:
            sys.exit(f"Already in applications: {a.company} / {a.role}")
        pro = dup[0] if dup else {}
        row = dict(date_applied=today(), company=a.company, role=a.role, link=a.link or pro.get("link", ""),
                   source=a.source, contact=a.contact, location=a.location or pro.get("location", ""), comp_asked=a.comp, cv_used=a.cv,
                   status=a.status or "Applied", last_update=today(), next_step=a.next,
                   next_step_date=a.next_date, notes="")
        add_note(row, a.note)
        apps.append(row)
        for p in dup:  # the prospect became an application
            p["status"] = "Applied"
        write(APPS, APP_COLS, apps)
        write(PROS, PRO_COLS, pros)
        print(f"Added application: {a.company} / {a.role}")

    elif a.cmd == "update":
        row = find(apps, a.company, a.role)
        check_status(a.status, ACTIVE + ENDED)
        for key, val in [("status", a.status), ("next_step", a.next), ("next_step_date", a.next_date),
                         ("contact", a.contact), ("comp_asked", a.comp), ("link", a.link)]:
            if val:
                row[key] = val
        add_note(row, a.note)
        row["last_update"] = today()
        write(APPS, APP_COLS, apps)
        print(f"Updated: {row['company']} / {row['role']} -> {row['status']}")

    elif a.cmd == "prospect":
        if a.sub == "add":
            if not (a.company and a.role):
                sys.exit("--company and --role are required")
            if any(r["company"].lower() == a.company.lower() and r["role"].lower() == a.role.lower() for r in apps + pros):
                sys.exit(f"Already tracked: {a.company} / {a.role}")
            pros.append(dict(added=today(), priority=a.priority or "2", company=a.company, role=a.role, link=a.link,
                             location=a.location, pay=a.pay, why=a.why, gaps=a.gaps, status="Open",
                             added_by=a.added_by or "Claude"))
            write(PROS, PRO_COLS, pros)
            print(f"Added prospect: {a.company} / {a.role}")
        elif a.sub == "set":
            check_status(a.status, PRO_STATUS)
            row = find(pros, a.company, a.role)
            row["status"] = a.status
            write(PROS, PRO_COLS, pros)
            print(f"Prospect {row['company']} / {row['role']} -> {a.status}")
        else:
            rows = pros if a.all else [r for r in pros if r["status"] in ("Open", "Watch", "")]
            rows.sort(key=lambda r: (r["priority"], r["added"]))
            show(rows, ["priority", "status", "company", "role", "location", "pay", "link"])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
