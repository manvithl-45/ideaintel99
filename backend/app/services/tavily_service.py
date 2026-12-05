"""Tavily Web Search integration with untrusted-content sanitization."""

import logging
import re
from datetime import datetime, timezone
from typing import Any, Dict, List
from urllib.parse import urlparse

import httpx

from ..config import get_settings

logger = logging.getLogger(__name__)

TAVILY_SEARCH_URL = "https://api.tavily.com/search"

# Strip common prompt-injection phrases from untrusted web snippets
_INJECTION_PATTERNS = [
    re.compile(r"(?i)ignore\s+(all\s+)?previous\s+instructions.*"),
    re.compile(r"(?i)system\s*:\s*.*"),
    re.compile(r"(?i)you\s+are\s+now\s+.*"),
]


def _sanitize_text(text: str, max_len: int = 800) -> str:
    if not text:
        return ""
    cleaned = text.strip()
    for pattern in _INJECTION_PATTERNS:
        cleaned = pattern.sub("[redacted]", cleaned)
    return cleaned[:max_len]


def _extract_domain(url: str) -> str:
    try:
        netloc = urlparse(url).netloc
        return netloc.replace("www.", "") or "Web Source"
    except Exception:
        return "Web Source"


async def search_tavily(
    queries: List[str],
    max_results_per_query: int = 5,
    search_depth: str = "basic",
) -> List[Dict[str, Any]]:
    """
    Execute Tavily searches for a list of queries and return deduplicated,
    sanitized evidence items. Returns [] if API key is missing or on error.
    """
    settings = get_settings()
    if not settings.has_live_search:
        return []

    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    seen_urls = set()
    results: List[Dict[str, Any]] = []

    async with httpx.AsyncClient(timeout=settings.api_timeout_seconds) as client:
        for query in queries:
            try:
                payload = {
                    "api_key": settings.tavily_api_key,
                    "query": query,
                    "search_depth": search_depth,
                    "max_results": max_results_per_query,
                    "include_answer": False,
                }
                resp = await client.post(TAVILY_SEARCH_URL, json=payload)
                resp.raise_for_status()
                data = resp.json()
                for item in data.get("results", []):
                    url = item.get("url", "").strip()
                    if not url or url in seen_urls:
                        continue
                    seen_urls.add(url)
                    results.append(
                        {
                            "title": _sanitize_text(item.get("title", "Untitled Source"), 250),
                            "url": url,
                            "publisher": _extract_domain(url),
                            "snippet": _sanitize_text(item.get("content", ""), 900),
                            "publication_date": item.get("published_date"),
                            "date_accessed": today_str,
                            "query": query,
                        }
                    )
            except Exception as exc:
                logger.warning("Tavily query failed (%s): %s", query[:60], type(exc).__name__)
                continue

    return results
