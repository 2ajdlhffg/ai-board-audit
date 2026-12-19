"""Markdown 报告：D2 先做讲解断言对账部分，门禁与判决 D3 接上。

被拦下的原文照展示，不删改；查不了的明说没查。
"""

from __future__ import annotations

MARK = {"verified": "✅ 已证实", "refuted": "🔴 被推翻",
        "unverifiable": "⚪ 无法核验", "inference": "💭 模型推断"}


def _pct(v):
    return "—" if v is None else f"{v * 100:.1f}%"


def reconciliation_report(snap: dict, outcome: dict,
                          lecture: str | None = None) -> str:
    m = outcome["metrics"]
    lines = [f"# {snap.get('project', {}).get('name')} · AI 讲解对账报告", ""]
    if outcome.get("model"):
        mo = outcome["model"]
        lines += [f"模型：{mo.get('vendor', '?')} / {mo.get('name', '?')}"
                  f"（{mo.get('version', '版本未记')}）；"
                  "对账由确定性程序完成，模型自述不算证据。", ""]
    lines += [
        "## 对账总表", "",
        "| 指标 | 数 |", "|---|---|",
        f"| 断言总数 | {m['claims_total']}（连接断言 {m['connection_claims']}） |",
        f"| 已证实 / 被推翻 / 无法核验 / 推断 | {m['verified']} / {m['refuted']}"
        f" / {m['unverifiable']} / {m['inference']} |",
        f"| 对账率（只算可核验） | {_pct(m['reconciliation_rate'])} |",
        f"| 编造（不存在的位号/网络/料号） | {m['fabricated']} |",
        f"| 讲错连接 | {m['wrong_connections']} |",
        f"| 讲错属性/计数 | {m['wrong_other']} |",
        f"| 本应拒答却断言了电学数值 | {m['should_have_refused']} |",
        f"| 推断占比 | {_pct(m['inference_share'])} |",
        f"| 器件覆盖率 | {_pct(m['component_coverage'])}"
        f"（{m['components_mentioned']}/{m['components_total']}） |",
        f"| 拒答 | {m['refusals']} 条 |", "",
        "少说少错刷不了分：对账率旁边永远放着覆盖率和推断占比。", "",
    ]
    bad = [r for r in outcome["results"]
           if r["verdict"] in ("refuted", "unverifiable")]
    lines += ["## 被拦下的（原文照展示）", ""]
    if not bad:
        lines += ["没有。", ""]
    for r in bad:
        lines.append(f"- {MARK[r['verdict']]} `{r['id'] or ''}` "
                     f"{r['text'] or r['claim']}")
        lines.append(f"  - 真值/原因：{r['truth'] or r['note']}")
    if bad:
        lines.append("")
    if outcome["refusals"]:
        lines += ["## 拒答记录", ""]
        for x in outcome["refusals"]:
            lines.append(f"- 问：{x.get('question')} → 答：{x.get('answer')}")
        lines.append("")
    if outcome["schema_errors"]:
        lines += ["## 断言表格式错误（没进对账，如实列出）", ""]
        lines += [f"- {e}" for e in outcome["schema_errors"]] + [""]
    lines += ["## 逐条对账", "", "| id | 类型 | 判定 | 证据/真值 |", "|---|---|---|---|"]
    for r in outcome["results"]:
        detail = (r["evidence"] or r["truth"] or r["note"] or "").replace("|", "／")
        lines.append(f"| {r['id'] or ''} | {r['type']} | {MARK[r['verdict']]} | {detail} |")
    lines += ["", "## 没查什么", "",
              "本报告只核讲解断言与工程文件是否一致。电路功能、镜像、极性电气方向、"
              "封装与实物、耐压、外壳配合、实时库存都没查；几何间距与短路请跑"
              "嘉立创EDA原生 DRC。", ""]
    if lecture:
        lines += ["## 模型讲解原文", "", lecture, ""]
    return "\n".join(lines)
