"""Validate one review or subsequent decision, then append it to STAGE_REPORT.md.

Python 3.9+, standard library only. Input is UTF-8 JSON from stdin or --input.
Write one round, independent findings, or status updates. See references/record-review.md.
"""

import argparse
import json
import os
import re
import sys
from datetime import date
from pathlib import Path

LEGACY = "<!-- review:v1 "
MARK = "<!-- review:v2 "
CHECKS = {"checked", "not_checked", "not_applicable", "insufficient_evidence", "carried_forward"}
STATUS = {"pending", "confirmed", "false_positive"}
RESULTS = {"resolved", "unresolved", "recurred", "pending"}
EFFORTS = {"none", "minimal", "low", "medium", "high", "xhigh", "ultra", "unknown"}
PHASES = {"DR": "Design", "CR": "Code"}


# Old v1 and v2 reports used localized enum values. Map only schema fields
# during replay, leaving the stored bytes, evidence and free text untouched.
HISTORICAL_VALUES = {
    "\u4eba\u5de5": "human",
    "\u5df2\u68c0\u67e5": "checked",
    "\u672a\u68c0\u67e5": "not_checked",
    "\u4e0d\u9002\u7528": "not_applicable",
    "\u8bc1\u636e\u4e0d\u8db3": "insufficient_evidence",
    "\u6cbf\u7528": "carried_forward",
    "\u5f85\u786e\u8ba4": "pending",
    "\u5df2\u786e\u8ba4": "confirmed",
    "\u8bef\u62a5": "false_positive",
    "\u5df2\u89e3\u51b3": "resolved",
    "\u4ecd\u5b58\u5728": "unresolved",
    "\u590d\u53d1": "recurred",
    "\u672a\u77e5": "unknown",
    "\u901a\u8fc7": "passed",
    "\u9700\u4fee\u6539": "changes_required",
    "\u9996\u5ba1": "initial",
    "\u590d\u5ba1": "re-review",
}


def normalize_history(obj, legacy):
    """Normalize old structured values without interpreting user prose."""
    if not isinstance(obj, dict):
        return

    def normalize(record, key):
        if isinstance(record, dict) and isinstance(record.get(key), str):
            record[key] = HISTORICAL_VALUES.get(record[key], record[key])

    # Only translate reserved placeholders in otherwise free-form model fields.
    if obj.get("author") == "\u672a\u77e5":
        obj["author"] = "unknown"
    if obj.get("reviewer_model") in ("\u4eba\u5de5", "\u672a\u77e5"):
        normalize(obj, "reviewer_model")
    normalize(obj, "review_type")
    for key in ("author_effort", "reviewer_effort", "outcome", "status", "result"):
        normalize(obj, key)
    if legacy:
        normalize(obj, "severity")
        checks = obj.get("checks")
        if isinstance(checks, dict):
            for rule in checks:
                normalize(checks, rule)
    for field in ("groups", "findings", "rechecks", "updates"):
        items = obj.get(field)
        if isinstance(items, list):
            for item in items:
                normalize_history(item, legacy)


def require(ok, why):
    if not ok:
        raise ValueError(why)


def unique(pairs):
    obj = dict(pairs)
    require(len(pairs) == len(obj), "Duplicate JSON key")
    return obj


def fields(obj, required, optional=""):
    require(isinstance(obj, dict), "Expected a JSON object")
    missing = set(required.split()) - obj.keys()
    extra = obj.keys() - set((required + " " + optional).split())
    require(not missing and not extra, f"Missing fields {sorted(missing)}, unexpected fields {sorted(extra)}")


def text(value, name):
    require(
        isinstance(value, str)
        and value.strip()
        and value == value.strip()
        and all(c.isprintable() or c == "\u3000" for c in value),
        f"{name} must contain nonempty single-line text without surrounding whitespace",
    )
    return value


def choice(value, options, name):
    require(text(value, name) in options, f"{name} must be one of {sorted(options)}")


def check_id(value, prefix):
    require(re.fullmatch(prefix + r"(?!000)[0-9]{3}", text(value, "ID")), f"Invalid ID {value}")


