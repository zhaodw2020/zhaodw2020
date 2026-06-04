#!/bin/bash
# save-session.sh — 保存当前会话到记忆系统
# 用法: ./save-session.sh <题目> <摘要>
# 示例: ./save-session.sh "搭建登录页面" "完成了用户登录模块的 HTML/CSS/JS"

MEMORY_DIR="$(cd "$(dirname "$0")/.." && pwd)"
INDEX="$MEMORY_DIR/index.jsonl"
TITLE="$1"
SUMMARY="$2"

# Count existing sessions
NEXT_ID=$(wc -l < "$INDEX" 2>/dev/null || echo 0)
NEXT_ID=$(printf "%03d" $((10#$NEXT_ID + 1)))

DATE=$(date "+%Y-%m-%d")
TIME=$(date "+%H:%M")
TIMESTAMP=$(date "+%s")
DIR_NAME="${DATE}_${NEXT_ID}-$(echo "$TITLE" | sed 's/[^a-zA-Z0-9\u4e00-\u9fa5_-]/-/g' | sed 's/--*/-/g' | sed 's/^-//;s/-$//' | head -c40)"

mkdir -p "$MEMORY_DIR/sessions/$DIR_NAME"

cat > "$MEMORY_DIR/sessions/$DIR_NAME/readme.md" << EOF
# 会话记录 · ${NEXT_ID}

**时间**: ${DATE} ${TIME}
**题目**: ${TITLE}

## 目标
${SUMMARY}

## 关键动作
（待补充）

## 产出
（待补充）

## 标签
（待补充）
EOF

# Update index
echo "{\"id\":\"$NEXT_ID\",\"date\":\"$DATE\",\"time\":\"$TIME\",\"title\":\"$TITLE\",\"dir\":\"$DIR_NAME\",\"tags\":[],\"files\":0,\"summary\":\"$SUMMARY\"}" >> "$INDEX"

# Update recent.md with last 3 sessions
tail -3 "$INDEX" | python3 -c "
import json, sys
lines = list(sys.stdin)
print('# 最近 3 场会话\n')
for line in reversed(lines):
    line = line.strip()
    if not line: continue
    d = json.loads(line)
    print(f\"## {d['id']} · {d['title']} ({d['time']})\")
    print(f\"{d['summary']}\n\")
" > "$MEMORY_DIR/recent.md"

echo "✅ 会话 ${NEXT_ID} 已保存: $DIR_NAME"
