
"use strict";
const data=JSON.parse(document.getElementById("index-data").textContent);
const by=id=>document.getElementById(id);
const norm=x=>x.normalize("NFKC").toLowerCase().replace(/[\p{P}\p{S}]+/gu," ").replace(/\s+/g," ").trim();
const aliases={"kv cache":["kv cache","kv缓存","键值缓存","键值头"],"长上下文":["长上下文","长文","long context","context length"],"失败恢复":["失败恢复","工具故障","状态核验","重试","fault recovery","reflexion","toolsandbox"]};
const code=x=>x.replace(/[^a-z0-9]/g,"");
const mapped=(value)=>Object.hasOwn(aliases,value)?[aliases[value].map(norm)]:value.split(" ").filter(Boolean).map(s=>[s]);
for(const r of data){r.key=norm([r.id,r.title,r.zh,r.kindLabel,r.group,r.head,r.lab,r.short].filter(Boolean).join(" "));}
let page=0;
const PAGE=18;
function make(tag,txt,cls){const el=document.createElement(tag);el.textContent=txt;if(cls)el.className=cls;return el;}
function addLink(nav,title,url){if(!url)return;const a=make("a",title);a.href=url;nav.append(a);}
function render(reset=true){
 if(reset)page=0;
 const source=by("scope").value;  
 for(const k of ["lab","level","kind"]){by(k).disabled=source==="llm";}
 const facets=source==="llm"?[]:["lab","level","kind"].filter(k=>by(k).value);
 const q=norm(by("q").value), terms=mapped(q), tcode=code(q);
 const idSearch=/^(?:lr\d{3}|mk\d{8}lr\d{3}|[a-k]\d{2})$/.test(tcode);
 const rows=data.filter(r=>(!source||source===r.scope)&&facets.every(k=>by(k).value===r[k])&&
 (!q||(idSearch?(code(r.id.toLowerCase())===tcode||code(r.short.toLowerCase())===tcode):terms.every(options=>options.some(v=>r.key.includes(v))))));
 if(q&&!idSearch){rows.sort((a,b)=>Number(norm(b.title+" "+b.zh).includes(q))-Number(norm(a.title+" "+a.zh).includes(q))||((a.level==="X")-(b.level==="X")));}
 const last=Math.max(0,Math.ceil(rows.length/PAGE)-1);page=Math.min(last,page);
 by("status").textContent=rows.length+" 条结果";
 by("pages").textContent=rows.length?(page+1)+" / "+(last+1)+" 页":"";
 by("prev").disabled=page===0;by("next").disabled=page>=last;
 const deck=by("results");deck.replaceChildren();
 if(!rows.length){deck.append(make("article","没有结果。试试另一种写法、清掉一个筛选器，或查稳定编号。","empty"));return;}
 for(const r of rows.slice(page*PAGE,(page+1)*PAGE)){
  const box=make("article","");box.dataset.key=r.short;
  box.append(make("div",r.scope==="llm"?r.id+" · LLM 原理 · "+r.group:r.short+" · "+r.lab+" · "+r.level+" / "+r.kindLabel,"meta"));
  box.append(make("h3",r.zh||r.title));
  if(r.zh&&r.zh!==r.title)box.append(make("p",r.title,"meta"));
  if(r.head)box.append(make("p","章节："+r.head,"meta"));
  const nav=make("div","","actions");
  addLink(nav,r.scope==="llm"?"打开对应精读":"打开档案",r.url);addLink(nav,"证据章节",r.evidence);addLink(nav,"结论章节",r.conclusion);addLink(nav,"边界章节",r.limit);
  if(r.scope==="lab"&&r.level==="X")box.append(make("p","范围受限：以原稿标注为准。","meta"));
  box.append(nav);deck.append(box);
 }
}
document.querySelector("form").addEventListener("submit",e=>{e.preventDefault();render();});
by("q").addEventListener("input",()=>render());
by("scope").addEventListener("change",()=>{if(by("scope").value==="llm"){for(const k of ["lab","level","kind"])by(k).value="";}render();});
for(const k of ["lab","level","kind"])by(k).addEventListener("change",()=>render());
for(const b of document.querySelectorAll("[data-query]"))b.addEventListener("click",()=>{by("q").value=b.dataset.query;render();by("q").focus();});
by("clear").addEventListener("click",()=>{document.querySelector("form").reset();render();by("q").focus();});
by("prev").addEventListener("click",()=>{page--;render(false);});
by("next").addEventListener("click",()=>{page++;render(false);});
render();
