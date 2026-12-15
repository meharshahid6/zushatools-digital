# 001 • Release candidate 15 December 2026

## Reproduce

Run python planner.py with XlsxWriter 3.3.5. Reuse the MIT dashboard helper design recorded in RESEARCH.md. Original implementation adds rolling targets, posted transaction logic, duplicate flags, partial bills and cash reserves. Include the complete MIT notice embedded in planner.py with distributions. Run python make_guide.py using ReportLab and Inter. Do not supply URLs. For listing art, refresh preview/data.json with synthetic Google Sheets values only, then run python preview/cache.py, node preview/draw.cjs and python preview/media.py using lxml, openpyxl utilities, the artifact renderer, Pillow, Inter and ffmpeg. The flattened preview is never a customer workbook.

## Actual checks
- Blank and filled files imported in native Google Sheets. Blank dashboard showed dashes. Demo Dashboard A6/C6/E6/G6 showed 2500/900/600/40. After moving payday to today, daily field showed Due today and returned to 40 after restore.
- QA-003: on Demo row 13 a second legitimate 100 expense linked to RENT01 produced 2400/800/600/40. Reusing TX04 in that row flagged Duplicate ID, outstanding rent returned to 900 and dashboard estimates were suppressed. Cleared test input and verified baseline again.
- QA-002: same-day zero divisor checked. Specific negative cash scenario, mobile device usability, locale switching, large-volume performance and independent buyer trial remain unverified. LibreOffice recalculation did not finish. Only Google Sheets is advertised. Input IDs should use letters and digits. Formula cells are unlocked.
- Annual bills entered once per occurrence. Reserve through payday inclusive. Country choice is currency label only. No bank connection. Video is a 36-second captioned slideshow.
- Offline policy guard passed 3/3. File integrity and 13 tag lengths checked. Etsy MCP refused draft write without transport Bearer authentication. No listing ID. Owner publication only.
