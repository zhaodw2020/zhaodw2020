# zhaodw2020 — Claude Memory Context

> 分支: claude | 目录: /Users/apple/github/zhaodw2020/workspace/
> 最后更新: 2026-06-04

## Branch 隔离规则（不要混用！）

```
main ── 合并目标（不直接工作）
  ├── claude ── Claude 专用 ← 当前
  └── codex  ── Codex 专用
```

**工作方式：**
- Claude 始终在 `claude` 分支上读写 ✅
- Codex 始终在 `codex` 分支上读写 ✅
- 完成一个任务后：commit → 切 main → merge → push
- 另一个 agent 从 main 拉取后再切回自己的分支

## workspace 目录索引

```
workspace/
├── AGENTS.md          ← 本文件（唯一 git 跟踪）
├── 个人基础/           ← 个人档案/证书/合同
├── 医疗工作/           ← 病历/临床文档
├── 医院管理/           ← 行政/管理文件
├── 科研学术/           ← 论文/文献/研究
├── 项目管理/           ← 设计/开发项目
├── 工具素材/           ← 工具/模板/代码
├── 书籍/               ← 电子书（不提交 git）
├── 笔记/               ← Typora/OneNote/文学
├── 临时文件/           ← 暂存区
```

实际文件路径：`~/Documents/文稿分类/`

## Claude 任务日志

| 日期 | 任务 | 状态 |
|------|------|------|
| 2026-04-29 | ATC 靶向治疗论文 | ✅ |
| 2026-05-14~16 | 甲状腺癌综述修订 | ✅ |
| 2026-04-29 | 历史小说《墙》 | ⚠️ 源文件缺失 |
| 2026-04-29 | 文件12分类 | ✅ |
| 2026-05 | 论文审阅Skill | ✅ |
| 2026-06-04 | 工作区迁移到 workspace/ | ✅ |

## git 快捷指令

```bash
git add -A && git commit -m "msg" && git push origin claude
```
