# Specification: Python Comment Clean (Default Mode)

## Overview
本任务旨在实现基于 `tree-sitter` 的 Python 注释解析核心逻辑。该工具将采用“原地修改”的方式清理 Python 文件中的单行注释（`#`）。

## Functional Requirements
- **Tree-sitter 集成**：使用 `tree-sitter` 及其 Python 语法库来精确识别源码中的注释节点。
- **注释识别**：目标是所有的单行注释（tree-sitter 中的 `comment` 类型节点）。
- **默认清理模式 (Default Clean Mode)**：彻底移除识别出的注释内容。
- **原地修改 (In-place)**：读取输入文件，处理后将清理后的内容写回原文件。
- **上下文感知**：利用 tree-sitter 确保字符串内部或其他非注释上下文中的 `#` 字符不会被误删。

## Acceptance Criteria
- 给定一个包含注释及字符串内 `#` 字符的 Python 文件，执行后仅实际注释被移除。
- 文件内容完成原地更新。
- 命令 `uv run main.py <filename>` 能够成功执行并达到预期效果。
- 针对多种 Python 代码样本的单元测试全部通过。
