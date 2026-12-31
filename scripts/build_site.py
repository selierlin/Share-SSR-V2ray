#!/usr/bin/env python3
"""Build GitHub Pages content from the repository's Markdown sources."""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from latency_utils import (
    anchor_airport,
    display_airport,
    fastest_node,
    format_generated,
    format_ms,
    format_rate,
    home_alias,
    latency_level,
    sorted_nodes,
    sorted_summaries,
)


REPO_URL = "https://github.com/selierlin/Share-SSR-V2ray"
SOURCE_URL = f"{REPO_URL}/blob/master/1-share-ssr-v2ray.md"

# 站点绝对地址（含尾斜杠）。迁移自定义域名时只改这一处：
# canonical、og:url、sitemap.xml、robots.txt 全部由它推导。
SITE_BASE = "https://selierlin.github.io/Share-SSR-V2ray/"
SITE_NAME = "Share SSR V2ray"

# Google Search Console「HTML 标记」验证。删除本行会导致 GSC 掉所有权。
GOOGLE_SITE_VERIFICATION = "O_76VXLiuuWKoZ7mVEi3XaKBPBZdt0diYCyNwaTeArY"

# Bing Webmaster Tools「HTML Meta Tag」验证。
BING_SITE_VERIFICATION = "E8DE5838B76EF135ACAE44E9820DB2B2"

ANALYTICS_SNIPPET = (
    '<script async src="https://tongji.linliang.top/script.js" '
    'data-website-id="b8b50806-c8aa-42c4-98e7-a630e13b7004"></script>'
)


@dataclass
class Service:
    name: str
    url: str
    annual_plan: str
    monthly_plan: str
    other_plan: str
    direct_access: str
    note: str


@dataclass(frozen=True)
class Guide:
    slug: str
    source: str
    title: str
    platform: str
    summary: str


GUIDES = (
    Guide("clash-party-windows", "Clash/Clash_Windows.md", "Clash Party Windows", "Windows", "导入 Clash / Mihomo 订阅、选择节点并开启系统代理。"),
    Guide("clash-party-macos", "Clash/Clash_Mac.md", "Clash Party macOS", "macOS", "在 Mac 上导入订阅、选择节点并配置系统代理。"),
    Guide("clash-meta-android", "Clash/Clash_Android.md", "Clash Meta for Android", "Android", "导入 Clash / Mihomo 订阅并建立 Android VPN 连接。"),
    Guide("v2rayn-windows", "V2ray/V2rayN_Windows.md", "v2rayN Windows", "Windows", "在 Windows 上导入订阅、更新节点并配置代理模式。"),
    Guide("v2rayng-android", "V2ray/V2ray_Android.md", "v2rayNG Android", "Android", "在 Android 上导入订阅、更新节点并开启 VPN。"),
)


def render_meta(title: str, description: str, path: str, og_type: str = "website") -> str:
    url = SITE_BASE + path
    title_attr = html.escape(title, quote=True)
    description_attr = html.escape(description, quote=True)
    return "\n  ".join(
        [
            f'<meta name="description" content="{description_attr}">',
            f'<link rel="canonical" href="{url}">',
            f'<meta property="og:type" content="{og_type}">',
            f'<meta property="og:site_name" content="{SITE_NAME}">',
            f'<meta property="og:title" content="{title_attr}">',
            f'<meta property="og:description" content="{description_attr}">',
            f'<meta property="og:url" content="{url}">',
            '<meta property="og:locale" content="zh_CN">',
            '<meta name="twitter:card" content="summary">',
        ]
    )


def clean_cell(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip())


def parse_link(value: str) -> tuple[str, str]:
    match = re.fullmatch(r"\[([^]]+)\]\(([^)]+)\)", value.strip())
    if not match:
        return value.strip(), "#"
    return clean_cell(match.group(1)), match.group(2).strip()


