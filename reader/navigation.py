"""Build the opt-in reading map on the stable navigator's verified export."""
from collections import Counter, defaultdict
from hashlib import sha256
from html import escape
from pathlib import Path
from urllib.parse import quote, unquote
import argparse
import json
import posixpath
import re
import subprocess
import sys
import unicodedata

from crosswalk import require

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PREVIEW = "LoogSeek-D2-Preview.html"
R12 = "llm-principles/round-12/README.md"
ARCHIVE = "tech-blog-archive/"
RADAR = "frontier-labs/README.md"
LEDGER = ARCHIVE + "tracking/research-value-index.md"
REVIEW = ARCHIVE + "tracking/reading-quality-review.md"
DESTINATIONS = {
    "questions": "按问题读", "evidence": "对照与证据", "library": "浏览资料",
    "radar": "前沿观察", "methods": "方法与记录",
}
# Freeze group membership, order *inside* each group, labels and relative
# landings, not the row order in R12. Renew only after reviewing a change.
GROUP_SHA = "1f8527c0a5e86269529d3066e07300927772e84c87df17f26ffeeb2b723c69a5"


def stable(*flags):
    return subprocess.check_output(
        [sys.executable, "-B", str(HERE / "build.py"), *flags], cwd=ROOT, encoding="utf-8")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def digest(obj):
    return sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "Repeated navigation key")
    return obj


def compile_questions(data, spec, prefix):
    groups = defaultdict(list)
    group_of = {}
    for r in data:
        if r["scope"] != "llm":
            continue
        group_of[r["id"]] = r["group"]
        groups[r["group"]].append([r["id"], r["title"], r["zh"], r["url"].removeprefix(prefix)])
    require(digest(groups) == GROUP_SHA, "Review changed R12 labels, members or landings before rebuilding.")
    resolved = []
    used = set()
    for i, question in enumerate(spec["questions"], 1):
        require(question["key"] == f"q{i}" and len(question["groupKeys"]) == 3, question)
        membership = {}
        for representative in question["groupKeys"]:
            title = group_of[representative]
            require(title not in used, ("R12 group reused", title))
            used.add(title)
            membership[title] = [entry[0] for entry in groups[title]]
        ids = [item for group in membership.values() for item in group]
        require(question["first"] in ids and question["turn"] in ids, question)
        resolved.append(dict(question, groups=membership, size=len(ids)))
    require(used == groups.keys() and len(used) == 18, "R12 groups omitted")
    require([q["size"] for q in resolved] == [10, 10, 11, 10, 10, 10], "Check question counts")
    return resolved


def compile_symptoms(spec, items, prefix):
    text = read(R12)
    headings = re.findall(r"^## (.+)$", text, re.M)
    for key in ["症状", "记录", "索引", *spec["symptoms"]]:
        require(headings.count(key) == 1, ("Missing or ambiguous R12 anchor", key))
    lines = text.split("## 症状\n", 1)[1].split("\n## ", 1)[0]
    rows = re.findall(r"^\| ([^|]+?) \| \[([^]]+)\]\(#\2\)：([^|]+?) \|", lines, re.M)
    require(len(rows) == 7 and [r[1] for r in rows] == list(spec["symptoms"]), "Check R12 symptoms")
    symptoms = []
    for label, anchor, check in rows:
        section = text.split(f"## {anchor}\n", 1)[1].split("\n## ", 1)[0]
        refs = re.findall(r"\[([A-K]\d{2}) [^]]+\]\(([^)]+)\)", section)
        require(refs, ("Missing R12 evidence", anchor))
        for ident, rel in refs:
            expected = posixpath.normpath(posixpath.join(posixpath.dirname(R12), rel))
            require(unquote(items[ident]["url"].removeprefix(prefix)) == expected,
                    ("R12 reference disagrees with index", anchor, ident))
        symptoms.append(dict(label=label, anchor=anchor, check=check,
                             advice=spec["symptoms"][anchor], refs=[r[0] for r in refs]))
    return symptoms


