"""Read-only catalog of configured TVBox-compatible sources.

This module reports configuration metadata only. It does not execute remote
scripts, fetch media, or claim that a configured source is playable.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CONFIG_FILE = ROOT / "dist" / "tvbox.json"


def load_config() -> dict[str, Any]:
    if not CONFIG_FILE.is_file():
        return {}
    try:
        value = json.loads(CONFIG_FILE.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        return {}
    return value if isinstance(value, dict) else {}


def _source_type(site: dict[str, Any]) -> str:
    raw = site.get("type")
    if raw is None:
        return "cms-default"
    try:
        return f"type-{int(raw)}"
    except (TypeError, ValueError):
        return "unknown"


def list_sources() -> list[dict[str, Any]]:
    config = load_config()
    sites = config.get("sites", [])
    if not isinstance(sites, list):
        return []
    output: list[dict[str, Any]] = []
    for index, item in enumerate(sites):
        if not isinstance(item, dict):
            continue
        name = str(item.get("name") or item.get("key") or f"未命名源 {index + 1}")
        api = str(item.get("api") or "")
        output.append({
            "id": str(item.get("key") or f"source-{index + 1}"),
            "name": name[:120],
            "type": _source_type(item),
            "has_api": bool(api),
            "has_search": bool(item.get("searchable", True)),
            "enabled": item.get("disabled") is not True,
        })
    return output


def source_summary() -> dict[str, Any]:
    sources = list_sources()
    enabled = sum(1 for item in sources if item["enabled"])
    return {
        "total": len(sources),
        "enabled": enabled,
        "disabled": len(sources) - enabled,
        "types": sorted({item["type"] for item in sources}),
        "sources": sources,
        "runtime_ready": False,
        "runtime_note": "目前只读取配置目录；JS/PY 源运行和真实搜索适配尚未接入。",
    }
