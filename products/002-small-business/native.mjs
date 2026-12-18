// Use the three request lists once after native Google Sheets import. Do not store sheet IDs.
export function finish(sheets){
let req=[],bounds={Start:[5,9,1,2],Ledger:[5,305,0,7],Payouts:[5,55,0,3],Invoices:[5,55,0,5]}
for(let {properties:{sheetId,title}} of sheets){
let input=bounds[title],range={sheetId}
if(input){let [startRowIndex,endRowIndex,startColumnIndex,endColumnIndex]=input;range={sheetId,startRowIndex,endRowIndex,startColumnIndex,endColumnIndex}}
req.push({addProtectedRange:{protectedRange:{range:{sheetId},description:'Calculated cells and instructions. Only edit the input area.',warningOnly:true,...(input?{unprotectedRanges:[range]}:{})}}})
req.push({updateSheetProperties:{properties:{sheetId,gridProperties:{hideGridlines:true,frozenRowCount:title==='Start'||title==='Credits'?3:5}},fields:'gridProperties.hideGridlines,gridProperties.frozenRowCount'}})
if(title==='Start')req.push({updateCells:{start:{sheetId,rowIndex:2,columnIndex:0},rows:[{values:[{userEnteredValue:{stringValue:'   Edit B6:B9 here. From row 6, use Ledger A:G, Payouts A:C and Invoices A:E. Totals update automatically.'}}]}],fields:'userEnteredValue'}})
if(['Ledger','Invoices','Payouts'].includes(title)){
let k={Ledger:7,Invoices:6,Payouts:5}[title],statuses={Ledger:['OK'],Invoices:['Paid','Open','Part paid'],Payouts:['Matched']}[title],addr='$'+'ABCDEFGHI'[k]+'6'
req.push({addConditionalFormatRule:{index:0,rule:{ranges:[{sheetId,startRowIndex:5,endRowIndex:input[1],startColumnIndex:k,endColumnIndex:k+1}],booleanRule:{condition:{type:'CUSTOM_FORMULA',values:[{userEnteredValue:'=AND('+addr+'<>"",'+statuses.map(x=>addr+'<>"'+x+'"').join(',')+')'}]},format:{backgroundColor:{red:1,green:.91,blue:.83},textFormat:{bold:true,foregroundColor:{red:.48,green:.18,blue:.06}}}}}}})
}
}
return req
}
export function checks(sheets){
let requests=[]
for(let [title,i,end] of [['Overview',22,7],['Cash',23,6]]){
let sheetId=sheets.find(x=>x.properties.title===title).properties.sheetId,range={sheetId,startRowIndex:i,endRowIndex:i+1,startColumnIndex:0,endColumnIndex:end}
let calc='=IF(SUM(COUNTIF(Payouts!F6:F55,"Review ledger"),COUNTIF(Payouts!F6:F55,"Check ID"),COUNTIF(Payouts!F6:F55,"Check deposit"),COUNTIF(Payouts!F6:F55,"Add date"),COUNTIF(Payouts!F6:F55,"No ledger rows"))>0,"Check Payouts. Deposits with errors are excluded from net cash.",IF(SUMPRODUCT((Ledger!G6:G305<>"")*(ISNUMBER(Ledger!I6:I305))*(ARRAYFORMULA(COUNTIF(Payouts!A6:A55,Ledger!G6:G305))=0))>0,"A batch is missing. Add the missing Ledger batch ID to Payouts.","Compare the deposit dates with your statement before closing the month."))'
requests.push({mergeCells:{range,mergeType:'MERGE_ALL'}},{updateCells:{start:{sheetId,rowIndex:i,columnIndex:0},rows:[{values:[{userEnteredValue:{formulaValue:calc},userEnteredFormat:{backgroundColor:{red:.97,green:.96,blue:.92},textFormat:{bold:true,fontSize:10,foregroundColor:{red:.07,green:.2,blue:.19}},verticalAlignment:'MIDDLE'}}]}],fields:'userEnteredValue,userEnteredFormat'}})
}
return requests
}
export function collections(sheets){
const sheetId=sheets.find(s=>s.properties.title==='Overview').properties.sheetId
const req=[],color=h=>Object.fromEntries(['red','green','blue'].map((v,i)=>[v,parseInt(h.slice(2*i,2*i+2),16)/255]))
const box=(r,a,b)=>({sheetId,startRowIndex:r-1,endRowIndex:r,startColumnIndex:a,endColumnIndex:b})
function cell(r,a,b,value,bg,fg,bold=true,fmt=null){
 const range=box(r,a,b)
 if(b>a+1)req.push({mergeCells:{range,mergeType:'MERGE_ALL'}})
 const userEnteredFormat={backgroundColor:color(bg),textFormat:{fontFamily:'Arial',fontSize:10,bold,foregroundColor:color(fg)},verticalAlignment:'MIDDLE',horizontalAlignment:fmt?'RIGHT':'LEFT',wrapStrategy:'WRAP'}
 if(fmt)userEnteredFormat.numberFormat=fmt==='date'?{type:'DATE',pattern:'dd mmm yyyy'}:{type:'NUMBER',pattern:'#,##0.00;[Red](#,##0.00);0.00'}
 req.push({updateCells:{start:{sheetId,rowIndex:r-1,columnIndex:a},rows:[{values:[{userEnteredValue:{[value.startsWith('=')?'formulaValue':'stringValue']:value},userEnteredFormat}]}],fields:'userEnteredValue,userEnteredFormat'}})
}
let ink='142E2C',teal='006D63',mint='E3F4EF',iv='F8F6EF',white='FFFFFF'
cell(25,0,5,'   Invoice follow-up   /   All invoices, regardless of the reporting year',teal,white)
cell(25,5,7,'=IF(ISNUMBER(Start!B9),"Review date   "&TEXT(Start!B9,"dd mmm yyyy"),"Set review date in Start B9")',teal,white)
const due=t=>'SUMIF(Invoices!G6:G55,"'+t+'",Invoices!F6:F55)'
cell(26,0,2,'   Total unpaid',mint,ink);cell(26,2,3,'='+['Open','Part paid','Overdue','Set review date'].map(due).join('+'),mint,teal,true,'money')
cell(26,3,5,'   Of which overdue',iv,ink);cell(26,5,7,'=IF(ISNUMBER(Start!B9),'+due('Overdue')+',"Set date")',iv,ink,true,'money')
cell(27,0,7,'=IF(NOT(ISNUMBER(Start!B9)),"Set a review date in Start B9 to check late invoices.",IF(F5=0,"No overdue invoices. Update payments in Invoices column E.","Oldest overdue invoices first. Showing "&MIN(3,F5)&" of "&F5&". Update payments in Invoices column E."))',iv,ink,false)
for(const [a,b,k] of [[0,1,'Invoice ID'],[1,3,'Client'],[3,4,'Due date'],[4,5,'Days late'],[5,7,'Still owed']])cell(28,a,b,k,teal,white)
for(let i=1;i<=3;i++){
 let r=28+i,bg=i===2?iv:white
 for(const [a,b,j] of [[0,1,1],[1,3,2],[3,4,3],[4,5,0],[5,7,6]]){
 let formula=j?'INDEX(SORT(FILTER(Invoices!A6:F55,Invoices!G6:G55="Overdue"),3,TRUE,1,TRUE),'+i+','+j+')':'INT(Start!B9)-INT(D'+r+')'
 cell(r,a,b,'=IF($F$5<'+i+',"",'+formula+')',bg,j===6?teal:ink,j===6,j===6?'money':j===3?'date':null)
 }}
cell(32,0,7,'=IF(COUNTIF(Invoices!G6:G55,"Fix entry")+COUNTIF(Invoices!G6:G55,"Check ID")+COUNTIF(Invoices!G6:G55,"Overpaid")>0,"Review invalid, duplicate or overpaid invoices. These rows are excluded from unpaid totals.","Unpaid balances are reminders only. They do not increase profit or cash.")',mint,ink,false)
req.push({updateDimensionProperties:{range:{sheetId,dimension:'ROWS',startIndex:24,endIndex:32},properties:{pixelSize:36},fields:'pixelSize'}})
return req
}