def parse_table(lines: list[str], start: int) -> tuple[list[Service], int]:
    rows: list[Service] = []
    index = start
    while index < len(lines):
        line = lines[index].strip()
        if not line.startswith("|"):
            break
        cells = [clean_cell(cell) for cell in line.strip("|").split("|")]
        if len(cells) != 6:
            index += 1
            continue
        if index == start or all(set(cell) <= {"-", ":", " "} for cell in cells) or "~~" in cells[0]:
            index += 1
            continue
        name, url = parse_link(cells[0])
        rows.append(Service(name, url, *cells[1:]))
        index += 1
    return rows, index


def parse_source(source: str) -> tuple[list[Service], list[Service]]:
    lines = source.splitlines()
    normal: list[Service] = []
    low_cost: list[Service] = []
    current: list[Service] | None = None
    index = 0
    while index < len(lines):
        line = lines[index].strip()
        if line == "## 注册站点":
            current = normal
        elif line == "## 免费与低价机场":
            current = low_cost
        elif line.startswith("## "):
            current = None
        if current is not None and line.startswith("| 机场 | 年付套餐 |"):
            rows, index = parse_table(lines, index)
            current.extend(rows)
            continue
        index += 1
    return normal, low_cost


DATA_LATENCY_PATH = Path("data/latency.json")


def load_latency(path: Path = DATA_LATENCY_PATH) -> dict | None:
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or not isinstance(data.get("summaries"), list):
            raise ValueError("缺少 summaries")
        if not data["summaries"]:
            raise ValueError("summaries 为空")
        if not isinstance(data.get("nodes"), list):
            raise ValueError("缺少 nodes")
        return data
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"警告：延迟数据读取失败，跳过延迟模块：{exc}", file=sys.stderr)
        return None


def render_home_latency(service_name: str, latency_map: dict[str, dict]) -> str:
    airport = home_alias(service_name)
    summary = latency_map.get(airport)
    if not summary or not summary.get("tested"):
        return ""
    tested = int(summary.get("tested") or 0)
    reachable = int(summary.get("reachable") or 0)
    median = summary.get("median_ms")
    if median is None:
        content = f'<span class="latency-dot is-none"></span><span>当前不可达 <strong>{reachable}/{tested}</strong></span>'
    else:
        level = latency_level(median)
        content = (
            f'<span class="latency-dot is-{level}"></span>'
            f'<span>延迟中位 <strong>{format_ms(median)}</strong> · 可用 {reachable}/{tested}</span>'
        )
    return (
        f'<a class="service-latency" href="latency/#{anchor_airport(airport)}">{content}'
        '<span class="service-latency-arrow" aria-hidden="true">详情 →</span></a>'
    )


def render_card(service: Service, category: str, rank: int, latency_line: str = "") -> str:
    details = [
        ("年付套餐", service.annual_plan),
        ("月付套餐", service.monthly_plan),
        ("其它套餐", service.other_plan),
        ("注册页访问", service.direct_access),
    ]
    detail_html = "".join(
        f'<div class="detail"><span>{html.escape(label)}</span><strong>{html.escape(value)}</strong></div>'
        for label, value in details
    )
    note = "" if service.note == "—" else f'<p class="note">{html.escape(service.note)}</p>'
    safe_url = html.escape(service.url, quote=True)
    latency_block = f"\n  {latency_line}" if latency_line else ""
    return f"""<article class="service-card">
  <div class="card-heading">
    <h3>{html.escape(service.name)}</h3>
    <a class="register-button" href="{safe_url}" target="_blank" rel="nofollow sponsored noopener"
       data-umami-event="airport-register" data-umami-event-airport="{html.escape(service.name)}"
       data-umami-event-rank="{rank}" data-umami-event-category="{html.escape(category)}">立即注册<span aria-hidden="true"> ↗</span></a>
  </div>
  <div class="details">{detail_html}</div>{latency_block}
  {note}
</article>"""


