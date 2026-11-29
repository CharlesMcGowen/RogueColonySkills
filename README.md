# Rogue Colony Skills

Public-safe agent skills for **Rogue Colony**.

## Skills Index

| Skill | Description |
| --- | --- |
| [analyze-data](skills/analyze-data/SKILL.md) | Analyze datasets, CSV files, metrics, and time-series data with reproducible calculations, validation, uncertainty, and clear evidence. |
| [browser-tasks](skills/browser-tasks/SKILL.md) | Navigate browser pages and web apps to inspect information or perform an authorized task using available browser tools and observable page state. |
| [coding-implementation](skills/coding-implementation/SKILL.md) | Write, implement, refactor, or fix software code in an existing repository, including Python, JavaScript, TypeScript, and APIs. Use for coding tasks that require working changes. |
| [coordinate-work](skills/coordinate-work/SKILL.md) | Coordinate a complex swarm or multi-step project by decomposing tasks, defining handoffs, tracking dependencies, and integrating independently verified results. |
| [crypto-investor-fundamentals](skills/crypto-investor-fundamentals/SKILL.md) | Clinical, deterministic fundamental due diligence for digital assets—tokenomics dilution audits, real protocol revenue vs. inflationary emissions, on-chain economic usage, security/governance risk, and structured PASS/WARN/FAIL scorecards. Distinct from short-term TA or price prediction. |
| [debugging-failures](skills/debugging-failures/SKILL.md) | Debug software failures, exceptions, timeouts, slow responses, and crashes by reproducing a bug and tracing its root cause before changing code. |
| [evaluate-behavior](skills/evaluate-behavior/SKILL.md) | Evaluate agent behavior, tool calls, model outputs, benchmarks, and regressions with reproducible test cases and evidence-based comparisons. |
| [github-console-publisher](skills/github-console-publisher/SKILL.md) | Packages, sanitizes, and prepares the Sabrina Operator Console repository for GitHub publication. Audits safe paths, strips sensitive secrets/vaults/SQLite caches, generates sanitized .env.example, verifies execution_authorized=False invariant, and produces release artifacts. |
| [inspect-capabilities](skills/inspect-capabilities/SKILL.md) | Inspect Sabrina runtime status, registry skills, workspace permissions, services, and tool capabilities when asked what the system can do or how it is configured. |
| [recover-workflows](skills/recover-workflows/SKILL.md) | Recover interrupted workflows, resume long-running jobs, diagnose retry failures, and safely reconcile checkpoints and partial results. |
| [regression-testing](skills/regression-testing/SKILL.md) | Turn audit findings into focused pytest unit and integration tests. Use for defect reproduction, runner lifecycle regressions, SQLite locking and triggers, and before-and-after test comparisons. |
| [research-sources](skills/research-sources/SKILL.md) | Research questions using web search and primary sources, compare evidence, verify current claims, and provide direct citations. Use for source-backed investigation and fact checking. |
| [review-software](skills/review-software/SKILL.md) | Review code changes, diffs, pull requests, and APIs for actionable defects, regressions, and missing coverage. Use for review-only requests rather than implementation. |
| [security-audit](skills/security-audit/SKILL.md) | Audit application and agent security, prompt injection, authorization, credentials, trust boundaries, and unsafe dependencies when a security assessment is requested. |
| [static-ast-import-audit](skills/static-ast-import-audit/SKILL.md) | Deterministic Python AST transitive import and reachability auditor for Sabrina. Classifies modules into ACTIVE_DIRECT, ACTIVE_TRANSITIVE, ORPHAN, and SUSPECT_JUNK before any refactor, archive, or swarm cleanup mission. |
| [suspicious-document-analysis](skills/suspicious-document-analysis/SKILL.md) | Investigate suspected Office-document malware beyond antivirus using static inspection, isolated execution, benign-control memory comparisons, and verified evidence. Also distinguish malicious AI instructions from ordinary document content. |
| [tools-routing](skills/tools-routing/SKILL.md) | Discover and use available tools and APIs for an authorized task. Use when an agent must choose tools, inspect tool access, execute actions, or diagnose tool errors. |
| [windows-powershell](skills/windows-powershell/SKILL.md) | Execute secure read-only PowerShell metadata and inspection commands within workspace boundaries. |
| [windows11-agent-desktop](skills/windows11-agent-desktop/SKILL.md) | Drive Windows 11 desktop applications and inspect Windows 11 system state using Sabrina's Vercel agent-desktop UI Automation (UIA) session and scoped Windows PowerShell tools. |
