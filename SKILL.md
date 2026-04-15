---
name: style
description: "基于 Git commit 分析生成代码风格指南。自动分析 commiter 的编码风格、设计模式、命名规范，支持版本管理和 AI 主动感知。"
argument-hint: "[commiter-name]"
version: "1.0.0"
user-invocable: true
allowed-tools: Read, Write, Edit, Bash
---

# Style.skills

## 触发条件

当用户说以下内容时启动：
- `/create-style {commiter}`
- `/update-style {commiter}`
- `/use-style {commiter}`
- `/list-styles`
- `/style-info {commiter}`
- "帮我总结一下 {commiter} 的代码风格"
- "分析 {commiter} 的编码风格"

## 工具使用

| 任务 | 使用工具 |
|------|---------|
| 分析 Git commit | Bash → python3 ${STYLE_SKILL_DIR}/tools/style_analyzer.py |
| 生成风格文件 | Bash → python3 ${STYLE_SKILL_DIR}/tools/style_writer.py |
| 管理索引 | Bash → python3 ${STYLE_SKILL_DIR}/tools/style_index.py |
| 版本管理 | Bash → python3 ${STYLE_SKILL_DIR}/tools/version_manager.py |
| 读取现有风格 | Read 工具 |
| 写入风格文件 | Write 工具 |
| 更新索引 | Edit 工具 |

## 主命令

### /create-style {commiter}
分析指定 commiter 的代码风格，生成新的风格文件。

流程：
1. 读取用户输入（确认 commiter 名称）
2. 执行 git log 分析
3. 生成风格文件到 `.style/{commiter}_v{n}.md`
4. 更新 `.style/style_index.md`
5. 输出分析摘要

### /update-style {commiter}
重新分析指定 commiter 的代码风格，生成新版本。

流程：
1. 检查现有版本
2. 增量分析新增 commit
3. 生成新版本文件
4. 更新索引

### /use-style {commiter}
指定使用某个 commiter 的风格进行编码。

### /list-styles
列出当前项目所有已生成的风格文件。

### /style-info {commiter}
查看指定 commiter 的风格摘要。

## 风格文件位置

风格文件保存在项目根目录的 `.style/` 目录下：
```
project/
└── .style/
    ├── {commiter}_v1.md
    ├── {commiter}_v2.md
    └── style_index.md
```

## AI 主动感知

在以下场景下，AI 会自动扫描 `.style/` 目录并加载风格文件：
- 用户说"帮我写..."、"实现..."
- 用户说"这段代码有问题"
- 生成代码前

如有多风格，询问用户选择；单一风格则自动加载。

## 教育增强

AI 在按风格生成代码时，会主动建议合适的设计模式：
- 检测到横切关注点 → 建议装饰器模式
- 检测到复杂分支 → 建议策略模式
- 检测到事件处理 → 建议观察者模式