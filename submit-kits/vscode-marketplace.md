# VS Code Marketplace: BJ's Meal Totaler

- **File:** `/workspace/softrank/bjs-menu/vscode/release/bjs-meal-totaler-1.0.0.vsix` (homepage https://bjsmenus.com/tools/meal-builder/, README anchor "BJ's meal builder")
- **Publisher:** nbkdevs (exists). Blocker: no VSCE_PAT on the box.
- **Option A (browser, no token):** https://marketplace.visualstudio.com/manage/publishers/nbkdevs → **+ New extension → Visual Studio Code** → upload the .vsix. Everything (name, description, icon, README, homepage) comes from the package.
- **Option B (CLI):** make a PAT at https://dev.azure.com/ → User settings → Personal access tokens → Organization **All accessible organizations**, scope **Marketplace → Manage**. Then: `VSCE_PAT=<token> /tmp/vsce/node_modules/.bin/vsce publish --packagePath /workspace/softrank/bjs-menu/vscode/release/bjs-meal-totaler-1.0.0.vsix`
- **Expected URL:** https://marketplace.visualstudio.com/items?itemName=nbkdevs.bjs-meal-totaler (Nofollow, DA 90 / DR 92)
- Permissions: none. The extension makes no network requests and collects no data. Its webview runs with a strict CSP (nonce script only).
