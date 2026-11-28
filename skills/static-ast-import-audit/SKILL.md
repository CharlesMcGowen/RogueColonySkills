---
name: static-ast-import-audit
description: Deterministic Python AST transitive import and reachability auditor for Sabrina. Classifies modules into ACTIVE_DIRECT, ACTIVE_TRANSITIVE, ORPHAN, and SUSPECT_JUNK before any refactor, archive, or swarm cleanup mission.
---

# Static AST Import & Reachability Audit Skill

## 1. Triggers & Scope

### Invoke When
- Auditing a directory (such as `sabrina_console_desktop/tools/`) for unused, orphaned, or dead Python modules.
- Planning a multi-agent swarm refactor, plugin extraction, or code-cleanup mission.
- Verifying whether deleting or archiving a module will break any entrypoint or test import.

### Do NOT Invoke When
- Making blind file deletions—this skill is **read-only analysis** that emits a deterministic JSON manifest (`outputs/.../tools_inventory.json`) for human or PromotionLedger-gated execution.

---

## 2. Deterministic Audit Workflow

Never guess whether a module is unused by eyeballing filenames or asking an LLM. Always run the bundled AST reachability script first:

```powershell
.\freqtrade_pivot\.venv\Scripts\python.exe .\skills\static-ast-import-audit\scripts\ast_import_audit.py `
  --target sabrina_console_desktop\tools `
  --out sabrina_console_desktop\outputs\tools_refactor\tools_inventory.json
```

### Classification Rules
1. **`ACTIVE_DIRECT`:** Directly imported by a core entrypoint or test outside the target directory (`sabrina_console_desktop/*.py`, `swarm_console/*.py`, `swarm_command/*.py`).
2. **`ACTIVE_TRANSITIVE`:** Imported (at any depth via BFS) by an `ACTIVE_DIRECT` module inside the target directory. **Do not delete or move without updating callers.**
3. **`ORPHAN`:** Zero static import path from any core entrypoint or test. Safe candidate for swarm triage (`WRAP_AS_SWARM_TOOL | CONVERT_TO_SKILL | ARCHIVE | DELETE`).
4. **`SUSPECT_JUNK`:** Nested virtualenvs (`venv/`), syntax-invalid files, or security-risky/unrelated scripts flagged for immediate quarantine review.

### Dynamic-Import Caveat
Static AST analysis catches `import X` and `from X import Y`, not `importlib.import_module(...)` or subprocess CLI invocations. Before archiving any `ORPHAN` module, the script also checks string references in core entrypoints and marks any string-referenced file with `dynamic_ref: true` so it is never archived blindly.

---

## 3. Sharded Swarm Handoff (`m_eulerian_join_cut`)

The JSON output groups `ORPHAN` modules into domain shards (`orphan_shards`). Feed each shard to a separate sub-hub under `topology_mode="m_eulerian_join_cut"` and require each worker to emit a declarative disposition JSON (`WRAP_AS_SWARM_TOOL | CONVERT_TO_SKILL | ARCHIVE | DELETE`) into `sabrina_console_desktop/outputs/tools_refactor/`—never direct edits to core engine files.
