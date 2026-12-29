"""Shared helpers for the latency snapshot JSON and its rendered views."""

from __future__ import annotations

import hashlib
import re

# 探测源里的机场名 -> 对外展示名
AIRPORT_DISPLAY = {
    "XQ-Network": "小强云（XQ-Network）",
    "RenzheCloud": "忍者云（RenzheCloud）",
}

# 探测源里的机场名 -> 稳定的页面锚点
AIRPORT_ANCHOR = {
    "飞鸟云": "feiniaoyun",
    "XQ-Network": "xiaoqiangyun",
    "良心云": "liangxinyun",
    "比特云": "bityun",
    "白羊座": "baiyangzuo",
    "澜云官网": "lanyun",
    "RenzheCloud": "renzhecloud",
}

# 首页注册表机场名 -> 探测源机场名
HOME_ALIASES = {
    "小强云": "XQ-Network",
}


def display_airport(name: str) -> str:
    return AIRPORT_DISPLAY.get(name, name)


def anchor_airport(name: str) -> str:
    if name in AIRPORT_ANCHOR:
        return AIRPORT_ANCHOR[name]
    slug = re.sub(r"[^a-z0-9]+", "-", str(name).lower()).strip("-")
    if slug:
        return slug
    return "airport-" + hashlib.md5(str(name).encode("utf-8")).hexdigest()[:8]


def home_alias(name: str) -> str:
    return HOME_ALIASES.get(name, name)


def latency_level(ms: float | None) -> str:
    if ms is None:
        return "none"
    if ms <= 200:
        return "good"
    if ms <= 350:
        return "mid"
    return "high"


def format_ms(ms: float | None) -> str:
    if ms is None:
        return "—"
    return f"{round(ms)}ms"


def format_rate(reachable: int, tested: int) -> str:
    if not tested:
        return "—"
    return f"{reachable / tested * 100:.1f}%"


def format_generated(generated_at: str) -> str:
    if generated_at.endswith("+0800"):
        return generated_at[:-5] + "（UTC+8）"
    return generated_at


def sorted_summaries(summaries: list[dict]) -> list[dict]:
    return sorted(
        summaries,
        key=lambda s: (
            s.get("median_ms") is None,
            s.get("median_ms") if s.get("median_ms") is not None else 0,
            s.get("airport", ""),
        ),
    )


def sorted_nodes(nodes: list[dict]) -> list[dict]:
    return sorted(
        nodes,
        key=lambda n: (
            n.get("latency_ms") is None,
            n.get("latency_ms") if n.get("latency_ms") is not None else 0,
            n.get("node", ""),
        ),
    )


def fastest_node(nodes: list[dict]) -> dict | None:
    reachable = [n for n in nodes if n.get("latency_ms") is not None]
    if not reachable:
        return None
    return min(reachable, key=lambda n: n["latency_ms"])
