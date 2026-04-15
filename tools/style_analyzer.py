"""代码风格分析工具。"""

import re
from dataclasses import dataclass, field
from typing import Optional, List, Dict
from .git_utils import get_commits_by_author, get_commit_diff, CommitInfo


@dataclass
class StyleAnalysis:
    commiter: str
    commits_analyzed: int
    files_analyzed: List[str] = field(default_factory=list)
    code_structure: Dict = field(default_factory=dict)
    naming_patterns: Dict = field(default_factory=dict)
    design_patterns_found: List[str] = field(default_factory=list)
    error_handling: Dict = field(default_factory=dict)
    comment_style: Dict = field(default_factory=dict)
    code_examples: List[str] = field(default_factory=list)


def detect_design_patterns(diff_content: str) -> List[str]:
    """从代码 diff 中检测设计模式使用。"""
    patterns = []

    if re.search(r"class\s+\w+.*Singleton", diff_content, re.IGNORECASE):
        patterns.append("单例模式")
    if re.search(r"class\s+\w+Factory", diff_content, re.IGNORECASE):
        patterns.append("工厂模式")
    if re.search(r"class\s+\w+Strategy", diff_content, re.IGNORECASE):
        patterns.append("策略模式")
    if re.search(r"class\s+\w+Observer", diff_content, re.IGNORECASE):
        patterns.append("观察者模式")
    if re.search(r"class\s+\w+Decorator", diff_content, re.IGNORECASE):
        patterns.append("装饰器模式")
    if re.search(r"class\s+\w+Builder", diff_content, re.IGNORECASE):
        patterns.append("建造者模式")
    if re.search(r"def\s+__enter__|def\s+__exit__", diff_content):
        patterns.append("上下文管理器")
    if re.search(r"@property|@staticmethod|@classmethod", diff_content):
        patterns.append("装饰器")
    if re.search(r"async\s+def|await\s+", diff_content):
        patterns.append("异步模式")

    return list(set(patterns))


def detect_naming_patterns(files: List[str], diff_content: str) -> Dict[str, str]:
    """检测命名规范。"""
    patterns = {}

    all_text = " ".join(files)
    snake_case = len(re.findall(r"[a-z][a-z0-9]+_[a-z0-9_]+", all_text))
    camel_case = len(re.findall(r"[a-z][a-z0-9]+[A-Z]", all_text))
    pascal_case = len(re.findall(r"[A-Z][a-z0-9]+[A-Z][a-z0-9]+", all_text))

    if snake_case > camel_case and snake_case > pascal_case:
        patterns["file_naming"] = "snake_case (下划线分隔)"
    elif camel_case > snake_case:
        patterns["file_naming"] = "camelCase (小驼峰)"
    else:
        patterns["file_naming"] = "PascalCase (大驼峰)"

    class_names = re.findall(r"class\s+([A-Z][a-zA-Z0-9]+)", diff_content)
    if class_names:
        patterns["class_naming"] = "PascalCase"

    func_names = re.findall(r"def\s+([a-z_][a-zA-Z0-9_]+)", diff_content)
    if func_names:
        has_snake = any("_" in f for f in func_names)
        has_camel = any(
            f[0].islower() and any(c.isupper() for c in f[1:])
            for f in func_names
        )
        if has_snake and not has_camel:
            patterns["function_naming"] = "snake_case"
        elif has_camel:
            patterns["function_naming"] = "camelCase"

    return patterns


def analyze_commiter(
    commiter_name: str,
    since_days: int = 90,
    cwd: Optional[str] = None
) -> StyleAnalysis:
    """分析指定 commiter 的代码风格。"""
    commits = get_commits_by_author(commiter_name, since_days, cwd)

    if not commits:
        return StyleAnalysis(
            commiter=commiter_name,
            commits_analyzed=0
        )

    analysis = StyleAnalysis(
        commiter=commiter_name,
        commits_analyzed=len(commits)
    )

    all_files = set()
    all_patterns = set()
    all_naming = {}

    for commit in commits:
        all_files.update(commit.files_changed)
        diff = get_commit_diff(commit.hash, cwd)

        patterns = detect_design_patterns(diff)
        all_patterns.update(patterns)

        naming = detect_naming_patterns(commit.files_changed, diff)
        all_naming.update(naming)

        if len(analysis.code_examples) < 5:
            if len(diff) > 100:
                analysis.code_examples.append(diff[:500])

    analysis.files_analyzed = list(all_files)
    analysis.design_patterns_found = list(all_patterns)
    analysis.naming_patterns = all_naming

    return analysis


def suggest_improvements(analysis: StyleAnalysis) -> List[Dict[str, str]]:
    """基于分析结果，建议可以引入的设计模式。"""
    suggestions = []
    found = set(analysis.design_patterns_found)

    if "观察者模式" not in found:
        suggestions.append({
            "pattern": "观察者模式",
            "适用场景": "事件驱动的业务场景",
            "预期收益": "解耦事件发布和订阅"
        })

    if "装饰器模式" not in found:
        suggestions.append({
            "pattern": "装饰器模式",
            "适用场景": "多层横切关注点（日志、监控）",
            "预期收益": "减少重复代码"
        })

    if "策略模式" not in found:
        suggestions.append({
            "pattern": "策略模式",
            "适用场景": "多分支业务逻辑",
            "预期收益": "消除大量 if/else"
        })

    return suggestions