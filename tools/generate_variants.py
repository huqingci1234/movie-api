#!/usr/bin/env python3
"""Generate direct and jsDelivr-delivered TVBox subscription JSON files.

Run from the repository root:
    python tools/generate_variants.py

Both output files preserve the same TVBox configuration. The difference is
the URL used by the client to download the JSON:
- direct: raw.githubusercontent.com
- accelerated: cdn.jsdelivr.net
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "dist" / "tvbox.json"
DIRECT = ROOT / "dist" / "tvbox-direct.json"
ACCELERATED = ROOT / "dist" / "tvbox-accelerated.json"

OWNER = "huqingci1234"
REPOSITORY = "movie-api"
BRANCH = "main"

def main() -> None:
    if not SOURCE.is_file():
        raise SystemExit(f"找不到主配置文件：{SOURCE}")

    with SOURCE.open("r", encoding="utf-8-sig") as file:
        config = json.load(file)

    if not isinstance(config, dict) or not isinstance(config.get("sites"), list):
        raise SystemExit("主配置不是有效的 TVBox JSON（缺少 sites 数组）")

    serialized = json.dumps(config, ensure_ascii=False, indent=2) + "\n"
    DIRECT.write_text(serialized, encoding="utf-8")
    ACCELERATED.write_text(serialized, encoding="utf-8")

    direct_url = (
        f"https://raw.githubusercontent.com/{OWNER}/{REPOSITORY}/"
        f"{BRANCH}/dist/{DIRECT.name}"
    )
    accelerated_url = (
        f"https://cdn.jsdelivr.net/gh/{OWNER}/{REPOSITORY}@{BRANCH}/"
        f"dist/{ACCELERATED.name}"
    )

    print(f"已生成：{DIRECT}")
    print(f"已生成：{ACCELERATED}")
    print(f"直连 JSON：{direct_url}")
    print(f"CDN 加速 JSON：{accelerated_url}")
    print(f"站点数量：{len(config['sites'])}")

if __name__ == "__main__":
    main()
