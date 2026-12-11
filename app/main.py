from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse

from app.source_catalog import source_summary

app = FastAPI(
    title="尤湖沿影视 API",
    description="TVBox 配置管理、影视源目录与授权媒体服务接口",
    version="0.3.0",
)
ROOT = Path(__file__).resolve().parents[1]
CONFIG_FILE = ROOT / "dist" / "tvbox.json"
WEB_FILE = ROOT / "web" / "index.html"
QQ_GROUP = "956979768"


@app.get("/", include_in_schema=False)
def web_client() -> FileResponse:
    if not WEB_FILE.is_file():
        raise HTTPException(status_code=503, detail="Web 客户端文件尚未部署")
    return FileResponse(WEB_FILE, media_type="text/html; charset=utf-8")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "Movie API", "version": app.version}


@app.get("/api/v1/announcement")
def announcement() -> dict[str, str]:
    return {
        "title": "官方交流群",
        "content": f"交流群 QQ：{QQ_GROUP}",
        "qq_group": QQ_GROUP,
    }


@app.get("/api/v1/sources")
def sources() -> dict[str, Any]:
    """Return configured source metadata; this does not test upstream playability."""
    return source_summary()


@app.get("/api/v1/catalog")
def catalog() -> dict[str, Any]:
    return {
        "code": 0,
        "list": [],
        "message": "目录适配器尚未接入；当前仅提供配置源目录。",
    }


@app.get("/api/v1/search")
def search(q: str = Query(..., min_length=1, max_length=100)) -> dict[str, Any]:
    return {
        "code": 0,
        "query": q,
        "list": [],
        "message": "影视源执行引擎尚未启用，当前不能返回真实影片搜索结果。",
    }


@app.get("/api/v1/detail/{vod_id}")
def detail(vod_id: str) -> dict[str, Any]:
    raise HTTPException(status_code=404, detail="影片详情适配器尚未接入")


@app.get("/api/v1/play/{vod_id}")
def play(vod_id: str) -> dict[str, Any]:
    raise HTTPException(status_code=404, detail="播放会话适配器尚未接入")


@app.get("/tvbox/config.json")
def tvbox_config() -> dict[str, Any]:
    if not CONFIG_FILE.exists():
        raise HTTPException(
            status_code=503,
            detail="配置尚未生成，请先运行 python tools/import_sources.py",
        )
    try:
        value = json.loads(CONFIG_FILE.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        raise HTTPException(status_code=503, detail="配置文件无法读取") from exc
    if not isinstance(value, dict):
        raise HTTPException(status_code=503, detail="配置文件格式无效")
    return value
