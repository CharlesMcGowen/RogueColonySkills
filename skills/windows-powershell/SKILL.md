---
name: windows-powershell
description: Execute secure read-only PowerShell metadata and inspection commands within workspace boundaries.
---

The powershell_info action retrieves Windows 11 OS build, processor architecture, PowerShell version/edition, and approved read-only cmdlets.

The powershell_help action provides built-in usage documentation for allowed inspection commands (`Get-Command`, `Get-Help`, `Get-Item`, `Get-ChildItem`, `Get-FileHash`).

The powershell_item action inspects file or directory attributes (`name`, `is_directory`, `length`, `last_write_time_utc`, `readonly`) using secure literal paths like `{"path":"Reports/settings.json"}`.

The powershell_list action lists non-hidden, non-sensitive entries in a workspace directory such as `{"path":"."}` or `{"path":"Reports"}`.

The powershell_hash action computes deterministic SHA-256 hashes of workspace files via `Get-FileHash -Algorithm SHA256 -LiteralPath`, e.g. `{"path":"Reports/settings.json"}`.

Help is limited to the five built-in read-only cmdlets `Get-Command`, `Get-Help`, `Get-Item`, `Get-ChildItem`, and `Get-FileHash`.

Scope is read-only metadata.

The workspace boundary enforces strict path validation and prevents traversal outside the trusted root.

Cmdlet discovery is independent of tool permission.

Learn more about powershell executable parameters at [About PowerShell Exe](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_powershell_exe?view=powershell-5.1).

Learn more about command discovery at [Get Command](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-command?view=powershell-5.1).

Learn more about help documentation at [Get Help](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-help?view=powershell-5.1).

Learn more about file item handling at [Get Item](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-item?view=powershell-5.1).
