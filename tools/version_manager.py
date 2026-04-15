"""版本管理工具。"""

import re
from pathlib import Path
from typing import Optional, List


def get_next_version(style_dir: Path, commiter: str) -> str:
    """获取下一个版本号。"""
    existing_versions = []

    for f in style_dir.glob(f"{commiter}_v*.md"):
        match = re.search(r"_v(\d+)\.md$", f.name)
        if match:
            existing_versions.append(int(match.group(1)))

    if not existing_versions:
        return "v1"

    return f"v{max(existing_versions) + 1}"


def get_latest_version_file(style_dir: Path, commiter: str) -> Optional[Path]:
    """获取最新版本的风格文件路径。"""
    pattern = f"{commiter}_v*.md"
    files = sorted(style_dir.glob(pattern), key=lambda f: f.stat().st_mtime, reverse=True)
    return files[0] if files else None


def list_all_versions(style_dir: Path, commiter: str) -> List[Path]:
    """列出指定 commiter 的所有版本文件。"""
    return sorted(
        style_dir.glob(f"{commiter}_v*.md"),
        key=lambda f: f.stat().st_mtime
    )