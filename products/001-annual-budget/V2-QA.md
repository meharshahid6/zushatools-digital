# Setup and entry • 15 Dec 2026

Adapted the existing MIT-attributed generator at dd4736d, retaining original notice and XlsxWriter 3.3.5. See RESEARCH.md for alternatives. Native date validation and protection keep the import workbook macro-free. No new buyer dependencies. Duplicate entry checks now flag both occurrences. Light theme, plain labels, example and optional next income follow the approved design direction. Workbook tabs are not HTML controls.

Run python test_metadata.py from this directory. Independent QA found 14 failures on the baseline and 14 passes on the revised blank and demo XLSX files. Checks include all formula styles, protection on four sheets, sample editable inputs and all six date fields. Offline draft guard 3/3 passed.

Full demo tested in the installed JS artifact-tool spreadsheet engine after rewriting the existing input values to force recalculation. LibreOffice exited 137 even during separate conversion attempts. Never rely on initial cached zeros.

|Action|Balance|Bills|Remaining|Daily|
|---|---:|---:|---:|---:|
|Original demo|2500|900|600|40|
|Clear Start Here B9|2500|—|—|—|
|Set B9 to B8|2500|0|1500|Due today|
|Restore B9 and add 50 Food expense dated B8 on row 13|2450|900|550|36.66|

No native UI verdict. Repeat after private import. Verify date picker, invalid paste, lock survival, formula corruption recovery, duplicate IDs, scheduled bills, wildcards and novice walkthrough per AUDIT.md. Issues 4–8 remain open. No Excel compatibility or release claim.

## Native en_US Sheets import • 15 Dec 2026 • bill revision following 2be798e

Reused same generator, dependencies and license. Coordinator reproduced RENT* as Posted, premature overdue and 1500 after replacing F22 on a synthetic baseline. Independent source reviewer identified missing H22 and =1000 bypasses in first patch. Added ID screening, due-date distinction, reserve inclusion and independent hidden I22:I221 checks. Run python test_metadata.py. 10 new assertions failed on baseline, 24/24 total passed after fix. Draft guard 3/3.

Fresh full Demo.xlsx native import, connector writes and reads, no manual UI claim. Six date fields had DATE_BETWEEN. Test sequence and observed outcomes:

- Clear Plan F22:I22, then restore with F22 set to =1000. Both suppress estimates and prompt undo.
- Restore formulas. Transactions G9 RENT* gives Check Bill ID and suppresses totals.
- Restore RENT01. Report 20 Jan 2027, due 25 Jan, debit 18 Jan. Check debit, 900 reserved, 600 left. On 26 Jan overdue with 900 reserved.
- Original dates and F22 numeric 1000 give Restore formula and unavailable estimates.
- Restore formulas, add row 13 Food expense 50 on 15 Jan. 2450 balance, 900 bills, 550 left, 36.66 daily. Clear row inputs to restore 2500/900/600/40.
- Owner only. Seven warning-only ranges added after import via connector on this private demo only. Do not claim equivalent protection on buyer imports. Guard covers tested bill edits, not every possible modification. Manual UI, device, formula recovery and buyer path still pending. Keep issues open.

## Owner review • 2026-12-15
Fresh private blank import via Drive, GBP label, July 2027 to June 2028. 500 opening + 1000 income less 50 on leap day = 1450. Later 100 expense stayed Future until June 30. July 1 2028 flagged Outside year and blocked estimates. Removing that row produced 1350 and Due today. Reset inputs, verified blank state. Six date inputs retained date rules. Added seven warning ranges to blank native QA copy only after import. Both copies verified unshared. Demo baseline rechecked. Four guide pages visually reviewed. Review archive entries checked byte-for-byte against local build. 24 structural tests and 3 draft checks passed.
Browser sign-in declined. No visual picker or warning verdict. Buyer imports cannot assume native QA warnings. Owner review ZIP only, no release clearance.

## V2.3 • owner ZIP • 2026-12-15
Adapted the existing MIT-attributed V2 build and owner-supplied V2.2 examples. Retained light styles, six currency labels, bill punctuation, three charts and populated example caches. Category totals now reconcile unlisted spending to Other. Import locally from ZIP without shared links. Keep snapshots in sync with demo input changes. Independent diff review found the custom category omission.
33 structural and cache assertions passed and 3 offline draft guard tests passed. ZIP CRC and file identity verified. Private native Sheets import of Demo showed 3 charts. RENT-01_A linked 100 paid and 900 outstanding. EUR Food +50 gave 260 Food, 650 total, 550 remaining and 36.66 daily. NZD custom expense gave 210 Food and 50 Other, unchanged total. RENT* suppressed estimates. Restored synthetic sample. Existing Drive user inputs preserved. Both private copies report 3 charts. No public links.
Native Microsoft Excel desktop not available. LibreOffice PDF rendering ran out of memory. No calendar popover or mobile verdict. ZIP SHA256 f0b33b57f912e5c43a34377894ac2545aecd0786a59b93ba21f15f9c68f333e6
