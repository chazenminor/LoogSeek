"""Offline regression checks for the generated reader in a local Chromium browser."""
from html import escape, unescape
from pathlib import Path
from shutil import which
from tempfile import TemporaryDirectory
import json
import posixpath
import re
from urllib.parse import unquote
import subprocess
import sys

# Use the real embedded data, script, styles and input handlers. srcdoc keeps the
# test and reader same-origin on file: without relaxing browser security.
CHECKS = r"""
function run(frame, width) {
  frame.style.width = width + "px";
  const doc = frame.contentDocument;
  const el = id => doc.getElementById(id);
  const first = () => doc.querySelector("#results article[data-key]");
  const count = () => parseInt(el("status").textContent, 10);
  const assert = (value, label) => {if (!value) throw Error(width + " px: " + label)};
  function set(id, value) {
    el(id).value = value;
    el(id).dispatchEvent(new Event(id === "q" ? "input" : "change"));
  }
  function find(query, key) {
    set("q", query);
    assert(first()?.dataset.key === key, query + " → " + key);
    assert(doc.documentElement.scrollWidth <= doc.documentElement.clientWidth, query + " overflow");
    return first();
  }
  el("clear").click();
  assert(frame.contentWindow.innerWidth === width && count() === 485, "viewport or counts");
  el("next").click();
  assert(el("pages").textContent.startsWith("2 /"), "pagination");
  el("prev").click();
  for (const query of ["长上下文", "KV cache", "失败恢复"]) {
    doc.querySelector('[data-query="' + query + '"]').click();
    assert(count() > 0 && el("q").value === query, query);
  }
  const snapshot=el("content-commit").textContent;
  assert(/^[a-f0-9]{40}$/.test(snapshot) && /^[a-f0-9]{64}$/.test(el("build-hash").textContent), "versions");
  const prefix="https://github.com/chazenminor/LoogSeek/blob/"+snapshot+"/";
  const buttons=q=>doc.querySelector('[data-query="'+q+'"]');
  buttons("DeepSeek-R1").click();
  for (const q of ["DeepSeek-R1","deepseek r1","ＤｅｅｐＳｅｅｋ－Ｒ１"]) {
    find(q,"LR-560");
    const cards=[...el("results").querySelectorAll("article.paired")];
    assert(count()===2 && cards.length===2 && cards[1].dataset.key==="B03",q+" readings");
    assert(el("guide").innerText.includes("不是两次独立复现") &&
           el("guide").querySelector("a").href==="https://arxiv.org/abs/2501.12948v2",q+" work");
    for (const [i,anchor,page] of [[0,"#五把-64-份答卷摊开798867-和-900-到底差在哪里",60],
                                   [1,"#42-两次-rl-的前后差形状不同",9]]) {
      const row=cards[i], target=row.querySelector(".focus-link").href;
      assert(target.startsWith(prefix) && decodeURIComponent(target).endsWith(anchor),q+" focus "+i);
      assert(row.querySelector(".source-link").href==="https://arxiv.org/pdf/2501.12948v2#page="+page,q+" reference "+i);
      assert(!row.querySelector(".actions a").hash,q+" manuscript "+i);
    }
  }
  set("scope","llm"); assert(count()===1 && first().dataset.key==="B03","R1 principles");
  assert(!el("results").innerText.includes("LR-560") && !el("guide").querySelector("a[href*='evaluation.md']"),"archive leak");
  const expectedQuery = el("atlas") ? el("q").value : "DeepSeek-R1";
  el("guide").querySelector("button").click();assert(count()===2 && el("q").value===expectedQuery,"show both");
  set("scope","lab"); assert(count()===1 && first().dataset.key==="LR-560","R1 archive");
  assert(!el("results").innerText.includes("B03") && !el("guide").querySelector("a[href*='b03-']"),"principles leak");
  set("level","X"); assert(!count() && !el("guide").innerText,"X crosswalk");
  el("clear").click();
  for(const q of ["LR-560","MK-20261213-LR-560","B03"]){
    const row=find(q,q==="B03"?q:"LR-560");
    assert(count()===1 && !row.querySelector("a").hash && row.querySelector(".focus-link").hash,q);
    assert(!row.innerText.includes("\\|"),q+" escaped pipe");
    row.querySelector(".peer").click();
    assert(count()===2 && el("q").value==="DeepSeek-R1",q+" compare");
  }
  for(const [a,b] of [["A05","A02"],["A06","A03"],["A07","A13"]]){
    const row=find(a,a), target=row.querySelector("a").href;
    assert(count()===1 && row.querySelector(".peer").innerText.includes(b),a+" shared");
    row.querySelector(".peer").click();
    assert(first().dataset.key===b && count()===1 && first().querySelector("a").href===target,b+" peer");
    assert(find(b,b).querySelector(".peer").innerText.includes(a),b+" reverse");
  }
  buttons("长文找证据").click();
  const ids="LR-577,LR-562,E01,E02,E03,E04";
  assert(count()===6 && [...el("results").children].map(x=>x.dataset.key).join()===ids,"trail");
  for(const q of ["长文找证据","长上下文","long context"]){
    find(q,"LR-577");
    const links=[...el("guide").querySelectorAll("a")];
    assert(links.length===7 && links.every(a=>a.href.startsWith(prefix) && a.hash)
      && decodeURIComponent(links.at(-1).href).endsWith("round-12/README.md#证据"),q+" handoff");
  }
  set("q","长文找证据");set("scope","lab");
  assert(count()===2 && !el("guide").innerText,"filtered trail");
  el("clear").click();
  for(const q of ["LR-48","1.91","8164"]){set("q",q);assert(!count(),q+" false positive");}
  for (const q of ["B10", "τ²-Bench", "tau2-bench", "TAU² BENCH", "双控制"]) {
    const a = find(q, "B10").querySelector("a");
    assert(decodeURIComponent(a.href).endsWith("/04-benchmarks-agents.md#b10τ-bench答得像完成了不等于世界变对了"), q);
  }
  for (const q of ["H02", "τ-bench", "tau-bench"]) {
    assert(find(q, "H02").querySelector("a").href.endsWith("/h02-tau-bench.md"), q);
  }
  const queries = [
    [["816.4", "S24 prefill", "816.4 / S24 prefill"], "5.1",
     "51-有条件的实测同机同一测试窗口里prefill-和-decode-确实不同",
     "https://github.com/google-ai-edge/LiteRT-LM/tree/v0.7.0#supported-models-and-performance", "15.6"],
    [["1.91B", "E2B 参数口径", "1.91B / E2B 参数口径"], "2.1",
     "21-直接读原图算回-544b",
     "https://storage.googleapis.com/gweb-developer-goog-blog-assets/images/image6_BdtLmLG.original.jpg", "5.44B"]
  ];
  for (const [examples, section, anchor, source, value] of queries) {
    for (const q of examples) {
      const row = find(q, "LR-489");
      const a = row.querySelector("a");
      assert(count() === 1 && row.querySelectorAll(".evidence").length === 1, q + " ambiguity");
      assert(a.matches("a.section-link") && a.closest(".evidence").dataset.section === section, q);
      assert(decodeURIComponent(a.href).endsWith("/2025-06-26-gemma-3n-developer-guide.md#" + anchor), q);
      assert(row.querySelector(".original-source").href === source, q + " source");
      assert(row.querySelector(".condition").innerText && row.querySelector(".takeaway").innerText.includes(value), q);
    }
  }
  for (const q of ["LR-489", "MK-20261213-LR-489"]) {
    const row = find(q, "LR-489");
    assert(!row.querySelector("a").hash && row.querySelectorAll(".evidence").length === 2, q);
  }
  el("clear").click();
  set("scope", "lab");
  assert(count() === 424, "lab count");
  set("lab","Google");set("year","2025");assert(count()===93,"Google 2025");
  set("level","A");assert(count()===52,"Google A");
  set("kind","R");assert(count()===47,"Google A/R");
  set("kind","E");assert(count()===5,"Google A/E");
  set("scope","llm");assert(count()===61 && !el("year").value && el("year").disabled,"no hidden year");
  el("clear").click();
  set("scope","lab");
  set("level", "X");
  assert(count() === 39 && [...el("results").children].every(row => row.querySelectorAll("a").length === 1), "X");
  set("q", "816.4");
  assert(count() === 0 && !first(), "scope leak");
  set("level", "A"); set("lab", "Google"); set("kind", "E");
  assert(first()?.dataset.key === "LR-489", "combined filters");
  set("scope", "llm");
  assert(count() === 0, "scope switch");
  set("q", "");
  assert(count() === 61 && el("lab").disabled && !el("lab").value, "LLM count and facets");
  set("q", "unlisted-query-0000");
  assert(count() === 0 && el("results").querySelector(".empty"), "empty state");
}
window.addEventListener("load", () => {
  const result = document.getElementById("checks");
  try {
    for (const width of [1280, 390]) run(document.querySelector("iframe"), width);
    result.textContent = "PASS: desktop 1280, mobile 390, comparisons, shared sections, trail, aliases, IDs, filters, pagination";
  } catch (error) { result.textContent = "FAIL: " + error; }
});
"""


