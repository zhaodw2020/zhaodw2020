# CLAUDE.md — Claude Code 项目指令

本文件仅供 Claude Code 读取。Codex 请阅读 `CODEX.md`。公共项目信息见 `AGENTS.md`。

## 项目结构

```
zhaodw2020/
├── workspace/                    ← 所有项目源文件
│   ├── index.html               ← 项目门户导航页
│   ├── README.md
│   ├── push-repos.sh
│   │
│   ├── 甲状腺管理方案/
│   │   ├── 随访方案、管理平台、HTML工具
│   │   ├── Excel 源数据（3份）
│   │   ├── 细针穿刺规范
│   │   ├── 桌面应用/             ← 结节管理桌面应用（HTML+JSON+脚本）
│   │   ├── thyroid-screening/   ← Electron 甲状腺筛查系统（源码）
│   │   └── 学术/                ← 17份（PPT、文献综述、机制研究、论文投稿版）
│   │
│   ├── 医院运营管理/
│   │   ├── index.html           ← 子目录导航页
│   │   ├── 01_问题整改/         ← 12份
│   │   ├── 02_制度流程/         ← 13份
│   │   ├── 03_项目报告/         ← 8份
│   │   └── 04_睡眠监测/         ← 3份
│   │
│   ├── 宫颈息肉/                ← 陪护方案、服务流程、中英卡片（8份）
│   ├── xizangyao/               ← 西藏谣配曲（Web Audio 试听）
│   │
│   ├── docs/
│   │   ├── 医学参考/            ← AHA指南、苗药研究、CPR考试、NHC编码PDF
│   │   ├── 技术笔记/            ← DeepSeek报道、Claude会话恢复
│   │   └── 文件分类迁移对照表.docx
│   │
│   └── scripts/                 ← Python 工具脚本（5个）
│
├── CLAUDE.md                    ← Claude 专有指令（本文件）
├── CODEX.md                     ← Codex 专有指令
├── AGENTS.md                    ← 中性项目概览
└── .claude/                     ← Claude 私有配置
```

## ⚠️ Worktree 隔离策略（与 Codex 共享 workspace/）

**本仓库与 Codex 共享 `workspace/` 目录，Claude 必须通过 git worktree 隔离编辑文件。**

### 规则
1. **需要编辑 `workspace/` 下文件时** → 先用 `EnterWorktree` 进入隔离工作树
2. **只读操作**（Read、Bash 查看、搜索） → 不需要 worktree，直接操作
3. **Worktree 配置**已在 `.claude/settings.local.json` 中设置：
   - `baseRef: "head"` — 从本地 HEAD 分支，保留未提交状态
   - `bgIsolation: "worktree"` — 后台 agent 自动隔离
4. **工作完成后** → 用 `ExitWorktree` 退出，变更自动在原分支可见

## 独立仓库（GitHub Pages）

| 项目 | 页面 |
|------|------|
| Tetris | zhaodw2020.github.io/tetris/ |
| 住院部流程 | zhaodw2020.github.io/hospital-workflow/ |
| 转诊管理 | zhaodw2020.github.io/hospital-referral/ |