def provenance(manifest, items):
    frontier = read(RADAR)
    entries = re.findall(r"^- \*\*(FL-\d+) · (.+?)｜", frontier, re.M)
    groups = defaultdict(list)
    for key, team in entries:
        groups[team].append(key)
    require(len(groups) == 9 and groups["Qwen"] == ["FL-06", "FL-08"]
            and [k for k, _ in entries] == [f"FL-{n:02}" for n in range(1, 11)], "Review frontier groups")
    date, = re.findall(r"首轮核查：(\d{4}-\d\d-\d\d)", frontier)
    batches = re.findall(r"\]\((reading-quality-batch-\d+\.md)\)", read(REVIEW))
    require(batches == [f"reading-quality-batch-{n:02}.md" for n in range(1, 16)], "Check acceptance series")
    paths = [ARCHIVE + "tracking/" + name for name in batches]
    require(set(paths) == {k for k, v in manifest["files"].items() if v == "acceptance-batch"}, "Batch drift")
    tail = read(paths[-1])
    limited = re.findall(r"^\| (MK-\d+-LR-\d+) \|", tail, re.M)
    require(len(set(limited)) == len(limited) == 4 and "范围受限的证据复核" in tail
            and all(items[key]["level"] == "X" for key in limited), "Review final batch limits")
    return dict(teams=groups, checked=date, batches=paths, limited=len(limited))


def navigation(manifest, spec, prefix):
    data = manifest["readings"]
    items = {r["id"]: r for r in data}
    require(len(items) == len({r["short"] for r in data}) == 485, "Ambiguous ID")
    require(all(r["url"].startswith(prefix) for r in data), "Mixed content snapshots")
    cards = [(r, c) for r in data for c in r.get("sections", [])]
    for r, _ in cards:
        require(r["scope"] == "lab" and r["level"] != "X", r["id"])
    # Compare the same NFKC, case and separator classes as the browser.
    aliases = {}
    guides = manifest["guides"]
    reserved = {guides["sameWork"]["title"].lower().replace("-", " "), guides["route"]["query"],
                "长上下文", "long context", "kv cache", "失败恢复"}
    for r in data:
        for target in [r, *r.get("sections", [])]:
            for query in target.get("queries", target.get("aliases", [])):
                s = unicodedata.normalize("NFKC", query).lower()
                key = " ".join("".join(" " if c == "_" or unicodedata.category(c) == "Pd"
                                       else c for c in s).split())
                ident = r["id"], target.get("number", "")
                require(key and key not in reserved and not re.search(r"[/、,;]", key)
                        and not re.fullmatch(r"lr ?\d+|mk ?\d{8} ?lr ?\d+|[a-k]\d{2}", key)
                        and aliases.setdefault(key, ident) == ident, ("Alias conflict or reserved term", query))
    nav = dict(questions=compile_questions(data, spec, prefix),
               symptoms=compile_symptoms(spec, items, prefix), **provenance(manifest, items))
    nav["coverage"] = dict(questions=len(nav["questions"]), groups=sum(len(q["groups"]) for q in nav["questions"]),
                           memberships=sum(q["size"] for q in nav["questions"]), symptoms=len(nav["symptoms"]),
                           teams=len(nav["teams"]), batches=len(nav["batches"]), cards=len(cards),
                           cardReadings=len({r["id"] for r, _ in cards}),
                           noAutomaticOrCard=sum(not any(r.get(k) for k in ("evidence", "conclusion", "limit", "sections"))
                                                 for r in data))
    return nav


