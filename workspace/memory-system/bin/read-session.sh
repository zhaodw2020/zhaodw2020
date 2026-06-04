#!/bin/bash
# read-session.sh — 读取指定会话（按ID或目录名）
# 用法: ./read-session.sh <id|dir-name>

MEMORY_DIR="$(cd "$(dirname "$0")/.." && pwd)"
QUERY="$1"

if [ -z "$QUERY" ]; then
    echo "用法: $0 <会话ID或目录名>"
    echo "示例: $0 002"
    exit 1
fi

# 按 ID 或目录名查找
RESULT=$(grep "\"id\":\"$QUERY\"" "$MEMORY_DIR/index.jsonl" 2>/dev/null || \
         grep "$QUERY" "$MEMORY_DIR/index.jsonl" 2>/dev/null)

if [ -z "$RESULT" ]; then
    echo "未找到匹配的会话: $QUERY"
    exit 1
fi

DIR=$(echo "$RESULT" | python3 -c "import json,sys; print(json.loads(sys.stdin.read().strip())['dir'])")
NOTE="$MEMORY_DIR/sessions/$DIR/readme.md"

if [ -f "$NOTE" ]; then
    cat "$NOTE"
else
    echo "会话记录文件不存在: $NOTE"
    echo "元数据: $RESULT"
fi
