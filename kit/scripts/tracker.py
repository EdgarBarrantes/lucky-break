"""Job tracker on two CSV files: jobs/applications.csv and jobs/prospects.csv.

Usage:
    python3 kit/scripts/tracker.py summary                      # counts by status
    python3 kit/scripts/tracker.py list [--all]                 # active applications by next-step date
    python3 kit/scripts/tracker.py due                          # next steps due, and silent ones to close
    python3 kit/scripts/tracker.py add --company Acme --role "Senior Engineer" --link URL \\
        [--source LinkedIn] [--contact "Jo (recruiter)"] [--location "Remote EU"] [--comp "EUR 70k"] \\
        [--cv Acme] [--status Applied] [--next "No reply after 2027-01-10"] [--next-date 2027-01-10] [--note ...] \
        [--applied 2027-01-03]   # the day they sent it, when it was not today
    python3 kit/scripts/tracker.py update --company Acme [--role ...] [--status "First call"] \\
        [--next ...] [--next-date ...] [--note "Call booked with Jo, Tue 10:00"] \\
        [--link ...] [--source ...] [--contact ...] [--location ...] [--comp ...] [--cv ...] [--applied YYYY-MM-DD]
    python3 kit/scripts/tracker.py prospect add --company Acme --role ... --link ... [--priority 1] \\
        [--location ...] [--pay ...] [--why ...] [--gaps ...] [--added-by "me (chat)"]
    python3 kit/scripts/tracker.py prospect list [--all]
    python3 kit/scripts/tracker.py prospect set --company Acme [--role ...] --status Applied|Skipped|Closed|Watch|Open

Dates are YYYY-MM-DD. Each command accepts only the options listed for it.
Status values are always in English, whatever language you write in.

Another folder: add --dir FOLDER to any command (or set the environment variable LUCKY_BREAK_JOBS)
to use FOLDER/applications.csv and FOLDER/prospects.csv instead of jobs/. The tests use this.

Edit the CSVs by hand or in a spreadsheet app any time; keep the header row and save as CSV.
Files with semicolons (what Excel writes in many countries) work and are saved back the same way; a file
saved in the older Windows encoding is read and saved back as UTF-8; extra columns you add are kept.
Close the file in the spreadsheet app before running a command that changes it.
"""
import argparse
import csv
import datetime as dt
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

APP_COLS = ["date_applied", "company", "role", "link", "source", "contact", "location", "comp_asked", "cv_used",
            "status", "last_update", "next_step", "next_step_date", "notes"]
PRO_COLS = ["added", "priority", "company", "role", "link", "location", "pay", "why", "gaps", "status", "added_by"]

ACTIVE = ["Applied", "First call", "Interviewing", "Offer"]
ENDED = ["Accepted", "Rejected at CV", "Rejected after calls", "No reply", "Closed", "Withdrawn"]
PRO_STATUS = ["Open", "Watch", "Applied", "Skipped", "Closed"]
SILENT_DAYS = 28


def today():
    return dt.date.today().isoformat()


class Table(list):
    """Rows of one CSV, plus the columns (known ones first, then any the person added) and the delimiter."""
    cols = None
    delim = ","


def read(path, cols):
    table = Table()
    table.cols = list(cols)
    if not os.path.exists(path):
        return table
    with open(path, "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8-sig")  # utf-8-sig: Excel adds a BOM
    except UnicodeDecodeError:
        try:
            text = raw.decode("cp1252")
        except UnicodeDecodeError:
            sys.exit(f"{path} is not saved as UTF-8 text. In your spreadsheet app, save it again as CSV UTF-8.")
        print(f"Note: {path} was saved in the older Windows encoding; read it that way (it is saved as UTF-8 from now on).",
              file=sys.stderr)
    head = text.split("\n", 1)[0]
    table.delim = max([",", ";", "\t"], key=head.count) if head.count(",") + head.count(";") + head.count("\t") else ","
    reader = csv.DictReader(io.StringIO(text, newline=""), delimiter=table.delim)
    if reader.fieldnames is None:
        return table
    if "company" not in reader.fieldnames:
        sys.exit(f"{path} has no header row (first line should be: {','.join(cols)}). Put it back and try again.")
    table.cols = list(cols) + [c for c in reader.fieldnames if c and c not in cols]
    table.extend({c: (r.get(c) or "").strip() for c in table.cols} for r in reader)
    return table


