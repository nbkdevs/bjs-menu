# Open VSX: BJ's Meal Totaler

- **File:** `/workspace/softrank/bjs-menu/vscode/release/bjs-meal-totaler-1.0.0-openvsx.vsix` (homepage https://bjsmenus.com/nutrition/, README anchor "BJ's nutrition facts")
- **Start:** https://open-vsx.org/ → **Log in** (GitHub, account nbkdevs) → avatar → **Settings → Access Tokens → Generate New Token** (description "bjs").
- First-time steps: sign the Eclipse Publisher Agreement when the profile asks, then run:
  ```bash
  export OVSX_PAT=<token>
  /tmp/vsce/node_modules/.bin/ovsx create-namespace nbkdevs -p "$OVSX_PAT"   # once; the namespace doesn't exist yet
  /tmp/vsce/node_modules/.bin/ovsx publish /workspace/softrank/bjs-menu/vscode/release/bjs-meal-totaler-1.0.0-openvsx.vsix -p "$OVSX_PAT"
  ```
  If /tmp/vsce is gone: `mkdir -p /tmp/vsce && cd /tmp/vsce && npm init -y && npm i @vscode/vsce ovsx`.
- **Expected URL:** https://open-vsx.org/extension/nbkdevs/bjs-meal-totaler
