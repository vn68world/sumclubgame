import {spawn} from 'node:child_process';
import {mkdtempSync,rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
const dir=mkdtempSync(join(tmpdir(),'sumclub-test-'));
const root=new URL('..',import.meta.url).pathname;
const server=spawn('python3',['-m','http.server','18765','--bind','127.0.0.1','--directory',root],{stdio:'ignore'});
const chrome=spawn(process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless','--disable-gpu','--no-first-run','--remote-debugging-port=18766','--user-data-dir='+dir,'about:blank'],{stdio:'ignore'});
let ws;
try{
 let tabs;
 for(let i=0;i<100;i++){try{tabs=await (await fetch('http://127.0.0.1:18766/json/list')).json();break}catch{await new Promise(r=>setTimeout(r,100))}}
 if(!tabs)throw Error('Chrome did not start');
 ws=new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl);
 await new Promise((r,j)=>{ws.onopen=r;ws.onerror=j});
 let id=0;const pending=new Map();
 ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id&&pending.has(m.id)){const [r,j]=pending.get(m.id);pending.delete(m.id);m.error?j(Error(m.error.message)):r(m.result)}};
 function send(method,params={}){return new Promise((r,j)=>{let n=++id;pending.set(n,[r,j]);ws.send(JSON.stringify({id:n,method,params}))})}
 const pages=['','game-bai','casino','no-hu','ban-ca','tai-xiu','khuyen-mai','app','tin-tuc','gioi-thieu','lien-he','chinh-sach-bao-mat','dieu-khoan-dieu-kien','faq','mien-tru-trach-nhiem'];
 for(const width of [1440,768,375,320]){
  await send('Emulation.setDeviceMetricsOverride',{width,height:850,deviceScaleFactor:1,mobile:false});
  for(const p of pages){
   const path='/'+(p?p+'/':'');
   await send('Page.navigate',{url:'http://127.0.0.1:18765'+path});
   let v;
   for(let i=0;i<80;i++){
    const res=await send('Runtime.evaluate',{expression:`document.readyState==='complete' && location.pathname===${JSON.stringify(path)} ? ( [...document.images].forEach(i=>i.loading='eager'), JSON.stringify({width:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth,styled:getComputedStyle(document.body).backgroundColor!=='rgba(0, 0, 0, 0)' && ['flex','contents'].includes(getComputedStyle(document.querySelector('.top')).display),header:!!document.querySelector('header'),footer:!!document.querySelector('footer'),images:[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),h1:document.querySelectorAll('h1').length,crumb:!!document.querySelector('.crumb')}) ) : null`,returnByValue:true});
    if(res.result.value){v=JSON.parse(res.result.value);if(!v.images.length)break}await new Promise(r=>setTimeout(r,50));
   }
   if(!v||v.scroll>v.width||!v.styled||!v.header||!v.footer||v.images.length||v.h1!==1||v.crumb!==!!p)throw Error(JSON.stringify({width,path,v}));
  }
  console.log(width+'px: '+pages.length+' pages passed');
 }
}finally{ws?.close();chrome.kill();server.kill();await new Promise(r=>setTimeout(r,400));try{rmSync(dir,{recursive:true,force:true})}catch{}}
