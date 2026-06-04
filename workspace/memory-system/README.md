# Codex 记忆系统

## 目录结构

```
memory-system/
├── README.md              ← 本文件：系统说明
├── index.jsonl            ← 全部会话索引（JSONL格式）
├── recent.md              ← 最近3场会话摘要（优先读取）
│
├── sessions/              ← 每轮对话独立目录
│   └── YYYY-MM-DD_NNN-title/
│       └── readme.md      ← 单轮对话记录
│
└── bin/                   ← 辅助脚本
    ├── save-session.sh    ← 保存当前会话
    ├── list-recent.sh     ← 列出最近会话
    ├── read-session.sh    ← 读取指定会话
    └── cleanup-old.sh     ← 清理 >3个月记录
```

## 使用方式

启动任务时：
1. 读取 `recent.md` 了解最近3场会话
2. 创建新会话目录 `sessions/日期_NNN-题目/readme.md`
3. 任务完成后更新 `index.jsonl` 和 `recent.md`

## 保留策略

- 系统自动保留 3 个月
- `bin/cleanup-old.sh` 可手动清理
