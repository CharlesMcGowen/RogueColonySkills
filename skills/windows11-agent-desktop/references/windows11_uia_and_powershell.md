# Windows 11 UI Automation (UIA), Shell Surfaces & Scoped PowerShell Reference

## 1. Bundled Binary & Synced Local Documentation
- **Bundled Native Binary:** `sabrina_console_desktop/agent_desktop_service/bin/agent-desktop.exe` (`v1.3.1`, protocol `2.6`).
- **Local Synced Vendor Docs (`sabrina_console_desktop/docs/vendor/agent-desktop/`):**
  - `desktop.md` — Core observe-act-verify loop, ref lifecycle, error dispositions (`retry: safe` vs `inspect_before_retry`), session isolation (`AGENT_DESKTOP_HOME`).
  - `windows.md` — Windows 10/11 capability matrix, PowerShell `@ref` quoting, background vs minimized windows, DPI physical-pixel hit testing.
  - `commands-observation.md` — `snapshot`, `find`, `get`, `is`, `screenshot`, `list-surfaces`.
  - `commands-interaction.md` — `click`, `double-click`, `right-click`, `set-value`, `clear`, `select`, `toggle`, `check`, `uncheck`, `expand`, `collapse`, `scroll`, `scroll-to`, `press`, `wait`.
  - `commands-system.md` — `status`, `list-windows`, `list-apps`, `list-displays`, `open-system-surface`, `list-notifications`, `clipboard-*`, `session`.
  - `windows-shell-and-overlay.md` — Windows 11 `start-menu`, `taskbar`, `system-tray`, `system-tray-overflow`, `action-center` (note: Windows 11 Quick Settings & Notification Center use `action-center`), `ApplicationFrameHost` UWP identity, and cursor overlay pipe semantics.
  - `windows-permissions-and-elevation.md` — UIPI integrity levels (`Medium` vs `High`), `E_ACCESSDENIED` handling, Secure Desktop boundaries.
  - `windows-chromium-and-electron.md` — Chromium/Edge/Electron accessibility tree warmup, modal `sheet` detection, and offscreen virtualization.
  - `windows-troubleshooting.md` — Recovery steps for `STALE_REF`, `AMBIGUOUS_TARGET`, `ELEMENT_OFFSCREEN`, `WINDOW_NOT_FOUND`, and `POLICY_DENIED`.
  - `mcp-tools.json` — Full JSON Schema definitions for all MCP tools exposed by `agent-desktop mcp`.
- **Re-sync Command:**
  ```powershell
  .\freqtrade_pivot\.venv\Scripts\python.exe .\sabrina_console_desktop\tools\sync_agent_desktop_docs.py
  ```

## 2. Windows 11 Control Mapping Table (`desktop_session`)

| Windows 11 Control (WinUI 3 / WPF / Win32 / Edge) | UIA Role in Snapshot | Preferred `desktop_session` Action |
|---|---|---|
| Standard Button / Hyperlink / NavigationViewItem | `button`, `link`, `menuitem` | `{"action": "click", "ref": "..."}` |
| Settings `ToggleSwitch` | `switch`, `button`, `checkbox` | `{"action": "toggle", "ref": "..."}` |
| CheckBox (explicit target state) | `checkbox` | `{"action": "check", "ref": "..."}` or `{"action": "uncheck", "ref": "..."}` |
| Settings `Expander` / Folder `TreeItem` | `treeitem`, `group`, `button` | `{"action": "expand", "ref": "..."}` / `{"action": "collapse", "ref": "..."}` |
| `ComboBox` / `<select>` | `combobox`, `listitem` | `{"action": "select", "ref": "...", "value": "..."}` |
| `TextBox` / `RichEditBox` (Windows 11 Notepad / Search) | `textbox`, `edit`, `searchbox` | `{"action": "fill", "ref": "...", "value": "..."}` or `{"action": "clear", "ref": "..."}` |
| File Explorer Row / Desktop List Item | `listitem`, `dataitem` | `{"action": "double_click", "ref": "..."}` (requires `headed=True`) or `click` + `press` `"enter"` |
| Context Menu Trigger | any interactive control | `{"action": "right_click", "ref": "..."}` (`headed=True`) then `{"action": "snapshot", "surface": "menu"}` |
| Virtualized Long List (Settings / Explorer / Web) | `list`, `pane`, `document` | `{"action": "find", "query": "..."}` or `{"action": "scroll", "ref": "...", "direction": "down"}` |

## 3. Scoped Windows 11 Host & Workspace Inspection (`windows_powershell`)

When running in read-only `windows_powershell` mode (`sabrina_console_desktop/windows_powershell.py`), Sabrina executes an immutable UTF-16LE `-EncodedCommand` script with JSON stdin and strict path/reparse-point/symlink isolation:
- `powershell_info`: Reports PowerShell version, edition, Windows 11 OS build/caption (`Win32_OperatingSystem` / `[Environment]::OSVersion`), processor architecture, and verified read-only cmdlets.
- `powershell_help`: Retrieves synopsis and `-LiteralPath` support for approved read-only cmdlets (`Get-Help`, `Get-Command`, `Get-Item`, `Get-ChildItem`, `Get-FileHash`).
- `powershell_item`: Inspects workspace-relative file/directory metadata (`name`, `is_directory`, `length`, `last_write_time_utc`, `readonly`) while blocking symlinks, NTFS reparse points (`0x400`), parent traversal (`..`), and sensitive credential/database suffixes (`.env`, `.dpapi.json`, `.sqlite3`, `provider_vault.json`).
- `powershell_list`: Lists workspace-relative directory entries safely (bounded to top entries, skipping symlinks/reparse points and sensitive suffixes).
- `powershell_hash`: Computes deterministic SHA-256 file hashes via `Get-FileHash -Algorithm SHA256 -LiteralPath` for workspace files.
