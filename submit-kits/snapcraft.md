# Snap Store + Snap Updates: bjs-meal-totaler

> **Link rule (Nazzal, 12 Dec 2026, 11:40 PKT):** every site link goes to the homepage https://bjsmenus.com/ only (no inner pages). The main anchor "BJ's menu" is only for high-authority dofollow spots; everywhere else use the naked URL or a related keyword ("BJ's restaurant menu", "BJ's menu with prices", "BJ's Brewhouse menu", "bjsmenus.com").


- **Recipe:** `/workspace/softrank/bjs-menu/snap/snapcraft.yaml` (core22, npm plugin, strict, no plugs). website = https://bjsmenus.com/. The CLI is tested on the box (`node packages/npm/bin/cli.js`, 7 tests pass).
- **Blocker:** snapcraft and LXD aren't on the box, and there's no Snapcraft login.
- **Steps on any Ubuntu machine:**
  ```bash
  sudo snap install snapcraft --classic && sudo snap install lxd && sudo lxd init --auto
  git clone https://github.com/nbkdevs/bjs-menu && cd bjs-menu
  snapcraft login            # Ubuntu One account
  snapcraft register bjs-meal-totaler
  snapcraft                  # builds bjs-meal-totaler_1.0.0_amd64.snap
  snapcraft upload --release=stable bjs-meal-totaler_1.0.0_amd64.snap
  ```
  Or sign in at https://snapcraft.io/ → **Publish** → link the GitHub repo nbkdevs/bjs-menu → **Build from GitHub**. snap/snapcraft.yaml gets picked up.
- **Store listing (snapcraft.io/bjs-meal-totaler/listing):** title "BJ's Meal Totaler", icon `/workspace/softrank/bjs-menu/store-graphics/launch/logo-512x512.png`, screenshot `/workspace/softrank/bjs-menu/store-graphics/launch/screenshot-1280x800.png`, website https://bjsmenus.com/, contact nbkdevs@gmail.com, category Health & Fitness.
- **Snap Updates (dofollow):** once the snap is public it shows up on the snap-update directory. Search for "bjs-meal-totaler" there and log that page. Snap Updates is dofollow but low authority (DA 45 / DR 52), so it shows the naked URL https://bjsmenus.com/ from the website field, not the main anchor.
- **Expected URL:** https://snapcraft.io/bjs-meal-totaler
