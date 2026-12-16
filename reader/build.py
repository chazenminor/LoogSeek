"""Build the navigator and companion page; pass --manifest for a read-only export."""
from pathlib import Path
from urllib.parse import quote
from hashlib import sha256
import argparse
import collections
import json
import re
import runpy
import subprocess
import sys
import unicodedata as ud

from crosswalk import compile_guides, compare_page, parse_crosswalk, require

if not __debug__:
    raise SystemExit("Validation requires assertions. Run Python without -O.")
cli = argparse.ArgumentParser(description=__doc__)
modes = cli.add_mutually_exclusive_group()
modes.add_argument("--manifest", action="store_true", help="print source inventory and index JSON; write nothing")
modes.add_argument("--check", action="store_true", help="fail on stale outputs; write nothing")
args = cli.parse_args()
root = Path(__file__).resolve().parents[1]
outdoor = root / "reader"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=root, encoding="utf-8").strip()


# Content S can predate the build. A new publication containing only reader files
# must not change the next build's links. Never index a dirty content tree.
sources = ("tech-blog-archive", "llm-principles", "frontier-labs")
base = git("log", "-1", "--format=%H", "--", *sources)
require(re.fullmatch("[0-9a-f]{40}", base), "Missing source snapshot")
url = "https://github.com/chazenminor/LoogSeek/blob/" + base
files = set(git("ls-tree", "-rz", "--name-only", base).rstrip("\0").split("\0"))


def verify_snapshot():
    if subprocess.call(["git", "diff", "--quiet", base, "--", *sources], cwd=root):
        raise SystemExit(f"Content differs from {base}. Commit or isolate it before building.")


def get(p):
    if outdoor not in p.parents:
        require(p.relative_to(root).as_posix() in files, ("Untracked source", p))
    return p.read_text(encoding="utf-8")


verify_snapshot()
build_files = ("build.py", "crosswalk.py", "crosswalk.json", "sections.json", "template.html", "search.js")
inputs = {name: get(outdoor / name) for name in build_files}
build = sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()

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

# Reuse the priority generator's validated join: directory dates, ledger tiers and types.
priority = runpy.run_path(str(root / "tech-blog-archive/by-priority/build.py"))
archive_data, texts = [], {}
type_names = {"R": "研究", "E": "工程", "G": "治理", "I": "指南", "P": "发布"}
for row in priority["load"]():
    p = priority["ARCHIVE"] / row.path
    content = get(p)
    require(re.search(r"\b" + row.sid + r"\b", content[:700]), ("Header mismatch", row.sid))
    texts[row.sid] = (p, content)
    short = row.sid.split("-", 2)[-1]
    title, _, zh = row.title.partition(" —— ")
    h = headings(content) if row.tier != "X" else []
    e, l, c = section_links(p, content, h)
    head = next((t for t, a, _ in h if e.endswith("#" + quote(a, safe=""))), "")
    archive_data.append(dict(scope="lab", lab=priority["LABS"][row.lab], date=row.when,
                             level=row.tier, kind=row.kind, kindLabel=type_names[row.kind],
                             id=row.sid, short=short, title=title, zh=zh, url=href(p),
                             head=head, evidence=e, limit=l, conclusion=c))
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
        texts[ident]=(p,s)
        if ident=="B10":require(anchor, "R12 must link directly to B10")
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
pilot=json.loads(inputs["sections.json"])
by_short={r["short"]:r for r in data}
for ident,aliases in pilot["aliases"].items():
    item=by_short[ident]
    assert item["scope"]=="llm" and aliases and all(isinstance(v,str) and v.strip() for v in aliases),ident
    item["aliases"]=aliases
for ident,sections in pilot["sections"].items():
    item=by_short[ident]
    assert item["scope"]=="lab" and item["level"]!="X" and sections,ident
    p,content=texts[item["id"]]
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


guides = compile_guides(parse_crosswalk(inputs["crosswalk.json"]), data, texts, headings, href, guide)
compare = compare_page(guides, data, url)
verify_snapshot()


def role(path, manuscripts):
    if path in manuscripts:
        return "archive-reading" if path.startswith("tech-blog-archive/") else "principles-reading"
    if re.search(r"/reading-quality-batch-\d+\.md$", path):
        return "acceptance-batch"
    if re.search(r"/index-\d{4}-\d\d-", path) or "/project-history/" in path:
        return "history"
    if path.endswith(".py"):
        return "test" if "check-" in path else "builder"
    if path.endswith("CONTRIBUTING.md") or "/methodology/" in path:
        return "method"
    if path == "reader/README.md":
        return "index"
    if path.startswith("reader/"):
        return "reader-output" if path.endswith(("Navigator.html", "compare.md")) else "reader-input"
    for part, label in (("/tracking/", "tracking"), ("/background/", "background"),
                        ("/by-priority/", "priority-index"), ("frontier-labs/", "watch"),
                        ("llm-principles/round-", "lesson"), ("LICENSE", "license")):
        if part in path:
            return label
    require(path.endswith(("README.md", "quick-jump.md", "reading-list.md")), ("Unclassified", path))
    return "index"


def export_manifest():
    manuscripts = {p.relative_to(root).as_posix() for p, _ in texts.values()}
    inventory = {p: role(p, manuscripts) for p in sorted(files)}
    watch = re.findall(r"^- \*\*(FL-\d+) ", get(root / "frontier-labs/README.md"), re.M)
    summary = dict(files=len(files), readings=len(data), manuscripts=len(manuscripts),
                   landings=len({r["url"] for r in data}), batches=list(inventory.values()).count("acceptance-batch"),
                   watch=watch, restricted=sum(r.get("level") == "X" for r in data),
                   noAutomaticSection=sum(not (r["evidence"] or r["conclusion"] or r["limit"]) for r in data))
    return dict(contentCommit=base, buildSHA256=build, summary=summary, files=inventory, readings=data, guides=guides)


def embedded(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("<","\\u003c").replace(">","\\u003e")


if args.manifest:
    sys.stdout.buffer.write((json.dumps(export_manifest(), ensure_ascii=False) + "\n").encode("utf-8"))
    raise SystemExit()

html = (inputs["template.html"].replace("__BASE__", url)
        .replace("__CONTENT__", base).replace("__BUILD__", build)
        .replace("__YEARS__", "".join(f"<option>{year}</option>" for year in
                                      sorted({r["date"][:4] for r in archive_data}, reverse=True)))
        .replace("__JS__", inputs["search.js"]).replace("__GUIDES__", embedded(guides))
        .replace("__DATA__", embedded(data)))
outputs = {"compare.md": compare, "LoogSeek-Research-Navigator.html": html}
for name, text in outputs.items():
    target = outdoor / name
    if args.check:
        require(target.is_file() and get(target) == text, f"Stale: {name}. Re-run reader/build.py.")
    else:
        target.write_bytes(text.encode("utf-8"))
print(f'{len(data)} readings; source {base}; build SHA-256 {build}')
