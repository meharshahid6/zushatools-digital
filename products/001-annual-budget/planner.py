"""ZushaTools annual planner. Python 3 + XlsxWriter 3.3.5.
KPI box, hidden grid and budget/actual labels adapted from buildDashboard
https://github.com/muhammad-s44/budget-planner/blob/69729ffce5863f8dd1b1313186eb0d786db26cc9/src/Code.gs
Reworked as four native Sheets tabs with ledger and payday calculations.
MIT License

Copyright (c) 2026 Haseeb Siddiqui

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

"""
import xlsxwriter as x
from datetime import datetime as dt
from xlsxwriter.utility import xl_col_to_name as col
INK='#142E2C';TEAL='#006D63';LIME='#D7F56B';IV='#F8F6EF';WHITE='#FFFFFF';GRAY='#526662';MINT='#E3F4EF'
money='#,##0.00;[Red](#,##0.00);0.00'
date='dd mmm yyyy'
S="'Start Here'!$B$"
def build(demo):
 w=x.Workbook('Demo.xlsx' if demo else 'Planner.xlsx')
 w.set_properties({'author':'ZushaTools','title':'Annual Budget Planner'})
 def fmt(bg=WHITE,fg=INK,bold=False,sz=10,align='left',num=None,**kw):
  d=dict(bg_color=bg,font_color=fg,bold=bold,font_size=sz,font_name='Arial',valign='vcenter',align=align,indent=int(align!='center'),**kw)
  if num:d['num_format']=num
  return w.add_format(d)
 band=fmt(MINT,TEAL,True,10);title=fmt(IV,INK,True,19);hint=fmt(IV,GRAY);head=fmt(MINT,INK,True);sub=fmt(MINT,TEAL,True)
 lab=fmt(IV,INK,True);txt=fmt();dark=fmt(IV,TEAL,True,10,'center');light=fmt(LIME,INK,True,10,'center')
 amount=fmt(IV,INK,True,10,'right',money);result=fmt(LIME,INK,True,13,'right',money)
 ymd=fmt(IV,INK,False,10,'left',date);warning=fmt('#FCE7DF','#873E20',True);ok=fmt(IV,TEAL,True)
 entry,amt,day=[fmt(MINT,TEAL,False,10,'left' if n!=money else 'right',n,bottom=1,bottom_color=WHITE,locked=False)for n in [None,money,date]]
 label=fmt(MINT,INK,True,10,'center')
 def merge(s,a,v,f):
  s.merge_range(a,v,f)
 def row(s,r,vs,f):
  for i,v in enumerate(vs):s.write(r-1,i,v,f)
 def page(n,number,t,desc,widths,freeze):
  s=w.add_worksheet(n);s.hide_gridlines(2);s.set_tab_color(TEAL if number<3 else INK);s.set_default_row(23)
  for i,z in enumerate(widths):s.set_column(i,i,z)
  end=col(len(widths)-1)
  for r,h,v,f in [(1,24,'Z U S H A T O O L S      /      '+('DEMO DATA' if demo else 'ANNUAL BUDGET')+'      /      0'+str(number),band),(2,40,t,title),(3,26,desc,hint)]:
   s.set_row(r-1,h);merge(s,f'A{r}:{end}{r}',v,f)
  s.freeze_panes(freeze,0);s.set_zoom(90);s.set_landscape();s.fit_to_pages(1,0);s.set_margins(.25,.25,.4,.4)
  s.set_footer('&LZushaTools    /    Clarity in every click.&R&P')
  return s
 a=page('Start Here',1,'Start here   /   Annual budget planner','Step 1    Enter your dates and balance in column B. Mint cells are for typing. Totals update automatically.',[30,21,80],3)
 b=page('Dashboard',2,'Annual budget planner','Estimates use only posted entries through your selected date. Check the status below before spending.',[18]*8,3)
 t=page('Transactions',3,'Transaction journal','Start with A–D. Example: 15 Jan 2027  /  Expense  /  Food  /  50. Use a positive amount. Column J checks each row.',[18,16,21,16,18,18,16,16,28,23],5)
 p=page('Plan',4,'Plan the next 12 months','Enter monthly targets in mint. Actual totals include posted activity through your as-of date. Enter bills below, starting at row 22.',[18,21,18,18,18,18,18,23],5)
 d=lambda k:dt(2027,1,k)
 row(a,4,['01   Set up','Your input','How it works'],head)
 fields=[
 ('Currency','USD',entry,'USD, GBP, EUR, CAD, AUD or NZD. Labels only, no currency conversion.'),
 ('Start date',d(1),day,'Use the first day of any month, such as 1 Jan 2027.'),
 ('Opening balance',800,amt,'Cash just before your start date. Do not enter it again as income.'),
 ('Check balance on',d(15),day,'Include transactions through this date. Later entries wait.'),
 ('Next income date',d(30),day,'When will you next receive money? Leave blank for annual totals only.'),
 ('Essentials left',500,amt,'Food and travel still to pay before your next income. Exclude bills.'),
 ('Savings reserve',300,amt,'Money still inside your balance that you want to keep untouched.'),
 ('Safety buffer',200,amt,'Extra cash to protect. Never count the same reserve twice.')]
 for r,(key,v,f,desc) in enumerate(fields,5):
  a.write('A'+str(r),key,lab);a.write('B'+str(r),v if demo or r==5 else None,f);a.write('C'+str(r),desc,txt)
 a.data_validation('B5',dict(validate='list',source=['USD','GBP','EUR','CAD','AUD','NZD']))
 def positive(s,area,minimum=0):s.data_validation(area,dict(validate='decimal',criteria='>=',value=minimum))
 positive(a,'B10:B12');positive(p,'B6:C17');positive(p,'E22:E221',.01);positive(t,'D6:D5005',.01)
 for sh,area in [(a,'B6'),(a,'B8:B9'),(t,'A6:A5005'),(p,'C22:D221')]:
  sh.data_validation(area,dict(validate='date',criteria='between',minimum=dt(1901,1,1),maximum=dt(9999,12,31),
     input_title='Choose a date',input_message='Example: 15 Jan 2027. Use a calendar where available.',error_title='Check the date',error_message='Enter a valid date, such as 15 Jan 2027.'))
 a.write('A13' ,'Setup status',lab);a.write('B13','=IFERROR(IF(AND(OR(B5="USD",B5="GBP",B5="EUR",B5="CAD",B5="AUD",B5="NZD"),COUNT(B6:B8)=3,B6>=DATE(1901,1,1),B6=INT(B6),B8=INT(B8),DAY(B6)=1,B8>=B6,B8<EDATE(B6,12),OR(B9="",AND(ISNUMBER(B9),B9=INT(B9),B9>=B8)),MIN(B10:B12)>=0,COUNT(B10:B12)=COUNTA(B10:B12)),"Ready","Check inputs"),"Check inputs")',ok)
 a.write('C13','Start date, opening balance and check date are required. Blank reserves = 0.',hint)
 for r,tx in enumerate(['02   Plan   /   Set a monthly target','In Plan, type your expected income in B6 and spending limit in C6. Add bills from row 22. Give each bill its own ID, such as RENT01.','03   Transactions   /   Try one expense','In the first empty row, enter a date in your year, choose Expense and Food, then enter 50. For a bill payment, add its ID in G.','04   Dashboard   /   See what changed','Check for Posted in column J. A new 50 expense lowers current balance by 50. You never need to run a formula.','05   Start a new year','Save this year. Open a fresh blank copy and enter your closing cash as the opening balance. Carry over unpaid bills.'],15):merge(a,f'A{r}:C{r}',tx,sub if r%2 else txt)
 merge(a,'A24:C24','Keep a backup. Paste values only into mint cells. No bank connection or automatic payments.   •   Clarity in every click.',hint)
 a.print_area('A1:C24')
 row(t,5,['Date','Type','Category','Amount','Account','To account','Bill ID','Entry ID','Notes','Status'],head)
 row(t,4,['Required']*4+['For transfers','For transfers','For payments','Optional ID','Optional','Auto'],hint)
 t.data_validation('B6:B5005',dict(validate='list',source=['Income','Expense','Transfer']))
 t.data_validation('C6:C5005',dict(validate='list',source=['Pay','Housing','Food','Utilities','Transport','Health','Debt','Savings','Leisure','Subscriptions','Transfer','Other'],show_error=False))
 sample=[[d(2),'Income','Pay',2300,'Current',None,None,'PAY01','Net deposit'],[d(4),'Expense','Food',210,'Current',None,None,'TX02','Groceries'],[d(6),'Expense','Transport',90,'Current',None,None,'TX03','Train'],[d(9),'Expense','Housing',100,'Current',None,'RENT01','TX04','Part payment'],[d(11),'Expense','Utilities',140,'Current',None,'POWER01','TX05','Electricity'],[d(12),'Expense','Leisure',60,'Current',None,None,'TX06','Books'],[d(13),'Transfer','Transfer',200,'Current','Savings',None,'TX07','Internal move']]
 def invalid_id(cell):
  # Do not pass patterns or comparison operators through to SUMIFS.
  stripped=f'UPPER({cell})'
  for ch in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_':
   stripped=f'SUBSTITUTE({stripped},"{ch}","")'
  return f'OR(LEN({cell})>32,{stripped}<>"")'
 def cases(checks,default):
  for condition,v in reversed(checks):default=f'IF({condition},"{v}",{default})'
  return '='+default
 for i in range(6,5006):
  for j,f in enumerate([day,entry,entry,amt,entry,entry,entry,entry,entry]):t.write(i-1,j,sample[i-6][j] if demo and i<13 else None,f)
  checks=[(f'COUNTA(A{i}:I{i})=0',''),(f'OR(COUNT(A{i},D{i})<>2,D{i}<=0,C{i}="",AND(B{i}<>"Income",B{i}<>"Expense",B{i}<>"Transfer"))','Check fields'),(f'OR(A{i}<{S}6,A{i}>=EDATE({S}6,12))','Outside year'),(f'AND(B{i}="Transfer",OR(E{i}="",F{i}="",E{i}=F{i}))','Check transfer'),(f'AND(G{i}<>"",OR({invalid_id(f"G{i}")},B{i}<>"Expense",COUNTIF(Plan!$A$22:$A$221,G{i})<>1))','Check Bill ID'),(f'AND(H{i}<>"",COUNTIF(H$6:H$5005,H{i})>1)','Duplicate ID'),(f'A{i}>{S}8','Future')]
  t.write(f'J{i}',cases(checks,'"Posted"'),ok)
 t.autofilter('A5:J5005');t.repeat_rows(0,4);t.print_area('A1:J35')
 row(p,4,['Annual plan','Targets','Targets','Recorded','Recorded','Target − actual','In − out','Running cash'],hint)
 row(p,5,['Month','Income','Spending','Income','Spending','Room left','Net','Cash balance'],head)
 def tr(c):return 'Transactions!$'+c+'$6:$'+c+'$5005'
 def total(typ,extra=''):return f'SUMIFS({tr("D")},{tr("J")},"Posted",{tr("B")},"{typ}"{extra})'
 for i in range(6,18):
  p.write(f'A{i}',f'=IF({S}6="","",EDATE({S}6,{i-6}))',ymd)
  for c,v in [('B',4600),('C',3400 if i%3 else 3600)]:p.write(c+str(i),v if demo else None,amt)
  extra=f',{tr("A")},">="&A{i},{tr("A")},"<"&EDATE(A{i},1)'
  for c,v in [('D',total('Income',extra)),('E',total('Expense',extra)),('F',f'IF(C{i}="","",C{i}-E{i})'),('G',f'D{i}-E{i}'),('H',f'{S}7+SUM(G$6:G{i})')]:p.write(c+str(i),f'=IF(OR(A{i}="",A{i}>{S}8),"",{v})',amount)
 p.write('A18','Year / YTD',head)
 for c in 'BCDEFG':p.write(c+'18',f'=SUM({c}6:{c}17)' if c!='F' else '=IF(COUNT(C6:C17)=12,C18-E18,"")',amount)
 p.write('H18',f'=IF({S}7="","",{S}7+G18)',result)
 merge(p,'A19:H19','Bills   /   Enter one row per occurrence. Link payments by Bill ID. Check debit means the scheduled date passed. Confirm payment before the due date.',sub)
 merge(p,'A20:H20','Row 18 shows annual targets, actuals to date and annual budget remaining in F18. Bill IDs: 1–32 letters, digits, - or _.',hint)
 row(p,21,['Bill ID','Bill name','Due date','Debit date','Bill amount','Paid','Outstanding','Status'],head)
 bills=[['RENT01','Rent',d(22),d(21),1000],['POWER01','Electricity',d(12),None,140],['INS01','Insurance',dt(2027,2,4),None,160]]
 p.set_column('I:I',12,None,{'hidden':True})
 for i in range(22,222):
  for j,f in enumerate([entry,entry,day,day,amt]):p.write(i-1,j,bills[i-22][j] if demo and i<=24 else None,f)
  extra=f',{tr("G")},A{i}'
  paid=total("Expense",extra)
  p.write(f'F{i}',f'=IF(OR(A{i}="",{invalid_id(f"A{i}")}),"",{paid})',amount)
  # Separate from editable data and displayed bill status. A missing check also fails closed.
  p.write(f'I{i}',f'=IFERROR(IF(AND(_xlfn.ISFORMULA(F{i}),_xlfn.ISFORMULA(G{i}),_xlfn.ISFORMULA(H{i}),IF(OR(A{i}="",H{i}="Check fields"),TRUE(),AND(F{i}={paid},G{i}=MAX(0,E{i}-F{i})))),1,0),0)',ok)
  p.write(f'G{i}',f'=IF(OR(A{i}="",E{i}=""),"",MAX(0,E{i}-F{i}))',amount)
  p.write(f'H{i}',cases([(f'NOT(AND(_xlfn.ISFORMULA(F{i}),_xlfn.ISFORMULA(G{i})))','Restore formula'),(f'COUNTA(A{i}:E{i})=0',''),(f'OR({invalid_id(f"A{i}")},A{i}="",B{i}="",COUNT(C{i},E{i})<>2,AND(D{i}<>"",NOT(ISNUMBER(D{i}))),E{i}<=0)','Check fields'),(f'COUNTIF(A$22:A$221,A{i})>1','Duplicate ID'),(f'F{i}>E{i}','Overpaid'),(f'G{i}=0','Paid'),(f'C{i}<{S}8','Overdue'),(f'AND(ISNUMBER(D{i}),D{i}<{S}8)','Check debit'),(f'MIN(C{i}:D{i})<={S}9','Reserved')],'"Later"'),ok)
 p.print_area('A1:H38')
 # Input styles are unlocked. Recheck after conversion to native Sheets.
 for sh in (a,b,t,p):sh.protect('',{'autofilter':True})
 for s,area,vals in [(t,'J6:J5005',['Check fields','Outside year','Check transfer','Check Bill ID','Duplicate ID']),(p,'H22:H221',['Check fields','Duplicate ID','Overpaid','Overdue','Check debit','Restore formula'])]:
  for val in vals:s.conditional_format(area,dict(type='cell',criteria='==',value='"'+val+'"',format=warning))
 merge(b,'A4:D4',f'=IF({S}13="Ready","As of "&TEXT({S}8,"dd mmm yyyy")&"    /    "&{S}5,"Complete Start Here")',dark)
 merge(b,'E4:H4',f'=IF({S}13="Ready","Next income   "&IF({S}9="","Optional",TEXT({S}9,"dd mmm yyyy")),"Waiting for setup")',dark)
 kpi=fmt(IV,INK,True,21,'center',money);hero=fmt(TEAL,LIME,True,21,'center',money)
 b.set_row(5,42)
 for j,(k,v) in enumerate([('Current balance','Plan!H18'),('Bills before next income','D10'),('Left to spend','H12'),('Daily estimate',f'IF({S}9>{S}8,ROUNDDOWN(MAX(0,H12)/({S}9-{S}8),2),"Due today")')]):
  if j:v=f'IF({S}9="","—",{v})'
  start,end=col(j*2),col(j*2+1)
  merge(b,start+'5:'+end+'5',k,light if j==2 else label)
  merge(b,start+'6:'+end+'6',f'=IF(OR({S}13<>"Ready",D13+H13>0),"—",{v})',hero if j==2 else kpi)
 merge(b,'A7:D7','01    Cash movement   /   Year to date',sub);merge(b,'E7:H7','02    Cash set aside   /   Until next income',sub)
 left=[('Income to date','Plan!D18'),('Expenses to date','Plan!E18'),('Bills to cover','SUMIF(Plan!H22:H221,"Check debit",Plan!G22:G221)+SUMIF(Plan!H22:H221,"Overdue",Plan!G22:G221)+SUMIF(Plan!H22:H221,"Reserved",Plan!G22:G221)'),('Overdue bills included','COUNTIF(Plan!H22:H221,"Overdue")'),('Days to next income',f'MAX(0,{S}9-{S}8)'),('Transactions to review','+'.join(f'COUNTIF(Transactions!J6:J5005,"{v}")' for v in ['Check fields','Outside year','Check transfer','Check Bill ID','Duplicate ID']))]
 right=[('Essentials left',S+'10+0'),('Savings reserve',S+'11+0'),('Safety buffer',S+'12+0'),('Total set aside incl. bills','SUM(H8:H10)+D10'),('Cash less commitments','Plan!H18-H11'),('Bills to review','COUNTIF(Plan!H22:H221,"Check fields")+COUNTIF(Plan!H22:H221,"Duplicate ID")+COUNTIF(Plan!H22:H221,"Overpaid")+200-COUNTIF(Plan!I22:I221,1)')]
 count=fmt(IV,INK,True,11,'right','0')
 for block,key,items in [('A{}:C{}','D',left),('E{}:G{}','H',right)]:
  for i,(k,v) in enumerate(items,8):
   merge(b,block.format(i,i),k,lab)
   if (key=='D' and i in (10,12)) or (key=='H' and i in (11,12)):v=f'IF({S}9="","",{v})'
   if key=="H" and i in (11,12):v=f'IF(D13+H13>0,"",{v})'
   b.write(key+str(i),'='+v if i==13 else f'=IF({S}13="Ready",{v},"")',count if i==13 or key=='D' and i in (11,12) else amount)
 merge(b,'A14:H14',f'=IF({S}13<>"Ready","Start Here   /   Check your dates and opening cash.",IF(COUNTIF(Plan!I22:I221,1)<>200,"Formula replaced in Plan. Undo the edit or restore a previous version.",IF(D13+H13>0,"Review flagged rows in Transactions and Plan before relying on any totals.",IF({S}9="","Annual view   /   Add your next income date in Start Here B9 for spending estimates.",IF(H12<0,"Shortfall   /   Your commitments exceed posted cash. Review unpaid bills and reserves.",IF(D12=0,"Income due today   /   Confirm the deposit before advancing your date.",IF(D11>0,"Check overdue bills in Plan. They are included in your reserve.",IF(COUNTIF(Plan!H22:H221,"Check debit")>0,"Check debit   /   Confirm the scheduled payment in Plan. The bill is still reserved.","Up to date   /   All entered rows passed basic checks. Confirm your bank balance."))))))))',dark)
 merge(b,'A15:H15','Negative values in parentheses indicate a shortfall. Transfers between included accounts are excluded. See Plan for monthly detail.',hint)
 for j,series in enumerate([[('Target','C',TEAL),('Posted','E','#89AF28')],[('Income','D',TEAL),('Expenses','E','#89AF28')]]):
  chart=w.add_chart({'type':'column'})
  for n,k,c in series:
   chart.add_series({'name':n,'categories':'=Plan!$A$6:$A$17','values':f'=Plan!${k}$6:${k}$17','fill':{'color':c},'border':{'none':True}})
  chart.set_title({'name':['Spending vs target','Income and expenses'][j],'name_font':{'size':13,'color':INK}})
  chart.set_x_axis({'num_format':'mmm','num_font':{'size':8}})
  chart.set_y_axis({'num_format':'#,##0','num_font':{'size':9}})
  chart.set_legend({'position':'bottom'});chart.set_size({'width':496,'height':295})
  b.insert_chart('E16' if j else 'A16',chart)
 merge(b,'A27:H27','03    Spending by category   /   Year to date     •     Custom categories appear in Other',sub)
 merge(b,'A28:B28','Category',head)
 b.write('C28','Spent to date',head)
 b.write('D28','Share',head)
 pct=fmt(WHITE,TEAL,True,10,'right','0.0%')
 for i,name in enumerate(['Housing','Food','Utilities','Transport','Health','Debt','Savings','Leisure','Subscriptions','Other'],29):
  merge(b,f'A{i}:B{i}',name,lab)
  value=total('Expense',f',{tr("C")},A{i}') if i<38 else 'MAX(0,ROUND(D9-SUM(C29:C37),2))'
  b.write(f'C{i}',f'=IF({S}13="Ready",{value},0)',amount)
  b.write(f'D{i}',f'=IFERROR(C{i}/$C$39,0)',pct)
 merge(b,'A39:B39','Total posted spending',head)
 b.write('C39','=SUM(C29:C38)',amount)
 b.write('D39','=SUM(D29:D38)',pct)
 bar=w.add_chart({'type':'bar'})
 bar.add_series({'categories':'=Dashboard!$A$29:$A$38','values':'=Dashboard!$C$29:$C$38','fill':{'color':TEAL},'border':{'none':True}})
 bar.set_title({'name':'Spending by category','name_font':{'color':INK,'size':13}})
 bar.set_legend({'none':True})
 bar.set_size({'width':496,'height':326})
 bar.set_y_axis({'reverse':True,'num_font':{'size':9}})
 bar.set_x_axis({'num_format':'#,##0','num_font':{'size':9}})
 b.insert_chart('E28',bar)
 b.print_area('A1:H39')
 b.set_paper(8)
 b.fit_to_pages(1,1)
 # Cached examples from the owner's V2.2 package for non-calculating viewers.
 # Excel recalculates on open. Regenerate snapshots if example inputs change.
 from pathlib import Path
 import json
 cache=json.loads(Path(__file__).with_name('example_values.json').read_text(encoding='utf8'))['Demo' if demo else 'Planner']
 for sheet in (a,b,t,p):
  for r,items in sheet.table.items():
   for j,cell in items.items():
    if hasattr(cell,'formula'):
     key=sheet.name+'!'+col(j)+str(r+1)
     items[j]=cell._replace(value=1 if sheet is p and j==8 else cache.get(key,''))
 w.close()
for demo in [True,False]:build(demo)

