const fs=require('fs');
(async()=>{
const {FileBlob,SpreadsheetFile}=await import(require.resolve('@oai/artifact-tool'));
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load('preview/live.xlsx'));
for (let [i,n,r] of [['a0','Start Here','A1:C13'],['b3','Plan','A19:H25'],['a2','Transactions','A1:J12'],['a3','Plan','A1:H18'],['a1','Dashboard','A1:H26'],['b1','Dashboard','A1:H15']]){
 console.log(i);let pic=await wb.render({sheetName:n,range:r,scale:2,format:'png',headers:false});
 fs.writeFileSync('preview/'+i+'.png',new Uint8Array(await pic.arrayBuffer()))
}
})()
