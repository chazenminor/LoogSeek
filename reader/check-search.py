"""Offline regression checks for the generated reader in a local Chromium browser."""
from html import escape, unescape
from pathlib import Path
from shutil import which
from tempfile import TemporaryDirectory
import re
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
    result.textContent = "PASS: desktop 1280, mobile 390, aliases, sections, IDs, filters, pagination";
  } catch (error) { result.textContent = "FAIL: " + error; }
});
"""


def main():
    local = ["google-chrome", "chromium", "chromium-browser", "chrome", "msedge",
             "C:/Program Files/Google/Chrome/Application/chrome.exe",
             "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    browser = sys.argv[1] if len(sys.argv) > 1 else next((which(p) for p in local if which(p)), None)
    if not browser:
        raise SystemExit("Pass a local Chrome, Chromium or Edge executable path.")
    page = Path(__file__).with_name("LoogSeek-Research-Navigator.html").read_text(encoding="utf-8")
    with TemporaryDirectory(prefix="loogseek-check-", ignore_cleanup_errors=True) as temp:
        fixture = Path(temp) / "check.html"
        fixture.write_text(
            '<!doctype html><meta charset="utf-8"><pre id="checks">WAIT</pre>'
            f'<iframe height="844" srcdoc="{escape(page)}"></iframe><script>{CHECKS}</script>',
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
