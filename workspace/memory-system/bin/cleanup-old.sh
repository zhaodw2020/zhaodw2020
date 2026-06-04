#!/bin/bash
# cleanup-old.sh — 清理超过3个月的会话记录
# 用法: ./cleanup-old.sh [--dry-run]

MEMORY_DIR="$(cd "$(dirname "$0")/.." && pwd)"
INDEX="$MEMORY_DIR/index.jsonl"
CUTOFF=$(date -v-3m "+%s" 2>/dev/null || date -d "-3 months" "+%s" 2>/dev/null || echo 0)
DRY_RUN=false

[ "$1" = "--dry-run" ] && DRY_RUN=true

if [ "$CUTOFF" = "0" ]; then
    echo "⚠ 无法计算截止日期，请手动检查"
    exit 1
fi

echo "🔍 清理 $3个月前的会话（$(date -r $CUTOFF "+%Y-%m-%d") 之前）..."

KEPT=0
REMOVED=0
TMPFILE=$(mktemp)

while IFS= read -r line; do
    [ -z "$line" ] && continue
    TS=$(echo "$line" | python3 -c "import json,sys; d=json.loads(sys.stdin.read()); print(d.get('ts',d.get('timestamp',d.get('time',''))))" 2>/dev/null)
    
    # Parse date-based timestamp
    if echo "$TS" | grep -qE '^[0-9]+$'; then
        if [ "$TS" -lt "$CUTOFF" ]; then
            DIR=$(echo "$line" | python3 -c "import json,sys; print(json.loads(sys.stdin.read())['dir'])" 2>/dev/null)
            if $DRY_RUN; then
                echo "  [dry-run] 将删除: $DIR"
            else
                rm -rf "$MEMORY_DIR/sessions/$DIR"
                echo "  ✅ 已删除: $DIR"
            fi
            REMOVED=$((REMOVED + 1))
            continue
        fi
    fi
    echo "$line" >> "$TMPFILE"
    KEPT=$((KEPT + 1))
done < "$INDEX"

if ! $DRY_RUN; then
    mv "$TMPFILE" "$INDEX"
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
fi

echo "📊 保留 $KEPT 条，清理 $REMOVED 条"
