# Style.skills 使用指南

## 安装

### Trae IDE 安装

```bash
# 项目级安装
mkdir -p .trae/skills
git clone https://github.com/your-username/style.skills .trae/skills/style

# 全局安装
git clone https://github.com/your-username/style.skills ~/.trae/skills/style
```

## 使用命令

| 命令 | 说明 |
|------|------|
| `/create-style zhangsan` | 分析 zhangsan 的代码风格，生成风格文件 |
| `/update-style zhangsan` | 重新分析，更新到新版本 |
| `/use-style zhangsan` | 指定使用 zhangsan 的风格 |
| `/list-styles` | 列出所有风格文件 |
| `/style-info zhangsan` | 查看风格摘要 |

## 工作流程

### 1. 创建风格

```bash
# 在 Trae 中输入
/create-style zhangsan

# AI 会：
# 1. 分析最近 3 个月的 git commit
# 2. 生成风格文件 .style/zhangsan_v1.md
# 3. 更新索引 .style/style_index.md
```

### 2. 使用风格

```bash
# 方式一：明确指定
/use-style zhangsan

# 方式二：AI 自动感知
# 当你说"帮我写一个用户认证"时，AI 会自动加载 zhangsan 的风格
```

### 3. 更新风格

```bash
# 当团队成员有新代码时，更新风格
/update-style zhangsan
```

## 风格文件结构

```markdown
# 张三 代码风格指南

## 强制规范（AI 必须遵守）
- 代码组织规范
- 错误处理规范
- 注释规范

## 建议规范（AI 参考执行）
- 设计模式使用
- 代码习惯

## 教育增强
- 建议引入的设计模式
```

## 注意事项

1. `.style/` 目录建议加入 `.gitignore`（风格文件本地私有）
2. 每次重新分析会生成新版本，保留历史版本便于对比
3. AI 主动感知需要在对话中提及编码任务才会触发