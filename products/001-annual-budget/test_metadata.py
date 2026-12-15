"""Adapted from verify_numbers.py. Run python test_metadata.py [planner.py] with Python 3.11+ and XlsxWriter."""
import sys, zipfile, subprocess, tempfile
from pathlib import Path
from xml.etree import ElementTree as ET
NS = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
ET.register_namespace('', NS[1:-1])
fails = []
def check(name, test, actual):
    print('PASS' if test else 'FAIL', name, actual, flush=True)
    if not test: fails.append(name)
def worksheet(z, i):
    return ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
def cell(root, address):
    return root.find(f'.//{NS}c[@r="{address}"]')
def validate(path):
    with zipfile.ZipFile(path) as z:
        for i, required in enumerate([['B6','B8','B9'],[],['A6:A5005'],['C22:D221']],1):
            root=worksheet(z,i)
            validations = [k.get('sqref') for k in root.findall('.//{*}dataValidation') if k.get('type')=='date']
            if required:
                def covered(target):
                    from xlsxwriter.utility import xl_cell_to_rowcol as rc
                    a,b = map(rc,[target.split(':')[0],target.split(':')[-1]])
                    return all(any(x<=r<=y and c<=col<=d for raw in validations for rng in raw.split() for ((x,c),(y,d)) in [list(map(rc,[rng.split(':')[0],rng.split(':')[-1]]))]) for r in range(a[0],b[0]+1) for col in range(a[1],b[1]+1))
                check(f'{path.name} dates {i}', all(map(covered,required)),validations)
            def formula(addr):
                return cell(root,addr).findtext('{*}f') or ''
            if i == 1:
                check("six currencies",all(code in formula("B13") for code in ("USD","GBP","EUR","CAD","AUD","NZD")),path.name)
            if i == 2:
                check("custom expense remainder","D9-SUM(C29:C37)" in formula("C38") and "SUM(C29:C38)" in formula("C39"),path.name)
                check("three charts",len([n for n in z.namelist() if n.startswith("xl/charts/chart") and n.endswith(".xml")])==3,path.name)
                if path.name=="Demo.xlsx":
                    figures=[float(cell(root,k).findtext('{*}v')) for k in ('A6','C6','E6','G6','C30','C39')]
                    check('cached dashboard',figures==[2500,900,600,40,210,600],figures)
            if i == 3:
                check('bill punctuation',all(token in formula('J6') for token in ['"-"','"_"']),path.name)
            if i == 2:
                check('fail closed on missing checks','I22:I221' in formula('H13') and 'H13' in formula('E6'),path.name)
                check('scheduled funds included','"Check debit"' in formula('D10'),path.name)
            if i == 3:
                check('reject payment patterns',all('SUBSTITUTE(UPPER(G' in formula(a) for a in ('J6','J5005')),path.name)
            if i == 4:
                guards=[c for c in root.findall('.//{*}c') if c.get('r').startswith('I') and 'ISFORMULA' in (c.findtext('{*}f') or '')]
                check('independent bill checks',len(guards)==200,len(guards))
                check('due versus scheduled','"Check debit"' in formula('H22') and 'MIN(C22:D22)<' not in formula('H22').split('"Overdue"')[0],path.name)
            protection=root.find('{*}sheetProtection')
            styles=ET.fromstring(z.read('xl/styles.xml')).find('{*}cellXfs')
            def unlocked(c):
                p=styles[int(c.get('s',0))].find('{*}protection')
                return p is not None and p.get('locked')=='0'
            edits=[['B5','B6','B7','B8','B9','B10','B11','B12'],[],['A6','B6','D6','A5005'],['B6','C6','C22','D22','E221']][i-1]
            exposed=[c.get('r') for c in root.findall('.//{*}c') if c.find('{*}f') is not None and unlocked(c)]
            frozen=[a for a in edits if not unlocked(cell(root,a))]
            check(f'{path.name} protected {i}',protection is not None and protection.get('sheet')=='1' and not exposed and not frozen, (len(exposed),frozen))

with tempfile.TemporaryDirectory() as work:
    wd=Path(work)
    subprocess.run([sys.executable,str(Path(sys.argv[1] if len(sys.argv)>1 else 'planner.py').resolve())],cwd=wd,check=True)
    for file in ['Planner.xlsx','Demo.xlsx']:validate(wd/file)
print('Failures:',fails)
sys.exit(bool(fails))

