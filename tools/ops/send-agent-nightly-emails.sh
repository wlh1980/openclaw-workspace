#!/usr/bin/env bash
set -euo pipefail

WORKSPACE="/root/.openclaw/workspace"
MAIL_SCRIPT="$WORKSPACE/tools/mail/send-mail.js"
PDF_SCRIPT="$WORKSPACE/tools/pdf-qr-gen/generate-pdf.js"

DATE_SGT="$(TZ=Asia/Singapore date +%F)"
NOW_UTC="$(date -u '+%Y-%m-%d %H:%M UTC')"
OUT_DIR="$WORKSPACE/daily-summaries/mail-pdf/$DATE_SGT"
mkdir -p "$OUT_DIR"

AGENTS=(
  "Nova|/root/.openclaw/workspace"
  "Bob|/root/.openclaw/workspace-builder"
  "Benedict|/root/.openclaw/workspace-benedict"
  "Mary|/root/.openclaw/workspace-mary"
  "Chris|/root/.openclaw/workspace-chris"
)

TXT_FILE="$OUT_DIR/团队管理汇总-${DATE_SGT}.txt"
PDF_FILE="$OUT_DIR/团队管理汇总-${DATE_SGT}.pdf"

{
  echo "团队每日管理汇总（中文）"
  echo
  echo "日期（SGT）：${DATE_SGT}"
  echo "生成时间（UTC）：${NOW_UTC}"
  echo
  echo "说明：仅保留管理层关心信息（完成/进行中/阻塞/下一步），不包含内部日志细节。"
  echo
  echo "============================================================"
  echo
} > "$TXT_FILE"

for entry in "${AGENTS[@]}"; do
  AGENT="${entry%%|*}"
  WS="${entry##*|}"
  SUMMARY_FILE="$WS/daily-summaries/$DATE_SGT.md"

  {
    echo "成员：${AGENT}"
    echo
  } >> "$TXT_FILE"

  if [[ -f "$SUMMARY_FILE" ]]; then
    {
      echo "【今日进展摘要】"
      # 只取前面管理层摘要部分，避免带入后续内部日志
      sed -n '1,80p' "$SUMMARY_FILE"
      echo
    } >> "$TXT_FILE"
  else
    {
      echo "【今日进展摘要】"
      echo "- 完成：待汇总"
      echo "- 进行中：待汇总"
      echo "- 阻塞：无关键阻塞上报"
      echo "- 下一步：按既定任务推进"
      echo
    } >> "$TXT_FILE"
  fi

  {
    echo "------------------------------------------------------------"
    echo
  } >> "$TXT_FILE"
done

node "$PDF_SCRIPT" "$TXT_FILE" "$PDF_FILE"

MAIL_SUBJECT="[${SENDER_TAG}] 【团队管理汇总】${DATE_SGT} 21:00 (SGT)"
MAIL_TEXT="发送者：[${SENDER_TAG}]\n请查收附件：团队管理汇总（中文PDF，仅管理信息）。"

MAIL_TO="hubert@restosuite.ai" \
MAIL_SUBJECT="$MAIL_SUBJECT" \
MAIL_TEXT="$MAIL_TEXT" \
MAIL_ATTACHMENT="$PDF_FILE" \
MAIL_DEDUPE_WINDOW_MS=0 \
node "$MAIL_SCRIPT"