def render_group(
    title: str,
    services: list[Service],
    description: str = "",
    latency_map: dict[str, dict] | None = None,
    start_rank: int = 1,
) -> str:
    description_html = f'<p class="group-description">{html.escape(description)}</p>' if description else ""
    cards = "\n".join(
        render_card(
            service,
            title,
            rank,
            render_home_latency(service.name, latency_map) if latency_map is not None else "",
        )
        for rank, service in enumerate(services, start=start_rank)
    )
    anchor = "low-cost" if title.startswith("免费") else "recommended"
    return f"""<section class="service-group" id="{anchor}">
  <div class="section-heading">
    <p class="eyebrow">{len(services)} 个选项</p>
    <h2>{html.escape(title)}</h2>
    {description_html}
  </div>
  <div class="service-grid">
{cards}
  </div>
</section>"""


def guide_cards(base: str = "") -> str:
    return "\n".join(
        f"""<article class="guide-card">
  <p class="platform">{html.escape(guide.platform)}</p>
  <h3>{html.escape(guide.title)}</h3>
  <p>{html.escape(guide.summary)}</p>
  <a class="text-link" href="{base}guides/{guide.slug}/">查看教程 →</a>
</article>"""
        for guide in GUIDES
    )


def render_latency_page(data: dict) -> str:
    summaries = sorted_summaries([s for s in data.get("summaries", []) if isinstance(s, dict)])
    nodes = [n for n in data.get("nodes", []) if isinstance(n, dict)]
    total_tested = sum(int(s.get("tested") or 0) for s in summaries)
    total_reachable = sum(int(s.get("reachable") or 0) for s in summaries)
    overall_rate = format_rate(total_reachable, total_tested)
    generated = html.escape(format_generated(str(data.get("generated_at") or "")))

    table_rows: list[str] = []
    mobile_cards: list[str] = []
    detail_blocks: list[str] = []

    for summary in summaries:
        airport = str(summary.get("airport") or "")
        display = html.escape(display_airport(airport))
        anchor = anchor_airport(airport)
        tested = int(summary.get("tested") or 0)
        reachable = int(summary.get("reachable") or 0)
        rate_text = format_rate(reachable, tested)
        rate_width = round(reachable / tested * 100, 1) if tested else 0
        median = summary.get("median_ms")
        level = latency_level(median)
        median_text = "全部不可达" if tested and reachable == 0 else format_ms(median)
        ap_nodes = sorted_nodes([n for n in nodes if n.get("airport") == airport])
        fast = fastest_node(ap_nodes)
        fast_text = (
            "最快 · "
            + html.escape(
                f"{fast.get('node', '')} · {fast.get('type', '')} · {format_ms(fast.get('latency_ms'))}"
            )
            if fast
            else "暂无可用节点"
        )
        detail_meta = f"中位 {median_text}" if median is not None else median_text

        table_rows.append(
            f"""<tr>
          <th scope="row"><a class="latency-airport-name" href="#{anchor}">{display}</a><span class="latency-airport-sub">{fast_text}</span></th>
          <td>{reachable} / {tested}</td>
          <td><span class="latency-rate"><span class="latency-rate-bar"><i style="width: {rate_width}%"></i></span><span>{rate_text}</span></span></td>
          <td>{format_ms(summary.get("min_ms"))}</td>
          <td><span class="latency-badge is-{level}">{median_text}</span></td>
          <td>{format_ms(summary.get("max_ms"))}</td>
        </tr>"""
        )
        mobile_cards.append(
            f"""<article class="latency-mobile-card">
        <div class="latency-mobile-head"><a class="latency-airport-name" href="#{anchor}">{display}</a><span class="latency-badge is-{level}">{median_text}</span></div>
        <div class="latency-mobile-meta"><span>可达 <strong>{reachable}/{tested}</strong></span><span>可达率 <strong>{rate_text}</strong></span></div>
        <div class="latency-mobile-meta"><span>最低 {format_ms(summary.get("min_ms"))}</span><span>最高 {format_ms(summary.get("max_ms"))}</span></div>
        <p class="latency-mobile-fast">{fast_text}</p>
      </article>"""
        )

        node_rows: list[str] = []
        for node in ap_nodes:
            latency = node.get("latency_ms")
            if latency is None:
                latency_html = '<span class="latency-badge is-none">不可达</span>'
            else:
                latency_html = f'<span class="latency-badge is-{latency_level(latency)}">{format_ms(latency)}</span>'
            node_rows.append(
                "<tr>"
                f'<td class="latency-node-name">{html.escape(str(node.get("node") or ""))}</td>'
                f"<td>{html.escape(str(node.get('type') or ''))}</td>"
                f"<td>{latency_html}</td>"
                "</tr>"
            )
        if not node_rows:
            node_rows.append('<tr><td colspan="3" class="latency-empty">暂无节点明细</td></tr>')

        detail_blocks.append(
            f"""<details class="latency-airport-details" id="{anchor}">
      <summary><span class="latency-summary-name">{display}</span><span class="latency-summary-meta">可用 {reachable}/{tested} · {detail_meta}</span></summary>
      <div class="latency-node-wrap">
        <table class="latency-node-table">
          <thead><tr><th>节点</th><th>协议</th><th>延迟</th></tr></thead>
          <tbody>{''.join(node_rows)}</tbody>
        </table>
      </div>
    </details>"""
        )

    page_title = f"节点延迟参考｜{SITE_NAME}"
    description = "各机场节点的延迟与可达性参考，包含中位延迟、可达率和节点明细；由广州移动线路定期探测。"
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  {render_meta(page_title, description, "latency/")}
  <meta name="theme-color" content="#f7f8fc">
  <title>{html.escape(page_title)}</title>
  <link rel="stylesheet" href="../style.css">
  {ANALYTICS_SNIPPET}
