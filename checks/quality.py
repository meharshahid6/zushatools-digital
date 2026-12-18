"""Extend the offline draft guard with review evidence and release comparison."""
import argparse
import hashlib
import json
import re
from datetime import date
from pathlib import Path
from zipfile import ZipFile, BadZipFile
from draft_guard import price_ok

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def strings(value):
    return (type(value) is list and all(isinstance(s, str) and s.strip() for s in value)
            and len(value) == len(set(value)))


def holds(version, tabs, seen):
    require(type(seen) is dict, "missing observations")
    for key in ("manual_checks_pending", "preview_tabs", "ai_used_for", "disclosed_for"):
        require(strings(seen.get(key)), key)
    for key in ("preview_verified", "copy_links_promised", "buyer_copy_verified", "notice_verified"):
        require(type(seen.get(key)) is bool, key)
    for key in ("price_cents", "effective_cents"):
        require(type(seen.get(key)) is int, key)
    require(isinstance(seen.get("delivery_version"), str) and seen["delivery_version"].strip(), "delivery_version")
    checks = {
        "VERSION": seen["delivery_version"] != version,
        "PREVIEW": (not seen["preview_verified"] or bool(tabs and not seen["preview_tabs"])
                    or bool(set(seen["preview_tabs"]) - set(tabs))),
        "PRICE": not price_ok(seen),
        "AI": bool(set(seen["ai_used_for"]) - set(seen["disclosed_for"])),
        "NOTICE": not seen["notice_verified"],
        "COPY": seen["copy_links_promised"] and not seen["buyer_copy_verified"],
        "MANUAL": bool(seen["manual_checks_pending"]),
    }
    return sorted(k for k, active in checks.items() if active)


def validate(item):
    for key in ("candidate", "product", "source", "archive_sha256", "reviewed", "recheck_on"):
        require(isinstance(item.get(key),str) and item[key].strip(),key)
    for key in ("files","notice","tabs","expected_holds"):
        require(strings(item.get(key)),key)
    require(item["files"] and (not item["notice"] or "Notices.txt" in item["files"]), "files")
    require(re.fullmatch("[a-f0-9]{64}",item["archive_sha256"]), "archive_sha256")
    require(re.fullmatch("[a-f0-9]{40}",item["source"]), "source")
    reviewed = date.fromisoformat(item["reviewed"])
    require(reviewed <= date.today(), "future review date")
    require(date.fromisoformat(item["recheck_on"]) > reviewed, "invalid follow-up date")
    return holds(item["candidate"],item["tabs"],item.get("observed"))


def overdue(item, today):
    return today >= date.fromisoformat(item["recheck_on"])


def archive_errors(path,item):
    # Reject unknown bytes before opening any ZIP entries.
    with path.open("rb") as stream:
        if hashlib.file_digest(stream,"sha256").hexdigest() != item["archive_sha256"]:
            return ["HASH"]
        with ZipFile(stream) as z:
            if sorted(z.namelist()) != sorted(item["files"]) or z.testzip():
                return ["CONTENTS"]
            if item["notice"]:
                body=z.read("Notices.txt").decode("utf-8")
                if any(line not in body for line in item["notice"]):
                    return ["NOTICE"]
    return []


def report(product=None, archive=None):
    registry=json.loads((ROOT/"PRODUCT-REGISTRY.json").read_text())
    rules=json.loads((ROOT/"quality/regressions.json").read_text())
    require(registry and (product is None or product in registry), "unknown product or empty register")
    known={r["code"] for r in rules}
    snapshots={p.stem for p in (ROOT/"quality").glob("*.json") if p.stem!="regressions"}
    require(snapshots <= set(registry),"unregistered product snapshot")
    pending=False
    for key in ([product] if product else sorted(registry)):
        require(re.fullmatch("[A-Za-z0-9_-]+",key),"unsafe product id")
        if key not in snapshots:
            print(key,"HOLD • add offline evidence in quality/"+key+".json")
            pending=True
            continue
        record=json.loads((ROOT/"quality"/(key+".json")).read_text())
        issues=validate(record)
        require(record["product"]==key and issues==record["expected_holds"] and set(issues)<=known,
                f"{key} unexpected review result {issues}. Review the evidence before updating expected_holds.")
        print(key,record["reviewed"],"candidate",record["candidate"],"• offline review only")
        if overdue(record, date.today()):
            print("HOLD • Recheck evidence due", record["recheck_on"])
            pending=True
        if archive:
            errors=archive_errors(archive,record)
            print("Archive",errors or "matches recorded bytes, contents and notice markers")
            pending |= bool(errors)
        for rule in rules:
            if rule["code"] in issues:
                print("HOLD",rule["id"],rule["code"],rule["fix"])
        pending |= bool(issues)
    print("Offline checks never authorize a draft or publication.")
    return pending


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--product")
    parser.add_argument("--archive",type=Path)
    parser.add_argument("--strict",action="store_true")
    args=parser.parse_args()
    if args.archive and not args.product:
        parser.error("--archive requires --product")
    try:
        pending=report(args.product,args.archive)
    except (ValueError,KeyError,OSError,BadZipFile) as exc:
        parser.error(str(exc))
    if pending and (args.strict or args.archive):
        raise SystemExit(1)
