"""Reusable append-only, fsynced JSONL journal and per-run exclusive lock."""

from __future__ import annotations

import json
import os
from pathlib import Path

if os.name == "nt":
    import msvcrt
else:
    import fcntl


class LockHeld(Exception):
    pass


class RunJournal:
    def __init__(self, state_dir: str, run_id: str):
        self.run_id = run_id
        self.directory = Path(state_dir).resolve() / run_id
        self.path = self.directory / "events.jsonl"
        self.lock_path = self.directory / ".lock"
        self._lock_fd: int | None = None

    def __enter__(self):
        self.directory.mkdir(parents=True, exist_ok=True)
        self._lock_fd = os.open(self.lock_path, os.O_CREAT | os.O_RDWR, 0o600)
        if os.fstat(self._lock_fd).st_size == 0:
            os.write(self._lock_fd, b"0")
        os.lseek(self._lock_fd, 0, os.SEEK_SET)
        try:
            if os.name == "nt":
                msvcrt.locking(self._lock_fd, msvcrt.LK_NBLCK, 1)
            else:
                fcntl.flock(self._lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except (OSError, BlockingIOError) as exc:
            os.close(self._lock_fd)
            self._lock_fd = None
            raise LockHeld(self.run_id) from exc
        os.lseek(self._lock_fd, 0, os.SEEK_SET)
        os.write(self._lock_fd, str(os.getpid()).encode("ascii").ljust(20, b" "))
        os.fsync(self._lock_fd)
        return self

    def __exit__(self, *_exc):
        if self._lock_fd is not None:
            os.lseek(self._lock_fd, 0, os.SEEK_SET)
            if os.name == "nt":
                msvcrt.locking(self._lock_fd, msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(self._lock_fd, fcntl.LOCK_UN)
            os.close(self._lock_fd)
            self._lock_fd = None

    def append(self, event: dict) -> None:
        record = json.dumps(event, ensure_ascii=False, separators=(",", ":")) + "\n"
        fd = os.open(self.path, os.O_APPEND | os.O_CREAT | os.O_WRONLY, 0o600)
        try:
            os.write(fd, record.encode("utf-8"))
            os.fsync(fd)
        finally:
            os.close(fd)
        if hasattr(os, "O_DIRECTORY"):
            directory_fd = os.open(self.directory, os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(directory_fd)
            finally:
                os.close(directory_fd)

    def events(self) -> list[dict]:
        if not self.path.exists():
            return []
        values = []
        for line in self.path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                values.append(json.loads(line))
        return values