class Directory:
    """Write both views together. Only content paths may become pinned URLs."""

    def __init__(self, prefix, paths):
        self.prefix, self.paths = prefix, paths
        self.md = ["<!-- Generated by reader/navigation.py. -->", "", "# LoogSeek · 阅读地图 | Reader map", ""]
        self.html = []
        self.ids, self.targets = set(), set()

    def anchor(self, key, title):
        require(key not in self.ids and re.fullmatch(r"[a-z0-9-]+", key), key)
        if self.ids:
            self.html.append("</section>")
        self.ids.add(key)
        self.md.extend([f'<a name="{key}"></a>', "", "## " + title, ""])
        self.html.append(f'<section id="{key}" tabindex="-1"><h2>{escape(title)}</h2>')

    def write(self, text, tag="p"):
        self.md.extend([("### " if tag == "h3" else "") + text, ""])
        self.html.append(f"<{tag}>{escape(text)}</{tag}>")

    def link(self, label, target):
        if target.startswith(self.prefix):
            target = unquote(target[len(self.prefix):])
        attrs = ""
        if target.startswith("#"):
            self.targets.add(target[1:])
            md = url = target
        elif target.startswith("https://"):
            require("github.com/chazenminor/LoogSeek/" not in target, ("Unpinned link", target))
            md = url = target
        else:
            path, _, fragment = target.partition("#")
            require(path in self.paths and not path.startswith("reader/"), ("Not in content snapshot", path))
            if fragment and path in [R12, ARCHIVE + "quick-jump.md"]:
                s = read(path)
                require(s.count(f'\n## {fragment}\n') + s.count(f'<a name="{fragment}"></a>') == 1, target)
            md = "../" + target
            url = self.prefix + quote(path, safe="/") + ("#" + quote(fragment, safe="") if fragment else "")
        if url.startswith("https://"):
            attrs = ' target="_blank" rel="noopener noreferrer"'
        return f"[{label}]({md})", f'<a href="{escape(url)}"{attrs}>{escape(label)}</a>'

    def links(self, *rows, title=""):
        md, html = zip(*(self.link(*row) for row in rows))
        self.md.extend([("**" + title + "**　" if title else "") + " · ".join(md), ""])
        label = f"<strong>{escape(title)}</strong>" if title else ""
        self.html.append('<div class="links">' + label + "\n".join(html) + "</div>")

    def finish(self):
        require(self.targets <= self.ids, ("Unresolved map links", self.targets - self.ids))
        return "\n".join(self.md), "\n".join([*self.html, "</section>"])


