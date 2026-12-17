"""Check the opt-in map against its published baseline and a local Chromium."""
from collections import deque
from urllib.parse import unquote
import json
import posixpath
import re
import runpy
import subprocess
import sys

from crosswalk import require
from navigation import HERE, ROOT, PREVIEW, R12, read

PUBLISHED = "8b1ed828ad80a7a5f9ce74930a73f4a918f91b6d"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, encoding="utf-8")


def targets(path, text):
    for target in re.findall(r"\]\(([^ ()\s#]+)", text):
        if not re.match(r"^\w+:", target):
            yield posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(target)))


def graph(manifest):
    old = set(git("ls-tree", "-rz", "--name-only", PUBLISHED).rstrip("\0").split("\0"))
    md = {p for p in old if p.endswith(".md")}
    start = "README.md"
    direct = set(targets(start, git("show", f"{PUBLISHED}:{start}")))
    require(len(md) == 545 and len(direct) == 19 and direct <= set(targets(start, read(start))), "Old homepage")
    visited = {start: 0}
    queue = deque(visited)
    while queue:
        path = queue.popleft()
        for dst in targets(path, read(path)):
            if dst not in visited and dst.endswith(".md") and (ROOT / dst).is_file():
                visited[dst] = visited[path] + 1
                queue.append(dst)
    require(all(visited.get(path, 4) <= 3 for path in md | {"reader/map.md"}), "Orphaned Markdown")
    manuscripts = {p for p, role in manifest["files"].items() if role.endswith("-reading")}
    require(len(manuscripts) == 465 and all(visited.get(p, 3) <= 2 for p in manuscripts), "Reading depth")
    for path in ("reader/README.md", "reader/map.md"):
        for dst in targets(path, read(path)):
            require((ROOT / dst).is_file(), ("Broken link", path, dst))
    old_html = git("show", f"{PUBLISHED}:reader/LoogSeek-Research-Navigator.html")
    old_items = json.loads(re.search(r'id="index-data" type="application/json">(.*?)</script>', old_html)[1])
    keys = "id short url head lab date title zh level kind evidence conclusion limit group".split()

    def identity(rows):
        # A new GitHub navigation commit repins reader links, not reading identities.
        # Compare each exact repo path/fragment and separately verify the new content pin.
        def locator(value):
            if isinstance(value, str):
                return re.sub(r"^(https://github\.com/chazenminor/LoogSeek/blob/)[0-9a-f]{40}/",
                              r"\g<1>{source}/", value)
            return value
        return {r["id"]: tuple(locator(r.get(k)) for k in keys) for r in rows}

    rows = manifest["readings"]
    require(len(rows) == 485 and identity(rows) == identity(old_items), "D1 reading identities changed")
    require(len({r["url"] for r in rows}) == 482, "Landing count")
    page = read("reader/" + PREVIEW)
    prefix = f'https://github.com/chazenminor/LoogSeek/blob/{manifest["contentCommit"]}/'
    links = re.findall(r'href="([^"]+)"', page)
    require(all(unquote(url[len(prefix):].split("#")[0]) in manifest["files"]
                for url in links if url.startswith(prefix)), "Unpublished link in HTML")
    page_md = read("reader/map.md")
    anchors = re.findall(r'<a name="(.*?)"></a>', page_md)
    require(len(set(anchors)) == len(anchors) and set(re.findall(r"\]\(#([^)]+)\)", page_md)) <= set(anchors),
            "Missing or ambiguous map anchor")
    for anchor in ["questions", "diagnose", "evidence", "library", "radar", "methods", *[f"q{i}" for i in range(1, 7)]]:
        require(anchor in anchors and page.count(f'id="{anchor}"') == 1, ("Missing destination", anchor))
    for k in "证据 规则 计算 操作 恢复 验收 延迟 记录 症状".split():
        require(f"../{R12}#{k}" in page_md and prefix + R12 + "#" + k in unquote(page), ("Missing R12", k))
    require(not re.search(r"(?:href|name|id)=\"[^\"]*#fl-\d+", page, re.I), "Invented radar anchor")
    print("PASS: D1 19 direct links, 545 Markdown <=3 hops, 465 manuscripts <=2 hops, 485 identities, 482 landings")


