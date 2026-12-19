"""故障注入：只改工程副本的 .eprj3 源文件，原工程一字节不动。

四刀，刀刀对应一项门禁，预期表随 manifest 出：
1. 删一个立创编号（三层属性里凡是这个编号的 Supplier Part 全清空，
   不然下层会把料号「复活」——会议 QC 提醒过的吞注入坑）；
2. 删掉一个命名网络的全部走线（记录改成空 body 墓碑，走日志语义，
   不是删行假装没发生过）；
3. 电源网走线全改细（整网改，不是一段——一段会被长度加权吃掉）；
4. 一个元件挪出板框。

本地解析验证命中只是第一层；EDA 真打开 + format validate +
原生 DRC 是第二层，要在装了专业版的机器上跑，manifest 里留状态位。
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path

from .parse_eprj3 import build_snapshot


def _edit_lines(path: Path, transform) -> int:
    """逐行过记录日志；transform(doc_type, head, body) 返回新 body 或
    'tombstone' 或 None（不改）。返回改动行数。"""
    out, changed, doc_type = [], 0, None
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        if "||" not in line:
            out.append(line); continue
        head_text, body_text = line.split("||", 1)
        try:
            head = json.loads(head_text)
            body = json.loads(body_text.rstrip("|")) if body_text.strip("| ") else None
        except json.JSONDecodeError:
            out.append(line); continue
        if head.get("type") == "DOCHEAD":
            doc_type = (body or {}).get("docType")
        new = transform(doc_type, head, body) if body is not None else None
        if new is None:
            out.append(line)
        elif new == "tombstone":
            out.append(head_text + "||")
            changed += 1
        else:
            out.append(head_text + "||" + json.dumps(new, ensure_ascii=False,
                                                     separators=(",", ":")) + "|")
            changed += 1
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return changed


def inject(src, dst, lcsc_part: str, net: str, power_net: str,
           designator: str, pcb: str | None = None, thin_mil: float = 6) -> dict:
    src, dst = Path(src), Path(dst)
    root = src.parent if src.is_file() else src
    if dst.exists():
        raise ValueError(f"副本目录已存在，先删或换名：{dst}")
    snap = build_snapshot(src, pcb=pcb)
    board = snap["pcb"]
    comp = next((c for c in board["components"]
                 if c["designator"] == designator), None)
    if comp is None or not board.get("outline"):
        raise ValueError(f"选中的 PCB 上没有 {designator} 或没有板框")
    shutil.copytree(root, dst)
    manifest = {"source": str(src), "copy": str(dst), "pcb": board["title"],
                "eda_reopened": "待真机（format validate + EDA 打开 + 原生 DRC）",
                "injections": []}

    # 1 删料号：原理图源文件里这个编号的 Supplier Part 全清空
    def blank_part(doc_type, head, body):
        hit = False
        if body.get("key") == "Supplier Part" and body.get("value") == lcsc_part:
            body["value"] = ""; hit = True
        attrs = body.get("attributes") or {}
        if attrs.get("Supplier Part") == lcsc_part:
            attrs["Supplier Part"] = ""; hit = True
        body_attrs = body.get("attrs") or {}
        if body_attrs.get("Supplier Part") == lcsc_part:
            body_attrs["Supplier Part"] = ""; hit = True
        return body if hit else None

    n = sum(_edit_lines(p, blank_part) for p in dst.rglob("*.esch2"))
    affected = [c["designator"] for c in snap["schematic"]["components"]
                if (c.get("part") or {}).get("lcsc_part") == lcsc_part]
    manifest["injections"].append({
        "fault": f"删除立创编号 {lcsc_part}", "records_changed": n,
        "expected": [{"check": "no_lcsc_part", "severity": "red", "subject": r}
                     for r in affected]})

    pcb_file = dst / board["file"]

    # 2 删网络走线（墓碑） 3 电源改细 4 元件出框：只动 PCB 文档
    counts = {"tracks_deleted": 0, "power_thinned": 0, "moved": 0}

    def edit_pcb(doc_type, head, body):
        if doc_type != "PCB":
            return None
        if head.get("type") in ("LINE", "ARC") and body.get("netName") == net:
            counts["tracks_deleted"] += 1
            return "tombstone"
        if head.get("type") in ("LINE", "ARC") and body.get("netName") == power_net:
            body["width"] = thin_mil
            counts["power_thinned"] += 1
            return body
        if head.get("type") == "COMPONENT" and head.get("id") == comp["component_id"]:
            body["x"] = board["outline"]["bbox"][2] + 300
            counts["moved"] += 1
            return body
        return None

    _edit_lines(pcb_file, edit_pcb)
    manifest["injections"] += [
        {"fault": f"删除网络 {net} 全部走线", "records_changed": counts["tracks_deleted"],
         "expected": [{"check": "no_copper", "severity": "red或yellow(有空铺铜/内层降黄)",
                       "subject": net}]},
        {"fault": f"电源网 {power_net} 走线全改 {thin_mil}mil",
         "records_changed": counts["power_thinned"],
         "expected": [{"check": "power_width", "severity": "yellow", "subject": power_net}]},
        {"fault": f"{designator} 挪出板框 300mil", "records_changed": counts["moved"],
         "expected": [{"check": "edge", "severity": "red", "subject": designator}]},
    ]
    (dst / "injection-manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    return manifest
