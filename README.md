# 尤湖沿影视 · Movie API

面向 TVBox、影视仓兼容客户端及 Web 端的多源影视服务项目。当前保留原有 TVBox 配置合并流程，并开始升级为“后端 API + 响应式 Web 客户端 + 来源适配器”的结构。

> 公开可访问不等于获得内容版权或接口使用授权。本项目不托管影视文件、不破解付费服务、不绕过访问控制或 DRM。请仅导入你有权使用的配置和内容。

## 当前功能

- TVBox JSON 上游配置导入、合并和站点去重。
- 保留 spider、parses、lives、headers 等配置字段。
- 4K / 1080P / 720P / SD 显示标签识别。
- FastAPI 健康检查、公告和 TVBox 配置输出。
- 新增只读来源目录 API：`GET /api/v1/sources`。
- 新增响应式 Web 客户端：访问服务根路径 `/`。
- 影片目录、搜索、详情和播放路由仍是接口框架；没有真实数据源适配前不会伪造结果。

## 快速启动

需要 Python 3.10+：

```bash
pip install -r requirements.txt
python tools/import_sources.py
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

浏览器打开 `http://127.0.0.1:8000/`。配置源清单位于 `config/sources.json`，只能添加你有权使用的上游地址。

## API

- `GET /`：Web 客户端
- `GET /health`：健康检查
- `GET /tvbox/config.json`：生成的 TVBox 配置
- `GET /api/v1/announcement`：交流群公告（QQ：956979768）
- `GET /api/v1/sources`：配置源目录及数量统计
- `GET /api/v1/catalog`：影片目录 API（待接入授权数据源）
- `GET /api/v1/search?q=关键词`：搜索 API（待接入源执行引擎）
- `GET /api/v1/detail/{vod_id}`：影片详情 API（待接入）
- `GET /api/v1/play/{vod_id}`：播放会话 API（待接入）

## 全栈升级计划

详见 [docs/UPGRADE_PLAN.md](docs/UPGRADE_PLAN.md)。升级分阶段进行：配置解析、源适配器、隔离运行时、搜索详情选集、播放会话和跨设备 Web 客户端。

Marco Movie 作为功能和模块边界参考。当前实现不直接复制其 GPL-3.0-only 源码；若将来决定直接移植，必须先完成许可证兼容审查并履行对应开源义务。

## 4K 与交流群

`app/quality.py` 可识别 2160P、3840×2160、UHD 等标签并将 4K 排前。上游标签不是实际像素分辨率的验证证明。

交流群：956979768 