</head>
<body class="latency-page">
  <header class="latency-hero">
    <nav class="nav shell" aria-label="主导航">
      <a class="brand" href="../">Share SSR V2ray</a>
      <div class="nav-links">
        <a href="../#recommended">注册推荐</a>
        <a href="../#low-cost">免费 / 低价</a>
        <a href="./">延迟参考</a>
        <a href="../guides/">客户端教程</a>
        <a href="{REPO_URL}" target="_blank" rel="noopener">GitHub ↗</a>
      </div>
    </nav>
    <div class="shell latency-hero-inner">
      <div class="latency-title-row">
        <div>
          <p class="eyebrow">LATENCY REPORT · 广州移动</p>
          <h1>节点延迟参考</h1>
          <p class="latency-meta">最近探测：<strong>{generated}</strong> · 每日 20:50 自动探测</p>
        </div>
        <p class="latency-lead">每节点向 <code>dl.google.com</code> 发起 6 次 HEAD 请求，仅测延迟与可达性。<br>不代表下载速度、流媒体解锁能力或长期稳定性。</p>
      </div>
    </div>
  </header>

  <main class="shell latency-main">
    <section class="latency-stats" aria-label="总体概览">
      <div class="latency-stat"><span class="latency-stat-label">覆盖机场</span><strong>{len(summaries)}</strong><span class="latency-stat-sub">含暂不可达机场</span></div>
      <div class="latency-stat"><span class="latency-stat-label">测试节点</span><strong>{total_tested}</strong><span class="latency-stat-sub">每节点 6 次请求</span></div>
      <div class="latency-stat"><span class="latency-stat-label">可达节点</span><strong>{total_reachable}</strong><span class="latency-stat-sub">完成代理请求</span></div>
      <div class="latency-stat"><span class="latency-stat-label">整体可达率</span><strong>{overall_rate}</strong><span class="latency-stat-sub">{total_reachable} / {total_tested}</span></div>
    </section>

    <section class="latency-panel">
      <div class="latency-panel-head">
        <div>
          <h2>机场延迟总览</h2>
          <p>按中位延迟排序，暂不可达的机场排在最后。</p>
        </div>
        <div class="latency-legend" aria-label="延迟阈值">
          <span><i class="latency-dot is-good"></i>≤200ms</span>
          <span><i class="latency-dot is-mid"></i>200–350ms</span>
          <span><i class="latency-dot is-high"></i>&gt;350ms</span>
        </div>
      </div>
      <div class="latency-table-wrap">
        <table class="latency-table">
          <thead>
            <tr>
              <th scope="col">机场 / 最快节点</th>
              <th scope="col">可达 / 测试</th>
              <th scope="col">可达率</th>
              <th scope="col">最低</th>
              <th scope="col">中位延迟</th>
              <th scope="col">最高</th>
            </tr>
          </thead>
          <tbody>
            {''.join(table_rows)}
          </tbody>
        </table>
      </div>
      <div class="latency-mobile-list">
        {''.join(mobile_cards)}
      </div>
      <p class="latency-panel-note">延迟为广州移动线路的代理请求耗时；受线路、时段和节点负载影响，仅供参考。</p>
    </section>

    <section class="latency-details-section">
      <div class="latency-section-head">
        <div>
          <h2>节点明细</h2>
          <p>点击机场展开；可用节点按延迟由低到高排列，不可达节点排在最后。</p>
        </div>
      </div>
      <div class="latency-details">
        {''.join(detail_blocks)}
      </div>
    </section>
  </main>

  <footer class="footer shell">
    <span>Share SSR V2ray</span>
    <span>延迟数据来自广州移动线路 · 仅供参考</span>
  </footer>
  <script>
    (() => {{
      const openTarget = () => {{
        if (!location.hash) return;
        const el = document.getElementById(decodeURIComponent(location.hash.slice(1)));
        if (el && el.tagName === "DETAILS") el.open = true;
      }};
      openTarget();
      window.addEventListener("hashchange", openTarget);
    }})();
  </script>