def check_snapshot(page):
    """Check the actual R12 second hop from the pinned commit, not the working copy."""
    root = Path(__file__).resolve().parents[1]
    pin = re.search(r'id="content-commit">([0-9a-f]{40})</code>', page)[1]
    prefix = "https://github.com/chazenminor/LoogSeek/blob/"
    commits = set(re.findall(re.escape(prefix) + r"([^/]+)/", page))
    if commits != {pin}:
        raise SystemExit(f"Mixed reader snapshots: {commits}")
    rows = json.loads(re.search(r'id="index-data" type="application/json">(.*?)</script>', page)[1])
    guide = "llm-principles/round-12/README.md"
    src = subprocess.check_output(["git", "show", f"{pin}:{guide}"], cwd=root, encoding="utf-8")
    target, = re.findall(r"\[B10 [^\]]+\]\(([^)]+)\)", src)
    second_hop = posixpath.normpath(posixpath.join(posixpath.dirname(guide), target))
    direct, = [unquote(r["url"]) for r in rows if r["id"] == "B10"]
    if "#" not in target or direct != prefix + pin + "/" + second_hop:
        raise SystemExit("R12 and direct B10 links disagree.")
    if any(r.get("level") == "X" and any(r.get(k) for k in ["head", "sections", "limit", "evidence", "conclusion"])
           for r in rows):
        raise SystemExit("Restricted reading exposed a section.")


