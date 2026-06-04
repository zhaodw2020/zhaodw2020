# 会话记录 · 003

**时间**: 2026-06-04 02:30-03:10
**题目**: 搭建记忆系统

## 目标
搭建结构化记忆系统，使每轮对话可独立存档、可检索最近3场、自动保留3个月。

## 结构
```
workspace/memory-system/
├── README.md          ← 系统说明
├── index.jsonl        ← 全部会话索引
├── recent.md          ← 最近3场摘要
├── sessions/          ← 每轮独立目录
│   └── YYYY-MM-DD_NNN-title/readme.md
└── bin/               ← 辅助脚本
```

## 决策
- .agents/memory/ 因 sandbox 只读无法写入，改到 workspace/memory-system/
- Markdown + JSONL 双格式
- 日期前缀 YYYY-MM-DD_NNN- 便于排序和查找
- recent.md 优先读取，避免遍历所有会话

## 标签
系统, 记忆, 持久化, 架构
