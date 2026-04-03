#!/usr/bin/env python3
"""
Chạy lần lượt các cell code của một notebook trong cùng process Python.

Dùng khi `jupyter nbconvert --execute` lỗi nạp PyTorch (WinError 1114) do kernel
ZMQ / subprocess — trong process chính `import torch` thường ổn.

Biến môi trường (tùy chọn):
  TIENNGU_MAX_CLUSTERS=N   — giới hạn số cluster / file trong vòng lặp chính
  TIENNGU_SKIP_TRAIN=1     — bỏ trainer.train() (notebook 3, 6)
  TIENNGU_EMBED_BATCH=N    — batch PhoBERT (notebook 2, 4); mặc định 32 (GPU) / 16 (CPU)
  TIENNGU_FAST_EVAL=1      — validation không beam-generate, nhanh hơn nhiều (notebook 3, 6)
  TIENNGU_EVAL_BEAMS=N     — số beam khi eval (nếu không FAST_EVAL); ví dụ 1 ≈ greedy, nhanh hơn 5 beam
  TIENNGU_HYBRID_BEAMS=N   — beam khi generate trong pipeline hybrid (notebook 4)

Usage (từ thư mục gốc repo):
  set TIENNGU_MAX_CLUSTERS=2
  python scripts/run_notebook_inline.py notebooks/2_extractive_summarization.ipynb
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("notebook", type=Path)
    p.add_argument("--stop-on-error", action="store_true", default=True)
    args = p.parse_args()
    path = args.notebook.resolve()
    if not path.is_file():
        print(f"Không tìm thấy: {path}", file=sys.stderr)
        return 1

    nb = json.loads(path.read_text(encoding="utf-8"))
    g: dict = {"__name__": "__main__", "__file__": str(path)}
    n_code = 0
    for i, cell in enumerate(nb.get("cells", [])):
        if cell.get("cell_type") != "code":
            continue
        src = "".join(cell.get("source", []))
        if not src.strip():
            continue
        n_code += 1
        name = f"{path.name}:In[{n_code}]"
        try:
            exec(compile(src, name, "exec"), g, g)
        except Exception as e:
            print(f"\n[FAIL] cell index {i} ({name})\n{e!r}", file=sys.stderr)
            if args.stop_on_error:
                raise
    print(f"\nOK — {path} ({n_code} code cells)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
