import json,sys,os
from zipfile import ZipFile,ZIP_DEFLATED
from lxml import etree as ET
from openpyxl.utils.cell import coordinate_to_tuple
from pathlib import Path
os.chdir(Path(__file__).parent)
ns='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def q(n):return ns+n
dat=json.load(open('data.json'))
with ZipFile('../Demo.xlsx') as z, ZipFile('live.xlsx','w',ZIP_DEFLATED) as out:
 for name in z.namelist():
  raw=z.read(name)
  if name.startswith('xl/worksheets/sheet') and name.endswith('xml'):
   sheet=['Start Here','Dashboard','Transactions','Plan'][int(name[-5])-1]
   rows=dat[sheet]
   doc=ET.fromstring(raw)
   root=doc.find(q('sheetData'))
   for row in list(root):
    if int(row.get('r'))>len(rows):root.remove(row);continue
    for c in row.iter(q('c')):
     f=c.find(q('f'))
     if f is None:continue
     ri,ci=coordinate_to_tuple(c.get('r'));v=c.find(q('v'))
     try: val=rows[ri-1][ci-1]
     except IndexError:val=''
     c.remove(f)
     if v is not None:c.remove(v)
     if val is None or val=='': continue
     if isinstance(val,str):
      c.set('t','inlineStr')
      ET.SubElement(ET.SubElement(c,q('is')),q('t')).text=val
     else:
      c.set('t','n')
      ET.SubElement(c,q('v')).text=str(val)
   raw=ET.tostring(doc)
  out.writestr(name,raw)
