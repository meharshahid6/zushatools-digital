"""Build the end-user PDF using ReportLab. Run with optional blank and demo Google copy URLs."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from pathlib import Path
import os,sys
links=sys.argv[1:]
if links and (len(links)!=2 or not all(x.startswith("https://docs.google.com/spreadsheets/") for x in links)): raise SystemExit("Expected blank and demo Google Sheets links, or no arguments.")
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
page(1,'01   /   Getting started','Annual Budget Planner','Use Google Sheets to plan the year and see how much is left until payday. For the first setup, use a computer and sign in to your Google account.')
if links:
 for i,(x,label) in enumerate([(46,'Copy the blank planner'),(312,'Copy the demo')]):
  box(x,204,254,54,teal if not i else lime);txt(x+14,236,label,13,'B',white if not i else ink)
  c.linkURL(links[i],(x,H-258,x+254,H-204),relative=0,thickness=0)
 step(304,'01','Save your own copy','Choose a button above and confirm Make a copy. If a preview opens, select File > Make a copy. Keep the demo separate from your own records.')
 step(407,'02','Prefer the downloaded files?','Extract the ZIP. In Google Sheets, open a blank sheet, select File > Import > Upload and choose Planner.xlsx. Select Create new spreadsheet, then Import data. Repeat with Demo.xlsx if needed.')
else:
 box(46,207,520,79,teal)
 txt(61,234,'Planner.xlsx',16,'B',white);txt(61,260,'Start with your own figures',11.5,'I',white)
 box(298,221,1,49,mint);txt(315,234,'Demo.xlsx',16,'B',lime);txt(315,260,'Try a worked example first',11.5,'I',white)
 step(327,'01','Extract your files','Open your downloaded ZIP and choose Extract All on Windows or double-click the ZIP on Mac. If the files came separately, skip extraction.')
 step(423,'02','Import the planner into Google Sheets','Go to sheets.google.com and open a blank spreadsheet. Choose File > Import > Upload and select Planner.xlsx. Select Create new spreadsheet and then Import data. Repeat for Demo.xlsx to explore the sample.')
 c.linkURL('https://sheets.google.com',(89,H-453,264,H-432),relative=0,thickness=0)
step(530,'03','Name your working file','Rename the blank planner for your starting year. Open Start Here and fill in the mint cells. Keep the original download so you can start fresh later.')
tip(625,'Keep your figures private','Use one personal copy per year. Check that only you have access. You enter the amounts yourself. The planner has no bank connection.')
c.showPage()
page(2,'02   /   Setup','Set up your first month','Start on the Start Here tab. The cell references below point to the mint inputs. Paste values only. Formula cells are unlocked.')
info(207,'B5 - B6','Currency and first month','Choose USD or GBP and the first day of any month. Enter all amounts in that currency. Changing the label does not convert funds.')
info(288,'B7','Opening cash','Combine the balances of all included accounts just before day one. Do not enter that amount again as income.')
info(369,'B8 - B9','As-of date and next payday','Set the day you want to check and the next date you expect income. Update these dates as time passes.')
info(450,'B10','Remaining essentials','Estimate what you still need for groceries, transport and similar costs until payday. Exclude any bills listed on Plan.')
info(531,'B11 - B12','Savings reserve and safety buffer','Separate cash you want to save from a cushion for unexpected costs. Count each amount only once. Empty reserves count as zero.')
tip(624,'Next, open Plan','In rows 6 to 17, enter your monthly income and spending targets in columns B and C. Targets help you compare results. They do not move cash.')
c.showPage()
page(3,'03   /   Daily use','Log a bill and a payment','A bill records what you owe. A transaction records what actually moved. The Bill ID connects them, even when you pay in instalments.')
step(219,'01','Add a bill on Plan','Use rows 22 to 221. Add a unique Bill ID, name, due date, optional debit date and full amount. Use a separate row and ID for each occurrence, such as RENT01 for January and RENT02 for February.')
step(315,'02','Enter a payment on Transactions','From row 6, enter the date, Expense, category, positive amount and account. Put the matching Bill ID in column G. Give each payment a unique Entry ID in H so repeats can be flagged. Use only letters and digits for IDs.')
box(46,391,520,102,white)
for x,h,v in [(60,'Date','9 Jan 2027'),(165,'Type','Expense'),(266,'Amount','100.00'),(361,'Bill ID','RENT01'),(465,'Entry ID','TX04')]:
 txt(x,415,h,10.5,'B',teal);txt(x,439,v,12,'B')
box(60,450,490,.8,rule);txt(60,475,'Demo example   /   Housing   /   1,000 due less 100 paid leaves 900.',11.5,'I',slate)
step(528,'03','Record other activity','Use Income for deposits and Expense for spending. Leave Bill ID blank for everyday entries. For transfers between included accounts, use Transfer and fill in both accounts. Record the move only once.')
tip(621,'Before you check your balance','Review flagged rows and keep your as-of date current. If you spend 20 from a grocery reserve of 100, log the expense and change remaining essentials to 80.')
c.showPage()
page(4,'04   /   Review & help','Read your dashboard','Open Demo to follow the example for 15 January 2027. The next payday is 30 January, leaving 15 days in the plan.')
box(46,203,520,182,white)
for i,(name,value) in enumerate([('Cash after recorded activity','$2,500'),('Unpaid bills through payday','- $900'),('Remaining essentials','- $500'),('Savings reserve and buffer','- $500')]):
 txt(62,226+i*25,name,12,'I');txt(550,226+i*25,value,12,'B',ink,1)
box(46,318,520,67,teal);txt(62,343,'Estimated amount left',11,'B',white);txt(62,370,'$600',19,'B',lime)
txt(307,343,'Daily amount over 15 days',11,'B',white);txt(307,370,'$40',19,'B',lime)
para(46,410,'Bills use the earlier of debit and due dates, including overdue amounts and bills on payday. Later income stays out until the as-of date reaches it.',519,11.8,16,slate)
txt(46,466,'Quick fixes',17,'B')
for y,t,b in [(492,'Dates look wrong','Check File > Settings > Locale, then re-enter affected dates using the date picker. Use the first of the month for B6.'),(546,'Totals missing','The dashboard hides estimates when rows need fixes. Check setup, duplicate IDs and payment links, then review reserves.'),(600,'Formula missing','Undo the last edit or use File > Version history. For support, send the tab and cell via Etsy Messages without private data.')]:
 txt(46,y,t,11.7,'B',teal);para(192,y,b,372,11.4,15,ink,limit=3)
tip(649,'Starting another year?','Keep the old file. Import a fresh planner and carry over your closing cash and any unpaid bills. Check the estimate against your bank records.')
c.showPage();c.save()
