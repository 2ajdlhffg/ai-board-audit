"""程序化变异测试：不让「自己注、自己抓」冒充证据。

明示注入（D2）只能证明手写的几条假话会被拦。变异测试换一个问法：
拿一批已证实的真断言，用带种子的程序随机改一处（换位号 / 换网络 /
改计数 / 改属性值），再看对账层抓住多少。改法和种子都随仓公开，
谁都能复现同一批变异体；抓不住的逐条列出来，不藏。

两个数一起报，缺一不可：
- 抓取率 = 被推翻的变异体 / 变异体总数（无法核验不算抓住）；
- 误红率 = 原真断言里被推翻的 / 原真断言总数。只会喊红的程序
  抓取率是 100%，误红率会把它揭穿。

等价变异体如实存在：比如把 R1 的料号换成同料号 R2 的料号，改完
仍然是真话。这种「没抓住」不是漏检，报告里单独说明，不预先用
对账层把它们滤掉——滤了就是自己出题自己改卷。
"""

from __future__ import annotations

import copy
import random
import re

from .verify_claims import Truth, verify

OPERATORS = ("swap_designator", "swap_net", "change_count", "change_attr")


def derive_true_claims(snap: dict) -> list[dict]:
    """没存档断言时，从快照派生真断言当变异底料。

    如实标注：派生断言证明的是对账层的判别力，不是模型成绩。
    有模型存档（claims 文件）时优先用存档，那才是真讲解的底料。
    """
    sch, pcb = snap.get("schematic") or {}, snap.get("pcb")
    claims: list[dict] = []
    for c in sch.get("components", []):
        ref = c["designator"]
        claims.append({"type": "component_exists", "subject": ref})
        part = c.get("part") or {}
        for field in ("lcsc_part", "manufacturer_part", "value"):
            if part.get(field):
                claims.append({"type": "component_attr", "subject": ref,
                               "field": field, "value": part[field]})
        for pin in c.get("pins", []):
            if pin.get("number") and pin.get("name"):
                claims.append({"type": "pin_name", "subject": ref,
                               "pin": pin["number"], "value": pin["name"]})
    for net in sch.get("named_nets", []):
        claims.append({"type": "net_exists", "net": net})
    if pcb:
        for c in pcb.get("components", []):
            if not c.get("designator") or c.get("pseudo"):
                continue
            for x in c.get("connections", []):
                if x.get("net") and x.get("pad_number") not in (None, ""):
                    claims.append({"type": "connection",
                                   "subject": c["designator"],
                                   "pin": x["pad_number"], "net": x["net"]})
    claims.append({"type": "count", "metric": "components",
                   "value": len(sch.get("components", []))})
    claims.append({"type": "count", "metric": "named_nets",
                   "value": len(sch.get("named_nets", []))})
    for i, c in enumerate(claims):
        c["id"] = f"T{i}"
    return claims


def _applicable(claim: dict) -> list[str]:
    ops = []
    if claim.get("subject") and claim["type"] != "component_exists":
        ops.append("swap_designator")
    if claim.get("subject"):
        ops.append("ghost_designator")  # 换成不存在的位号
    if claim.get("net"):
        # 存在性断言换成另一个真网络必然等价，不是有效算子
        ops += (["swap_net"] if claim["type"] == "connection" else []) + ["ghost_net"]
    if claim["type"] == "count":
        ops.append("change_count")
    if claim["type"] in ("component_attr", "pin_name"):
        ops.append("change_attr")
    return ops


def _mutate(claim: dict, op: str, rng: random.Random,
            refs: list[str], nets: list[str], attr_pool: list[str]) -> dict:
    m = copy.deepcopy(claim)
    if op == "swap_designator":
        others = [r for r in refs if r != m["subject"]] or refs
        m["subject"] = rng.choice(others)
    elif op == "ghost_designator":
        base = re.match(r"[A-Za-z]+", str(m["subject"]))
        m["subject"] = f"{base.group(0) if base else 'U'}{rng.randint(900, 999)}"
        while m["subject"] in refs:
            m["subject"] += "9"
    elif op == "swap_net":
        others = [n for n in nets if n != m["net"]] or nets
        m["net"] = rng.choice(others)
    elif op == "ghost_net":
        m["net"] = f"{m['net']}_X{rng.randint(90, 99)}"
    elif op == "change_count":
        delta = rng.choice([-5, -2, -1, 1, 2, 5, 10])
        m["value"] = max(0, int(m["value"]) + delta)
        if m["value"] == int(claim["value"]):
            m["value"] += 1
    elif op == "change_attr":
        others = [v for v in attr_pool if v != m["value"]]
        if others and rng.random() < 0.7:
            m["value"] = rng.choice(others)
        else:  # 改一位数字/加后缀，模拟模型记混料号
            text = str(m["value"])
            digits = [i for i, ch in enumerate(text) if ch.isdigit()]
            if digits:
                i = rng.choice(digits)
                text = text[:i] + str((int(text[i]) + rng.randint(1, 9)) % 10) + text[i + 1:]
            else:
                text += "X"
            m["value"] = text
    return m


