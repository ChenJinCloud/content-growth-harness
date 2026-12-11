#!/usr/bin/env python3
"""Build a self-contained offline HTML Content Operations Board from profile + board JSON."""
import argparse
import html
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_profile_path = ROOT / "skills/content-growth-flow/scripts/product_profile.py"
_profile_spec = importlib.util.spec_from_file_location("harness_product_profile", _profile_path)
_profile = importlib.util.module_from_spec(_profile_spec)
_profile_spec.loader.exec_module(_profile)


HTML_TEMPLATE = """<!doctype html>
<html lang="__LOCALE__">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>__TITLE__ · Content Operations Board</title>
<style>
  :root {
    --bg: #f8fafc; --card: #ffffff; --ink: #0f172a; --muted: #475569;
    --border: #e2e8f0; --accent: __ACCENT__; --accent-soft: color-mix(in srgb, __ACCENT__ 10%, white);
    --ok: #15803d; --warn: #b45309; --radius: 12px;
  }
  * { box-sizing: border-box; }
  body { margin: 0; font: 14px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", sans-serif; background: var(--bg); color: var(--ink); }
  header { background: var(--card); border-bottom: 1px solid var(--border); padding: 16px 24px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px; }
  header h1 { margin: 0; font-size: 18px; }
  header .meta { color: var(--muted); font-size: 12px; }
  .toolbar { display: flex; gap: 8px; flex-wrap: wrap; }
  button { font: inherit; cursor: pointer; border-radius: 8px; border: 1px solid var(--border); background: var(--card); color: var(--ink); padding: 6px 12px; }
  button.primary { background: var(--accent); color: #fff; border-color: var(--accent); }
  button:hover { opacity: 0.9; }
  nav { display: flex; gap: 6px; padding: 12px 24px 0; border-bottom: 1px solid var(--border); background: var(--card); flex-wrap: wrap; }
  nav button { border: none; border-bottom: 2px solid transparent; border-radius: 0; padding: 8px 14px; color: var(--muted); background: transparent; }
  nav button.active { color: var(--accent); border-bottom-color: var(--accent); font-weight: 600; }
  main { max-width: 1120px; margin: 20px auto; padding: 0 20px 48px; }
  .panel { display: none; }
  .panel.active { display: block; }
  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 16px; }
  .card { background: var(--card); border: 1px solid var(--border); border-radius: var(--radius); padding: 16px; }
  .card h3 { margin: 0 0 6px; font-size: 15px; }
  .pill { display: inline-block; font-size: 11px; padding: 2px 8px; border-radius: 999px; background: var(--accent-soft); color: var(--accent); margin-right: 6px; font-weight: 600; }
  .pill.muted { background: #f1f5f9; color: var(--muted); }
  .pill.ok { background: #dcfce7; color: var(--ok); }
  .pill.warn { background: #fef3c7; color: var(--warn); }
  .copy-box { background: #f8fafc; border: 1px solid var(--border); border-radius: 8px; padding: 10px; margin: 10px 0; white-space: pre-wrap; font-size: 13px; }
  table { width: 100%; border-collapse: collapse; background: var(--card); border: 1px solid var(--border); border-radius: var(--radius); overflow: hidden; }
  th, td { text-align: left; padding: 10px 12px; border-bottom: 1px solid var(--border); vertical-align: top; }
  th { background: #f8fafc; font-size: 12px; color: var(--muted); }
  .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 12px; margin-bottom: 18px; }
  .stat { background: var(--card); border: 1px solid var(--border); border-radius: var(--radius); padding: 12px 16px; }
  .stat .num { font-size: 22px; font-weight: 700; color: var(--accent); }
  .stat .lbl { font-size: 12px; color: var(--muted); }
  .toast { position: fixed; right: 20px; bottom: 20px; background: #0f172a; color: #fff; padding: 8px 14px; border-radius: 8px; opacity: 0; transition: opacity 0.2s; pointer-events: none; }
  .toast.show { opacity: 1; }
</style>
</head>
<body>
<header>
  <div>
    <h1>__TITLE__ · 内容运营看板</h1>
    <div class="meta">Product ID: __PID__ · Mode: __MODE__ · 本地离线单文件（编辑自动保存在当前浏览器）</div>
  </div>
  <div class="toolbar">
    <button onclick="exportState()">导出备份 JSON</button>
    <button onclick="document.getElementById('importFile').click()">导入备份</button>
    <input id="importFile" type="file" accept=".json" style="display:none" onchange="importState(event)" />
  </div>
</header>
<nav id="tabs">
  <button class="active" data-tab="desk">分发台</button>
  <button data-tab="content">内容与排期</button>
  <button data-tab="sources">信源库</button>
  <button data-tab="loop">复盘与线索</button>
</nav>
<main>
  <section class="stats" id="stats"></section>
  <section id="panel-desk" class="panel active"></section>
  <section id="panel-content" class="panel"></section>
  <section id="panel-sources" class="panel"></section>
  <section id="panel-loop" class="panel"></section>
</main>
<div id="toast" class="toast"></div>
<script>
const DATA = __PAYLOAD__;
const STORAGE_KEY = "cgh_ops_board_" + DATA.product.id;
let state = JSON.parse(localStorage.getItem(STORAGE_KEY) || '{"sent":{}}');

function saveState() { localStorage.setItem(STORAGE_KEY, JSON.stringify(state)); }
function toast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg; el.classList.add("show");
  setTimeout(() => el.classList.remove("show"), 1800);
}
function esc(s) {
  return String(s ?? "").replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
}
function copyText(text, key) {
  navigator.clipboard.writeText(text).then(() => {
    state.sent[key] = new Date().toISOString().slice(0, 16).replace("T", " ");
    saveState(); render(); toast("已复制并标记");
  });
}
function renderStats() {
  const items = DATA.content || [];
  const published = items.filter(x => x.status === "published").length;
  const leads = (DATA.loops || []).reduce((acc, l) => acc + (l.leads || []).length, 0);
  const sources = (DATA.sources || []).filter(s => s.enabled).length;
  document.getElementById("stats").innerHTML = [
    ["内容条目", items.length],
    ["已核验发布", published],
    ["启用信源", sources],
    ["已登记脱敏线索", leads]
  ].map(([l, n]) => `<div class="stat"><div class="num">${n}</div><div class="lbl">${l}</div></div>`).join("");
}
function renderDesk() {
  const ready = (DATA.content || []).filter(x => x.distribution_copy && Object.keys(x.distribution_copy).length);
  if (!ready.length) {
    document.getElementById("panel-desk").innerHTML = '<div class="card">暂无可转发文案。完成 Step 5 后将文案写入 board-data.json 并重新运行 build_ops_board.py。</div>';
    return;
  }
  document.getElementById("panel-desk").innerHTML = '<div class="grid">' + ready.map(item => {
    const blocks = Object.entries(item.distribution_copy).map(([ch, text]) => {
      const k = item.content_id + "::" + ch;
      const done = state.sent[k];
      return `<div><div style="display:flex;justify-content:space-between;align-items:center"><strong>${esc(ch)}</strong>`
        + `<button class="${done ? '' : 'primary'}" onclick='copyText(${JSON.stringify(text)}, ${JSON.stringify(k)})'>${done ? '已复制 ' + esc(done) : '复制文案'}</button></div>`
        + `<div class="copy-box">${esc(text)}</div></div>`;
    }).join("");
    return `<div class="card"><div><span class="pill">${esc(item.route || 'quick_adapt')}</span><span class="pill muted">${esc(item.status)}</span></div>`
      + `<h3>${esc(item.title)}</h3><div class="meta">${esc(item.content_id)} · ${esc(item.account || '')} · ${esc(item.scheduled_for || '')}</div>${blocks}</div>`;
  }).join("") + '</div>';
}
function renderContent() {
  const rows = (DATA.content || []).map(x => `<tr>
    <td><code>${esc(x.content_id)}</code></td>
    <td><span class="pill">${esc(x.route || 'quick_adapt')}</span></td>
    <td><strong>${esc(x.title)}</strong><div class="meta">${esc(x.summary || '')}</div></td>
    <td>${esc(x.account || '-')}</td>
    <td>${esc(x.scheduled_for || '-')}</td>
    <td><span class="pill ${x.status === 'published' ? 'ok' : 'muted'}">${esc(x.status)}</span></td>
  </tr>`).join("");
  document.getElementById("panel-content").innerHTML = `<table><thead><tr><th>ID</th><th>路径</th><th>标题与摘要</th><th>账号</th><th>排期</th><th>状态</th></tr></thead><tbody>${rows}</tbody></table>`;
}
function renderSources() {
  const rows = (DATA.sources || []).map(s => `<tr>
    <td><code>${esc(s.id)}</code></td><td>${esc(s.platform)}</td><td>${esc(s.role)}</td><td>${esc(s.transport)}</td>
    <td><span class="pill ${s.enabled ? 'ok' : 'muted'}">${s.enabled ? 'enabled' : 'disabled'}</span></td>
  </tr>`).join("");
  document.getElementById("panel-sources").innerHTML = `<table><thead><tr><th>Source ID</th><th>平台</th><th>角色</th><th>采集方式</th><th>状态</th></tr></thead><tbody>${rows}</tbody></table>`;
}
function renderLoop() {
  const loops = DATA.loops || [];
  if (!loops.length) {
    document.getElementById("panel-loop").innerHTML = '<div class="card">暂无闭环复盘数据。</div>';
    return;
  }
  document.getElementById("panel-loop").innerHTML = '<div class="grid">' + loops.map(l => {
    const metrics = Object.entries(l.metrics || {}).map(([k, v]) =>
      `<span class="pill ${v === 'missing' ? 'warn' : 'ok'}">${esc(k)}: ${v === 'missing' ? '未采集(missing)' : esc(v)}</span>`
    ).join("");
    const leads = (l.leads || []).map(ld => `<li><code>${esc(ld.lead_id)}</code> [${esc(ld.status)}] ${esc(ld.stated_need)}</li>`).join("");
    const fb = (l.feedback_actions || []).map(a => `<li><strong>${esc(a.target_module)}</strong> (${esc(a.status)}): ${esc(a.summary)}</li>`).join("");
    return `<div class="card"><h3><code>${esc(l.content_id)}</code> · 复盘回流</h3><div class="meta">观测时间：${esc(l.observed_at)}</div>`
      + `<div style="margin:10px 0">${metrics}</div>`
      + `<strong>脱敏线索 (${(l.leads||[]).length})</strong><ul>${leads || '<li>无</li>'}</ul>`
      + `<strong>回写底座动作</strong><ul>${fb || '<li>无</li>'}</ul></div>`;
  }).join("") + '</div>';
}
function render() { renderStats(); renderDesk(); renderContent(); renderSources(); renderLoop(); }
function exportState() {
  const blob = new Blob([JSON.stringify(state, null, 2)], {type: "application/json"});
  const a = document.createElement("a"); a.href = URL.createObjectURL(blob);
  a.download = DATA.product.id + "-ops-board-backup.json"; a.click();
}
function importState(ev) {
  const file = ev.target.files[0]; if (!file) return;
  file.text().then(t => { state = JSON.parse(t); saveState(); render(); toast("已恢复备份"); });
}
document.querySelectorAll("#tabs button").forEach(btn => btn.onclick = () => {
  document.querySelectorAll("#tabs button, .panel").forEach(el => el.classList.remove("active"));
  btn.classList.add("active");
  document.getElementById("panel-" + btn.dataset.tab).classList.add("active");
});
render();
</script>
</body>
</html>
"""


