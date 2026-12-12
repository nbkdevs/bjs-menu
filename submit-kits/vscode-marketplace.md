# VS Code Marketplace: BJ's Meal Totaler

> **Link rule (Nazzal, 12 Dec 2026, 11:40 PKT):** every site link goes to the homepage https://bjsmenus.com/ only (no inner pages). The main anchor "BJ's menu" is only for high-authority dofollow spots; everywhere else use the naked URL or a related keyword ("BJ's restaurant menu", "BJ's menu with prices", "BJ's Brewhouse menu", "bjsmenus.com").


- **File:** `/workspace/softrank/bjs-menu/vscode/release/bjs-meal-totaler-1.0.1.vsix` (homepage https://bjsmenus.com/, README anchor "BJ's restaurant menu"). The sheet lists the VS Code Marketplace as **Nofollow** (DA 90 / DR 92), so it gets a related keyword, not the main anchor
- **Publisher:** nbkdevs (exists). Blocker: no VSCE_PAT on the box.
- **Option A (browser, no token):** https://marketplace.visualstudio.com/manage/publishers/nbkdevs → **+ New extension → Visual Studio Code** → upload the .vsix. Everything (name, description, icon, README, homepage) comes from the package.
- **Option B (CLI):** make a PAT at https://dev.azure.com/ → User settings → Personal access tokens → Organization **All accessible organizations**, scope **Marketplace → Manage**. Then: `VSCE_PAT=<token> /tmp/vsce/node_modules/.bin/vsce publish --packagePath /workspace/softrank/bjs-menu/vscode/release/bjs-meal-totaler-1.0.0.vsix`
- **Expected URL:** https://marketplace.visualstudio.com/items?itemName=nbkdevs.bjs-meal-totaler (Nofollow, DA 90 / DR 92)
- Permissions: none. The extension makes no network requests and collects no data. Its webview runs with a strict CSP (nonce script only).