</body>
</html>
"""


def render_page(normal: list[Service], low_cost: list[Service], latency_map: dict[str, dict] | None = None) -> str:
    generated = date.today().isoformat()
    title = "机场推荐与代理订阅注册入口"
    description = "整理机场与代理订阅注册信息，以及 Clash Party、v2rayN 和 v2rayNG 客户端配置教程入口。"
    latency_nav = '<a href="latency/">延迟参考</a>' if latency_map is not None else ""
    normal_group = render_group("注册站点", normal, "适合希望直接注册并自行选择套餐的用户。", latency_map)
    low_group = render_group(
        "免费与低价机场", low_cost, "适合轻度使用或临时备用；购买前请先核对服务商当前规则。",
        latency_map, start_rank=len(normal) + 1,
    )
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="google-site-verification" content="{GOOGLE_SITE_VERIFICATION}">
  <meta name="msvalidate.01" content="{BING_SITE_VERIFICATION}">
  {render_meta(title, description, "")}
  <meta name="theme-color" content="#f7f8fc">
  <title>{title}</title>
  <link rel="stylesheet" href="style.css">
  {ANALYTICS_SNIPPET}
</head>
<body>
  <header class="hero">
    <nav class="nav shell" aria-label="主导航">
      <a class="brand" href="./">Share SSR V2ray</a>
      <div class="nav-links">
        <a href="#recommended">注册推荐</a>
        <a href="#low-cost">免费 / 低价</a>
        {latency_nav}
        <a href="guides/">客户端教程</a>
        <a href="{REPO_URL}" target="_blank" rel="noopener">GitHub ↗</a>
      </div>
    </nav>
    <div class="hero-content shell">
      <p class="eyebrow">订阅服务信息整理</p>
      <h1>机场推荐与代理订阅注册入口</h1>
      <p class="lead">快速比较价格、流量和试用信息，直接进入服务商注册页面。</p>
      <div class="hero-actions">
        <a class="primary-button" href="#recommended">查看精选推荐 <span aria-hidden="true">↓</span></a>
        <a class="secondary-button" href="guides/">查看客户端教程</a>
      </div>
      <p class="trust-note">页面内容来自仓库中的 Markdown 表格；套餐、域名和可用性请以服务商官网实时信息为准。</p>
    </div>
  </header>

  <main class="shell main-content">
    <div class="notice">
      <strong>先看这里</strong>
      <span>部分链接可能包含邀请码或推广参数。项目不提供代理服务，也不保证第三方服务的可用性。</span>
    </div>
    {normal_group}
    {low_group}
    <section class="next-steps" id="guides">
      <p class="eyebrow">注册后使用</p>
      <h2>选择你的客户端教程</h2>
      <p>注册并获取订阅地址后，按设备选择客户端，导入订阅并完成基础配置。</p>
      <div class="guide-grid compact-guide-grid">
        {guide_cards()}
      </div>
      <div class="link-row">
        <a class="text-link" href="guides/">查看全部客户端教程 →</a>
        <a class="text-link" href="{SOURCE_URL}" target="_blank" rel="noopener">查看完整注册资料 ↗</a>
      </div>
    </section>
  </main>

  <footer class="footer shell">
    <span>Share SSR V2ray</span>
    <span>页面生成于 {generated} · 信息请以服务商官网为准</span>
  </footer>
</body>
</html>
"""