def active_rules(phase):
    """Read only the current table. An empty table needs an explicit declaration."""
    root = Path(__file__).resolve().parents[1]
    path = root / "maintenance" / "compatibility.md"
    doc = path.read_text(encoding="utf-8-sig")
    name = PHASES[phase]
    require(
        doc.startswith(f"# {name} review rules and workflow applicability\n"),
        f"Use the {PHASES[phase]} review writer and check {path}",
    )
    begin, end = "## Current configuration\n", "\n## Evaluation and change history\n"
    bad = f"Missing or invalid active rule table in {path}"
    require(doc.count(begin) == doc.count(end) == 1, bad)
    section, sep, _ = doc.split(begin)[1].partition(end)
    rows = section.strip().splitlines()
    require(
        sep
        and len(rows) >= 3
        and rows[:2]
        == ["| ID | Check | Confirmed enabled models | Confirmed disabled models |", "|---|---|---|---|"],
        bad,
    )
    if rows[2:] == ["No active rules."]:
        return {}
    disabled = {}
    for row in rows[2:]:
        cells = [col.strip() for col in row.split("|")]
        require(len(cells) == 6 and not cells[0] and not cells[-1] and all(cells[1:5]), bad)
        _, rid, _, yes, no, _ = cells
        check_id(rid, "R")
        require(rid not in disabled, f"Duplicate rule {rid}")
        names = []
        for cell in (yes, no):
            values = [] if cell == "—" else [s.strip() for s in cell.split(" / ")]
            for value in values:
                text(value, "model")
                require(
                    value.casefold() not in {"unknown", "unassessed", "—"}
                    and not re.search(r"[,;\u3001\uff0c\uff1b]", value),
                    bad,
                )
            require(len(set(values)) == len(values), bad)
            names.append(set(values))
        require(not names[0] & names[1], f"{rid} enables and disables the same model")
        disabled[rid] = names[1]
    return disabled


def rule_list(values):
    require(isinstance(values, list), "Rule IDs must form an array")
    for rule in values:
        check_id(rule, "R")
    require(len(set(values)) == len(values), "Duplicate rule ID")
    return values


def register(items, day, known, origin=None, legacy_code=False):
    """A defect belongs to the batch. A rule link does not assert a check."""
    for item in items:
        fields(item, "id rules status description evidence", "severity missed")
        fid = item["id"]
        check_id(fid, "F")
        require(fid not in known, f"Duplicate finding ID {fid}")
        check_status(item)
        text(item["description"], "description")
        if legacy_code:
            choice(item.get("severity"), {"P0", "P1", "P2", "P3", "unknown"}, "severity")
        elif "severity" in item:
            text(item["severity"], "severity")
        rule_list(item["rules"])
        known[fid] = (origin, dict(item, date=day))


