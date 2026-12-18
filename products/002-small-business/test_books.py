from openpyxl import load_workbook
from pathlib import Path
for kind in ['Demo','Blank']:
 name=Path('Books-'+kind+'.xlsx')
 book=load_workbook(name,data_only=True)
 formula=load_workbook(name)
 assert len(book.sheetnames)==8
 assert all(c.data_type!='e' for s in book for row in s for c in row)
 assert formula['Overview']['F20'].value=='=SUM(F8:F19)'
 assert len(formula['Cash']._charts)==1
 assert len(formula['Ledger'].data_validations.dataValidation)>=4
 for sheet,address,value in [('Overview','B20',2880),('Overview','F20',2255),('Categories','F16',2255),('Cash','D18',1405),('Cash','F18',850),('Overview','C5',1),('Overview','D5',0)]:
  v=book[sheet][address].value
  assert v==(value if kind=='Demo' else 0),(sheet,address,v)
 if kind=='Demo':
  assert [book['Payouts']['F'+str(i)].value for i in (6,7,8)]==['Matched','Short','Awaiting']
  assert book['Invoices']['F7'].value==400
  assert book['Ledger']['H12'].value=='Add receipt'
 else:
  assert all(c.value is None for row in book['Ledger']['A6:G305'] for c in row)
 print(kind,'PASS')
