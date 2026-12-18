import {Workbook,SpreadsheetFile} from '@oai/artifact-tool'
import fs from 'node:fs/promises'
// Adapted P01 page, merge, row, field and dashboard styles. See Notices.txt.
const demo=!process.argv.includes('--blank'), w=Workbook.create({defaultFont:'Arial'}),ink='#142E2C',teal='#006D63',mint='#E3F4EF',lime='#D7F56B',iv='#F8F6EF',white='#FFFFFF',money='#,##0.00;[Red](#,##0.00);0.00',date='dd mmm yyyy',end=305
const R=(s,r)=>s.getRange(r), V=(s,r,v)=>R(s,r).values=[[v]], F=(s,r,v)=>R(s,r).formulas=[['='+v]], day=(m,d)=>Date.UTC(2027,m-1,d)/86400000+25569
function paint(s,r,bg=iv,fg=ink,bold=false,size=10){let f=R(s,r).format;f.fill=bg;f.font={name:'Arial',size,bold,color:fg};f.verticalAlignment='center'}
function line(s,r,t,bg=iv,fg=ink,size=10,b=true){R(s,r).merge();paint(s,r,bg,fg,b,size);V(s,r.split(':')[0],t)}
function page(n,i,title,desc,widths,count){
 let s=w.worksheets.add(n),z='ABCDEFGHI'[widths.length-1];s.showGridLines=false
 let box='A1:'+z+count;paint(s,box,white);R(s,box).format.rowHeight=24
 widths.forEach((x,j)=>R(s,'ABCDEFGHI'[j]+'1').format.columnWidth=x)
 line(s,'A1:'+z+'1','   Z U S H A T O O L S     /     '+(demo?'SAMPLE BUSINESS':'BUSINESS BOOKS')+'     /     0'+i,mint,teal)
 line(s,'A2:'+z+'2','  '+title,iv,ink,18);R(s,'A2').format.rowHeight=38
 line(s,'A3:'+z+'3','   '+desc,iv,'#526662',10,false)
 s.freezePanes.freezeRows(i==1?3:5);return s}
