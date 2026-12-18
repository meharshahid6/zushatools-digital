// Use the two request lists once after native Google Sheets import. Do not store sheet IDs.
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