def validate(event, rounds, known, current=True, legacy=False):
    """Replay both formats in append order, applying today's rules only to new rounds."""
    require(isinstance(event, dict), "Expected a JSON object")
    base = "date intervention "
    update = "updates" in event
    if update:
        fields(
            event,
            base + "updates" + (" review_id" if legacy else ""),
            "reason" if legacy else "reason review_id",
        )
    elif not legacy and "findings" in event:
        fields(event, base + "author version findings", "reason")
    else:
        fields(event, base + "review_id review_type version groups", "reason previous")
    rid = event.get("review_id")
    if "review_id" in event:
        check_id(rid, r"(?:DR|CR)-")
    day = text(event["date"], "date")
    require(date.fromisoformat(day).isoformat() == day, "Use YYYY-MM-DD for dates")
    require(type(event["intervention"]) is bool, "intervention must be a boolean")
    if event["intervention"] or "reason" in event:
        text(event.get("reason"), "reason")
    if "findings" in event:
        text(event["author"], "author")
        text(event["version"], "version")
        require(isinstance(event["findings"], list) and event["findings"], "findings must be a nonempty array")
        register(event["findings"], day, known)
        return
    if update:
        if rid is not None:
            require(
                rid in rounds and day >= rounds[rid]["date"],
                "The referenced review must exist and must not postdate the update",
            )
        require(isinstance(event["updates"], list) and event["updates"], "updates must be a nonempty array")
        seen = set()
        for item in event["updates"]:
            fields(item, "id status evidence", "missed")
            fid = item["id"]
            check_id(fid, "F")
            require(
                fid in known and (not rid or known[fid][0] == rid) and fid not in seen,
                f"{fid} is unknown, belongs to a different round, or appears twice",
            )
            seen.add(fid)
            old = known[fid][1]
            check_status(item)
            if "missed" not in item and old.get("missed") and item["status"] == "confirmed":
                item["missed"] = True
            require(day >= old["date"], f"Update for {fid} predates its current status")
            require(
                (item["status"], item.get("missed", False))
                != (old["status"], old.get("missed", False)),
                f"No status or missed-flag change for {fid}",
            )
            known[fid] = (known[fid][0], dict(item, date=day))
        return
    phase = rid[:2]
    require(rid not in rounds, f"Duplicate review ID {rid}")
    choice(event["review_type"], {"initial", "re-review"}, "review_type")
    text(event["version"], "version")
    previous = event.get("previous")
    if event["review_type"] == "re-review":
        check_id(previous, phase + "-")
        require(previous in rounds and rounds[previous]["date"] <= day, "Previous review missing or dated after this review")
    else:
        require("previous" not in event, "Omit previous for an initial review")
    require(isinstance(event["groups"], list) and event["groups"], "Provide at least one review group")
    allowed = active_rules(phase) if current else None
    added, retested, covered = {}, set(), set()
    for group in event["groups"]:
        fields(
            group,
            "scope author author_effort reviewer reviewer_model reviewer_effort outcome "
            + ("checks" if legacy else "checked_rules"),
            "note findings rechecks",
        )
        for key in ("scope", "author", "reviewer", "reviewer_model"):
            text(group[key], key)
        for key in ("author_effort", "reviewer_effort"):
            choice(group[key], EFFORTS, key)
        choice(group["outcome"], {"passed", "changes_required", "pending"}, "outcome")
        if legacy:
            checks = group["checks"]
            require(isinstance(checks, dict), "checks must be a mapping")
            for rule, state in checks.items():
                check_id(rule, "R")
                choice(state, CHECKS, rule)
                key = (group["scope"], rule)
                if state == "carried_forward":
                    require(previous and key in rounds[previous]["covered"], "No basis for carrying this check forward")
                if state in {"checked", "carried_forward"}:
                    covered.add(key)
            if not checks or {"not_checked", "insufficient_evidence"} & set(checks.values()):
                text(group.get("note"), "note")
        else:
            for rule in rule_list(group["checked_rules"]):
                if current:
                    require(rule in allowed, f"Rule is inactive or absent in this phase: {rule}")
                    require(group["author"] not in allowed[rule], f"{rule} is disabled for this author model")
        if "note" in group:
            text(group["note"], "note")
        for key in ("findings", "rechecks"):
            require(isinstance(group.get(key, []), list), f"{key} must be an array")
        for item in group.get("findings", []):
            register([item], day, added, rid, legacy_code=legacy and phase == "CR")
            require(item["id"] not in known, f"Duplicate finding ID {item['id']}")
            if legacy:
                require(
                    all(checks.get(rule) == "checked" for rule in item["rules"]), "Invalid legacy rule association"
                )
        for item in group.get("rechecks", []):
            fields(item, "id result evidence", "failures")
            fid = item["id"]
            check_id(fid, "F")
            require(
                fid in known
                and fid not in retested
                and (not legacy or (previous and known[fid][0] and known[fid][0][:2] == phase)),
                f"Recheck {fid} must refer to a prior finding in this batch and occur once per round",
            )
            require(known[fid][1]["date"] <= day, f"Recheck for {fid} predates the finding or its latest update")
            require(known[fid][1]["status"] != "false_positive", f"{fid} is a false positive")
            retested.add(fid)
            choice(item["result"], RESULTS, "result")
            text(item["evidence"], "evidence")
            if phase == "CR" or "failures" in item:
                count = item.get("failures")
                require(type(count) is int and count >= 0, "failures must be a nonnegative integer")
                if current and phase == "CR" and count >= 2:
                    require(
                        event["intervention"],
                        f"{fid} failures={count}. Verify the count, set intervention=true and provide a reason",
                    )
                require(item["result"] != "resolved" or count == 0, "Set failures to zero when resolved")
        if group["outcome"] == "passed":
            require(
                not any(f["status"] != "false_positive" for f in group.get("findings", []))
                and all(r["result"] == "resolved" for r in group.get("rechecks", [])),
                "A group with pending or unresolved findings cannot pass",
            )
    rounds[rid] = {"date": day, "covered": covered}
    known.update(added)


def check_status(item):
    choice(item["status"], STATUS, "status")
    text(item["evidence"], "evidence")
    require(
        type(item.get("missed", False)) is bool
        and (not item.get("missed") or item["status"] == "confirmed"),
        "Only confirmed findings can be marked as missed",
    )