function head(s,r,n=5){let range='A'+n+':'+'ABCDEFGHI'[r.length-1]+n;R(s,range).values=[r];paint(s,range,teal,white,true)}
function input(s,r){paint(s,r,mint,teal)}
function num(s,r,fmt=money){R(s,r).setNumberFormat(fmt)}
function list(s,r,values){R(s,r).dataValidation={rule:{type:'list',values}}}
function valid(s,r,type='decimal',min=.01,max=999999999){s.dataValidations.add({range:r,rule:{type,operator:'between',formula1:min,formula2:max}})}
function dates(s,r){num(s,r,date);valid(s,r,'date',36526,73050)}
function rows(s,r,data){if(demo)R(s,r).values=data}
let a=page('Start',1,'Small business books','Use one copy per business. Mint cells accept entries. Leave white cells and calculated totals unchanged.',[26,23,82],24)
let b=page('Overview',2,'Profit and loss','Ledger dates set the month. Deposits and invoices do not change profit. Check flagged rows before using totals.',[21,18,17,16,18,19,19],24)
let l=page('Ledger',3,'Sales and costs','Use positive amounts. Give each line a unique ID. For a marketplace sale, use the same batch code for its sale, fee and refund.',[18,18,15,21,16,20,16,23,17],end)
let p=page('Payouts',4,'Deposit matching','Optional. Enter one row per batch. Compare the net amount in the ledger to the total received, including partial deposits.',[19,19,19,20,18,23],55)
let q=page('Invoices',5,'Unpaid invoices','Optional. Record the cumulative amount paid here. Log each sale once in Ledger. This register never adds to sales.',[18,22,18,17,17,17,22],55)
let c=page('Categories',6,'Where money goes','Use the same category spelling as the ledger. Unlisted categories are grouped under Other. Totals cover your selected year.',[27,19,19,19,19,19],19)
let cash=page('Cash',7,'Cash movement','Direct entries use ledger dates. For each batch, enter one deposit total on its bank date. See the checks below before relying on cash.',[19,20,20,19,20,20],38)
let t=page('Credits',8,'Source and licence','Dashboard styling adapted for bookkeeping. No external scripts or data connections.',[118,12],35)
head(a,['Your settings','Value','How to use this copy'])
for(let [i,k,v,h] of [[6,'Business',demo?'Willow Studio':'My business','Replace the sample name. This appears on Overview.'],[7,'Start month',day(1,1),'Enter the first day of a month. Reports cover 12 full months.'],[8,'Currency','USD','Choose USD or GBP. This changes the label only. Use one currency.'],[9,'Review date',day(3,15),'Set this date when you check which unpaid invoices are overdue.']]){V(a,'A'+i,k);V(a,'B'+i,v);V(a,'C'+i,h)}
input(a,'B6:B9');dates(a,'B7');dates(a,'B9');list(a,'B8',['USD','GBP'])
line(a,'A11:C11','   Your first entry',lime)
;['1    In Ledger, enter the date, a unique ID, type, category and amount. A 100 sale and a 6 fee need two rows.','2    Add a receipt file name for an expense or fee. Enter N/A if no receipt applies. A missing receipt still counts.','3    For the example, put both rows in batch TRY-01. Enter TRY-01 and 94 received in Payouts. The difference should be zero.','4    Open Overview. Sales less refunds, fees and expenses add 94 to profit. Check Categories for spending by type.','5    Each month, review missing receipts, compare deposits with bank records and update invoice payments.'].forEach((v,i)=>line(a,'A'+(12+i)+':C'+(12+i),'   '+v,white,ink,10,false))
line(a,'A17:C17','   6    Compare Cash with profit. Only tag lines with a batch ID if you also track the deposit in Payouts.',white,ink,10,false)
line(a,'A18:C18','   Before relying on your totals',mint,teal)
;['Use letters, digits and hyphens for IDs. Repeated IDs are excluded until corrected. A different ID will count as a new entry.','A positive payout gap means money is still due. Keep the deposit out of Ledger. Match each batch to one deposit total.','Record transactions in one consistent period. Rows outside the year stay in Ledger and are excluded from reports.','This is a management summary. It does not calculate tax, track inventory costs automatically or connect to a bank.','Capacity per copy is 300 ledger lines, 50 batches and 50 invoices. Keep a backup before importing or pasting data.'].forEach((v,i)=>line(a,'A'+(19+i)+':C'+(19+i),'   '+v,white,ink,10,false))
head(l,['Date','Line ID','Type','Category','Amount','Receipt ref','Batch ID','Check','Net amount'])
input(l,'A6:G305');dates(l,'A6:A305');valid(l,'E6:E305');num(l,'E6:E305');num(l,'I6:I305')
const types=['Sale','Refund','Fee','Expense'],cats=['Services','Products','Materials','Marketing','Software','Shipping','Office','Travel','Processing','Other']
list(l,'C6:C305',types);list(l,'D6:D305',cats)
rows(l,'A6:G14',[[day(1,4),'S-01','Sale','Products',1200,null,'P1'],[day(1,5),'F-01','Fee','Processing',45,'F01.pdf','P1'],[day(1,6),'R-01','Refund','Products',55,null,'P1'],[day(1,8),'E-01','Expense','Materials',350,'M01.pdf',null],[day(2,2),'S-02','Sale','Services',950,null,'P2'],[day(2,2),'F-02','Fee','Processing',30,'F02.pdf','P2'],[day(2,8),'E-02','Expense','Software',65,null,null],[day(3,1),'S-03','Sale','Products',730,null,'P3'],[day(3,3),'E-03','Expense','Shipping',80,'Post.pdf',null]])
const id=(x,r,last)=>'OR(LEFT('+x+r+',1)="<",LEFT('+x+r+',1)=">",LEFT('+x+r+',1)="=",ISNUMBER(FIND("*",'+x+r+')),ISNUMBER(FIND("?",'+x+r+')),ISNUMBER(FIND("~",'+x+r+')),COUNTIF($'+x+'$6:$'+x+'$'+last+','+x+r+')>1)'
const chain=(conds,otherwise)=>conds.reduceRight((z,[f,v])=>'IF('+f+',"'+v+'",'+z+')',otherwise)
let lf=[]
for(let r=6;r<=end;r++){
let check=chain([['COUNTA(A@:G@)=0',''],['OR(NOT(ISNUMBER(A@)),B@="",D@="",NOT(ISNUMBER(E@)),E@<=0)','Fix entry'],['AND(C@<>"Sale",C@<>"Fee",C@<>"Refund",C@<>"Expense")','Fix type'],[id('B',r,305),'Check ID'],['OR(LEFT(G@,1)="<",LEFT(G@,1)=">",LEFT(G@,1)="=",ISNUMBER(FIND("*",G@)),ISNUMBER(FIND("?",G@)),ISNUMBER(FIND("~",G@)))','Fix entry'],['OR(A@<Overview!$A$8,A@>=EDATE(Overview!$A$8,12))','Outside year'],['AND(OR(C@="Fee",C@="Expense"),F@="")','Add receipt']],'"OK"')
lf.push(['='+check.replaceAll('@',r),'=IF(OR(H@="OK",H@="Add receipt"),IF(C@="Sale",E@,-E@),"")'.replaceAll('@',r)])}
R(l,'H6:I305').formulas=lf
head(p,['Batch ID','Deposit date','Received','Expected','Gap','Status']);input(p,'A6:C55');dates(p,'B6:B55');valid(p,'C6:C55','decimal',0);num(p,'C6:E55')
rows(p,'A6:C8',[['P1',day(1,9),1100],['P2',day(2,7),800],['P3',null,null]])
head(q,['Invoice ID','Client','Due date','Billed','Paid to date','Balance','Status']);input(q,'A6:E55');dates(q,'C6:C55');num(q,'D6:F55');valid(q,'D6:D55');valid(q,'E6:E55','decimal',0)
rows(q,'A6:E8',[['IN-1','Oak Works',day(2,15),950,950],['IN-2','Ivy Studio',day(3,10),1130,730],['IN-3','Lake Co',day(4,1),300,0]])
const L=x=>'Ledger!$'+x+'$6:$'+x+'$305'
for(let i=6;i<=55;i++){
let write=(s,k,v)=>F(s,k+i,v.replaceAll('@',i))
write(p,'D','IF(OR(A@="",'+id('A',i,55)+'),"",SUMIF('+L('G')+',A@,'+L('I')+'))')
write(p,'E','IF(AND(ISNUMBER(D@),OR(C@="",ISNUMBER(C@))),ROUND(D@-C@,2),"")')
write(p,'F',chain([['COUNTA(A@:C@)=0',''],['OR(A@="",D@="")','Check ID'],['COUNTIF('+L('G')+',A@)=0','No ledger rows'],['COUNTIFS('+L('G')+',A@,'+L('H')+',"<>OK",'+L('H')+',"<>Add receipt")>0','Review ledger'],['C@=""','Awaiting'],['OR(NOT(ISNUMBER(C@)),C@<0)','Check deposit'],['NOT(ISNUMBER(B@))','Add date'],['E@=0','Matched'],['E@>0','Short']],'"Over"'))
write(q,'F','IF(AND(ISNUMBER(D@),D@>0,OR(E@="",ISNUMBER(E@))),ROUND(D@-E@,2),"")')
write(q,'G',chain([['COUNTA(A@:E@)=0',''],['OR(A@="",B@="",NOT(ISNUMBER(C@)),F@="",E@<0)','Fix entry'],[id('A',i,55),'Check ID'],['F@<0','Overpaid'],['F@=0','Paid'],['NOT(ISNUMBER(Start!B9))','Set review date'],['C@<Start!B9','Overdue'],['E@>0','Part paid']],'"Open"'))}
head(b,['Business','Currency','Missing receipts','Invalid lines','Outside year','Overdue invoices','Payout gaps'],4)
let count=(tag)=>'COUNTIF(Ledger!H6:H305,"'+tag+'")'
;['Start!B6','Start!B8',count('Add receipt'),['Fix entry','Check ID','Fix type'].map(count).join('+'),count('Outside year'),'COUNTIF(Invoices!G6:G55,"Overdue")','COUNTIF(Payouts!F6:F55,"Short")+COUNTIF(Payouts!F6:F55,"Over")+COUNTIF(Payouts!F6:F55,"Awaiting")'].forEach((f,i)=>F(b,'ABCDEFG'[i]+'5',f))
paint(b,'A5:G5',mint,teal,true,12)
head(b,['Month','Sales','Refunds','Fees','Expenses','Net profit','Profit to date'],7)
for(let i=8;i<20;i++){
F(b,'A'+i,i==8?'DATE(YEAR(Start!B7),MONTH(Start!B7),1)':'EDATE(A'+(i-1)+',1)')
types.forEach((k,j)=>F(b,'BCDE'[j]+i,(j?'-':'')+'SUMIFS('+L('I')+','+L('C')+',"'+k+'",'+L('A')+',">="&A'+i+','+L('A')+',"<"&EDATE(A'+i+',1))'))
F(b,'F'+i,'B'+i+'-SUM(C'+i+':E'+i+')');F(b,'G'+i,'SUM(F$8:F'+i+')');if(i%2==0)paint(b,'A'+i+':G'+i,iv)}
num(b,'A8:A19','mmm yyyy');num(b,'B8:G20');paint(b,'F8:F19',mint,teal,true);paint(b,'A20:G20',lime,ink,true,11);V(b,'A20','Year total')
for(let k of 'BCDEF')F(b,k+'20','SUM('+k+'8:'+k+'19)')
F(b,'G20','G19');line(b,'A22:G22','',iv,teal);F(b,'A22','IF(OR(NOT(ISNUMBER(Start!B7)),Start!B7<36526,Start!B8=""),"Check settings before using totals",IF(D5>0,"Review Ledger errors. Invalid entries are excluded.",IF(C5>0,"Add the missing receipts in Ledger. These costs are included.","No ledger errors found. Compare totals with your records.")))')
head(c,['Category','Sales','Refunds','Fees','Expenses','Net impact'])
cats.forEach((cat,j)=>{let i=6+j;V(c,'A'+i,cat);if(j%2==0)paint(c,'A'+i+':F'+i,iv);types.forEach((k,h)=>{let x='BCDE'[h];F(c,x+i,j==9?'Overview!'+x+'20-SUM('+x+'6:'+x+'14)':(h?'-':'')+'SUMIFS('+L('I')+','+L('C')+',"'+k+'",'+L('D')+',A'+i+')')});F(c,'F'+i,'B'+i+'-SUM(C'+i+':E'+i+')')})
paint(c,'A16:F16',lime,ink,true);V(c,'A16','Total');for(let k of 'BCDEF')F(c,k+16,'SUM('+k+'6:'+k+'15)');num(c,'B6:F16')
head(cash,['Month','Direct net','Deposits','Net cash','Profit','Profit less cash'])
for(let i=6;i<18;i++){
 F(cash,'A'+i,'Overview!A'+(i+2))
 F(cash,'B'+i,'SUMIFS('+L('I')+','+L('G')+',"",'+L('A')+',">="&A'+i+','+L('A')+',"<"&EDATE(A'+i+',1))')
 F(cash,'C'+i,['Matched','Short','Over'].map(tag=>'SUMIFS(Payouts!C6:C55,Payouts!F6:F55,"'+tag+'",Payouts!B6:B55,">="&A'+i+',Payouts!B6:B55,"<"&EDATE(A'+i+',1))').join('+'))
 F(cash,'D'+i,'B'+i+'+C'+i);F(cash,'E'+i,'Overview!F'+(i+2));F(cash,'F'+i,'E'+i+'-D'+i)
 if(i%2==0)paint(cash,'A'+i+':F'+i,iv)
}
num(cash,'A6:A17','mmm yyyy');num(cash,'B6:F18');paint(cash,'A18:F18',lime,ink,true);V(cash,'A18','Year total')
for(let k of 'BCDEF')F(cash,k+18,'SUM('+k+'6:'+k+'17)')
line(cash,'A20:F20','   Check every batch before closing the month',mint,teal)
line(cash,'A21:F21','   Only Matched, Short and Over deposits count. An empty batch ID means cash moved on the ledger date.',iv,ink,10,false)
line(cash,'A22:F22','   Enter each batch in Payouts. Split a batch into separate IDs if deposits arrive in different months.',iv,ink,10,false)
line(cash,'A23:F23','   Cash excludes opening balances, loans and owner transfers. This report tracks business activity only.',iv,ink,10,false)
const chart=cash.charts.add('bar',[R(cash,'A5:A17'),R(cash,'D5:E17')]);chart.title='Net cash and profit by month';chart.setPosition('A25','F38')
let notice=await fs.readFile('Notices.txt','utf8');notice.trim().split('\n').forEach((v,i)=>V(t,'A'+(5+i),v))
for(let [s,k] of [[b,'F8:F19'],[c,'F6:F15']])R(s,k).conditionalFormats.add('cellIs',{operator:'lessThan',formula:0,format:{fill:'#FCE7DF'}})
const name=demo?'Books-Demo':'Books-Blank'
await (await SpreadsheetFile.exportXlsx(w)).save(name+'.xlsx')
if(demo)await fs.writeFile('view.png',new Uint8Array(await (await w.render({sheetName:'Overview',range:'A1:G22',scale:0.85,format:'png'})).arrayBuffer()))
