# zhaodw2020 — 项目门户

医疗信息化工具与应用集合。部分项目已拆分为独立仓库通过 GitHub Pages 分发，部分保留本地。

## 独立仓库（GitHub Pages）

| 项目 | 仓库 | 在线访问 |
|------|------|----------|
| 俄罗斯方块 | [tetris](https://github.com/zhaodw2020/tetris) | [Play →](https://zhaodw2020.github.io/tetris/) |
| 住院部流程展示 | [hospital-workflow](https://github.com/zhaodw2020/hospital-workflow) | [View →](https://zhaodw2020.github.io/hospital-workflow/) |
| 转诊管理系统 | [hospital-referral](https://github.com/zhaodw2020/hospital-referral) | [View →](https://zhaodw2020.github.io/hospital-referral/) |

## 本地项目

| 项目 | 路径 | 说明 |
|------|------|------|
| 甲状腺结节管理 · 随访方案 | `甲状腺管理方案/index.html` | 基于224例数据，TI-RADS分层随访体系 |
| 肿瘤防治宣传周 · 筛查跟进方案 | `甲状腺管理方案/肿瘤防治宣传周-甲状腺筛查跟进方案.html` | A/B/C/D四级分层，D-Day→D+30全流程 |
| 甲状腺学术论文 & 报告 | `甲状腺管理方案/学术/` | 甲状腺癌系统治疗、未分化癌机制、四大指南对比、老年甲状腺PPT 等 |
| 甲状腺 FNA 全流程规范 | `甲状腺管理方案/甲状腺细针穿刺完整客户全流程规范.docx` | 穿刺客户管理全流程 |
| 医院运营管理 | `医院运营管理/` | 整改台账、会诊制度、新项目定价、穿刺整改、抢救流程 共11份 |
| 宫颈息肉摘除术 · 服务方案 | `宫颈息肉/` | 斐济籍患者全程陪护：多版流程、术后注意事项中英对照 |
| 西藏谣 · 风格配曲 | `xizangyao/index.html` | 歌词+世界音乐配曲 |
| Python 工具脚本 | `scripts/` | 论文下载、文件去重、桌面整理等 |
| 参考资料 | `misc/` | AHA指南对比、参考文献指南、会话记录等 |

## 技术栈

纯 HTML/CSS/JS 单文件实现，零外部依赖，浏览器即开即用。

## 本地使用

```bash
python3 -m http.server 8080
# 访问 http://localhost:8080/workspace/
```
