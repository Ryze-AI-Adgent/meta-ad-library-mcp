const {chromium}=require('playwright');
(async()=>{const [html,outdir,secs]=process.argv.slice(2);const n=Math.floor(parseFloat(secs)*10)+1;
const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1280,height:640}});
const url='file://'+require('path').resolve(html);
for(let k=0;k<n;k++){await pg.goto(url+'#t='+(k/10).toFixed(1));await pg.reload();await pg.screenshot({path:`${outdir}/${String(k).padStart(3,'0')}.png`});}
await b.close();})();
