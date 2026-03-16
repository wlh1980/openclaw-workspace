# TELEGRAM_NOTION_PITFALLS_PLAYBOOK.md

Source: HUBERT provided PDF (2026-03-15)

## 1) Telegram 群组机器人不回复排查

### Privacy Mode
- 关闭 BotFather 的 Privacy Mode 后，需要把 bot 重新拉群或设管理员才生效。
- 路径：BotFather -> /setprivacy -> Disable。

### 群组配置关键项（openclaw.json）
- 群组必须在 `channels.telegram.groups` 注册。
- 推荐：
  - `groupPolicy: "open"`
  - `requireMention: false`
- 注意：若未设置，可能继承 allowlist 导致群消息被拦。

### 多 Agent 绑定位置
- `bindings` 必须放在 openclaw.json 顶层，不放在 `channels.telegram` 内。

### 日志定位
- 看点：`reason: "not-allowed"` / 字段拼写报错 / unrecognized keys。

## 2) 多 Agent 共享配置与脚本
- 默认各 Agent workspace 独立，不会自动共享。
- 建议：建立 `shared/` 目录 + 符号链接到各 Agent workspace。
- 在各 Agent 的 SOUL/规则中明确“先读 shared/SHARED.md”。

## 3) 图片自动化（Notion配图）
- 用 S3 兼容对象存储（R2/OSS/COS/MinIO）做自动上传。
- 流程：上传 -> 生成 CDN 链接 -> Notion image block 插入。
- 目标：去掉人工搬运图片。

## 4) 推理输出与流式回复
- 若聊天里出现大段思考文本：关闭 reasoning 输出。
- Telegram 推荐流式：`partial`（若短回复看起来像一次性输出属正常）。

## 5) 配置修改安全
- 修改 `openclaw.json` 前必须备份。
- 特别注意字段层级，例如 provider 应在 `models.providers` 下。
- 任何风险修改遵守：backup -> gray/canary -> soak -> formalize。

## 执行建议（团队）
1) 将本清单纳入工程/运营SOP。
2) Bob DevOps 负责安全检查清单执行。
3) Nova 负责变更门禁和事故预防复盘。
