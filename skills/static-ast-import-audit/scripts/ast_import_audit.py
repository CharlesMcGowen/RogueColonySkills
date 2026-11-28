"""CLI wrapper for Sabrina's deterministic AST import & reachability auditor."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from swarm_console.ast_import_audit import audit_target


def main() -> int:
    ap = argparse.ArgumentParser(description="Deterministic Python AST import & reachability auditor.")
    ap.add_argument("--repo-root", type=Path, default=REPO_ROOT)
    ap.add_argument("--target", default="sabrina_console_desktop/tools")
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()

    report = audit_target(args.repo_root.resolve(), args.target)
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(report, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")

    print(json.dumps({"summary": report.get("summary"), "shard_sizes": {k: len(v) for k, v in (report.get("orphan_shards") or {}).items()}}, indent=2))
    return 0 if report.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
