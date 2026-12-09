const {app,BrowserWindow}=require('electron')
let win
function openWindow(){win=new BrowserWindow({width:1440,height:920,minWidth:900,minHeight:620,backgroundColor:'#0b0d10',title:'FunVerse Studio',webPreferences:{contextIsolation:true,nodeIntegration:false,sandbox:true}});win.loadURL(process.env.FUNVERSE_DEV_URL||'http://127.0.0.1:5173');win.on('closed',()=>win=null)}
app.whenReady().then(()=>{openWindow();app.on('activate',()=>{if(BrowserWindow.getAllWindows().length===0)openWindow()})})
app.on('window-all-closed',()=>{if(process.platform!=='darwin')app.quit()})