def run_mutation(snap: dict, claims_doc=None, seed: int = 20261219,
                 count: int | None = None) -> dict:
    """底料只取对账已证实的断言；原断言先全量对账算误红率。"""
    source = "存档断言" if claims_doc is not None else "快照派生断言（非模型成绩）"
    doc = claims_doc if claims_doc is not None else {"claims": derive_true_claims(snap)}
    baseline = verify(snap, doc)
    true_claims = [r["claim"] for r in baseline["results"]
                   if r["verdict"] == "verified"]
    verifiable = [r for r in baseline["results"]
                  if r["verdict"] in ("verified", "refuted")]
    false_red = [r for r in baseline["results"] if r["verdict"] == "refuted"]

    t = Truth(snap)
    refs = sorted(t.sch_components)
    nets = sorted(t.all_nets)
    attr_pool = sorted({str(c["value"]) for c in true_claims
                        if c["type"] in ("component_attr", "pin_name")})
    rng = random.Random(seed)
    pool = [c for c in true_claims if _applicable(c)]
    rng.shuffle(pool)
    if count:
        pool = pool[:count]

    mutants, meta = [], []
    for i, claim in enumerate(pool):
        op = rng.choice(_applicable(claim))
        m = _mutate(claim, op, rng, refs, nets, attr_pool)
        m["id"] = f"M{i}"
        m.pop("text", None)  # 原话已不对应改后的断言，别留着误导
        mutants.append(m)
        meta.append({"id": m["id"], "operator": op, "original": claim})

    outcome = verify(snap, {"claims": mutants})
    by_id = {r["id"]: r for r in outcome["results"]}
    rows = []
    for info, m in zip(meta, mutants):
        r = by_id.get(m["id"], {})
        rows.append({**info, "mutant": m, "verdict": r.get("verdict"),
                     "truth": r.get("truth"), "note": r.get("note")})
    killed = [r for r in rows if r["verdict"] == "refuted"]
    survived = [r for r in rows if r["verdict"] == "verified"]
    unverifiable = [r for r in rows if r["verdict"] == "unverifiable"]
    per_op = {}
    for r in rows:
        bucket = per_op.setdefault(r["operator"], {"total": 0, "killed": 0})
        bucket["total"] += 1
        bucket["killed"] += r["verdict"] == "refuted"
    return {
        "seed": seed, "source": source,
        "baseline": {"claims": len(baseline["results"]),
                     "verified": len(true_claims),
                     "refuted": len(false_red),
                     "verifiable": len(verifiable),
                     "false_red_rate": round(len(false_red) / len(verifiable), 4)
                     if verifiable else None},
        "mutants_total": len(rows), "killed": len(killed),
        "survived": len(survived), "unverifiable": len(unverifiable),
        "kill_rate": round(len(killed) / len(rows), 4) if rows else None,
        "per_operator": per_op,
        "survivors": survived, "unverifiable_mutants": unverifiable,
        "note": "存活变异体多为等价变异（改完仍是真话，如同料号互换）；"
                "逐条列出供人核，不预先过滤。无法核验不算抓住。",
    }


def mutation_report(result: dict) -> str:
    b = result["baseline"]
    lines = ["# 程序化变异测试", "",
             f"种子 {result['seed']}；底料：{result['source']}。"
             "改法由程序随机选，不是手挑的假话。", "",
             "| 指标 | 数 |", "|---|---|",
             f"| 原断言 | {b['claims']}（可核验 {b['verifiable']}，已证实 {b['verified']}） |",
             f"| 误红率（真断言被推翻） | {b['refuted']}/{b['verifiable']}"
             f" = {b['false_red_rate']} |",
             f"| 变异体 | {result['mutants_total']} |",
             f"| 抓住（被推翻） | {result['killed']} |",
             f"| 存活（改完仍被证实） | {result['survived']} |",
             f"| 无法核验（不算抓住） | {result['unverifiable']} |",
             f"| 抓取率 | {result['kill_rate']} |", "",
             "## 按变异算子", "", "| 算子 | 抓住/总数 |", "|---|---|"]
    for op, v in sorted(result["per_operator"].items()):
        lines.append(f"| {op} | {v['killed']}/{v['total']} |")
    lines += ["", "## 没抓住的（逐条，不藏）", ""]
    rest = result["survivors"] + result["unverifiable_mutants"]
    if not rest:
        lines.append("没有。")
    for r in rest:
        lines.append(f"- {r['id']} [{r['operator']}/{r['verdict']}] "
                     f"原 {r['original']} → 改 {r['mutant']}"
                     + (f"；原因：{r['note']}" if r.get("note") else ""))
    lines += ["", result["note"], ""]
    return "\n".join(lines)
