#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from __future__ import annotations

"""
arXiv 每日论文爬取脚本（零依赖版）
==================================

只用 Python 标准库，无需 pip install 任何东西，复制到任何电脑都能直接跑。

被 Claude Code 的 arxiv-digest skill 调用，也可以单独在终端运行：

    python3 fetch_arxiv.py --field cv --days 2 --max 15

它会：
  1. 按你指定的研究领域，从 arXiv 官方 API 拉取最新论文
  2. 过滤出最近 N 天内提交的
  3. 把标题、作者、摘要、链接整理成 JSON，打印到屏幕

Claude 拿到这份 JSON 后，会帮你挑出最值得读的几篇并写成中文日报。
"""

import sys
import json
import re
import time
import argparse
import html
import urllib.parse
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta

# ── 研究领域 → arXiv 分类代码 映射 ──────────────────────────────
# 左边是你能看懂的名字，右边是 arXiv 内部的分类代码。
# 想加领域，去 https://arxiv.org/category_taxonomy 查代码，照着加一行即可。
FIELDS = {
    "cv":        ("cs.CV",            "计算机视觉"),
    "ml":        ("cs.LG",            "机器学习"),
    "ai":        ("cs.AI",            "人工智能"),
    "nlp":       ("cs.CL",            "自然语言处理 / 大模型"),
    "robotics":  ("cs.RO",            "机器人"),
    "stats":     ("stat.ML",          "统计机器学习"),
    "image":     ("eess.IV",          "图像与视频处理"),
    "bio":       ("q-bio.QM",         "定量生物学"),
    "physics":   ("physics.med-ph",   "医学物理"),
    "math":      ("math.OC",          "最优化"),
}

ARXIV_API = "https://export.arxiv.org/api/query"
ARXIV_SEARCH = "https://arxiv.org/search/"
# arXiv Atom XML 的命名空间，解析时要用到
NS = {"atom": "http://www.w3.org/2005/Atom"}


def fetch_arxiv(category: str, max_results: int = 30, terms: list[str] | None = None) -> list:
    """
    调用 arXiv 官方 API，按分类拉取最新提交的论文。

    arXiv 偶尔会返回 429（请求过于频繁），这里自动等待后重试，
    最多试 3 次，每次失败等待时间翻倍（5s → 10s → 20s）。
    """
    search_query = f"cat:{category}"
    if terms:
        keyword_query = " OR ".join(
            f'all:"{term.replace(chr(34), "")}"' for term in terms
        )
        search_query = f"({search_query}) AND ({keyword_query})"

    query = urllib.parse.urlencode({
        "search_query": search_query,
        "sortBy":       "submittedDate",   # 按提交时间排序
        "sortOrder":    "descending",      # 最新的在前
        "max_results":  max_results,
    })
    url = f"{ARXIV_API}?{query}"
    req = urllib.request.Request(url, headers={"User-Agent": "arxiv-digest/1.0"})

    last_err = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                raw = resp.read()
            break
        except urllib.error.HTTPError as e:
            last_err = e
            if e.code == 429 and attempt < 2:
                wait = 5 * (2 ** attempt)   # 5s, 10s
                time.sleep(wait)
                continue
            raise
    else:
        raise last_err

    root = ET.fromstring(raw)
    papers = []
    for entry in root.findall("atom:entry", NS):
        title = (entry.findtext("atom:title", "", NS) or "").replace("\n", " ").strip()
        summary = (entry.findtext("atom:summary", "", NS) or "").replace("\n", " ").strip()
        published = entry.findtext("atom:published", "", NS) or ""
        link = entry.findtext("atom:id", "", NS) or ""
        authors = [
            a.findtext("atom:name", "", NS)
            for a in entry.findall("atom:author", NS)
        ]
        papers.append({
            "title":     title,
            "authors":   authors[:6],          # 作者太多只留前 6 位
            "published": published,
            "summary":   summary,
            "link":      link,
        })
    return papers


def _plain_text(fragment: str) -> str:
    fragment = re.sub(r"<[^>]+>", " ", fragment)
    return " ".join(html.unescape(fragment).split())


