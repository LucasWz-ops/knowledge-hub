'use strict';
const KEY='lucas-knowledge-hub-private-gallery-v2';
const FILE_ID=/^libfile[_-][A-Za-z0-9_-]{8,128}$/;
const DIR_ID=/^[A-Za-z0-9_-]{8,128}$/;
function privateUrl(raw){
 let u;try{u=new URL(raw)}catch{throw Error('请输入有效的 ChatGPT 文件库链接')}
 if(u.protocol!=='https:'||u.hostname!=='chatgpt.com'||u.username||u.password||u.port)throw Error('只接受 ChatGPT 文件库的 HTTPS 链接');
 if(u.pathname==='/library' || u.pathname==='/library/'){
  const id=u.searchParams.get('file_id');
  if(!FILE_ID.test(id||''))throw Error('缺少有效的图库文件 ID');
  return 'https://chatgpt.com/library?file_id='+encodeURIComponent(id)+'&account_id=personal';
 }
 const m=u.pathname.match(/^\/library\/d\/([A-Za-z0-9_-]{8,128})\/?$/);
 if(m&&DIR_ID.test(m[1]))return 'https://chatgpt.com/library/d/'+m[1];
 throw Error('请使用 ChatGPT 文件库的文件或目录链接')
}
if(typeof module!=='undefined'&&module.exports)module.exports={privateUrl};
if(typeof document!=='undefined'){
 const $=id=>document.getElementById(id),status=(t)=>$('status').textContent=t;
 let current='',saved=false;
 function render(){ $('connected').hidden=!current; if(current){$('open-gallery').href=current;$('store-state').textContent=saved?'本机已保存入口。打开时仍需账号授权。':'本次会话连接；未保存到本机。';$('remember').disabled=saved} }
 try{const v=localStorage.getItem(KEY);if(v){current=privateUrl(v);saved=true}}catch{}
 function activateFromFragment(){
  const gallery=new URLSearchParams(location.hash.slice(1)).get('gallery');
  if(!gallery)return;
  try{if(!FILE_ID.test(gallery))throw Error('连接参数无效');current=privateUrl('https://chatgpt.com/library?file_id='+gallery+'&account_id=personal');saved=false;status('已预填私人图库入口，仅在此会话打开。')}catch(e){status(e.message)}
  try{history.replaceState(null,'',location.pathname+location.search)}catch{}render();
 }
 window.addEventListener('hashchange',activateFromFragment);
 activateFromFragment();
 $('connect-form').onsubmit=e=>{e.preventDefault();try{current=privateUrl($('gallery-url').value);saved=false;$('gallery-url').value='';status('图库已连接；点击打开图库。');render()}catch(e){status(e.message)}};
 $('remember').onclick=()=>{if(!current)return;try{localStorage.setItem(KEY,current);saved=true;render();status('入口已保存到当前浏览器。')}catch{status('此浏览器无法保存入口。')}};
 $('clear').onclick=()=>{current='';saved=false;try{localStorage.removeItem(KEY)}catch{}render();status('已清除此设备的连接，不会删除私有文件。')};
 render();
}
