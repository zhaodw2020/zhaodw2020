#!/bin/bash
# list-recent.sh — 列出最近 N 场会话（默认 10）
# 用法: ./list-recent.sh [数量]

MEMORY_DIR="$(cd "$(dirname "$0")/.." && pwd)"
COUNT="${1:-10}"

tail -$COUNT "$MEMORY_DIR/index.jsonl" | python3 -c "
import json, sys
for line in sys.stdin:
    line = line.strip()
    if not line: continue
    d = json.loads(line)
    print(f\"  #{d['id']}  {d['date']} {d['time']}  {d['title']}\")
    print(f\"       ↳ {d['summary'][:80]}...\" if len(d['summary'])>80 else f\"       ↳ {d['summary']}\")
    print(f\"       标签: {', '.join(d['tags'])}\")
"
