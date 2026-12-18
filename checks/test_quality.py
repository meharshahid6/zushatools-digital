"""Offline tests adapted from Guard in draft_guard.py. No seller credentials."""
import unittest
import json
from quality import ROOT, holds, report, validate, archive_errors
import tempfile
from pathlib import Path
from zipfile import ZipFile
import hashlib

def baseline():
    return dict(delivery_version="new", price_cents=1299, effective_cents=1000,
                preview_verified=True, preview_tabs=["Dashboard"], ai_used_for=["images","guide"],
                disclosed_for=["images","guide"], copy_links_promised=True,
                buyer_copy_verified=True, notice_verified=True, manual_checks_pending=[])


class Learning(unittest.TestCase):
    def test_memory(self):
        rules = json.loads((ROOT/"quality/regressions.json").read_text())
        self.assertTrue(rules)
        self.assertEqual(len({r["id"] for r in rules}),len(rules))
        self.assertTrue(all(r["fix"].strip() for r in rules))
        self.assertEqual(holds("new", ["Dashboard"], baseline()), [])
        for rule in rules:
            with self.subTest(lesson=rule["id"]):
                self.assertEqual(holds("new", ["Dashboard"], {**baseline(), **rule["case"]}), [rule["code"]])

    def test_missing_and_bad_evidence(self):
        for key in baseline():
            for bad in (None, {}, 1.5):
                with self.subTest(key=key,bad=bad), self.assertRaises(ValueError):
                    holds("new", [], {**baseline(),key:bad})
        with self.assertRaises(ValueError):
            holds("new", [], {})
        self.assertIn("PRICE",holds("new",[],{**baseline(),"effective_cents":1300}))
        self.assertEqual(holds("new",["Dashboard"],{**baseline(),"copy_links_promised":False,"buyer_copy_verified":False}),[])

    def test_snapshot(self):
        report()
        record = json.loads((ROOT/"quality/001.json").read_text())
        record["archive_sha256"]="missing"
        with self.assertRaises(ValueError):
            validate(record)

    def test_evidence_dates_and_preview(self):
        from datetime import date
        from quality import overdue
        item = {"recheck_on":"2026-12-25"}
        snapshot = json.loads((ROOT/"quality/001.json").read_text())
        self.assertTrue(overdue(item, date(2027,1,1)))
        self.assertFalse(overdue(item, date(2026,12,18)))
        with self.assertRaises(ValueError):
            validate({**snapshot,"reviewed":"2099-01-01","recheck_on":"2099-01-02"})
        self.assertEqual(holds("new", ["Dashboard"], {**baseline(), "preview_tabs":[]}), ["PREVIEW"])
        self.assertEqual(holds("new", ["Dashboard"], {**baseline(), "preview_verified":False}), ["PREVIEW"])

    def test_archive(self):
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/"test.zip"
            with ZipFile(path,"w") as z:
                z.writestr("Notices.txt","MIT License")
            item=dict(files=["Notices.txt"],notice=["MIT License"],archive_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
            self.assertEqual(archive_errors(path,item),[])
            self.assertIn("NOTICE",archive_errors(path,{**item,"notice":["missing"]}))
            self.assertIn("CONTENTS",archive_errors(path,{**item,"files":["Other"]}))
            self.assertEqual(archive_errors(path,{**item,"archive_sha256":"0"*64}),["HASH"])