def directory(manifest, nav, spec, prefix):
    d = Directory(prefix, manifest["files"])
    data = manifest["readings"]
    items = {r["id"]: r for r in data}
    labs = [r for r in data if r["scope"] == "lab"]
    counts = nav["coverage"]
    guides = manifest["guides"]
    work, trail = guides["sameWork"], guides["route"]
    cards = [(r, c) for r in data for c in r.get("sections", [])]
    principles = R12 + "#索引"

    def read_link(key):
        item = items[key]
        return key + " · " + (item["zh"] or item["title"]), item["url"]

    def back(*extra):
        d.links(("全仓地图", "#explore"), *extra)

    d.md.extend([
        f"**试读版** · {len(labs)} 条公司档案 · {counts['memberships']} 项原理精读。按编号计，不代表独立研究数。", "",
        f"1. **我有线索。** [下载单文件检索版]({PREVIEW})（Download raw file），查编号、术语或核过的数字。",
        "2. **我想弄懂一个问题。** [从六问开始](#questions) · [按七种症状排查](#diagnose) · [原始诊断课](../" + R12 + ")。",
        "3. **我想核对证据。** [R1 的三种分数](#same-work) · [预填充快，解码也快吗？](#cards)", "",
        f"不下载，页内搜编号：[公司总表](../{LEDGER}) · [原理总目](#questions)。"
        " [原版检索与维护](README.md) · [回到首页](../README.md)", "",
    ])
    d.anchor("explore", "全仓地图 | Explore")
    d.links(*[(label, "#" + key) for key, label in DESTINATIONS.items()])
    d.links(("七种症状", "#diagnose"), ("长文找证据", "#long-context"), ("同源对读", "#same-work"),
            ("手核卡", "#cards"))
    d.write("打开原稿后，用浏览器返回原位置。单独下载的文件只含索引、导读和核过的卡片，不含整篇原稿。")
    d.md.extend(["[对读指南](compare.md) · [历轮课程](../llm-principles/README.md) · "
                 "[专题与背景](../tech-blog-archive/README.md)", ""])

    d.anchor("questions", "按问题读 | Questions")
    d.write("不知道论文名？先选你想解释的现象。已经遇到故障，直接看诊断。")
    d.links(("按七种症状排查", "#diagnose"), ("R12 原始索引", principles), ("长文找证据", "#long-context"))
    for i, q in enumerate(nav["questions"], 1):
        d.links((f"{i:02} · {q['label']}（{q['size']} 项）", "#" + q["key"]))
    back()
    for i, q in enumerate(nav["questions"], 1):
        d.anchor(q["key"], f"{i:02} · {q['label']}")
        for label, key, body in [("从这里读", "first", "start"), ("转到另一层", "turn", "pivot")]:
            d.links(read_link(q[key]), title=label)
            d.write(q[body])
        d.write("检查题：" + q["check"])
        if "companion" in q:
            ref = q["companion"]
            item = items[ref["id"]]
            require(item["scope"] == "lab" and item["level"] != "X", ref)
            card = next((c for c in item.get("sections", []) if c["number"] == ref["section"]), None)
            d.links((item["short"] + (f" §{card['number']}" if card else " · 打开原稿"),
                     card["url"] if card else item["url"]), ("核对条件", "#cards"),
                    title="公司旁证，不计入原理")
        d.write(f"本问 {q['size']} 项", "h3")
        for title, keys in q["groups"].items():
            d.links(*(read_link(k) for k in keys), title=title)
        back(("六问目录", "#questions"), ("上一问", f"#q{i-1}") if i > 1 else ("症状", "#diagnose"),
             ("下一问", f"#q{i+1}") if i < 6 else ("七种症状", "#diagnose"), ("核对证据", "#evidence"))

    d.anchor("diagnose", "按症状排查 | Diagnose")
    d.write("这是合成财报任务，用来练习诊断，不是模型成绩。先看已留记录，找出最早能证明的偏差。")
    for symptom in nav["symptoms"]:
        d.write(symptom["label"], "h3")
        d.links(("先查" + symptom["anchor"] + "：" + symptom["check"], R12 + "#" + symptom["anchor"]))
        d.write(symptom["advice"])
        d.links(*(read_link(key) for key in symptom["refs"]), title="本节依据")
    d.write("例题：R24 按当年披露，120 ÷ 100 − 1 = 20%。R25 用重列的上年数，156 ÷ 135 − 1 ≈ 15.56%。"
            "若错用旧数 120，就会得到 30%，名次也反过来。先查 135 是否送达，再查分母。两个同比不是三年同口径序列。")
    back(("记下这次排查", R12 + "#记录"), ("换个症状", R12 + "#症状"), ("六问目录", "#questions"))

    d.anchor("evidence", "对照与证据 | Evidence")
    d.write("有几篇解读，不等于有几份独立证据。先确认同源、同节还是同一专题，再查版本、单位和比较条件。")
    d.links(("同源 · R1 的三种分数", "#same-work"), ("同节 · 编号不同", "#shared"),
            ("同专题 · 长文找证据", "#long-context"), ("核查具体数字", "#cards"))
    d.write("原稿入口只定位文章；证据、结论、边界等章节按原稿标题定位；对读说明解释为什么并列。手核卡另附条件和原始资料。")
    back(("按问题读", "#questions"))
    d.anchor("same-work", work["title"] + " · 一份报告，两种读法")
    d.write(work["note"])
    d.links(("同源 · arXiv:" + work["arxiv"], work["source"]))
    for step in work["readings"]:
        d.write(step["question"], "h3")
        d.write(step["why"])
        d.links((step["short"] + " " + step["label"], step["url"]),
                (f'{work["version"]} · {step["sourceLabel"]} · 第 {step["page"]} 页', step["source"]))
    back(("对照与证据", "#evidence"), ("同节合读", "#shared"))

    d.anchor("shared", "合写在同一节，保留各自的编号")
    d.write("同节不代表同一研究。查编号仍能分别找到两项。")
    for pair in guides["sharedSections"]:
        d.links(*(read_link(k) for k in pair))
    back(("对照与证据", "#evidence"), ("长文找证据", "#long-context"))

    d.anchor("long-context", trail["title"])
    d.write(f'搜“{trail["query"]}”按下面的顺序读，搜“长上下文”还会找到同主题的其他条目。')
    for n, step in enumerate(trail["steps"], 1):
        d.links((f'{n:02} · {step["short"]} · {step["label"]}', step["url"]))
        d.write(step["why"])
    d.links(("R12 · 证据诊断（教学出口，不另计数）", trail["url"]))
    d.write(trail["exit"])
    back(("对照与证据", "#evidence"), ("长文与模态", "#q3"))

    d.anchor("cards", "核查具体数字 | Evidence cards")
    d.write(f"{len(cards)} 张手核卡，来自 {counts['cardReadings']} 份公司档案。未单独核成卡的内容请查原稿。")
    for r, card in cards:
        d.write(f"{r['short']} §{card['number']} · {card['label']}", "h3")
        d.write(card["takeaway"])
        d.write("条件：" + card["condition"])
        d.links(("打开本节", card["url"]), (card["sourceLabel"], card["source"]), ("完整档案", r["url"]))
    back(("对照与证据", "#evidence"), ("服务到底快在哪里？", "#q5"))

    d.anchor("library", "浏览资料 | Library")
    d.links(("全部公司档案", LEDGER), ("公司与年份", ARCHIVE + "quick-jump.md#labs"),
            ("分级与范围", ARCHIVE + "quick-jump.md#levels"))
    companies = Counter(r["lab"] for r in labs)
    levels = Counter(r["level"] for r in labs)
    kinds = Counter((r["kind"], r["kindLabel"]) for r in labs)
    d.links(*[(f"{name} · {n}", f"{ARCHIVE}lab-reports/{name.lower()}/README.md")
              for name, n in companies.items()])
    years = sorted({r["date"][:4] for r in labs})
    precision = Counter(len(r["date"]) for r in labs)
    d.write(f"档案日期 {years[0]}–{years[-1]}，不是入库日期。{precision[10]} 条精确到日，{precision[7]} 条只到月。"
            "同月先列已知日期，日期相同时按完整编号排列。")
    d.links(*[(f"{tier} · {label} {levels[tier]}", ARCHIVE + "by-priority/" + path + ".md")
              for tier, label, path in [("A", "优先精读", "a-deep-read"), ("B", "按需查阅", "b-reference"),
                                        ("C", "速览", "c-skim"), ("X", "范围受限", "x-limited")]])
    d.write("主类型：" + " · ".join(f"{code} {label} {n}" for (code, label), n in sorted(kinds.items())) + "。")
    d.write("A/B/C 说明先读什么。X 标记核查范围，并不代表价值低。阅读级别与主类型独立：LR-489 是 A/E，LR-002 是 X/R。")
    d.links(("六问目录", "#questions"), ("完整原理总目", principles), ("历轮课程", "llm-principles/README.md"),
            ("初版书单（非完整目录）", "llm-principles/reading-list.md"))
    d.links(("跨篇专题", ARCHIVE + "quick-jump.md#trails"),
            ("背景长文 · 自动研究循环", ARCHIVE + "background/autoresearch-rsi-experimental-loop.md"))
    back(("前沿观察", "#radar"), ("方法与记录", "#methods"))

    d.anchor("radar", "前沿观察 | Radar")
    d.write(f"截至 {nav['checked']} 首轮核查，{len(nav['teams'])} 个团队，"
            f"{sum(map(len, nav['teams'].values()))} 组材料。未复现实验，不计入精读总数。")
    d.links(("打开观察站，页内搜组号", RADAR))
    d.write(" · ".join(f"{team} {' / '.join(ids)}" for team, ids in nav["teams"].items()))
    d.write("Qwen 的两组材料属于同一团队。FL-09 和 FL-10 的语种、任务和指标不同，只宜并列，不排胜负。")
    back(("浏览资料", "#library"), ("方法与记录", "#methods"))

    d.anchor("methods", "方法与记录 | Methods")
    d.write("为什么未收？查公司核查记录中的原件、归并和排除理由。候选条数不等于核过的稿件数。")
    for label, path in spec["methods"]:
        d.links((label, path))
    d.write("按批次核对", "h3")
    d.write(f"共 {len(nav['batches'])} 批。尾批 {nav['limited']} 项只做范围受限的证据复核，不能当作全文技术精读。"
            "DeepSeek / Kimi 的独立记录不混入这里。")
    d.links(*[(f"第 {i:02} 批", path) for i, path in enumerate(nav["batches"], 1)])
    d.links(*spec["history"], title="历史记录，不是现行规程")
    d.links(*[(label, ARCHIVE + f"lab-reports/{label.lower()}/index-2024-03-2026-11.md")
              for label in ("Anthropic", "OpenAI", "Google")], title="旧索引，不作计数依据")
    d.md.extend(["[下载、重建和验证](README.md) · [回到仓库首页](../README.md)", ""])
    back(("浏览资料", "#library"), ("回到六问", "#questions"))
    return d.finish()


