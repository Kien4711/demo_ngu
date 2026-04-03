"""Portable project root for notebooks and scripts (Tienngu / ViMs layout)."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Optional, Sequence, TypeVar

T = TypeVar("T")


def env_positive_int(key: str) -> Optional[int]:
    """Đọc số nguyên dương từ biến môi trường (vd. smoke test)."""
    v = os.environ.get(key)
    if v is None or v == "":
        return None
    try:
        n = int(v)
        return n if n > 0 else None
    except ValueError:
        return None


def env_truthy(key: str) -> bool:
    """True nếu biến môi trường là 1 / true / yes / on (không phân biệt hoa thường)."""
    v = os.environ.get(key, "").strip().lower()
    return v in ("1", "true", "yes", "on")


def maybe_slice(seq: Sequence[T], *, env_key: str = "TIENNGU_MAX_CLUSTERS") -> list[T]:
    """Cắt danh sách nếu đặt TIENNGU_MAX_CLUSTERS (mặc định không cắt)."""
    n = env_positive_int(env_key)
    if n is None:
        return list(seq)
    return list(seq)[:n]


def project_root() -> Path:
    cwd = Path.cwd().resolve()
    for p in [cwd, *cwd.parents]:
        if (p / "data" / "raw" / "ViMs").is_dir():
            return p
    raise FileNotFoundError(
        "Không tìm thấy data/raw/ViMs. Chạy từ thư mục project Tienngu hoặc notebooks/."
    )
