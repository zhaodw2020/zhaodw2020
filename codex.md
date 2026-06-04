# Codex — 工作上下文

> 分支: codex | 目录: /Users/apple/github/zhaodw2020/workspace/
> 当前日期: 2026-06-04

## 分支隔离（不要混用）

```
main ── 合并目标（不直接工作）
  ├── claude ── Claude 专用
  └── codex  ── Codex 专用 ← 当前
```

**工作流程：**
- Codex 始终在 `codex` 分支上工作
- 完成任务后：`git add -A && git commit -m "msg"`
- 合并到 main：`git checkout main && git merge codex && git push --all`
- Claude 从 main 拉取后再切回 claude

## workspace 结构

```
workspace/
├── AGENTS.md          ← workspace 索引（唯一 git 跟踪）
├── 个人基础/ 医疗工作/ 医院管理/
├── 科研学术/ 项目管理/ 工具素材/
├── 书籍/ 笔记/ 临时文件/
```

实际文件路径：`~/Documents/文稿分类/`
所有 PDF/DOCX/PPTX 保留在原目录，workspace 仅为组织索引

## Codex 任务日志

| 日期 | 任务 | 状态 |
|------|------|------|
| 2026-06-04 | 文稿分类迁移到 workspace 目录 | ✅ |
| 2026-06-04 | Git 分支隔离（main/claude/codex） | ✅ |
| 2026-06-04 | 配置 agent 文件 + push 到 GitHub | ✅ |

## 快捷指令

```bash
# 提交当前分支
git add -A && git commit -m "描述"
# 推送到 GitHub
git push origin codex
# 合并到 main
git checkout main && git merge codex && git push --all && git checkout codex
```