def embed(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c").replace(">", "\\u003e")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    flags = parser.add_mutually_exclusive_group()
    flags.add_argument("--manifest", action="store_true", help="export the verified index plus navigation")
    flags.add_argument("--check", action="store_true", help="check both stable and preview artifacts without writing")
    args = parser.parse_args()
    if args.check:
        stable("--check")
    manifest = json.loads(stable("--manifest"))
    pin = manifest["contentCommit"]
    prefix = f"https://github.com/chazenminor/LoogSeek/blob/{pin}/"
    names = ["navigation.py", "navigation.json", "preview.html", "preview.js", "search.js"]
    inputs = {key: read("reader/" + key) for key in names}
    build = digest(dict(stable=manifest["buildSHA256"], inputs=inputs))
    spec = json.loads(inputs["navigation.json"], object_pairs_hook=unique)
    nav = navigation(manifest, spec, prefix)
    md, atlas = directory(manifest, nav, spec, prefix)
    if args.manifest:
        manifest.update(navigation=nav, previewBuildSHA256=build,
                        previewOutputs={"reader/map.md": "reader-output", "reader/" + PREVIEW: "reader-output"})
        sys.stdout.buffer.write((json.dumps(manifest, ensure_ascii=False) + "\n").encode())
        return

    readings = manifest["readings"]
    years = sorted({r["date"][:4] for r in readings if r["scope"] == "lab"}, reverse=True)
    examples = [c["queries"][0] for r in readings for c in r.get("sections", [])]
    html = (inputs["preview.html"].replace("__CONTENT__", pin).replace("__BUILD__", build)
            .replace("__YEARS__", "".join(f"<option>{year}</option>" for year in years))
            .replace("__EXAMPLES__", "".join(f'<button type="button" data-query="{escape(q)}">{escape(q)}</button>'
                                           for q in examples))
            .replace("__DESTINATIONS__", "".join(f'<a href="#{key}">{label}</a>' for key, label in DESTINATIONS.items()))
            .replace("__MAP__", atlas).replace("__BASE__", prefix.rstrip("/"))
            .replace("__GUIDES__", embed(manifest["guides"])).replace("__DATA__", embed(readings))
            .replace("__SEARCH__", inputs["search.js"]).replace("__PREVIEW__", inputs["preview.js"]))
    for name, value in [("map.md", md), (PREVIEW, html)]:
        target = HERE / name
        if args.check:
            require(target.is_file() and read("reader/" + name) == value, f"Stale: {name}. Run reader/navigation.py.")
        else:
            target.write_bytes(value.encode())
    print(f"Preview: {len(readings)} IDs; source {pin}; SHA-256 {build}; {nav['coverage']}")


if __name__ == "__main__":
    main()
