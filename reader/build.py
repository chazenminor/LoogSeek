
from pathlib import Path
from urllib.parse import quote
import re,json,unicodedata as ud,subprocess,collections
base=subprocess.check_output(["git","rev-parse","HEAD"],text=True,cwd=Path(__file__).resolve().parents[1]).strip()
root=Path(__file__).resolve().parents[1]
url="https://github.com/chazenminor/LoogSeek/blob/"+base
outdoor=root/"reader"
outdoor.mkdir(exist_ok=True)
def get(p):return p.read_text(encoding="utf-8")
def headings(s):
    seen={}; out=[]
    for m in re.finditer(r"^(#{2,4}) +([^\n]+)",s,re.M):
        title=m[2].rstrip("# ").strip()
        clean=title.replace("　","").lower()
        # GitHub drops superscript ² (category No) in B10 anchors. Keep it in search labels.
        a="".join(c for c in clean if c in "-_ " or ud.category(c)[0] in "LM" or ud.category(c) in ("Nd","Nl")).replace(" ","-")
        if not a:continue
        n=seen.get(a,0);seen[a]=n+1
        out.append((title,a+(f"-{n}" if n else ""),m.start()))
    return out
def href(p,a=""):
    if not p.is_file() or not p.is_relative_to(root):raise ValueError(p)
    return url+"/"+quote(p.relative_to(root).as_posix(),safe="/")+("#"+quote(a,safe="") if a else "")
def section_links(p,s,eligible):
    candidates=[(title,a) for title,a,_ in eligible if not re.search(r"https?://|[\[\]\x60$]",title)]
    def target(pattern):
        for title,a in candidates:
            if re.search(pattern,title,re.I):return href(p,a)
        return ""
    ev=target(r"复算|实测|主要结果|实验结果|图表核|数据核|读图|图 \d.*[结果核]|表 \d.*[复算实测]|实验与结果|证据链|数值复核")
    limit=target(r"局限|外推|不能推出|不能外推|不可外推|适用边界|证据边界|结论边界|局部结论|限制与")
    conclusion=target(r'结论|最该留下|核心发现|最后带走|要点回顾')
    return ev,limit,conclusion
archive=root/"tech-blog-archive/tracking/research-value-index.md"; archive_data=[]
type_names={"R":"研究","E":"工程","G":"治理","I":"指南","P":"发布"}
archive_paths={}
part=""
for line in get(archive).splitlines():
    m=re.match(r"### ([REGIP]) ·",line)
    if m:part=m[1]
    m=re.match(r"^\| ([ABCX]) \| (.+?) \| (MK-\d{8}-(LR-\d+)) \| (.+?) \|",line)
    if not m:continue
    level,lab,ident,short,ln=m.groups()
    link=re.fullmatch(r"\[(.*)\]\(([^()]+\.md)\)",ln); assert link,short
    t, rel=link.groups(); p=(archive.parent/rel).resolve(); content=get(p)
    archive_paths[short]=p
    lab=lab.split(" / ")[0]
    en,sep,zh=t.partition(" —— ")
    h=headings(content)
    e,l,c=("","","") if level=="X" else section_links(p,content,h)
    archive_data.append(dict(scope="lab",lab=lab,level=level,kind=part,kindLabel=type_names[part],id=ident,short=short,title=en,zh=zh,url=href(p),head=next((t for t,a,_ in h if e.endswith("#"+quote(a,safe=""))),""),evidence=e,limit=l,conclusion=c))
assert len(archive_data)==len({d["id"] for d in archive_data})==424
assert dict(collections.Counter(d["level"] for d in archive_data))=={"A":216,"B":102,"C":67,"X":39}
orig={}
for line in get(root/"llm-principles/reading-list.md").splitlines():
    m=re.match(r"^\| ([ABC]\d{2}) · [^|]+\| \[(.*?)\]\(",line)
    if m:orig[m[1]]=m[2]
assert len(orig)==35
llm_data=[]
guide=root/"llm-principles/round-12/README.md"
for line in get(guide).split("## 索引\n",1)[1].splitlines():
    if not line.startswith("|"):continue
    group=line.split("|")[1].strip()
    for m in re.finditer(r"\[([A-K]\d{2}) (.+?)\]\(([^ ()]+\.md)(?:#([^ )]+))?\)",line):
        ident,t,rel,anchor=m.groups(); p=(guide.parent/rel).resolve(); s=get(p); h=headings(s)
        if anchor:
            matches=[j for j,(_,a,_) in enumerate(h) if a==anchor];assert len(matches)==1,(p,anchor)
            eligible=h[matches[0]:matches[0]+1]
        else:
            eligible=h
        e,l,c=section_links(p,s,eligible)
        title=orig.get(ident,t)
        h1=s.splitlines()[0].lstrip("# ").strip()
        aux=(eligible[0][0] if anchor else h1)
        llm_data.append(dict(scope="llm",id=ident,short=ident,title=title,zh=(t if title!=t else ""),group=group,url=href(p,anchor or ""),head=aux,evidence=e,limit=l,conclusion=c))
assert len(llm_data)==len({d["id"] for d in llm_data})==61
data=llm_data+archive_data

# A curated section is a child of a verified item, never another search result.
# Bind the exact heading and reference to the same section, not just the same file.
pilot=json.loads(get(outdoor/"sections.json"))
by_short={r["short"]:r for r in data}
for ident,aliases in pilot["aliases"].items():
    item=by_short[ident]
    assert item["scope"]=="llm" and aliases and all(isinstance(v,str) and v.strip() for v in aliases),ident
    item["aliases"]=aliases
for ident,sections in pilot["sections"].items():
    item=by_short[ident]
    assert item["scope"]=="lab" and item["level"]!="X" and sections,ident
    p=archive_paths[ident]
    content=get(p)
    hs=headings(content)
    seen=set()
    item["sections"]=[]
    for entry in sections:
        title=entry["heading"]
        i,=[i for i,(t,_,_) in enumerate(hs) if t==title]
        _,anchor,start=hs[i]
        stop=hs[i+1][2] if i+1<len(hs) else len(content)
        number=title.split()[0]
        assert number not in seen and re.fullmatch(r"\d+(?:\.\d+)*",number),(ident,title)
        seen.add(number)
        source=entry["source"]
        assert source.startswith("https://") and f"]({source})" in content[start:stop],(ident,source)
        assert all(entry[k].strip() for k in ("label","takeaway","condition","sourceLabel")),ident
        assert entry["queries"] and all(isinstance(q,str) and q.strip() for q in entry["queries"]),ident
        item["sections"].append(dict(entry,number=number,url=href(p,anchor)))

html=outdoor.joinpath("template.html").read_text(encoding="utf-8").replace("__BASE__",url).replace("__JS__",outdoor.joinpath("search.js").read_text(encoding="utf-8")).replace("__DATA__",json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c").replace(">","\\u003e"))
assert "__DATA__" not in html
outdoor.joinpath("LoogSeek-Research-Navigator.html").write_text(html,encoding="utf-8",newline="\n")
print(len(data),sum(bool(d["evidence"]) for d in data),sum(bool(d["limit"]) for d in data),len(html.encode()))
