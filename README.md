# Style.skills

> 让 AI 生成的代码更像"那个人"写的

---

在 AI 大规模参与代码编写的今天，一个常见问题困扰着开发团队：

- AI 写的代码风格与项目原有风格差异大
- 代码审查时难以理解"为什么这样写"
- 问题排查时看代码变得困难
- 新成员难以融入项目的代码风格

**Style.skills** 将项目中优秀开发者的代码风格提炼成可复用的指南，让 AI 生成的代码更符合团队既有的编码习惯。

---

## 核心功能

### 1. 学习代码风格

```
/create-style zhangsan
```

分析张三最近 3 个月的 commit，自动生成风格指南：

- 目录结构与模块划分
- 命名规范（文件、类、函数）
- 设计模式使用偏好
- 错误处理方式
- 注释风格与密度

### 2. 版本管理

```
/update-style zhangsan
```

重新分析新增 commit，生成新版本。保留历史版本，便于对比风格演变。

### 3. AI 主动感知

创建风格后，在同一项目中使用时：

```
你：帮我写一个用户认证模块

AI：检测到项目有 zhangsan 的代码风格，正在参考...
```

- 只有一个风格 → 自动加载
- 多个风格 → 询问选择
- 用户明确指定 → 加载指定的

### 4. 教育增强

AI 在按风格生成代码时，会主动建议设计模式：

```python
# [风格参考·设计建议] 这里可以使用 策略模式 处理多种认证方式
```

---

## 工作原理

```
创建风格                    使用风格
    ↓                           ↓
分析 Git Log ──→ .style/{commiter}_v{n}.md ←── AI 加载
    │                                        │
    └──────── 主动建议设计模式 ────────────────┘
```

---

## 安装

### Trae IDE

```bash
# 项目级安装
mkdir -p .trae/skills
git clone https://github.com/your-username/style.skills .trae/skills/style

# 全局安装
git clone https://github.com/your-username/style.skills ~/.trae/skills/style
```

### Claude Code

```bash
mkdir -p .claude/skills
git clone https://github.com/your-username/style.skills .claude/skills/style
```

---

## 命令

| 命令 | 说明 |
|------|------|
| `/create-style {commiter}` | 分析 commit，生成风格文件 |
| `/update-style {commiter}` | 重新分析，更新到新版本 |
| `/use-style {commiter}` | 指定使用某个风格 |
| `/list-styles` | 列出所有风格文件 |
| `/style-info {commiter}` | 查看风格摘要 |

---

## 风格文件

生成的风格文件保存在项目的 `.style/` 目录：

```
project/
├── .style/
│   ├── zhangsan_v1.md     # 历史版本
│   ├── zhangsan_v2.md     # 最新版本
│   ├── lisi_v1.md
│   └── style_index.md     # 索引文件
└── .gitignore             # 建议加入 .style/
```

建议将 `.style/` 加入 `.gitignore`，风格文件本地私有。

---

## 解决的问题

| 问题 | 解决方案 |
|------|----------|
| AI 代码风格不统一 | 学习 commiter 风格后生成一致代码 |
| 代码难以理解 | 遵循项目既有风格，降低理解成本 |
| 问题排查困难 | 按风格组织的代码更易读 |
| 团队成员成长慢 | AI 主动建议设计模式，引导学习 |

---

## 项目结构

```
style_skills/
├── SKILL.md                    # Skill 主定义
├── tools/
│   ├── git_utils.py            # Git 操作封装
│   ├── style_analyzer.py       # 代码风格分析
│   ├── style_writer.py         # 风格文件生成
│   ├── style_index.py          # 索引管理
│   └── version_manager.py      # 版本管理
├── prompts/
│   ├── style_intake.md         # 用户输入引导
│   ├── analyzer.md             # 代码分析提示词
│   ├── builder.md              # 风格文件生成提示词
│   └── education_prompt.md     # 教育增强提示词
└── docs/
    └── style_guide.md          # 使用文档
```

---

## 灵感来源

本项目受 [colleague-skill](https://github.com/titanwings/colleague-skill) 启发。