def normalize_setext_headings(markdown: str) -> list[str]:
    lines = markdown.splitlines()
    normalized: list[str] = []
    index = 0
    while index < len(lines):
        if index + 1 < len(lines) and lines[index].strip() and re.fullmatch(r"=+|-+", lines[index + 1].strip()):
            level = "#" if lines[index + 1].strip().startswith("=") else "##"
            normalized.append(f"{level} {lines[index].strip()}")
            index += 2
            continue
        normalized.append(lines[index])
        index += 1
    return normalized


def render_inline(value: str, asset_paths: dict[str, str]) -> str:
    escaped = html.escape(value, quote=False)

    def image_repl(match: re.Match[str]) -> str:
        alt, source = html.unescape(match.group(1)), html.unescape(match.group(2))
        target = asset_paths.get(source, source)
        return f'<img src="{html.escape(target, quote=True)}" alt="{html.escape(alt, quote=True)}" loading="lazy">'

    def link_repl(match: re.Match[str]) -> str:
        label, url = match.group(1), html.unescape(match.group(2))
        return f'<a href="{html.escape(url, quote=True)}" target="_blank" rel="noopener">{label} ↗</a>'

    escaped = re.sub(r"!\[([^]]*)\]\(([^)]+)\)", image_repl, escaped)
    escaped = re.sub(r"(?<!!)\[([^]]+)\]\(([^)]+)\)", link_repl, escaped)
    escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    return escaped


def render_markdown(markdown: str, asset_paths: dict[str, str]) -> tuple[str, str]:
    lines = normalize_setext_headings(markdown)
    title = ""
    output: list[str] = []
    paragraph: list[str] = []
    list_items: list[str] = []
    list_type = ""
    quote_lines: list[str] = []

    def flush_paragraph() -> None:
        if paragraph:
            output.append(f"<p>{render_inline(' '.join(part.strip() for part in paragraph), asset_paths)}</p>")
            paragraph.clear()

    def flush_list() -> None:
        nonlocal list_type
        if list_items:
            output.append(f"<{list_type}>" + "".join(f"<li>{render_inline(item, asset_paths)}</li>" for item in list_items) + f"</{list_type}>")
            list_items.clear()
        list_type = ""

    def flush_quote() -> None:
        if quote_lines:
            output.append(f"<blockquote><p>{render_inline(' '.join(quote_lines), asset_paths)}</p></blockquote>")
            quote_lines.clear()

    for raw_line in lines:
        line = raw_line.rstrip()
        heading = re.match(r"^(#{1,6})\s+(.+)$", line)
        image_only = re.fullmatch(r"!\[([^]]*)\]\(([^)]+)\)", line.strip())
        quote = re.match(r"^>\s?(.*)$", line)
        unordered = re.match(r"^\s*[-*]\s+(.+)$", line)
        ordered = re.match(r"^\s*\d+\.\s+(.+)$", line)

        if heading:
            flush_paragraph(); flush_list(); flush_quote()
            level, text = len(heading.group(1)), heading.group(2)
            if level == 1 and not title:
                title = re.sub(r"<[^>]+>", "", render_inline(text, asset_paths))
                continue
            level = min(max(level, 2), 4)
            output.append(f"<h{level}>{render_inline(text, asset_paths)}</h{level}>")
        elif not line.strip():
            flush_paragraph(); flush_list(); flush_quote()
        elif quote:
            flush_paragraph(); flush_list()
            quote_lines.append(quote.group(1).strip())
        elif image_only:
            flush_paragraph(); flush_list(); flush_quote()
            output.append(f'<figure>{render_inline(line.strip(), asset_paths)}</figure>')
        elif unordered or ordered:
            flush_paragraph(); flush_quote()
            current_type = "ul" if unordered else "ol"
            if list_type and list_type != current_type:
                flush_list()
            list_type = current_type
            list_items.append((unordered or ordered).group(1))
        else:
            flush_list(); flush_quote()
            paragraph.append(line)

    flush_paragraph(); flush_list(); flush_quote()
    return title, "\n".join(output)