def write(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    try:
        with open(tmp, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=rows.cols, delimiter=rows.delim, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        os.replace(tmp, path)
    except PermissionError:
        sys.exit(f"Cannot write {path}. Close it in your spreadsheet app and try again.")


def find(rows, company, role=None):
    hits = [r for r in rows if r["company"].lower() == company.lower()]
    if role:
        exact = [r for r in hits if r["role"].lower() == role.lower()]
        hits = exact or [r for r in hits if role.lower() in r["role"].lower()]
    if not hits:
        sys.exit(f"No row for {company}" + (f" / {role}" if role else ""))
    if len(hits) > 1:
        sys.exit(f"{len(hits)} rows for {company}: add --role to pick one: " + "; ".join(r["role"] for r in hits))
    return hits[0]


def add_note(row, note):
    if note:
        row["notes"] = (row["notes"] + " | " if row["notes"] else "") + f"{today()}: {note}"


def date_arg(s):
    if s == "":  # option not given
        return s
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
            raise ValueError
        dt.datetime.strptime(s, "%Y-%m-%d")
    except ValueError:
        raise argparse.ArgumentTypeError(f'"{s}" is not a date. Write it as YYYY-MM-DD, for example 2027-01-10')
    return s


def show(rows, cols):
    for r in rows:
        print("  " + " | ".join(r[c] for c in cols if r[c]))


def build_parser():
    common = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    common.add_argument("--dir", default=os.environ.get("LUCKY_BREAK_JOBS") or os.path.join(ROOT, "jobs"),
                        help="folder holding applications.csv and prospects.csv (default: jobs/)")

    def cmd(sub, name, required=(), optional=(), **kw):
        p = sub.add_parser(name, parents=[common], allow_abbrev=False, **kw)
        for opt in required:
            p.add_argument(f"--{opt}", required=True, type=OPT_TYPES.get(opt))
        for opt in optional:
            p.add_argument(f"--{opt}", default="", type=OPT_TYPES.get(opt))
        return p

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                 allow_abbrev=False)
    sub = ap.add_subparsers(dest="cmd", required=True, metavar="command")
    cmd(sub, "summary")
    cmd(sub, "due")
    cmd(sub, "list").add_argument("--all", action="store_true")
    cmd(sub, "add", ["company", "role"], ["link", "source", "contact", "location", "comp", "cv", "status", "next",
                                           "next-date", "note", "applied"])
    cmd(sub, "update", ["company"], ["role", "link", "source", "contact", "location", "comp", "cv", "status", "next",
                                     "next-date", "note", "applied"])
    pro = sub.add_parser("prospect", help="prospect add | list | set").add_subparsers(dest="sub", required=True,
                                                                                      metavar="add|list|set")
    cmd(pro, "add", ["company", "role"], ["link", "priority", "location", "pay", "why", "gaps", "added-by"])
    cmd(pro, "list").add_argument("--all", action="store_true")
    cmd(pro, "set", ["company", "status"], ["role"])
    return ap


OPT_TYPES = {"next-date": date_arg, "applied": date_arg}


def main():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from cv import console_safe
    console_safe()
    ap = build_parser()
    a = ap.parse_args()
    # Statuses are checked here, because the allowed values depend on the command.
    if a.cmd in ("add", "update") and a.status and a.status not in ACTIVE + ENDED:
        ap.error(f'status "{a.status}" is not one of: {", ".join(ACTIVE + ENDED)}')
    if a.cmd == "prospect" and a.sub == "set" and a.status not in PRO_STATUS:
        ap.error(f'status "{a.status}" is not one of: {", ".join(PRO_STATUS)}')
    if a.cmd == "prospect" and a.sub == "add" and a.priority and a.priority not in ("1", "2", "3"):
        ap.error('--priority must be 1, 2 or 3')
    APPS, PROS = os.path.join(a.dir, "applications.csv"), os.path.join(a.dir, "prospects.csv")
    apps, pros = read(APPS, APP_COLS), read(PROS, PRO_COLS)

    if a.cmd == "summary":
        known = ACTIVE + ENDED
        other = sorted({r["status"] for r in apps if r["status"] not in known and r["status"]})
        for s in known + other:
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
        silent = [r for r in apps if r["status"] == "Applied"
                  and (r["last_update"] or r["date_applied"]) and (r["last_update"] or r["date_applied"]) <= cutoff]
        if silent:
            print(f"Silent {SILENT_DAYS}+ days (suggest status 'No reply'):")
            show(silent, ["company", "role", "date_applied"])

    elif a.cmd == "add":
        dup = [r for r in apps + pros if r["company"].lower() == a.company.lower() and r["role"].lower() == a.role.lower()]
        if dup and dup[0] in apps:
            sys.exit(f"Already in applications: {a.company} / {a.role}")
        pro = dup[0] if dup else {}
        row = dict(date_applied=a.applied or today(), company=a.company, role=a.role, link=a.link or pro.get("link", ""),
                   source=a.source, contact=a.contact, location=a.location or pro.get("location", ""), comp_asked=a.comp,
                   cv_used=a.cv, status=a.status or "Applied", last_update=today(), next_step=a.next,
                   next_step_date=a.next_date, notes="")
        add_note(row, a.note)
        apps.append(row)
        for p in dup:  # the prospect became an application
            p["status"] = "Applied"
        write(APPS, apps)
        if dup:
            write(PROS, pros)
        print(f"Added application: {a.company} / {a.role}")

    elif a.cmd == "update":
        row = find(apps, a.company, a.role)
        for key, val in [("status", a.status), ("next_step", a.next), ("next_step_date", a.next_date),
                         ("contact", a.contact), ("comp_asked", a.comp), ("link", a.link), ("cv_used", a.cv),
                         ("location", a.location), ("source", a.source), ("date_applied", a.applied)]:
            if val:
                row[key] = val
        add_note(row, a.note)
        row["last_update"] = today()
        write(APPS, apps)
        print(f"Updated: {row['company']} / {row['role']} -> {row['status']}")

    elif a.sub == "add":
        if any(r["company"].lower() == a.company.lower() and r["role"].lower() == a.role.lower() for r in apps + pros):
            sys.exit(f"Already tracked: {a.company} / {a.role}")
        pros.append(dict(added=today(), priority=a.priority or "2", company=a.company, role=a.role, link=a.link,
                         location=a.location, pay=a.pay, why=a.why, gaps=a.gaps, status="Open",
                         added_by=a.added_by or "Claude"))
        write(PROS, pros)
        print(f"Added prospect: {a.company} / {a.role}")

    elif a.sub == "set":
        row = find(pros, a.company, a.role)
        row["status"] = a.status
        write(PROS, pros)
        print(f"Prospect {row['company']} / {row['role']} -> {a.status}")

    else:  # prospect list
        rows = pros if a.all else [r for r in pros if r["status"] in ("Open", "Watch", "")]
        rows.sort(key=lambda r: (r["priority"], r["added"]))
        show(rows, ["priority", "status", "company", "role", "location", "pay", "link"])


if __name__ == "__main__":
    main()
