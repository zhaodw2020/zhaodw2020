# free-claude-code 架构规范

## 核心规则
1. 所有 Anthropic 公共逻辑放在 core/anthropic/ 下
2. 禁止跨服务商导入（例如 Anthropic 引用 OpenAI）
3. 服务商配置写在自身构造函数中，不写入基类
4. 接口命名保持平台无关
5. 禁止使用 # type: ignore
6. Python 代码必须按顺序检查：
   - ruff format
   - ruff check
   - ty check
   - pytest

## 编码风格
- 统一使用 async/await
- 错误处理保持一致
- 接口保持清晰、最小依赖
- 所有 Provider 保持相同结构

## 适用范围
free-claude-code 项目所有 Python 代码