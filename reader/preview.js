// D2 progressively enhances the stable reader. Its queries, metadata, cards and
// crosswalk are still resolved by search.js. No URL, storage or network state.
(() => {
  "use strict";
  if (!by("status").textContent) return; // Keep the static fallback if the index failed.
  const history = [];
  const compact = matchMedia("(max-width:759px)");
  const cards = new Map(data.map(r => [r.short, r]));
  const entry = name => by(name).value;
  const current = () => Object.fromEntries(facets.map(k => [k, entry(k)]));
  const assign = values => facets.forEach(k => { by(k).value = values?.[k] || ""; });
  let pane = "", priorScope = "", savedLab = null;

  // A month-only date sorts behind all of that month's known days. Preserve
  // R12 order for principles and leave comparison/trail ordering to search.js.
  data.sort((a,b) => a.scope !== b.scope ? (a.scope === "llm" ? -1 : 1) :
    a.scope === "llm" ? 0 : b.date.localeCompare(a.date) || a.id.localeCompare(b.id));

  function layout() {
    by("filters").open = !compact.matches;
    by("destinations").open = !compact.matches;
  }
  compact.addEventListener("change", layout);
  layout();

  function activate(key) {
    pane = key;
    by("atlas").hidden = !key;
    by("workspace").hidden = !!key;
    for (const node of by("atlas").children) node.hidden = node.id !== key;
    for (const link of document.querySelectorAll(".tabs a")) link.removeAttribute("aria-current");
    const tab = !key ? by("find") : /^(questions|diagnose|q\d)$/.test(key)
      ? document.querySelector('.tabs [href="#questions"]') :
      /^(evidence|cards|shared|same-work|long-context)$/.test(key)
        ? document.querySelector('.tabs [href="#evidence"]') : null;
    if (tab) tab.setAttribute("aria-current","page");
    by("trailbar").hidden = !history.length;
  }
  function remember(trigger) {
    const selectedId = trigger.closest("[data-key]")?.dataset.key;
    history.push({pane, scope:entry("scope"), query:entry("q"), facets:current(), page,
      open:by("filters").open, menu:by("destinations").open, savedLab, selectedId,
      scrollY:window.scrollY, fromGuide:!!trigger.closest('#guide'), trigger});
    by("trailbar").hidden = false;
  }
  function restore() {
    const state = history.pop();
    if (!state) return;
    by("scope").value = state.scope;
    by("q").value = state.query;
    savedLab = state.savedLab;
    assign(state.facets);
    page = state.page;
    by("filters").open = state.open;
    by("destinations").open = state.menu;
    render(false);
    sync();
    activate(state.pane);
    const row = state.selectedId && by("results").querySelector('[data-key="' + state.selectedId + '"]');
    const target = state.trigger.isConnected ? state.trigger :
      state.fromGuide ? by("guide").querySelector("button") : row?.querySelector(".peer");
    if (state.selectedId && !row) by("status").append(" · 原条目已不在此页，已回到页首。");
    (target || by("status")).focus({preventScroll:true});
    window.scrollTo(0, target ? state.scrollY : 0);
  }
  by("back").addEventListener("click", restore);

  function loseFilters() {
    savedLab = null;
    by("scope").value = "";
    assign();
    render();
    sync();
    by("q").focus();
  }
  function chip(label, action) {
    const b = make("button",label + " ×");
    b.type = "button";
    b.addEventListener("click", action);
    by("chips").append(b);
  }
  function showFilters() {
    priorScope = entry("scope");
    const active = facets.filter(k => entry(k));
    by("chips").replaceChildren();
    by("filter-label").textContent = active.length ? "筛选 " + active.length + " · " + by("scope").selectedOptions[0].text : "筛选与示例";
    if (priorScope) chip(by("scope").selectedOptions[0].text, loseFilters);
    for (const key of active) chip(by(key).selectedOptions[0].text, () => {
      by(key).value = "";
      render();
      sync();
      by("q").focus();
    });
  }
  // Unreviewed numerical literals must not turn into independent digit tokens
  // and accidentally match record numbers (e.g. 36.1% matching LR-136).
  function numericMiss(hit) {
    const raw = entry("q").normalize("NFKC").trim();
    if (hit || !/^[+−-]?\d[\d,.'\s]*(?:[%‰×]|倍|[a-z]+(?:\/[a-z]+)?)?$/iu.test(raw)) return false;
    page = 0;
    by("status").textContent = "0 条结果";
    by("pages").textContent = "";
    by("prev").disabled = by("next").disabled = true;
    by("guide").replaceChildren();
    by("results").replaceChildren(make("article","","empty"));
    return true;
  }
  function showEmpty(numberOnly) {
    const box = by("results").querySelector(".empty");
    if (!box) return;
    const narrowed = !!entry("scope");
    box.replaceChildren(make("h3", numberOnly ? "这个数字还没有手核定位" : narrowed ? "当前范围未命中" : "没有匹配的索引项"));
    if (numberOnly) box.append(make("p","试试模型名、标题或完整编号。按年份找资料，请用年份筛选。"));
    box.append(make("p","可查编号、标题、主题、标题线索和少量手核词。这里不搜全文。"));
    if (narrowed) {
      const retry = make("button", "清除筛选，保留输入","restore");
      retry.type = "button";
      retry.addEventListener("click",loseFilters);
      box.append(retry);
    }
    const actions = make("div","","actions");
    addLink(actions,"原理总目",by("questions").querySelector('a[href*="round-12/README.md"]').href);
    addLink(actions,"公司总表",by("library").querySelector('a[href*="research-value-index.md"]').href);
    box.append(actions);
  }
  function explain(row, shortcutHit) {
    const item = cards.get(row.dataset.key);
    if (!item || item.level === "X") return;
    const raw = entry("q").trim();
    const id = code(aliasKey(raw));
    const exact = [item.id,item.short].some(s => code(s.toLowerCase()) === id);
    const hit = shortcutHit?.item === item;
    const reason = hit ? (shortcutHit.section ? "手核词" : "别名") :
      exact ? "编号" : row.classList.contains("paired") ? "同源对读" :
      steps.has(item.id) && raw === trail.query ? "专题路线" :
      norm(item.title + " " + item.zh).includes(norm(raw)) ? "标题" : "主题或标题线索";
    if (raw) row.querySelector(".meta").after(make("p", "命中：" + reason + " · " + raw, "match"));
    if (hit && shortcutHit.section) {
      row.classList.add("direct");
      row.querySelector(".match").after(make("h3", display(item.zh || item.title)),
        make("p", "原稿小节：" + shortcutHit.section.heading, "meta wide"));
    } else if (exact && !item.sections) {
      row.append(make("p","尚未单独核成卡，请查看原稿。","meta"));
    }
  }
  function sync() {
    showFilters();
    const hit = shortcut(entry("q"));
    showEmpty(numericMiss(hit));
    for (const row of by("results").querySelectorAll("article[data-key]")) explain(row,hit);
    for (const a of by("workspace").querySelectorAll('a[href^="https://"]')) {
      a.target = "_blank";
      a.rel = "noopener noreferrer";
    }
    by("trailbar").hidden = !history.length;
  }

  // Store the lab filters *before* the stable reader clears them for principles.
  by("scope").addEventListener("change", () => {
    if (entry("scope") === "llm" && priorScope === "lab")
      savedLab = {facets:current(), page, query:entry("q")};
    if (!entry("scope")) { savedLab = null; assign(); }
    if (entry("scope") === "lab" && priorScope === "llm") assign(savedLab?.facets);
  }, true);
  by("scope").addEventListener("change", () => {
    if (entry("scope") === "lab" && priorScope === "llm" && savedLab?.query === entry("q")) {
      page = savedLab.page;
      render(false);
    }
    sync();
  });
  for (const k of facets) {
    by(k).addEventListener("change", () => { if (entry(k)) by("scope").value = "lab"; }, true);
    by(k).addEventListener("change", sync);
  }
  by("q").addEventListener("input", () => { activate(""); sync(); });
  document.querySelector("form").addEventListener("submit", () => { activate(""); sync(); });
  by("clear").addEventListener("click", () => {
    history.length = 0;
    savedLab = null;
    activate("");
    sync();
  });
  for (const id of ["next","prev"]) by(id).addEventListener("click", () => {
    sync();
    by("status").focus({preventScroll:true});
    by("status").scrollIntoView({block:"start"});
  });

  // Only a deliberate navigation action adds a return point. Keep typed text
  // and scroll offsets in this tab; the downloaded file never stores queries.
  document.addEventListener("click", e => {
    const link = e.target.closest('a[href^="#"]');
    if (link && !e.ctrlKey && !e.metaKey && !e.shiftKey && !e.altKey) {
      e.preventDefault();
      const key = link.id === "find" ? "" : link.hash.slice(1);
      if (key !== pane) remember(link);
      if (compact.matches) {
        by("destinations").open = false;
        by("filters").open = false;
      }
      activate(key);
      window.scrollTo(0,0);
      (key ? by(key) : by("q")).focus({preventScroll:true});
      return;
    }
    const btn = e.target.closest("button");
    if (!btn) return;
    if (btn.closest("#guide")) {
      e.stopPropagation();
      remember(btn);
      loseFilters();
    } else if (btn.matches("[data-query], #results .peer")) {
      remember(btn);
    }
  }, true);
  document.addEventListener("click", e => {
    if (!e.target.matches("[data-query], .peer")) return;
    if (compact.matches) by("filters").open = false;
    activate("");
    sync();
  });
  // A peer button's old article is removed by the stable search handler. The
  // captured event still bubbles along the original path, so no observer or
  // timer is required to synthesize a return point.
  render();
  sync();
  const initial = location.hash.slice(1);
  activate(by(initial)?.parentElement === by("atlas") ? initial : "");
  by("lookup").hidden = false;
  by("fallback").hidden = true;
})();
