#!/usr/bin/env python3
"""src/ の分割ファイルを順に連結して単一HTML index.html を生成する。"""
import pathlib
root = pathlib.Path(__file__).resolve().parent
parts = sorted((root / "src").glob("*.*"))
out = "".join(p.read_text() for p in parts)
(root / "index.html").write_text(out)
print(f"built index.html from {len(parts)} parts, {len(out)} chars")
