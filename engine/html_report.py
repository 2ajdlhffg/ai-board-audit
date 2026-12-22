"""一页 HTML 判决报告：单文件、自包含、双击即看。

给学生看的判决书，不是仪表盘：首屏大章 + 一句话判决，红项逐条
证据/人话/去 EDA 哪里改，查不了清单全绿也不删。无外部资源、
无需联网；板图可选 base64 内嵌，无图优雅降级。

安全：工程/讲解文本全部是数据，进 HTML 前一律转义，防注入
（丝印里写 <script> 也只是普通文字）。只读，不改判决口径：
判决与门禁结论全部来自 verdict.judge / checks.run_checks 原文。
"""

from __future__ import annotations

import base64
import html

from .verdict import CHECK_NAME

# 大章文字与现有判决四档一一对应；全绿也永不盖「放心下单」
STAMP = {
    "do_not_order": ("先别下单", "red"),
    "not_ready": ("还不能下单", "red"),
    "order_with_eyes": ("先看黄项", "amber"),
    "green_with_bounds": ("没查出红黄", "green"),
}
SEV_LABEL = {"red": "红项", "yellow": "黄项", "unable": "无法检查",
             "suspect": "疑似提醒", "info": "信息"}
CLAIM_MARK = {"verified": "✅ 已证实", "refuted": "🔴 被推翻",
              "unverifiable": "⚪ 无法核验", "inference": "💭 模型推断"}

CSS = """
*{box-sizing:border-box}
body{margin:0;background:#ece7db;color:#1d1a14;
 font-family:"PingFang SC","Microsoft YaHei","Noto Sans SC",sans-serif;
 line-height:1.65}
.page{max-width:880px;margin:28px auto 48px;background:#fdfbf5;
 padding:44px 52px 36px;box-shadow:0 6px 32px rgba(60,50,30,.18);
 border:1px solid #ddd3bc}
.kicker{letter-spacing:.35em;font-size:12px;color:#8a7d5c;margin:0 0 6px}
h1{font-family:"Noto Serif SC","Songti SC",SimSun,serif;font-size:30px;
 margin:0 0 4px;line-height:1.3}
.sub{color:#6b6250;font-size:14px;margin:0 0 26px}
.casenote{border:2px solid #b91c1c;background:#fdf0f0;padding:12px 16px;
 margin:0 0 22px;font-size:15px;font-weight:700}
.verdict{position:relative;border:2px solid #1d1a14;padding:26px 28px 22px;
 margin-bottom:28px;background:#fffdf7}
.verdict .headline{font-family:"Noto Serif SC","Songti SC",SimSun,serif;
 font-size:27px;font-weight:700;line-height:1.45;margin:0 150px 10px 0}
.verdict .boundary{color:#6b6250;font-size:13.5px;margin:0 150px 14px 0}
.stamp{position:absolute;top:18px;right:22px;transform:rotate(-8deg);
 font-family:"Noto Serif SC","Songti SC",SimSun,serif;font-weight:900;
 font-size:30px;letter-spacing:.12em;padding:8px 14px 8px 18px;
 border:4px double currentColor;border-radius:6px;opacity:.92;
 background:rgba(255,255,255,.55)}
.stamp.red{color:#b91c1c}.stamp.amber{color:#b45309}.stamp.green{color:#3f6212}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{font-size:13.5px;padding:3px 12px;border-radius:999px;border:1px solid}
.chip.red{color:#b91c1c;border-color:#f0b4b4;background:#fdf0f0}
.chip.yellow{color:#92400e;border-color:#ecd29a;background:#fdf6e0}
.chip.unable{color:#57534e;border-color:#d6d0c2;background:#f5f2ea}
.chip.suspect{color:#57534e;border-color:#d6d0c2;background:#f5f2ea}
h2{font-family:"Noto Serif SC","Songti SC",SimSun,serif;font-size:20px;
 border-bottom:2px solid #1d1a14;padding-bottom:6px;margin:34px 0 16px}
h2 .n{color:#b91c1c}
.fixfirst{margin:0;padding-left:26px}
.fixfirst li{margin:8px 0}
.card{border:1px solid #e2dac6;border-left:6px solid #d6d0c2;background:#fff;
 padding:16px 20px;margin:14px 0}
.card.red{border-left-color:#b91c1c;background:#fffafa}
.card.yellow{border-left-color:#d97706;background:#fffdf4}
.card.unable,.card.suspect,.card.info{border-left-color:#a8a29e}
.tag{display:inline-block;font-size:12px;letter-spacing:.15em;padding:1px 9px;
 border-radius:3px;color:#fff;background:#78716c;margin-right:8px;
 vertical-align:2px}
.card.red .tag{background:#b91c1c}.card.yellow .tag{background:#d97706}
.card .msg{font-size:16.5px;font-weight:600;margin:2px 0 8px}
.card p{margin:4px 0;font-size:14.5px}
.card .lab{color:#8a7d5c;font-weight:700;margin-right:6px}
figure{margin:0 0 8px;text-align:center}
figure img{max-width:100%;border:1px solid #ddd3bc}
figcaption{color:#6b6250;font-size:13px;margin-top:8px}
table{border-collapse:collapse;width:100%;font-size:14.5px;margin:10px 0}
th,td{border:1px solid #e2dac6;padding:7px 12px;text-align:left}
th{background:#f5f0e0;width:46%}
.unchecked{display:grid;grid-template-columns:1fr 1fr;gap:6px 26px;
 margin:0;padding-left:20px;font-size:14.5px}
.footnote{border-top:1px dashed #c9bc97;margin-top:36px;padding-top:14px;
 color:#6b6250;font-size:13px}
pre.lecture{white-space:pre-wrap;word-break:break-word;background:#f7f3e8;
 border:1px solid #e2dac6;padding:16px 18px;font-size:13.5px;
 font-family:inherit}
@media(max-width:640px){.page{padding:26px 20px;margin:0}
 .verdict .headline,.verdict .boundary{margin-right:0}
 .stamp{position:static;display:inline-block;margin-bottom:12px}
 .unchecked{grid-template-columns:1fr}}
@media print{body{background:#fff}.page{box-shadow:none;border:none;
 margin:0;max-width:none;padding:12px}
 .card,.verdict{break-inside:avoid}}
"""