def copy_guide_assets(source: Path, output: Path) -> dict[str, str]:
    asset_paths: dict[str, str] = {}
    for match in re.finditer(r"!\[[^]]*\]\(([^)]+)\)", source.read_text(encoding="utf-8")):
        markdown_path = match.group(1)
        image = (source.parent / markdown_path).resolve()
        if not image.is_file():
            raise SystemExit(f"教程图片不存在：{source}: {markdown_path}")
        destination = output / "assets" / "images" / image.name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(image, destination)
        asset_paths[markdown_path] = f"../../assets/images/{image.name}"
    return asset_paths


def render_guide_page(guide: Guide, title: str, body: str, latency_available: bool = False) -> str:
    page_title = f"{title}｜{SITE_NAME}"
    latency_nav = '<a href="../../latency/">延迟参考</a>' if latency_available else ""
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  {render_meta(page_title, guide.summary, f"guides/{guide.slug}/", "article")}
  <meta name="theme-color" content="#f7f8fc">
  <title>{html.escape(page_title)}</title>
  <link rel="stylesheet" href="../../style.css">
  {ANALYTICS_SNIPPET}
</head>
<body>
  <nav class="nav shell" aria-label="主导航">
    <a class="brand" href="../../">Share SSR V2ray</a>
    <div class="nav-links">
      <a href="../../">注册推荐</a>
      {latency_nav}
      <a href="../">客户端教程</a>
      <a href="{REPO_URL}" target="_blank" rel="noopener">GitHub ↗</a>
    </div>
  </nav>
  <main class="shell guide-layout">
    <a class="back-link" href="../">← 返回客户端教程</a>
    <article class="guide-article">
      <header class="guide-header">
        <p class="eyebrow">{html.escape(guide.platform)} 客户端</p>
        <h1>{html.escape(title)}</h1>
        <p class="lead">{html.escape(guide.summary)}</p>
      </header>
      <div class="guide-content">
{body}
      </div>
      <footer class="guide-source">内容源自 <a href="{REPO_URL}/blob/master/{guide.source}" target="_blank" rel="noopener">仓库 Markdown 文档 ↗</a>，修改仓库后会自动更新本页。</footer>
    </article>
  </main>
  <footer class="footer shell"><span>Share SSR V2ray</span><span>教程信息请以客户端官方页面为准</span></footer>
