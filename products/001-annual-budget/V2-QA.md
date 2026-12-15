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
