# Open VSX: BJ's Meal Totaler

> **Link rule (Nazzal, 12 Dec 2026, 11:40 PKT):** every site link goes to the homepage https://bjsmenus.com/ only (no inner pages). The main anchor "BJ's menu" is only for high-authority dofollow spots; everywhere else use the naked URL or a related keyword ("BJ's restaurant menu", "BJ's menu with prices", "BJ's Brewhouse menu", "bjsmenus.com").


- **File:** `/workspace/softrank/bjs-menu/vscode/release/bjs-meal-totaler-1.0.1-openvsx.vsix` (homepage https://bjsmenus.com/, README anchor "BJ's Brewhouse menu")
- **Start:** https://open-vsx.org/ → **Log in** (GitHub, account nbkdevs) → avatar → **Settings → Access Tokens → Generate New Token** (description "bjs").
- First-time steps: sign the Eclipse Publisher Agreement when the profile asks, then run:
  ```bash
  export OVSX_PAT=<token>
  /tmp/vsce/node_modules/.bin/ovsx create-namespace nbkdevs -p "$OVSX_PAT"   # once; the namespace doesn't exist yet
  /tmp/vsce/node_modules/.bin/ovsx publish /workspace/softrank/bjs-menu/vscode/release/bjs-meal-totaler-1.0.0-openvsx.vsix -p "$OVSX_PAT"
  ```
  If /tmp/vsce is gone: `mkdir -p /tmp/vsce && cd /tmp/vsce && npm init -y && npm i @vscode/vsce ovsx`.
- **Expected URL:** https://open-vsx.org/extension/nbkdevs/bjs-meal-totaler