</body>
</html>
"""


def render_guides_index(latency_available: bool = False) -> str:
    page_title = f"客户端使用教程｜{SITE_NAME}"
    description = "Clash Party、Clash Meta for Android、v2rayN 与 v2rayNG 的订阅导入和基础配置教程。"
    latency_nav = '<a href="../latency/">延迟参考</a>' if latency_available else ""
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  {render_meta(page_title, description, "guides/")}
  <meta name="theme-color" content="#f7f8fc">
  <title>{html.escape(page_title)}</title>
  <link rel="stylesheet" href="../style.css">
  {ANALYTICS_SNIPPET}
</head>
<body>
  <nav class="nav shell" aria-label="主导航">
    <a class="brand" href="../">Share SSR V2ray</a>
    <div class="nav-links"><a href="../">注册推荐</a>{latency_nav}<a href="{REPO_URL}" target="_blank" rel="noopener">GitHub ↗</a></div>
  </nav>
  <main class="shell guide-index">
    <header class="guide-index-header">
      <p class="eyebrow">主推客户端</p>
      <h1>客户端使用教程</h1>
      <p class="lead">注册并获取订阅地址后，选择你的设备和客户端，按教程完成导入与连接。</p>
    </header>
    <section class="guide-grid">
      {guide_cards(base="../")}
    </section>
    <div class="notice"><strong>提示</strong><span>订阅地址通常相当于账号凭证，请勿公开分享；客户端请优先从官方发布页下载。</span></div>
  </main>
  <footer class="footer shell"><span>Share SSR V2ray</span><span>历史客户端资料仍保留在 GitHub 仓库</span></footer>
</body>
</html>
"""


def build_guides(output: Path, latency_available: bool = False) -> None:
    (output / "guides").mkdir(parents=True, exist_ok=True)
    for guide in GUIDES:
        source = Path(guide.source)
        assets = copy_guide_assets(source, output)
        title, body = render_markdown(source.read_text(encoding="utf-8"), assets)
        if not title:
            title = guide.title + " 使用教程"
        destination = output / "guides" / guide.slug
        destination.mkdir(parents=True, exist_ok=True)
        (destination / "index.html").write_text(
            render_guide_page(guide, title, body, latency_available), encoding="utf-8"
        )
    (output / "guides" / "index.html").write_text(render_guides_index(latency_available), encoding="utf-8")


def build_seo_files(output: Path, include_latency: bool = False) -> None:
    urls = [SITE_BASE]
    if include_latency:
        urls.append(f"{SITE_BASE}latency/")
    urls += [f"{SITE_BASE}guides/"] + [f"{SITE_BASE}guides/{guide.slug}/" for guide in GUIDES]
    entries = "\n".join(f"  <url>\n    <loc>{url}</loc>\n  </url>" for url in urls)
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{entries}\n"
        "</urlset>\n"
    )
    (output / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    robots = f"User-agent: *\nAllow: /\n\nSitemap: {SITE_BASE}sitemap.xml\n"
    (output / "robots.txt").write_text(robots, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default="1-share-ssr-v2ray.md")
    parser.add_argument("--output", default="site-dist")
    args = parser.parse_args()

    source = Path(args.source).read_text(encoding="utf-8")
    normal, low_cost = parse_source(source)
    if not normal or not low_cost:
        raise SystemExit("未找到完整的注册站点表格，停止生成以避免发布空页面。")

    latency = load_latency()
    latency_map = (
        {str(s["airport"]): s for s in latency["summaries"] if isinstance(s, dict) and s.get("airport")}
        if latency
        else None
    )
    if latency and not latency_map:
        latency = None
        latency_map = None
    latency_available = bool(latency and latency_map)

    output = Path(args.output)
    if output.exists():
        shutil.rmtree(output)
    output.mkdir(parents=True)
    (output / "index.html").write_text(render_page(normal, low_cost, latency_map), encoding="utf-8")
    (output / "style.css").write_text(Path("site/style.css").read_text(encoding="utf-8"), encoding="utf-8")
    if latency_available:
        (output / "latency").mkdir()
        (output / "latency" / "index.html").write_text(render_latency_page(latency), encoding="utf-8")
    build_guides(output, latency_available)
    build_seo_files(output, include_latency=latency_available)
    latency_part = " + latency page" if latency_available else ""
    print(
        f"Generated {output}: {len(normal)} registered + {len(low_cost)} low-cost services "
        f"+ {len(GUIDES)} guides{latency_part} + sitemap/robots"
    )


if __name__ == "__main__":
    main()