def main(name="LoogSeek-Research-Navigator.html", checks=CHECKS, fallback=False):
    local = ["google-chrome", "chromium", "chromium-browser", "chrome", "msedge",
             "C:/Program Files/Google/Chrome/Application/chrome.exe",
             "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    browser = sys.argv[1] if len(sys.argv) > 1 else next((which(p) for p in local if which(p)), None)
    if not browser:
        raise SystemExit("Pass a local Chrome, Chromium or Edge executable path.")
    page = Path(__file__).with_name(name).read_text(encoding="utf-8")
    check_snapshot(page)
    with TemporaryDirectory(prefix="loogseek-check-", ignore_cleanup_errors=True) as temp:
        fixture = Path(temp) / "check.html"
        # The optional sandbox permits parent inspection, but cannot run the reader script.
        static = (f'<iframe id="static" sandbox="allow-same-origin" height="844" '
                  f'srcdoc="{escape(page)}"></iframe>') if fallback else ""
        fixture.write_text(
            '<!doctype html><meta charset="utf-8"><pre id="checks">WAIT</pre>'
            f'<iframe height="844" srcdoc="{escape(page)}"></iframe>{static}<script>{checks}</script>',
            encoding="utf-8",
        )
        dom = subprocess.check_output([
            browser, "--headless", "--disable-background-networking", "--disable-extensions",
            "--no-first-run", "--no-default-browser-check", "--disable-gpu",
            f"--user-data-dir={temp}/profile", "--dump-dom", fixture.as_uri(),
        ], timeout=45, encoding="utf-8", errors="replace", stderr=subprocess.DEVNULL,
           creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    result = re.search(r'<pre id="checks">([^<]+)</pre>', dom)
    if not result or not result[1].startswith("PASS:"):
        raise SystemExit(unescape(result[1]) if result else "No check result from the browser.")
    print(result[1])


if __name__ == "__main__":
    main()
