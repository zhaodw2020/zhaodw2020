# AGENTS.md — 项目公共概览

本文件供所有 AI 编码工具（Claude Code、Codex 等）读取，提供项目的中性事实信息。

## 项目定位

医疗信息化工具与应用集合。部分项目已拆分为独立仓库通过 GitHub Pages 分发，部分保留本地开发。

## 目录结构

```
zhaodw2020/
├── CLAUDE.md              ← Claude 专用指令
├── CODEX.md               ← Codex 专用指令
├── AGENTS.md              ← 本文件：中性项目概览
├── index.html             ← 根入口（跳转到 workspace/）
│
├── .agents/               ← Codex 私有配置（不入库）
├── .claude/               ← Claude 私有配置（不入库）
├── .gitignore
├── .git/
│
└── workspace/             ← 所有项目源文件
    ├── index.html         ← 项目门户导航页
    ├── README.md
    ├── push-repos.sh
    │
    ├── xizangyao/         ← 西藏谣风格配曲（含 Web Audio 试听）
    │
    ├── 甲状腺管理方案/     ← 甲状腺结节管理（核心医疗项目）
    │   ├── 随访方案 HTML/DOCX
    │   ├── 肿瘤筛查方案 HTML/DOCX
    │   ├── 管理平台 HTML
    │   ├── Excel 源数据（3份）
    │   ├── 细针穿刺规范
    │   └── 学术/           ← 17份学术文档（PPT、文献综述、机制研究、论文投稿版）
    │
    ├── 医院运营管理/       ← 医院运营文档
    │   ├── index.html      ← 子目录导航页
    │   ├── 01_问题整改/    ← 12份（整改台账、会议纪要、穿刺整改）
    │   ├── 02_制度流程/    ← 13份（会诊/转诊/急救/排班/值班制度）
    │   ├── 03_项目报告/    ← 8份（可行性报告、单病种名录、外院分享）
    │   └── 04_睡眠监测/    ← 3份（住院睡眠监测实施方案）
    │
    ├── 宫颈息肉/           ← 宫颈息肉项目（陪护方案/服务流程/中英卡片）
    │
    ├── docs/              ← 通用参考文档
    │   ├── 医学参考/       ← AHA指南、苗药研究、CPR培训考试题
    │   ├── 技术笔记/       ← DeepSeek报道、Claude会话恢复
    │   └── 文件分类迁移对照表.docx
    │
    └── scripts/           ← Python 工具脚本（5个）
        ├── cleanup_duplicates.py
        ├── download_papers.py
        ├── import_to_doxent.py
        ├── main.py
        └── organize_desktop.py
```

## 技术规范

- **HTML 项目**: 纯 HTML/CSS/JS 单文件，零外部依赖，浏览器即开即用
- **Python 脚本**: python-docx（Word）、python-pptx（PPT），通过 `uv` 或系统 Python 执行
- **语言**: 中文（用户交互和文档内容）

## 独立仓库（已拆分）

| 项目 | GitHub Pages |
|------|-------------|
| 俄罗斯方块 Tetris | https://zhaodw2020.github.io/tetris/ |
| 住院部流程展示 | https://zhaodw2020.github.io/hospital-workflow/ |
| 医院转诊管理系统 | https://zhaodw2020.github.io/hospital-referral/ |

## 通用约定

- 生成文档输出到对应的 `workspace/` 子目录
- 中文为主要交互语言
- 删除文件前需确认
- HTML 文件用浏览器直接打开即可预览，或用 `python3 -m http.server 8080`
