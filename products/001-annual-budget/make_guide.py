"""Build the ZIP-only Excel and Google Sheets guide using ReportLab."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from pathlib import Path
import os
for n,v in [('I','400Regular'),('B','700Bold')]:
 fm.registerFont(TTFont(n,str(Path(os.getenv('INTER_DIR','/usr/share/fonts/truetype/artifacts/inter'))/('Inter_'+v+'.ttf'))))
W,H=612,792
c=canvas.Canvas('Guide.pdf',pagesize=(W,H),pageCompression=1)
c.setTitle('Annual Budget Planner | Start here'); c.setAuthor('ZushaTools')
ink,teal,lime,ivory,slate,white,mint,rule=map(HexColor,['#142E2C','#006D63','#D7F56B','#F8F6EF','#526662','#FFFFFF','#E5F4EF','#D5DFD9'])
def box(x,y,w,h,f):
 c.setFillColor(f);c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def txt(x,y,s,size=12,font='I',f=ink,right=False):
 c.setFont(font,size);c.setFillColor(f)
 assert 0 <= x+(-1 if right else 1)*fm.stringWidth(s,font,size)<=W,(s,x)
 (c.drawRightString if right else c.drawString)(x,H-y,s)
def para(x,y,s,w=510,size=12.4,gap=17.5,f=ink,font='I',limit=3):
 lines=simpleSplit(s,font,size,w)
 assert len(lines)<=limit,(s,len(lines))
 for i,line in enumerate(lines):txt(x,y+i*gap,line,size,font,f)
def brand():
 box(46,30,34,34,ink);c.saveState();c.translate(46,H-30);c.scale(.068,-.068);c.translate(55,55);c.scale(3.25,3.25)
 for color,pts in [(ivory,[(24,24),(96,24),(96,41),(52,79),(38,65),(65,42),(24,42)]),(lime,[(24,81),(38,69),(49,81),(96,81),(96,98),(24,98)])]:
  p=c.beginPath();p.moveTo(*pts[0])
  for z in pts[1:]:p.lineTo(*z)
  p.close();c.setFillColor(color);c.drawPath(p,fill=1,stroke=0)
 c.restoreState();txt(90,53,'ZushaTools',17,'B')
def page(num,tag,title,subtitle):
 c.bookmarkPage(str(num));c.addOutlineEntry(title,str(num))
 box(0,0,W,H,ivory);brand();txt(566,51,tag,10.5,'B',teal,1)
 box(46,80,520,.85,rule);txt(46,130,title,32,'B')
 para(46,161,subtitle,515,13,18,slate,limit=2)
 box(46,737,520,.85,rule);txt(46,763,'ZushaTools   /   Annual Budget Planner',10,'B',slate)
 txt(566,763,'0%d   /   04'%num,10,'B',teal,1)
def step(y,id,title,body):
 box(46,y-18,31,26,lime);txt(53,y+0.5,id,11,'B')
 txt(89,y,title,15,'B');para(89,y+23,body,473,12.1,16.5,slate)
def tip(y,title,body):
 box(46,y,520,721-y,ink);txt(62,y+25,title,13,'B',lime);para(62,y+48,body,485,11.8,16,white)
def info(y,label,title,detail):
 box(46,y,520,75,white);box(46,y,91,75,mint);txt(57,y+27,label,11.7,'B',teal)
 txt(151,y+22,title,12.8,'B');para(151,y+43,detail,401,11.4,15,slate,limit=2)
page(1,'01   /   Getting started','Annual Budget Planner','Unzip the download on your computer. Pick Excel or Google Sheets below. Try the example on page 3 before entering your own figures.')
box(46,207,520,79,teal)
txt(61,234,'Planner.xlsx',16,'B',white);txt(61,260,'Start with your own figures',11.5,'I',white)
box(298,221,1,49,mint);txt(315,234,'Demo.xlsx',16,'B',lime);txt(315,260,'Try a worked example first',11.5,'I',white)
step(327,'01','Option A   /   Microsoft Excel','Open Demo.xlsx in desktop Excel. For your own budget, open Planner.xlsx and use Save As to keep a working copy. Keep the .xlsx format.')
step(423,'02','Option B   /   Google Sheets','Sign in at sheets.google.com and open a blank spreadsheet. Select File > Import > Upload and choose Demo.xlsx. Select Create new spreadsheet and Import data. Repeat for Planner.xlsx.')
c.linkURL('https://sheets.google.com',(143,H-453,270,H-430),relative=0,thickness=0)
step(530,'03','Protect your work','Keep the original ZIP as a backup. Excel sheet protection helps prevent accidental edits. Google Sheets may let you edit formulas after import. Paste values only into mint cells.')
tip(625,'Avoid counting the same expense twice','Keep a backup. If you spend 20 from a grocery reserve of 100, record the expense and reduce the remaining reserve in Start Here B10 to 80.')
c.showPage()
page(2,'02   /   Setup','Set up your first month','Type in the mint cells on Start Here. Totals update automatically. Check that B13 says Ready before reviewing your Dashboard.')
info(207,'B5 - B6','Currency and first month','Select USD, GBP, EUR, CAD, AUD or NZD. This label does not convert money. In B6, enter day 1 of any month.')
info(288,'B7','Opening balance','Combine the balances of all included accounts just before day one. Do not enter that amount again as income.')
info(369,'B8 - B9','Check date and next income','B8 includes activity through this date. B9 is when you next expect money. Leave B9 blank for annual totals only.')
info(450,'B10','Remaining essentials','Estimate what you still need for groceries, transport and similar costs until your next income. Exclude any bills listed on Plan.')
info(531,'B11 - B12','Savings reserve and safety buffer','Separate cash you want to save from a cushion for unexpected costs. Count each amount only once. Empty reserves count as zero.')
tip(624,'Next, open Plan','In rows 6 to 17, enter your monthly income and spending targets in columns B and C. Targets help you compare results. They do not move cash.')
c.showPage()
page(3,'03   /   Daily use','Log a bill and a payment','A bill records what you owe. A transaction records what actually moved. The Bill ID connects them, even when you pay in instalments.')
step(219,'01','Add a bill on Plan','Use rows 22 to 221. Add a unique ID, name, due date, optional debit date and full amount. Use a new ID for each bill, such as RENT01 for January and RENT02 for February.')
step(315,'02','Enter a payment on Transactions','From row 6, enter the date, Expense, category, positive amount and account. Put the matching Bill ID in column G. An optional unique ID in H helps flag duplicates. Bill IDs allow letters, digits, - and _.')
box(46,391,520,102,white)
for x,h,v in [(60,'Date','9 Jan 2027'),(165,'Type','Expense'),(266,'Amount','100.00'),(361,'Bill ID','RENT01'),(465,'Entry ID','TX04')]:
 txt(x,415,h,10.5,'B',teal);txt(x,439,v,12,'B')
box(60,450,490,.8,rule);txt(60,475,'Demo example   /   Housing   /   1,000 due less 100 paid leaves 900.',11.5,'I',slate)
step(528,'03','Try a $50 expense in Demo','In Transactions, enter 15 Jan 2027, Expense, Food and 50 in A13 to D13. Leave the rest blank. Check for Posted in J13. Dashboard should show $550 left and $36.66 per day. Clear A13 to D13 to reset.')
tip(621,'Before you check your balance','Use Income for deposits. For transfers between your own accounts, choose Transfer and fill in both accounts. Record each move once.')
c.showPage()
page(4,'04   /   Review & help','Read your dashboard','Before adding the $50 expense, open Demo to follow the example for 15 January 2027. The next income date is 30 January, leaving 15 days in the plan.')
box(46,203,520,182,white)
for i,(name,value) in enumerate([('Cash after recorded activity','$2,500'),('Unpaid bills through the next income date','- $900'),('Remaining essentials','- $500'),('Savings reserve and buffer','- $500')]):
 txt(62,226+i*25,name,12,'I');txt(550,226+i*25,value,12,'B',ink,1)
box(46,318,520,67,teal);txt(62,343,'Estimated amount left',11,'B',white);txt(62,370,'$600',19,'B',lime)
txt(307,343,'Daily amount over 15 days',11,'B',white);txt(307,370,'$40',19,'B',lime)
para(46,410,'Dashboard row 28 shows spending by category. Food rises from $210 to $260. Custom categories appear in Other. Check debit means a payment needs confirmation.',519,11.8,16,slate)
txt(46,466,'Quick fixes',17,'B')
for y,t,b in [(492,'Dates look wrong','Date checks cover Start Here B6, B8, B9, Transactions A and Plan C and D. If no calendar opens, type a date such as 15 Jan 2027.'),(546,'Totals missing','Check Start Here B13, Transactions column J and Plan column H. Add B9 to see a daily estimate.'),(600,'Formula missing','Undo the last edit or restore a backup. In Sheets, try File > Version history. Keep private details out of support messages.')]:
 txt(46,y,t,11.7,'B',teal);para(192,y,b,372,11.4,15,ink,limit=3)
tip(649,'Starting another year?','Keep the old file. Import a fresh planner and carry over your closing cash and any unpaid bills. Check the estimate against your bank records.')
c.showPage();c.save()
