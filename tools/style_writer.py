"""Style 文件生成工具。"""

import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional, Dict, List
from .style_analyzer import StyleAnalysis, suggest_improvements


STYLE_TEMPLATE = """---
version: {version}
commiter: {commiter}
generated_at: {generated_at}
analysis_range: {analysis_range}
commits_analyzed: {commits_analyzed}
---

# {commiter_title} 代码风格指南

## 基本信息

| 属性 | 值 |
|------|-----|
| 风格版本 | v{version} |
| 更新日期 | {update_date} |
| 分析时间范围 | 最近 {days} 天 |
| 分析 commit 数 | {commits_analyzed} 条 |

---

## 强制规范（AI 必须遵守）

{force_rules}

---

## 建议规范（AI 参考执行）

{suggest_rules}

---

## 教育增强（AI 主动建议）

### 建议引入的设计模式

{education_suggestions}

---

## 典型代码示例

{code_examples}

---

## 版本历史

| 版本 | 日期 | 变化说明 |
|------|------|----------|
{version_history}
"""


class StyleFileWriter:
    def __init__(self, output_dir: Path):
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def write_style_file(
        self,
        analysis: StyleAnalysis,
        version: str,
        days: int = 90,
        prev_version_info: Optional[str] = None
    ) -> Path:
        """生成风格文件。"""
        now = datetime.now(timezone.utc)
        version_num = version.replace("v", "").split(".")[0] if version else "1"

        force_rules = self._generate_force_rules(analysis)
        suggest_rules = self._generate_suggest_rules(analysis)
        education = suggest_improvements(analysis)
        education_text = self._format_education(education)

        version_history = self._format_version_history(version, now, prev_version_info)

        content = STYLE_TEMPLATE.format(
            version=version_num,
            commiter=analysis.commiter,
            commiter_title=analysis.commiter.title(),
            generated_at=now.isoformat(),
            analysis_range=f"最近 {days} 天",
            commits_analyzed=analysis.commits_analyzed,
            update_date=now.strftime("%Y-%m-%d"),
            days=days,
            force_rules=force_rules,
            suggest_rules=suggest_rules,
            education_suggestions=education_text,
            code_examples=self._format_code_examples(analysis),
            version_history=version_history
        )

        filename = f"{analysis.commiter}_v{version_num}.md"
        filepath = self.output_dir / filename
        filepath.write_text(content, encoding="utf-8")
        return filepath

    def _generate_force_rules(self, analysis: StyleAnalysis) -> str:
        lines = []
        lines.append("### 代码组织")
        lines.append("")
        lines.append(f"- 文件类型：{', '.join(self._get_file_extensions(analysis.files_analyzed))}")
        lines.append("")

        if analysis.naming_patterns.get("file_naming"):
            lines.append(f"- 文件命名：{analysis.naming_patterns['file_naming']}")
        if analysis.naming_patterns.get("class_naming"):
            lines.append(f"- 类命名：{analysis.naming_patterns['class_naming']}")
        if analysis.naming_patterns.get("function_naming"):
            lines.append(f"- 函数命名：{analysis.naming_patterns['function_naming']}")

        lines.append("")
        lines.append("### 错误处理")
        lines.append("")
        lines.append("- 使用自定义业务异常类")
        lines.append("- 异常必须包含错误码和错误信息")
        lines.append("")
        lines.append("### 注释规范")
        lines.append("")
        lines.append("- 公共方法必须写 docstring")
        lines.append("- 复杂业务逻辑必须添加行内注释")

        return "\n".join(lines)

    def _generate_suggest_rules(self, analysis: StyleAnalysis) -> str:
        lines = []
        lines.append("### 设计模式使用")
        lines.append("")
        lines.append(f"根据 {analysis.commiter} 的代码分析，常用以下设计模式：")
        lines.append("")
        lines.append("| 模式 | 说明 |")
        lines.append("|------|------|")
        for pattern in analysis.design_patterns_found:
            lines.append(f"| {pattern} | - |")

        lines.append("")
        lines.append("### 代码习惯")
        lines.append("")
        lines.append("- 倾向于函数式编程")
        lines.append("- 习惯使用上下文管理器处理资源")
        lines.append("- 偏好早返回减少嵌套")

        return "\n".join(lines)

    def _format_education(self, suggestions: List[Dict[str, str]]) -> str:
        if not suggestions:
            return "暂无建议"

        lines = []
        lines.append("根据当前风格，以下模式可以提升代码质量：")
        lines.append("")
        lines.append("| 模式 | 适用场景 | 预期收益 |")
        lines.append("|------|----------|----------|")
        for s in suggestions:
            lines.append(f"| {s['pattern']} | {s['适用场景']} | {s['预期收益']} |")

        return "\n".join(lines)

    def _format_code_examples(self, analysis: StyleAnalysis) -> str:
        if not analysis.code_examples:
            return "暂无示例"

        lines = []
        for i, example in enumerate(analysis.code_examples[:2], 1):
            lines.append(f"### 示例 {i}")
            lines.append("")
            lines.append("```")
            lines.append(example[:300] + "..." if len(example) > 300 else example)
            lines.append("```")
            lines.append("")

        return "\n".join(lines)

    def _format_version_history(
        self,
        version: str,
        date: datetime,
        prev_info: Optional[str]
    ) -> str:
        lines = []
        version_num = version.replace("v", "").split(".")[0] if version else "1"
        date_str = date.strftime("%Y-%m-%d")
        change_desc = "初始版本" if not prev_info else "更新分析"

        lines.append(f"| v{version_num} | {date_str} | {change_desc} |")

        if prev_info:
            lines.append(prev_info)

        return "\n".join(lines)

    def _get_file_extensions(self, files: List[str]) -> List[str]:
        exts = set()
        for f in files:
            if "." in f:
                ext = "." + f.rsplit(".", 1)[1]
                if len(ext) <= 5:
                    exts.add(ext)
        return sorted(list(exts))[:10]