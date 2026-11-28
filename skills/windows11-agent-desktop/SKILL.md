---
name: windows11-agent-desktop
description: Drive Windows 11 desktop applications and inspect Windows 11 system state using Sabrina's Vercel agent-desktop UI Automation (UIA) session and scoped Windows PowerShell tools.
---

# Windows 11 & Vercel `agent-desktop` Automation Skill

Use this skill whenever a mission inspects or operates a Windows 11 application window via `desktop_session` (backed by Vercel `agent-desktop 1.3.1` and Microsoft UI Automation) or runs read-only Windows 11 host/workspace diagnostics via `windows_powershell`.

## 1. Core Observe-Act-Verify Loop (`desktop_session`)

1. **Always start with `snapshot`:**
   - `{"action": "snapshot"}` captures the accessibility tree of the operator-selected window (`w-<hwnd>`) and assigns snapshot-scoped aliases like `[ref=d1e3]`.
   - For open menus or modal dialogs attached to the selected application, inspect surfaces with `{"action": "list_surfaces"}` and snapshot the open surface via `{"action": "snapshot", "surface": "menu"}` or `{"action": "snapshot", "surface": "sheet"}`.
   - Large trees split cleanly across pages (`[Snapshot page 1 of N]`). Instead of scanning every page manually, run `{"action": "find", "query": "Save"}` (with optional `"role": "button"`) to locate matching controls across all pages and jump straight to the reported `page` index with `{"action": "snapshot", "page": 2}`.
2. **Every ref is snapshot-generational:**
   - Every mutating action automatically captures and returns a fresh snapshot (`d2e...`, `d3e...`). Never reuse a `d1e...` ref after `d2` is issued.
3. **Use rich Windows 11 semantic UIA actions before coordinate clicks:**
   - **Buttons & links:** `{"action": "click", "ref": "d1e3"}`
   - **WinUI 3 `ToggleSwitch` & checkboxes:** `{"action": "toggle", "ref": "d1e4"}`, `{"action": "check", "ref": "d1e5"}`, `{"action": "uncheck", "ref": "d1e5"}`
   - **WinUI 3 `Expander`, `TreeItem`, & dropdowns:** `{"action": "expand", "ref": "d1e6"}`, `{"action": "collapse", "ref": "d1e6"}`, `{"action": "select", "ref": "d1e7", "value": "Option"}`
   - **Text inputs:** `{"action": "fill", "ref": "d1e8", "value": "search text"}` (uses `set-value --stdin`) or `{"action": "clear", "ref": "d1e8"}`
   - **Read exact control state/property:** `{"action": "get", "ref": "d1e8", "property": "value"}` (`text`, `value`, `states`, `bounds`, `role`) and `{"action": "is", "ref": "d1e8", "state": "checked"}` (`enabled`, `disabled`, `checked`, `expanded`, `focused`, `offscreen`, `selected`)
   - **Wait on UI transitions instead of blind retries:** `{"action": "wait", "text": "Saved", "timeout_ms": 3000}`, `{"action": "wait", "menu": true}`, or `{"action": "wait", "ms": 500}`
   - **Headed-only actions (`headed=True` required):**
     - `{"action": "click_at", "ref": "d2e3"}` ONLY after `click` fails with `AMBIGUOUS_TARGET` (`not_delivered`) on that exact unobscured control.
     - `{"action": "double_click", "ref": "d1e9"}` for Windows 11 File Explorer folders / list rows requiring double-activation.
     - `{"action": "right_click", "ref": "d1e9"}` to open a context menu, followed by `{"action": "snapshot", "surface": "menu"}`.

## 2. Windows 11 Platform Rules & Gotchas

- **Headless UIA vs. Minimized Windows:** On Windows 11, background windows behind other windows remain fully drivable via headless UIA patterns (`Invoke`, `Value`, `Toggle`, `ExpandCollapse`, `SelectionItem`) without stealing the operator's foreground focus. However, **minimized** windows mark all elements `offscreen` and reject actions until restored.
- **PowerShell `@ref` Splatting Rule (Direct CLI):** When invoking `agent-desktop.exe` from PowerShell scripts or harness probes, **always single-quote refs** (`'@s8f3k2p9:e1'`). Unquoted `@s8f3k2p9:e1` is parsed by PowerShell as splatting and stripped before the binary sees it (`INVALID_ARGS`).
- **UWP / WinUI 3 Hosted Apps (`ApplicationFrameHost.exe`):** Windows 11 Settings, Calculator, and packaged apps report the `ApplicationFrameHost` HWND as `w-<id>` while attributing `app` and `pid` to the hosted `CoreWindow`. Suspended UWP apps drop their `CoreWindow` until brought back into an active state.
- **UIPI & Elevation Boundaries (`E_ACCESSDENIED`):** Medium-integrity Sabrina processes can read UIA trees of elevated (Administrator) windows, but UIPI blocks input injection (`click`, `press`, `set-value`) into higher-integrity windows and never accesses the Windows Secure Desktop (UAC prompts / lock screen). When blocked by elevation or UAC, stop and report via `{"action": "request_user"}`.

## 3. Hard Safety & Governance Boundaries

- **Selected-Window Lock:** Never attempt to escape the operator-selected `window_id` via global shell hotkeys.
- **Zero Credential / Challenge Bypass:** Password fields are automatically redacted in snapshots and `get` calls. Never enter passwords, 2FA codes, or payment details, and never solve or click through CAPTCHAs or human-verification challenges—always yield to the operator with `{"action": "request_user"}`.
- **Local Vendor Docs Reference:** Authoritative version-matched guides for `agent-desktop 1.3.1` live locally at `sabrina_console_desktop/docs/vendor/agent-desktop/` (`desktop.md`, `windows.md`, `commands-observation.md`, `commands-interaction.md`, `commands-system.md`, `windows-shell-and-overlay.md`, `windows-permissions-and-elevation.md`, `windows-chromium-and-electron.md`, `windows-troubleshooting.md`, `mcp-tools.json`) and `skills/windows11-agent-desktop/references/windows11_uia_and_powershell.md`.
