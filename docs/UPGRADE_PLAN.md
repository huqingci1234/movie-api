# 尤湖沿影视全栈升级方案

目标仓库：`huqingci1234/movie-api`

参考项目：`Pilipala9919/MarcoMovie`。本项目参考其公开文档和模块边界设计，不直接复制其 GPL-3.0-only 实现文件。若后续决定直接移植代码，必须先完成许可证兼容审查、保留版权与 NOTICE、披露对应修改源码，并核对每个第三方依赖的独立许可。

## 当前基线

- Python 3.10+ / FastAPI 后端。
- TVBox JSON 上游导入与站点 key 去重。
- 已有 4K / 1080P / 720P / SD 标签识别。
- 已有健康检查、配置输出、公告、搜索/详情/播放占位 API。
- 当前没有实际 CMS / JS / PY 源运行时，也没有可用的影片搜索和播放会话实现。

## 目标架构

```
Web / Mobile / Desktop Client
        |
        v
FastAPI API Layer
  |-- Config & Source Catalog
  |-- Search / Catalog / Detail
  |-- Episode & Playback Session
  |-- Quality Normalizer
  |-- Cache / Rate Limit / Diagnostics
        |
        v
Provider Adapter Layer
  |-- TVBox JSON / XML CMS
  |-- M3U / TXT Live Catalog
  |-- Authorized HTTP JSON APIs
  |-- Optional JS / Python runtime (isolated)
        |
        v
User-authorized upstream services
```

## Marco Movie 中值得借鉴的能力边界

1. CMS 配置解析：JSON / XML / 多仓配置、BOM / UTF-16 / gzip / Base64 / 2423 密文识别、URL 规范化。
2. 源运行时：JS / DRPY 与 Python Spider 需要隔离执行、超时、资源上限、会话隔离和请求头策略。
3. 搜索与目录：来源并发检索、分页、详情字段合并、剧集标识保留。
4. 播放协议：线路解析、请求头、HLS / HTTP Range、字幕和播放会话生命周期。
5. 质量标签：展示上游标注，不能把标签当作真实视频分辨率证明。

## 实施阶段

### Phase 1 — 基础服务与客户端壳（本分支）

- 保留原有路由和 TVBox JSON 输出。
- 增加只读配置源目录 API。
- 增加响应式 Web 客户端基础页。
- 明确展示尚未接入的功能，避免伪造搜索/播放结果。

### Phase 2 — 解析器与适配器

- 建立统一 Source / Category / Vod / Episode / PlayLine 数据模型。
- 分别实现 TVBox JSON、MacCMS XML、M3U/TXT 解析器。
- 为每个解析器添加固定 fixture 和回归测试。
- 输入大小、压缩后大小、递归深度、URL scheme 和超时均设上限。
- 默认只允许 HTTP(S)；拒绝 file、ftp、localhost、私网地址及云元数据地址，防止 SSRF。

### Phase 3 — 源执行沙箱

- 先实现静态 JSON / XML 适配器。
- JS / Python 仅在明确需要且完成威胁建模后启用。
- 子进程/隔离运行、CPU/内存/时间上限、无宿主文件系统访问、无任意出站网络。
- 运行时不保存或输出用户 Cookie、Token、密码；跨域跳转不转发敏感请求头。
- 对每个来源显示状态：正常、需要登录、不支持、超时、解析失败、待验证。

### Phase 4 — 影视 API

- 分类、分页、搜索、详情、剧集、线路。
- 并发搜索要有来源级超时、取消和限流。
- 统一错误结构，不将空结果误报成源不可用。
- 仅适配用户有权使用的来源，不绕过付费、访问控制或 DRM。

### Phase 5 — 播放与客户端

- Web 播放器支持 HLS / MP4 等浏览器原生可用格式。
- 代理仅用于必要的请求头和受控 Range 转发，设置白名单、带宽/并发上限。
- 手机、平板、桌面响应式布局；后续再评估电视遥控器交互。
- 播放失败需区分上游 HTTP、鉴权、格式不支持和解码失败。

## 兼容承诺

现有 `/health`、`/api/v1/announcement`、`/api/v1/catalog`、`/api/v1/search`、`/api/v1/detail/{vod_id}`、`/api/v1/play/{vod_id}` 和 `/tvbox/config.json` 保持路径不变。后续字段采用向后兼容方式增加；未经确认不删除旧字段或替换配置文件。

## 验收标准

- 原配置导入脚本和生成变体脚本通过。
- 所有原有 API 路由仍可响应。
- 解析器 fixture 覆盖正常、异常、超大输入、错误编码和恶意 URL。
- 搜索结果有真实上游响应证据；播放线路经 HTTP 状态与媒体类型检查后才标记可用。
- Web 客户端在窄屏手机与桌面宽屏均可操作。
