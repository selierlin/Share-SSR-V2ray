#!/usr/bin/env python3
"""把探测机的原始延迟结果脱敏为公开 JSON，并生成 LATENCY.md。

用法：
  ssh <probe-host> 'cat /opt/clash-speedtest/results/latency-latest.json' | python3 scripts/update_latency.py
  python3 scripts/update_latency.py --input /path/to/latency-latest.json
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

from latency_utils import (
    display_airport,
    format_generated,
    format_ms,
    format_rate,
    sorted_nodes,
    sorted_summaries,
)

SENSITIVE_NODE_RE = re.compile(r"https?://|www\.|token=|password|passwd|密码|订阅地址", re.I)
REPO_URL = "https://github.com/selierlin/Share-SSR-V2ray"
LATENCY_URL = "https://selierlin.github.io/Share-SSR-V2ray/latency/"


def _latency_value(value, label: str):
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{label} 不是数字：{value!r}")
    if value < 0:
        raise ValueError(f"{label} 不能为负数：{value}")
    return round(float(value), 2)


def sanitize(raw: dict) -> dict:
    if not isinstance(raw, dict):
        raise ValueError("顶层必须是 JSON 对象")

    generated_at = raw.get("generated_at")
    if not isinstance(generated_at, str) or not generated_at.strip():
        raise ValueError("缺少 generated_at")

    summaries_in = raw.get("summaries")
    if not isinstance(summaries_in, list) or not summaries_in:
        raise ValueError("缺少 summaries 或为空")

    summaries = []
    for item in summaries_in:
        if not isinstance(item, dict):
            raise ValueError("summaries 中存在非对象条目")
        airport = str(item.get("airport") or "").strip()
        if not airport:
            raise ValueError("summaries 条目缺少 airport")
        tested = int(item.get("tested") or 0)
        reachable = int(item.get("reachable") or 0)
        if tested < 0 or reachable < 0 or reachable > tested:
            raise ValueError(f"{airport} 的测试数量不合理：reachable={reachable}, tested={tested}")
        summaries.append(
            {
                "airport": airport,
                "tested": tested,
                "reachable": reachable,
                "min_ms": _latency_value(item.get("min_ms"), f"{airport}.min_ms"),
                "median_ms": _latency_value(item.get("median_ms"), f"{airport}.median_ms"),
                "max_ms": _latency_value(item.get("max_ms"), f"{airport}.max_ms"),
            }
        )

    known_airports = {s["airport"] for s in summaries}
    nodes_in = raw.get("nodes")
    if not isinstance(nodes_in, list):
        raise ValueError("缺少 nodes")

    nodes = []
    for item in nodes_in:
        if not isinstance(item, dict):
            continue
        airport = str(item.get("airport") or "").strip()
        if airport not in known_airports:
            continue
        name = str(item.get("node") or "").strip()
        if not name:
            continue
        if SENSITIVE_NODE_RE.search(name):
            raise ValueError(f"节点名疑似包含链接或凭证，请人工确认后再发布：{name[:80]}")
        nodes.append(
            {
                "airport": airport,
                "node": name,
                "type": str(item.get("type") or "").strip(),
                "latency_ms": _latency_value(item.get("latency_ms"), f"{airport}/{name}.latency_ms"),
            }
        )

    return {"generated_at": generated_at.strip(), "summaries": summaries, "nodes": nodes}


def md_cell(value: object) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def render_markdown(data: dict) -> str:
    summaries = sorted_summaries(data["summaries"])
    nodes = data["nodes"]
    total_tested = sum(s["tested"] for s in summaries)
    total_reachable = sum(s["reachable"] for s in summaries)

    lines = [
        "# 节点延迟参考",
        "",
        f"[在线看板]({LATENCY_URL}) · [项目首页]({REPO_URL})",
        "",
        f"- 最近探测：{format_generated(data['generated_at'])}",
        "- 探测线路：广州移动",
        "- 测试方式：clash-speedtest fast，每节点向 `dl.google.com` 发起 6 次 HEAD 请求",
        f"- 总体可达：{total_reachable} / {total_tested}",
        "",
        "> 仅反映延迟与可达性，不代表下载速度、流媒体解锁能力或长期稳定性。此文件由 `scripts/update_latency.py` 手动更新。",
        "",
        "## 机场概览",
        "",
        "| 机场 | 可达/测试 | 可达率 | 最低 | 中位延迟 | 最高 |",
        "|---|---:|---:|---:|---:|---:|",
    ]

    for s in summaries:
        lines.append(
            "| {airport} | {reachable}/{tested} | {rate} | {min_ms} | {median} | {max_ms} |".format(
                airport=md_cell(display_airport(s["airport"])),
                reachable=s["reachable"],
                tested=s["tested"],
                rate=format_rate(s["reachable"], s["tested"]),
                min_ms=format_ms(s["min_ms"]),
                median=format_ms(s["median_ms"]),
                max_ms=format_ms(s["max_ms"]),
            )
        )

    lines += ["", "## 节点明细", ""]
    for s in summaries:
        airport = s["airport"]
        ap_nodes = sorted_nodes([n for n in nodes if n["airport"] == airport])
        lines += [
            "<details>",
            f"<summary>{md_cell(display_airport(airport))} · 可用 {s['reachable']} / {s['tested']}</summary>",
            "",
            "| 节点 | 协议 | 延迟 |",
            "|---|---:|---:|",
        ]
        for n in ap_nodes:
            latency = "不可达" if n["latency_ms"] is None else format_ms(n["latency_ms"])
            lines.append(f"| {md_cell(n['node'])} | {md_cell(n['type'])} | {latency} |")
        lines += ["", "</details>", ""]

    lines.append("")
    return "\n".join(lines)


def write_atomic(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(content, encoding="utf-8")
    os.replace(tmp, path)


def main() -> int:
    parser = argparse.ArgumentParser(description="脱敏延迟探测结果并生成公开文件")
    parser.add_argument("--input", default="-", help="原始 JSON 路径，- 表示从 stdin 读取")
    parser.add_argument("--json-out", default="data/latency.json", help="公开 JSON 输出路径")
    parser.add_argument("--md-out", default="LATENCY.md", help="Markdown 摘要输出路径")
    args = parser.parse_args()

    try:
        raw_text = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
        raw = json.loads(raw_text)
        data = sanitize(raw)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"更新失败：{exc}", file=sys.stderr)
        return 1

    write_atomic(Path(args.json_out), json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    write_atomic(Path(args.md_out), render_markdown(data))
    print(f"已更新 {args.json_out} 与 {args.md_out}（探测时间 {data['generated_at']}）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
