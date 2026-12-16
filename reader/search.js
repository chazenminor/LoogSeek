
"use strict";
const data=JSON.parse(document.getElementById("index-data").textContent);
const by=id=>document.getElementById(id);
const norm=x=>x.normalize("NFKC").toLowerCase().replace(/[\p{P}\p{S}]+/gu," ").replace(/\s+/g," ").trim();
const aliases={"kv cache":["kv cache","kv缓存","键值缓存","键值头"],"长上下文":["长上下文","长文","long context","context length"],"失败恢复":["失败恢复","工具故障","状态核验","重试","fault recovery","reflexion","toolsandbox"]};
const code=x=>x.replace(/[^a-z0-9]/g,"");
const mapped=(value)=>Object.hasOwn(aliases,value)?[aliases[value].map(norm)]:value.split(" ").filter(Boolean).map(s=>[s]);
const {sameWork:work, sharedSections:pairs, route:trail}=JSON.parse(by("reading-guides").textContent);
const facets=["lab","year","level","kind"];
const paired=new Map(work.readings.map(item=>[item.id,item]));
const steps=new Map(trail.steps.map((item,i)=>[item.id,i]));
const peers=new Map(pairs.flatMap(([a,b])=>[[a,b],[b,a]]));
const display=s=>s.replaceAll("\\|","|");
for(const r of data){
 r.key=norm([r.id,r.title,r.zh,r.kindLabel,r.group,r.head,r.lab,r.short].filter(Boolean).join(" "));
 r.year=r.date?.slice(0,4);
}
let page=0;
const PAGE=18;
function make(tag,txt,cls){const el=document.createElement(tag);el.textContent=txt;if(cls)el.className=cls;return el;}
function addLink(nav,title,url,cls){if(!url)return;const a=make("a",title,cls);a.href=url;nav.append(a);}
// Only explicitly curated queries are shortcuts. Keep decimals and distinguish τ from τ².
const aliasKey=x=>x.normalize("NFKC").toLowerCase().replace(/[\p{Pd}_\s]+/gu," ").trim();
const routes=new Map();
function register(item,section,queries){
 const route={item,section};
 for(const value of queries){
  const key=aliasKey(value);
  if(!key||routes.has(key)&&routes.get(key)!==route)throw Error("Conflicting reader shortcut: "+value);
  routes.set(key,route);
 }
}
for(const item of data){
 if(item.aliases)register(item,null,item.aliases);
 for(const section of item.sections||[])register(item,section,section.queries);
}
function shortcut(raw){
 const keys=raw.split(/[/、，,;；]/u).map(aliasKey).filter(Boolean);
 const hit=routes.get(keys[0]);
 return hit&&keys.every(k=>routes.get(k)===hit)?hit:null;
}
function showEvidence(box,section,primary){
 const card=make("section","","evidence");
 card.dataset.section=section.number;
 const heading=make(primary?"h3":"h4","");
 addLink(heading,"§"+section.number+" · "+section.label,section.url,"section-link");
 card.append(heading,make("p",section.takeaway,"takeaway"),make("p","条件："+section.condition,"condition"));
 addLink(card,"原始资料："+section.sourceLabel+" ↗",section.source,"original-source");
 box.append(card);
}

function searchFor(query){
 by("q").value=query;render();by("q").focus();
}
function jump(box,label,query){
 const button=make("button",label,"peer");
 button.type="button";
 button.addEventListener("click",()=>searchFor(query));
 box.append(button);
}
function compareHeader(panel,filtered){
 panel.append(make("h3",work.title+" · 同一研究，两种读法"));
 const note=make("p",work.note+" ");
 addLink(note,"共同来源：arXiv:"+work.arxiv+" ↗",work.source);
 panel.append(note);
 if(filtered){
  panel.append(make("p","当前筛选只显示一篇。"));
  const restore=make("button","清除筛选，查看两篇","peer");
  restore.type="button";
  restore.addEventListener("click",()=>{document.querySelector("form").reset();searchFor(work.title);});
  panel.append(restore);
 }
}
function compareItem(box,item){
 const title=make("h3","");
 addLink(title,item.label+"｜"+item.question,item.url,"focus-link");
 box.classList.add("paired");
 box.append(title,make("p",item.why));
 addLink(box,"核对 "+work.version+" "+item.sourceLabel+" · 第 "+item.page+" 页 ↗",item.source,"source-link");
}
function showTrail(panel){
 panel.append(make("h3",trail.title));
 const list=make("ol","");
 for(const s of trail.steps){
  const li=make("li","");
  addLink(li,s.short+" · "+s.label,s.url);
  li.append("　"+s.why);list.append(li);
 }
 const exit=make("p","");
 addLink(exit,"R12 · 证据诊断",trail.url);
 exit.append("　"+trail.exit);
 panel.append(list,exit);
}

