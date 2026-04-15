"""Style 索引管理工具。"""

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional, List


@dataclass
class StyleEntry:
    commiter: str
    version: str
    filename: str
    updated_at: str


INDEX_TEMPLATE = """# Style Index

| Commiter | 当前版本 | 风格文件 | 更新时间 |
|----------|----------|----------|----------|
{entries}

---
更新时间：{updated_at}
"""


class StyleIndexManager:
    def __init__(self, style_dir: Path):
        self.style_dir = style_dir
        self.index_file = style_dir / "style_index.md"

    def add_entry(self, commiter: str, version: str, filename: str) -> None:
        """添加或更新一个 style 条目。"""
        entries = self.list_entries()

        existing = next((e for e in entries if e.commiter == commiter), None)
        if existing:
            entries.remove(existing)

        entries.append(StyleEntry(
            commiter=commiter,
            version=version,
            filename=filename,
            updated_at=datetime.now(timezone.utc).isoformat()
        ))

        self._write_index(entries)

    def list_entries(self) -> List[StyleEntry]:
        """列出所有 style 条目。"""
        if not self.index_file.exists():
            return []

        entries = []
        in_table = False

        for line in self.index_file.read_text(encoding="utf-8").split("\n"):
            if "| Commiter |" in line:
                in_table = True
                continue
            if in_table and "|" in line and "---" not in line and line.strip():
                parts = [p.strip() for p in line.split("|")]
                if len(parts) >= 5 and parts[1]:
                    entries.append(StyleEntry(
                        commiter=parts[1],
                        version=parts[2],
                        filename=parts[3],
                        updated_at=parts[4]
                    ))

        return entries

    def get_entry(self, commiter: str) -> Optional[StyleEntry]:
        """获取指定 commiter 的 style 条目。"""
        entries = self.list_entries()
        return next((e for e in entries if e.commiter == commiter), None)

    def get_latest_version(self, commiter: str) -> Optional[str]:
        """获取指定 commiter 的最新版本号。"""
        entry = self.get_entry(commiter)
        return entry.version if entry else None

    def remove_entry(self, commiter: str) -> None:
        """移除指定 commiter 的 style 条目。"""
        entries = self.list_entries()
        entries = [e for e in entries if e.commiter != commiter]
        self._write_index(entries)

    def _write_index(self, entries: List[StyleEntry]) -> None:
        lines = []
        for e in entries:
            lines.append(f"| {e.commiter} | {e.version} | {e.filename} | {e.updated_at} |")

        content = INDEX_TEMPLATE.format(
            entries="\n".join(lines),
            updated_at=datetime.now(timezone.utc).isoformat()
        )

        self.style_dir.mkdir(parents=True, exist_ok=True)
        self.index_file.write_text(content, encoding="utf-8")