def encode(event):
    data = json.dumps(event, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return (
        MARK
        + data.replace("<", r"\u003c").replace(">", r"\u003e").replace("--", r"\u002d\u002d")
        + " -->"
    )


def render(e):
    if "groups" in e:
        rid = e["review_id"]
        title = f"Independent {PHASES[rid[:2]].lower()} review {rid}"
    else:
        title = "New findings" if "findings" in e else "Finding updates"
    lines = [f"## {title} · {e['date']}", ""]
    if "groups" in e:
        prior = ", follows " + e["previous"] if "previous" in e else ""
        lines.append(f"{e['review_type']}{prior} · {e['version']}")
    if "findings" in e:
        lines.append(f"Author · {e['author']} · {e['version']}")
    for g in e.get("groups", [e] if "findings" in e else []):
        if "scope" in g:
            lines += [
                "",
                f"### {g['scope']} · {g['outcome']}",
                "",
                f"- Author · {g['author']} ({g['author_effort']})",
                f"- Reviewer · {g['reviewer']} · {g['reviewer_model']} ({g['reviewer_effort']})",
                "- Rules checked · " + (", ".join(g["checked_rules"]) or "none"),
            ]
        if "note" in g:
            lines.append("- Note · " + g["note"])
        for f in g.get("findings", []):
            lines += [
                "",
                f"#### {f['id']} · {f['description']}",
                "",
                f"- Related rules · {', '.join(f['rules']) or 'none'}",
                "- Status · " + f["status"] + (" · missed" if f.get("missed") else ""),
            ]
            if "severity" in f:
                lines.append("- Severity · " + f["severity"])
            lines.append("- Evidence · " + f["evidence"])
        if g.get("rechecks"):
            lines += ["", "#### Rechecks", ""]
        for f in g.get("rechecks", []):
            tries = f" · Consecutive failed fixes = {f['failures']}" if "failures" in f else ""
            lines.append(f"- {f['id']} · {f['result']}{tries} · {f['evidence']}")
    for f in e.get("updates", []):
        lines.append(
            f"- {f['id']} · {f['status']}"
            + (" · missed" if f.get("missed") else "")
            + " · "
            + f["evidence"]
        )
    lines += ["", "Human intervention · " + ("yes" if e["intervention"] else "no")]
    if "reason" in e:
        lines.append("Reason · " + e["reason"])
    human = "\n".join(lines).replace("<!--", "&lt;!--")
    return human + "\n\n" + encode(e) + "\n"


def append(report, event, dry_run=False):
    require(report.name == "STAGE_REPORT.md", "Specify STAGE_REPORT.md in the batch directory")
    require(not report.is_symlink(), "Refusing to write through a symbolic link")
    lock = report.with_name(".record_review.lock")
    with lock.open("xb"):
        pass
    try:
        raw = report.read_bytes() if report.exists() else b""
        rounds, known = {}, {}
        for n, line in enumerate(raw.decode("utf-8-sig").splitlines(), 1):
            if line.lstrip().startswith("<!-- review:"):
                marker = LEGACY if line.startswith(LEGACY) else MARK
                require(
                    line.startswith(marker) and line.endswith(" -->"),
                    f"Malformed review record or unknown version on line {n}",
                )
                obj = json.loads(line[len(marker) : -4], object_pairs_hook=unique)
                normalize_history(obj, marker == LEGACY)
                validate(obj, rounds, known, current=False, legacy=marker == LEGACY)
        validate(event, rounds, known)
        newline = "\r\n" if b"\r\n" in raw else "\n"
        prefix = "" if not raw else "\n" if raw.endswith(b"\n") else "\n\n"
        payload = (prefix + render(event)).replace("\n", newline).encode("utf-8")
        if dry_run:
            sys.stdout.buffer.write(payload)
            return
        with report.open("r+b" if report.exists() else "xb") as stream:
            require(stream.seek(0, 2) == len(raw), "Report changed concurrently. Read it again before retrying")
            try:
                stream.write(payload)
                stream.flush()
                os.fsync(stream.fileno())
            except OSError:
                stream.truncate(len(raw))
                raise
    finally:
        lock.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="path to STAGE_REPORT.md")
    parser.add_argument("--input", type=Path, help="one UTF-8 JSON event (default: stdin)")
    parser.add_argument("--dry-run", action="store_true", help="preview without appending")
    args = parser.parse_args()
    try:
        data = args.input.read_bytes() if args.input else sys.stdin.buffer.read()
        event = json.loads(data.decode("utf-8-sig"), object_pairs_hook=unique)
        append(args.report, event, args.dry_run)
    except (ValueError, TypeError, OSError) as exc:
        parser.exit(1, f"record_review: {exc}\n")
    if not args.dry_run:
        print(
            "OK",
            event.get("review_id")
            or ",".join(item["id"] for item in (event.get("findings") or event["updates"])),
        )


if __name__ == "__main__":
    main()