function render(reset=true){
 if(reset)page=0;
 const source=by("scope").value;
 for(const k of facets)by(k).disabled=source==="llm";
 const filters=source==="llm"?[]:facets.filter(k=>by(k).value);
 const raw=by("q").value, key=aliasKey(raw), q=norm(raw), terms=mapped(q), tcode=code(q);
 const idSearch=/^(?:lr ?\d+|mk ?\d{8} ?lr ?\d+|[a-k]\d{2})$/.test(key);
 const route=idSearch?null:shortcut(raw);
 const compare=key===aliasKey(work.title);
 const guided=key===trail.query;
 const longContext=guided||key==="长上下文"||key==="long context";
 const rows=data.filter(r=>{
  if((source&&source!==r.scope)||!filters.every(k=>by(k).value===r[k]))return false;
  if(idSearch)return code(r.id.toLowerCase())===tcode||code(r.short.toLowerCase())===tcode;
  if(route)return r===route.item;
  if(compare)return paired.has(r.id);
  if(guided)return steps.has(r.id);
  if(longContext&&steps.has(r.id))return true;
  // Don't split an unknown decimal into loose digits and match unrelated IDs.
  if(/^\d+\.\d+[a-z]*$/.test(key))return (aliasKey([r.title,r.zh,r.head].join(" ")).match(/\d+(?:\.\d+)+[a-z]*/g)||[]).includes(key);
  return !q||terms.every(options=>options.some(v=>r.key.includes(v)));
 });
 const panel=by("guide");panel.replaceChildren();
 if(compare){
  rows.sort((a,b)=>work.readings.indexOf(paired.get(a.id))-work.readings.indexOf(paired.get(b.id)));
  if(rows.length)compareHeader(panel,rows.length===1);
 }else if(longContext){
  rows.sort((a,b)=>(steps.get(a.id)??data.length)-(steps.get(b.id)??data.length));
  if(!source&&!filters.length)showTrail(panel);
 }else if(q&&!idSearch&&!route){
  rows.sort((a,b)=>Number(norm(b.title+" "+b.zh).includes(q))-Number(norm(a.title+" "+a.zh).includes(q))||((a.level==="X")-(b.level==="X")));
 }
 const last=Math.max(0,Math.ceil(rows.length/PAGE)-1);page=Math.min(last,page);
 by("status").textContent=rows.length+" 条结果"+(rows.length&&route?.section?" · 已定位 "+route.item.short+" §"+route.section.number:"");
 by("pages").textContent=rows.length?(page+1)+" / "+(last+1)+" 页":"";
 by("prev").disabled=page===0;by("next").disabled=page>=last;
 const deck=by("results");deck.replaceChildren();
 if(!rows.length){deck.append(make("article","没有结果。试试另一种写法、清掉一个筛选器，或查稳定编号。","empty"));return;}
 for(const r of rows.slice(page*PAGE,(page+1)*PAGE)){
  const box=make("article","");box.dataset.key=r.short;
  box.append(make("div",r.scope==="llm"?r.id+" · LLM 原理 · "+r.group:r.short+" · "+r.lab+" · "+r.date+" · "+r.level+" / "+r.kindLabel,"meta"));
  const hit=route?.item===r?route.section:null;
  const browse=idSearch&&r.sections;
  if(hit||browse)box.classList.add("with-section");
  if(compare){
   compareItem(box,paired.get(r.id));
  }else if(hit){
   showEvidence(box,hit,true);
  }else{
   box.append(make("h3",display(r.zh||r.title)));
   if(r.zh&&r.zh!==r.title)box.append(make("p",display(r.title),"meta"));
   if(r.head&&!browse)box.append(make("p",(r.url.includes("#")?"小节：":r.evidence?"证据标题：":"原稿：")+display(r.head),"meta"));
  }
  const nav=make("div","","actions");
  addLink(nav,r.scope==="llm"?"打开对应精读":"打开档案",r.url);
  if(!hit&&!browse)addLink(nav,"证据章节",r.evidence);
  addLink(nav,"结论章节",r.conclusion);
  addLink(nav,"边界章节",r.limit);
  if(r.scope==="lab"&&r.level==="X")box.append(make("p","范围受限：以原稿标注为准。","meta"));
  box.append(nav);
  if(browse)for(const section of r.sections)showEvidence(box,section,false);
  if(peers.has(r.id))jump(box,"同节合读 · 另查 "+peers.get(r.id),peers.get(r.id));
  if(!compare&&paired.has(r.id)){
   const entry=paired.get(r.id);
   addLink(nav,entry.label,entry.url,"focus-link");
   jump(box,"同源对读 · "+work.title,work.title);
  }
  deck.append(box);
 }
}
document.querySelector("form").addEventListener("submit",e=>{e.preventDefault();render();});
by("q").addEventListener("input",()=>render());
by("scope").addEventListener("change",()=>{if(by("scope").value==="llm"){for(const k of facets)by(k).value="";}render();});
for(const k of facets)by(k).addEventListener("change",()=>render());
for(const b of document.querySelectorAll("[data-query]"))b.addEventListener("click",()=>searchFor(b.dataset.query));
by("clear").addEventListener("click",()=>{document.querySelector("form").reset();render();by("q").focus();});
by("prev").addEventListener("click",()=>{page--;render(false);});
by("next").addEventListener("click",()=>{page++;render(false);});
render();
