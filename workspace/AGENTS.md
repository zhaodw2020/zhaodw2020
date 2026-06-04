# workspace — 文件工作区

> 最后更新：2026-06-04

## Git 分支隔离策略（Codex + Claude）

避免两个 AI 代理在同一目录互相干扰，采用三分支隔离：

```
main ─── 稳定基线（只接受 merge）
  ├── claude ─── Claude 专用分支
  └── codex  ─── Codex 专用分支
```

### 使用方式

| 谁用 | 切到分支 | 执行命令 |
|------|----------|----------|
| Claude | `claude` | `git checkout claude` |
| Codex | `codex` | `git checkout codex` |
| 合并 | `main` | `git checkout main && git merge <分支>` |

### .gitignore 隔离规则

| 分支 | 忽略路径 | 原因 |
|------|---------|------|
| `claude` | `/.codex/` | Codex 工作树不干扰 Claude |
| `codex` | `/.claude/` | Claude 工作树不干扰 Codex |
| `main` | `/.claude/` + `/.codex/` | 稳定基线不跟踪任何代理文件 |

### 文件管理规则

- `workspace/AGENTS.md` — 唯一被 git 跟踪的文件（目录索引）
- `workspace/*` — 其他内容保留在磁盘上，但 **不提交到 git**
- 二进制文件（PDF/DOCX/PPTX/图片等）全部在 `.gitignore` 中排除
- 实际文件存放在 `~/Documents/文稿分类/` 中，workspace 仅作组织索引

### 目录结构

```
workspace/
├── AGENTS.md          ← 本文件（唯一跟踪）
├── 个人基础/           ← 个人基础档案
├── 医疗工作/           ← 临床医疗工作
├── 医院管理/           ← 医院管理行政
├── 科研学术/           ← 医学科研学术
├── 项目管理/           ← 项目设计与管理
├── 工具素材/           ← 工具模板素材
├── 文本文档/           ← 文本文件
├── 书籍/               ← 电子藏书（不提交 git，文件在原目录）
├── 笔记/               ← 笔记与知识管理
├── 临时文件/           ← 临时暂存
│
└── 01_ATC靶向治疗论文/  ← Claude 历史任务输出
└── 02_甲状腺癌综述修订/
└── 03_历史小说/
└── 04_文件分类任务/
└── 05_论文审阅技能/
```

### 原始文件位置
- 原始分类目录：`~/Documents/文稿分类/`
- `15_books`（13GB 书籍）仍在原目录，未移入 workspace
- 所有文件保留在原目录，workspace 仅为组织索引