def fetch_arxiv_html(terms: list[str], fallback_term: str, max_results: int = 30) -> list:
    """Use arXiv's official search page when the Atom API is unavailable."""
    papers_by_link = {}
    for query_text in terms or [fallback_term]:
        scoped_query = f"{query_text} {fallback_term}" if terms else fallback_term
        page_size = next((size for size in (25, 50, 100, 200) if max_results <= size), 200)
        params = urllib.parse.urlencode({
            "query": scoped_query,
            "searchtype": "all",
            "abstracts": "show",
            "order": "-announced_date_first",
            "size": page_size,
        }, quote_via=urllib.parse.quote)
        request = urllib.request.Request(
            f"{ARXIV_SEARCH}?{params}",
            headers={"User-Agent": "arxiv-digest/1.1"},
        )
        with urllib.request.urlopen(request, timeout=45) as response:
            page = response.read().decode("utf-8", errors="replace")

        for block in re.findall(r'<li class="arxiv-result">(.*?)</li>', page, flags=re.S):
            link_match = re.search(r'href="(https://arxiv\.org/abs/[^"]+)"', block)
            title_match = re.search(r'<p class="title[^>]*>(.*?)</p>', block, flags=re.S)
            authors_match = re.search(r'<p class="authors[^>]*>(.*?)</p>', block, flags=re.S)
            abstract_match = re.search(
                r'<span class="abstract-full[^>]*>(.*?)<a class="is-size-7"',
                block,
                flags=re.S,
            )
            submitted_match = re.search(r'Submitted</span>\s*([^;<]+)', block)
            if not (link_match and title_match):
                continue

            published = ""
            if submitted_match:
                try:
                    parsed = datetime.strptime(_plain_text(submitted_match.group(1)), "%d %B, %Y")
                    published = parsed.replace(tzinfo=timezone.utc).isoformat()
                except ValueError:
                    pass

            authors = []
            if authors_match:
                authors = [
                    _plain_text(value)
                    for value in re.findall(r'<a[^>]*>(.*?)</a>', authors_match.group(1), flags=re.S)
                ]
            link = link_match.group(1)
            papers_by_link[link] = {
                "title": _plain_text(title_match.group(1)),
                "authors": authors[:6],
                "published": published,
                "summary": _plain_text(abstract_match.group(1)) if abstract_match else "",
                "link": link,
            }
        time.sleep(0.25)

    papers = sorted(
        papers_by_link.values(), key=lambda paper: paper["published"], reverse=True
    )
    return papers[:max_results]


def filter_recent(papers: list, days: int) -> list:
    """只保留最近 days 天内提交的论文。"""
    cutoff = datetime.now(timezone.utc) - timedelta(days=days)
    recent = []
    for p in papers:
        try:
            pub = datetime.fromisoformat(p["published"].replace("Z", "+00:00"))
        except ValueError:
            continue
        if pub >= cutoff:
            recent.append(p)
    return recent


def main():
    parser = argparse.ArgumentParser(description="从 arXiv 爬取指定领域的最新论文")
    parser.add_argument("--field", default="cv",
                        help=f"研究领域，可选：{', '.join(FIELDS.keys())}")
    parser.add_argument("--days", type=int, default=2,
                        help="只看最近几天的论文（默认 2 天）")
    parser.add_argument("--max", type=int, default=30,
                        help="最多拉取多少篇候选（默认 30）")
    parser.add_argument("--query", action="append", default=[],
                        help="关键词，可重复传入；多个关键词按 OR 组合")
    args = parser.parse_args()

    if args.field not in FIELDS:
        print(json.dumps({
            "error": f"未知领域 '{args.field}'，可选：{list(FIELDS.keys())}"
        }, ensure_ascii=False))
        sys.exit(1)

    category, field_cn = FIELDS[args.field]

    retrieval_source = "arxiv_atom_api"
    try:
        all_papers = fetch_arxiv(category, args.max, args.query)
    except Exception as api_error:
        retrieval_source = "arxiv_html_search_fallback"
        try:
            all_papers = fetch_arxiv_html(args.query, args.field, args.max)
        except Exception as html_error:
            print(json.dumps({
                "error": f"arXiv API 和搜索页均请求失败：API={api_error}; HTML={html_error}"
            }, ensure_ascii=False))
            sys.exit(1)

    recent = filter_recent(all_papers, args.days)

    result = {
        "field":        args.field,
        "field_cn":     field_cn,
        "category":     category,
        "queries":      args.query,
        "retrieval_source": retrieval_source,
        "days":         args.days,
        "fetched_at":   datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_found":  len(all_papers),
        "recent_count": len(recent),
        "papers":       recent,
    }
    # 打印 JSON 给 Claude 读取
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