def _e(v) -> str:
    return html.escape("" if v is None else str(v), quote=True)


def _pct(v):
    return "—" if v is None else f"{v * 100:.1f}%"


def _card(f: dict) -> str:
    name = CHECK_NAME.get(f["check"], f["check"])
    return (f'<div class="card {_e(f["severity"])}">'
            f'<p class="msg"><span class="tag">{_e(SEV_LABEL.get(f["severity"], f["severity"]))}'
            f' · {_e(name)}</span>{_e(f["message"])}</p>'
            f'<p><span class="lab">证据</span>{_e(f["evidence"])}</p>'
            f'<p><span class="lab">去 EDA 哪里改</span>{_e(f["fix"])}</p></div>')


def _section(title: str, findings: list[dict], empty: str = "") -> str:
    if not findings:
        return f"<h2>{title}</h2><p>{empty}</p>" if empty else ""
    return f"<h2>{title}</h2>" + "".join(_card(f) for f in findings)


def _claims_section(outcome, lecture, claims_note=None) -> str:
    if outcome is None:
        return ("<h2>AI 讲解对账</h2><p>讲解对账还没跑：把 pack.json 喂给大模型"
                "出断言表后，重跑 audit --claims claims.json，逐句对账结果"
                "会并进这页。</p>")
    m = outcome["metrics"]
    rows = [
        ("断言总数", f"{m['claims_total']}（连接断言 {m['connection_claims']}）"),
        ("已证实 / 被推翻 / 无法核验 / 推断",
         f"{m['verified']} / {m['refuted']} / {m['unverifiable']} / {m['inference']}"),
        ("对账率（只算可核验）", _pct(m["reconciliation_rate"])),
        ("编造（不存在的位号/网络/料号）", m["fabricated"]),
        ("讲错连接", m["wrong_connections"]),
        ("讲错属性/计数", m["wrong_other"]),
        ("本应拒答却断言了电学数值", m["should_have_refused"]),
        ("推断占比", _pct(m["inference_share"])),
        ("器件覆盖率", f"{_pct(m['component_coverage'])}"
         f"（{m['components_mentioned']}/{m['components_total']}）"),
        ("拒答", f"{m['refusals']} 条"),
    ]
    out = ["<h2>AI 讲解对账</h2>"]
    if outcome.get("model"):
        mo = outcome["model"]
        out.append(f"<p>模型：{_e(mo.get('vendor', '?'))} / {_e(mo.get('name', '?'))}"
                   f"（{_e(mo.get('version', '版本未记'))}）；对账由确定性程序"
                   "完成，模型自述不算证据。</p>")
    out.append("<table>" + "".join(
        f"<tr><th>{_e(k)}</th><td>{_e(v)}</td></tr>" for k, v in rows)
        + "</table>")
    out.append("<p>少说少错刷不了分：对账率旁边永远放着覆盖率和推断占比。</p>")
    # 口径行紧贴对账表、同字号：数字不许脱离构造方式引用。调用方给了
    # 本次口径（如非盲测/穷举）就原文展示；没给也保留通用边界。
    if claims_note:
        out.append(f'<p class="scope"><strong>口径：</strong>{_e(claims_note)}</p>')
    out.append("<p>对账只核对已填进结构化断言表、且类型在 schema 内的"
               "陈述；条数与覆盖率取决于断言表怎么构造（全焊盘穷举会"
               "拉满），不等于模型自然讲解准确率。是否盲测以本页口径行/"
               "讲解原文为准。</p>")
    bad = [r for r in outcome["results"]
           if r["verdict"] in ("refuted", "unverifiable")]
    out.append("<h2>被拦下的（原文照展示）</h2>")
    if not bad:
        out.append("<p>没有。</p>")
    for r in bad:
        out.append(
            f'<div class="card {"red" if r["verdict"] == "refuted" else "unable"}">'
            f'<p class="msg"><span class="tag">{_e(CLAIM_MARK[r["verdict"]])}</span>'
            f'{_e(r["id"] or "")} {_e(r["text"] or r["claim"])}</p>'
            f'<p><span class="lab">真值/原因</span>{_e(r["truth"] or r["note"])}</p></div>')
    if outcome["refusals"]:
        out.append("<h2>拒答记录</h2><ul>" + "".join(
            f"<li>问：{_e(x.get('question'))} → 答：{_e(x.get('answer'))}</li>"
            for x in outcome["refusals"]) + "</ul>")
    if outcome["schema_errors"]:
        out.append("<h2>断言表格式错误（没进对账，如实列出）</h2><ul>"
                   + "".join(f"<li>{_e(e)}</li>"
                             for e in outcome["schema_errors"]) + "</ul>")
    if lecture:
        out.append(f'<h2>模型讲解原文</h2><pre class="lecture">{_e(lecture)}</pre>')
    return "".join(out)