EXTRA = r"""
function checkPreview(width) {
  const frame = document.querySelector("iframe");
  frame.style.width = width+"px";
  const win = frame.contentWindow, doc = frame.contentDocument, el = key => doc.getElementById(key);
  const assert = (ok, msg) => {if(!ok)throw Error(width+"px: "+msg);};
  const set = (id, v) => {
    el(id).value=v;
    el(id).dispatchEvent(new Event(id==="q"?"input":"change"));
  };
  const clear = () => el("clear").click();
  const count = () => parseInt(el("status").textContent, 10);
  const ids = () => [...el("results").querySelectorAll("article[data-key]")].map(r=>r.dataset.key);
  const text = id => el(id).textContent;
  const expectFit = note => assert(doc.documentElement.scrollWidth <= doc.documentElement.clientWidth, note+" overflow");
  const first = () => el("results").querySelector("article");
  function collect(restricted=false) {
    const observed=[], sizes=[];
    for(let n=0; n<30; n++){
      observed.push(...ids());
      sizes.push(ids().length);
      if(restricted) for(const r of el("results").children) {
        assert(r.querySelectorAll("a").length===1 && !r.querySelector("button,.evidence,.match,.peer")
           && r.innerText.includes("范围受限"),"restricted item "+r.dataset.key);
      }
      if(el("next").disabled) break;
      el("next").click();
    }
    assert(new Set(observed).size===count() && observed.length===count(),"ID set size");
    if(restricted) assert(sizes.join()==="18,18,3","X pages");
    return new Set(observed);
  }
  clear();
  assert(el("fallback").hidden && !el("lookup").hidden && !el("workspace").hidden,"script start");
  assert(el("status").getAttribute("aria-live")==="polite","status live");
  el("filters").open=true;
  set("lab","Google");
  assert(el("scope").value==="lab","implicit lab scope");
  set("level","A");
  const a=collect();
  set("level","");set("year","2025");
  const b=collect();
  const intersection=[...a].filter(id=>b.has(id));
  assert(a.size===93 && b.size===93 && intersection.length===52,"distinct Google 93 sets");
  assert(a.has("LR-401")&&!b.has("LR-401")&&b.has("LR-454")&&!a.has("LR-454")
    && intersection.includes("LR-489"),"set witnesses");
  set("level","A");
  const both=collect();
  assert(both.size===52 && intersection.every(id=>both.has(id)),"complete intersection");
  set("kind","E");
  assert(ids().sort().join()==="LR-489,LR-513,LR-529,LR-531,LR-537","engineering subset");
  set("kind","R");
  el("next").click();
  const oldPage=ids().join();
  el("scope").focus();set("scope","llm");
  assert(count()===61 && ["lab","year","kind","level"].every(k=>el(k).disabled&&!el(k).value),"clear lab filters");
  set("scope","lab");
  assert(count()===47 && text("pages").startsWith("2 /") && ids().join()===oldPage
    && doc.activeElement===el("scope"),"restore lab state and focus");
  set("scope","");
  assert(count()===485&&!el("year").value,"all clears filters");
  set("q","Ａ０５");
  first().querySelector(".peer").click();
  assert(ids().join()==="A02" && !el("trailbar").hidden,"shared peer");
  el("back").click();
  assert(ids().join()==="A05" && el("q").value==="Ａ０５" && doc.activeElement===first().querySelector(".peer"),"shared return");
  set("q","LR-560");
  first().querySelector(".peer").click();
  assert(ids().join()==="LR-560,B03","cross collection");
  set("scope","llm");
  el("guide").querySelector("button").click();
  assert(count()===2,"two readings");
  el("back").click();
  assert(count()===1 && ids()[0]==="B03" && doc.activeElement===el("guide").querySelector("button"),"return to filtered comparison");
  clear();
  set("level","X");
  assert(collect(true).size===39,"all restricted");
  set("q","LR-002");
  assert(ids().join()==="LR-002" && first().querySelectorAll("a").length===1,"X direct");
  for(const q of ["DeepSeek-R1","长文找证据","816.4"]){
    set("q",q);
    assert(!count() && !text("guide") && !el("results").querySelector(".evidence,.paired,.focus-link,.section-link")
      && text("results").includes("当前范围未命中"),"X leak "+q);
  }
  el("results").querySelector(".restore").click();
  assert(count()===1 && el("q").value==="816.4" && first().querySelector(".condition"),"clear filters only");
  for(const a of el("results").querySelectorAll("a"))
    assert(a.target==="_blank" && a.rel.includes("noopener"),"leaving local reader");
  if(width<760){el("filters").open=false;el("destinations").open=false;}
  expectFit("card");
  if(width===390) assert(first().querySelector(".section-link").getBoundingClientRect().top<844,"first tap too low");
  for (const a of doc.querySelectorAll(".tabs a, .lookup button, .section-link, .original-source, .actions a")) {
    const r=a.getBoundingClientRect();
    if(r.width) assert(r.width>=44 && r.height>=44,"tap target "+a.textContent);
  }
  const launch=doc.querySelector('.tabs [href="#questions"]');
  win.scrollTo(0,28);
  const y=win.scrollY;
  launch.click();
  assert(!el("questions").hidden && el("workspace").hidden && doc.activeElement===el("questions"),"question landing");
  el("questions").querySelector('[href="#diagnose"]').click();
  assert(!el("diagnose").hidden && text("diagnose").includes("保存超时") && text("diagnose").includes("回执"),"diagnosis");
  el("back").click();el("back").click();
  assert(!el("workspace").hidden && el("q").value==="816.4" && win.scrollY===y
    && doc.activeElement===launch,"return to result at exact scroll and focus");
  for(const link of el("destinations").querySelectorAll("a")) {
    link.click();
    assert(!el(link.hash.slice(1)).hidden,"destination");
    expectFit(link.hash);
    el("back").click();
  }
  clear();
  for(const q of ["36.1%","1.91%","6.5×","１，７１２","8164","48","60 ms"]){
    set("q",q);
    assert(!count()&&!ids().length&&text("results").includes("模型名")&&el("next").disabled,
      "loose numeric match "+q);
  }
  set("q","LR-048");assert(ids().join()==="LR-048","literal guard leaked into IDs");
  set("q","a".repeat(200));
  expectFit("long query");
  clear();
  assert(count()===485 && doc.activeElement===el("q") && el("trailbar").hidden,"clear");
  assert(win.performance.getEntriesByType("resource").length===0,"reader fetched a resource");

  const frame2=document.getElementById("static");
  frame2.style.width=width+"px";
  const no=frame2.contentDocument;
  assert(no.getElementById("lookup").hidden && !no.getElementById("fallback").hidden
    && !no.getElementById("status").textContent && !no.body.innerText.includes("正在载入索引"),"scriptless startup");
  assert(!no.querySelector("#atlas [hidden]") && no.body.innerText.includes("保存超时")
    && no.body.innerText.includes("816.4") && no.body.innerText.includes("不是两次独立复现"),"scriptless content");
  for(const a of no.querySelectorAll('a[href^="#"]')) assert(no.getElementById(a.hash.slice(1)),a.href);
  assert(no.documentElement.scrollWidth<=no.documentElement.clientWidth,"scriptless overflow");
  assert(frame2.contentWindow.performance.getEntriesByType("resource").length===0,"fallback requested data");
}
window.addEventListener("load",()=>{
  const out=document.getElementById("checks");
  if(!out.textContent.startsWith("PASS:"))return;
  try {
    for(const width of [1280,640,390,320])checkPreview(width);
    const frame=document.querySelector("iframe"),doc=frame.contentDocument;
    frame.style.width="1280px";
    doc.documentElement.style.zoom="200%";
    if(doc.documentElement.scrollWidth>doc.documentElement.clientWidth)throw Error("200% overflow");
    out.textContent="PASS: preview 1280/640/390/320, 200% CSS zoom, search, facets, X, navigation, focus, return, sandboxed no-script, zero resource loads";
  } catch(err) {out.textContent="FAIL: "+err+" "+err.stack;}
});
"""


def main():
    subprocess.run([sys.executable, "-B", str(HERE / "navigation.py"), "--check"], check=True)
    manifest = json.loads(subprocess.check_output(
        [sys.executable, "-B", str(HERE / "navigation.py"), "--manifest"], encoding="utf-8"))
    graph(manifest)
    stable_tests = runpy.run_path(str(HERE / "check-search.py"))
    stable_tests["main"](PREVIEW, stable_tests["CHECKS"] + EXTRA, fallback=True)


if __name__ == "__main__":
    main()