def build_board(profile_path: Path, data_path: Path, output_path: Path) -> dict:
    profile = _profile.load_profile(profile_path)
    board_data = json.loads(data_path.read_text(encoding="utf-8"))
    if board_data.get("product_id") != profile["product"]["id"]:
        raise ValueError("board data product_id does not match profile")
    payload = {
        "product": profile["product"],
        "mode": profile.get("mode", "distribution"),
        "sources": profile.get("sources", []),
        "content": board_data.get("content", []),
        "loops": board_data.get("loops", []),
    }
    accent = profile.get("brand", {}).get("palette", {}).get("accent", "#1D4ED8")
    rendered = (
        HTML_TEMPLATE
        .replace("__LOCALE__", html.escape(profile["locale"]))
        .replace("__TITLE__", html.escape(profile["product"]["name"]))
        .replace("__PID__", html.escape(profile["product"]["id"]))
        .replace("__MODE__", html.escape(profile.get("mode", "distribution")))
        .replace("__ACCENT__", accent)
        .replace("__PAYLOAD__", json.dumps(payload, ensure_ascii=False).replace("</", "<\\/"))
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8")
    return {"output": str(output_path), "items": len(payload["content"]), "loops": len(payload["loops"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, required=True)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(build_board(args.profile, args.data, args.output), ensure_ascii=False))
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.exit(1, str(error) + "\n")


if __name__ == "__main__":
    main()