def html_report(snap: dict, checks: dict, verdict: dict,
                diff: dict | None = None, outcome: dict | None = None,
                lecture: str | None = None,
                board_image: bytes | None = None,
                board_image_mime: str = "image/png",
                claims_note: str | None = None,
                case_note: str | None = None) -> str:
    """生成单文件 HTML。board_image 给了就 base64 内嵌，不给就不出图。

    case_note 是调用方给的案例披露（如这块板的来历），紧跟标题、
    在判决之前正常字号展示——截图只截上半屏也带得走。不给就不出，
    生成器不替任何一块板编来历。"""
    name = (snap.get("project") or {}).get("name") or "未命名工程"
    stamp_text, stamp_cls = STAMP.get(verdict["level"], ("判决", "amber"))
    findings = checks["findings"]
    reds = [f for f in findings if f["severity"] == "red" and f["in_verdict"]]
    yellows = [f for f in findings
               if f["severity"] == "yellow" and f["in_verdict"]]
    unable = [f for f in findings if f["severity"] == "unable"]
    rest = [f for f in findings if not f["in_verdict"]
            and f["severity"] != "unable"]
    chips = "".join([
        f'<span class="chip red">🔴 红项 {len(reds)}</span>',
        f'<span class="chip yellow">🟡 黄项 {len(yellows)}</span>',
        f'<span class="chip unable">⚪ 无法检查 {len(unable)}</span>',
        f'<span class="chip suspect">👀 疑似提醒 '
        f'{sum(1 for f in rest if f["severity"] == "suspect")}</span>',
        f'<span class="chip suspect">ℹ️ 信息 '
        f'{sum(1 for f in rest if f["severity"] == "info")}</span>',
    ])
    parts = [
        "<!DOCTYPE html>",
        '<html lang="zh-CN"><head><meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width,initial-scale=1">',
        f"<title>{_e(name)} · 下单判决报告</title>",
        f"<style>{CSS}</style></head><body><main class=\"page\">",
        '<p class="kicker">AI 画 的 板 · 我 敢 下 单 吗</p>',
        f"<h1>{_e(name)} · 下单判决报告</h1>",
        '<p class="sub">先审 AI 的嘴，再决定能不能下单。执行可以交给 AI，'
        "确认不能也交给同一个 AI——本页结论由确定性程序对工程文件逐条"
        "核对得出，只读原工程。</p>",
        (f'<p class="casenote">{_e(case_note)}</p>' if case_note else ""),
        '<section class="verdict">',
        f'<div class="stamp {stamp_cls}">{_e(stamp_text)}</div>',
        f'<p class="headline">{_e(verdict["headline"])}</p>',
        f'<p class="boundary">{_e(verdict["boundary"])}</p>',
        f'<div class="chips">{chips}</div></section>',
    ]
    if verdict["fix_first"]:
        parts.append("<h2>先修这几条</h2><ol class=\"fixfirst\">" + "".join(
            f"<li><strong>{_e(f['message'])}</strong><br>"
            f"证据：{_e(f['evidence'])}<br>在 EDA 里：{_e(f['fix'])}"
            + (f"<br><strong>⚠️ {_e(f['fix_first_note'])}</strong>"
               if f.get("fix_first_note") else "")
            + "</li>"
            for f in verdict["fix_first"]) + "</ol>"
            + (f"<p>{_e(verdict['fix_first_more'])}</p>"
               if verdict.get("fix_first_more") else ""))
    if board_image:
        b64 = base64.b64encode(board_image).decode("ascii")
        parts.append(
            f'<figure><img alt="板图" src="data:{_e(board_image_mime)};'
            f'base64,{b64}"><figcaption>随附板图（已内嵌本文件，'
            "离线可看；图上标注以图注/原文件说明为准，本工具不拿图片"
            "当检查证据）</figcaption></figure>")
    parts.append(_section(f'🔴 红项逐条（<span class="n">{len(reds)}</span>）',
                          reds, "没有红项。"))
    parts.append(_section(f"🟡 黄项逐条（{len(yellows)}）", yellows,
                          "没有黄项。"))
    parts.append(_section(f"⚪ 无法检查（{len(unable)}，不等于通过）", unable))
    parts.append(_section("👀 疑似提醒与信息（不进判决）", rest))
    stats = (checks.get("stats") or {}).get("part_kinds")
    if stats:
        parts.append(
            f"<p>料种数：基础库 {stats['basic']} 种、扩展库 "
            f"{stats['extended']} 种、未标库别 {stats['unknown_class']} 种。"
            f"{_e(stats['note'])}。</p>")
    if diff is not None:
        parts.append(
            "<h2>复检对比</h2><ul>"
            f"<li>修掉 {len(diff['fixed'])} 条："
            f"{_e('、'.join(f['id'] for f in diff['fixed']) or '无')}</li>"
            f"<li>新增 {len(diff['new'])} 条："
            f"{_e('、'.join(f['id'] for f in diff['new']) or '无')}</li>"
            f"<li>还在 {len(diff['remaining'])} 条："
            f"{_e('、'.join(f['id'] for f in diff['remaining']) or '无')}</li>"
            "</ul>")
    parts.append(_claims_section(outcome, lecture, claims_note))
    parts.append("<h2>查不了清单（全绿也不删）</h2>"
                 '<ul class="unchecked">' + "".join(
                     f"<li>{_e(x)}</li>" for x in verdict["unchecked"])
                 + "</ul>")
    parts.append(
        '<div class="footnote">诚实注脚：本页证据来自工程文件的静态解析，'
        "不冒充板厂 DFM 认证，不判断电路设计本身对不对，也不重复嘉立创EDA"
        "原生 DRC 的几何间距与短路检查——下单前请在 EDA 里跑一遍原生 DRC。"
        "单焊盘孤网连 EDA 飞线都不会生成、原生 DRC 也沉默，这类红项是"
        "静态对照结论，建议在 GUI 里人工复看（口径见对应条目原文）。"
        "无数据不等于通过；本工具永不无边界说「放心下单」。"
        f"{_e(checks.get('note') or '')}</div>")
    parts.append("</main></body></html>")
    return "\n".join(parts) + "\n"
