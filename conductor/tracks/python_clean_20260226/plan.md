# Implementation Plan: Python Comment Clean (Default Mode)

## Phase 1: 环境准备与 Tree-sitter 集成 [checkpoint: 43dadea]

- [x] **Task: 项目配置与依赖管理** [9fde270]
    - [x] 使用 `uv` 将 `tree-sitter` 和 `tree-sitter-python` 添加到 `pyproject.toml`。
    - [x] 确认 `tech-stack.md` 中的版本信息（如必要则更新）。
- [x] **Task: Tree-sitter 初始化工具** [5eef4db]
    - [x] 创建用于加载 Python 语法并初始化解析器的工具。
    - [x] 编写测试以验证解析器能正常加载简单的 Python 字符串。
- [ ] **Task: Conductor - User Manual Verification 'Phase 1' (Protocol in workflow.md)**

## Phase 2: 核心解析逻辑 (TDD) [checkpoint: 90f1ae8]

- [x] **Task: 定义注释查询 (Query)** [93dcd61]
    - [x] 编写 tree-sitter 查询语句，目标为 `comment` 节点。
    - [x] 编写针对多种上下文（行内、整行、字符串内部 `#`）的失败测试用例。
- [x] **Task: 实现注释提取** [93dcd61]
    - [x] 在 `src/parser.py` 中利用查询语句实现 `get_comments_list`。
    - [x] 确保测试在所有上下文场景下均能通过。
- [ ] **Task: Conductor - User Manual Verification 'Phase 2' (Protocol in workflow.md)**

## Phase 3: 原地清理逻辑 [checkpoint: 117f215]

- [x] **Task: 内容移除算法** [32273fa]
    - [x] 编写失败测试，验证能否从源字符串中精准移除指定的注释范围。
    - [x] 实现移除逻辑，确保保留代码缩进及格式（处理行尾空格）。
- [x] **Task: 文件 I/O 集成** [32273fa]
    - [x] 更新 `main.py` 以读取文件、调用解析器处理，并写回原文件。
    - [x] 编写集成测试，验证文件的真实修改情况。
- [ ] **Task: Conductor - User Manual Verification 'Phase 3' (Protocol in workflow.md)**

## Phase 4: 最终验证与清理

- [x] **Task: 全面测试与覆盖率检查** [3a96b90]
    - [x] 运行完整测试套件，验证覆盖率是否 >60%。
    - [x] 在真实的 Python 脚本上进行手动验证。
- [x] **Task: 文档更新** [3a96b90]
    - [x] 更新 README 中的用法示例（如必要）。
- [ ] **Task: Conductor - User Manual Verification 'Phase 4' (Protocol in workflow.md)**
