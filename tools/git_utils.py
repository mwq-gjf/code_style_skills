"""Git 操作封装工具。"""

from dataclasses import dataclass
from datetime import datetime, timezone, timedelta
from typing import Optional, List
import subprocess


@dataclass
class CommitInfo:
    hash: str
    author: str
    date: datetime
    message: str
    files_changed: List[str]


def run_git(cmd: List[str], cwd: Optional[str] = None) -> str:
    """执行 git 命令并返回输出。"""
    result = subprocess.run(
        ["git"] + cmd,
        cwd=cwd,
        capture_output=True,
        text=True,
        check=True
    )
    return result.stdout.strip()


def get_commits_by_author(
    author: str,
    since_days: int = 90,
    cwd: Optional[str] = None
) -> List[CommitInfo]:
    """获取指定作者最近 N 天的所有 commit。"""
    since_date = datetime.now(timezone.utc).replace(
        hour=0, minute=0, second=0, microsecond=0
    ) - timedelta(days=since_days)

    cmd = [
        "log",
        f"--author={author}",
        f"--since={since_date.isoformat()}",
        "--format=%H|%an|%ai|%s",
        "--name-only",
        "-m"
    ]

    output = run_git(cmd, cwd=cwd)
    commits = []
    current_commit = None

    for line in output.split("\n"):
        if not line:
            continue
        if "|" in line:
            parts = line.split("|")
            if len(parts) == 4:
                commit_hash, author_name, date_str, message = parts
                try:
                    commit_date = datetime.fromisoformat(date_str.replace(" +0000", "+00:00").replace(" ", "T"))
                except ValueError:
                    continue
                current_commit = CommitInfo(
                    hash=commit_hash,
                    author=author_name,
                    date=commit_date,
                    message=message,
                    files_changed=[]
                )
                commits.append(current_commit)
        elif current_commit is not None and (line.startswith("a/") or line.startswith("b/")):
            file_path = line[2:] if line.startswith("a/") else line[3:]
            if file_path and file_path not in current_commit.files_changed:
                current_commit.files_changed.append(file_path)

    return commits


def get_commit_diff(
    commit_hash: str,
    cwd: Optional[str] = None
) -> str:
    """获取指定 commit 的代码变更内容。"""
    return run_git(["show", commit_hash, "--format=", "-p"], cwd=cwd)


def get_active_authors(cwd: Optional[str] = None, since_days: int = 90) -> List[str]:
    """获取最近 N 天有提交的所有作者。"""
    since_date = datetime.now(timezone.utc).replace(
        hour=0, minute=0, second=0, microsecond=0
    ) - timedelta(days=since_days)

    cmd = [
        "log",
        f"--since={since_date.isoformat()}",
        "--format=%an",
    ]

    output = run_git(cmd, cwd=cwd)
    authors = list(set(output.split("\n")))
    return [a for a in authors if a.strip()]