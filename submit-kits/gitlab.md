# GitLab mirror

> **Link rule (Nazzal, 12 Dec 2026, 11:40 PKT):** every site link goes to the homepage https://bjsmenus.com/ only (no inner pages). The main anchor "BJ's menu" is only for high-authority dofollow spots; everywhere else use the naked URL or a related keyword ("BJ's restaurant menu", "BJ's menu with prices", "BJ's Brewhouse menu", "bjsmenus.com").


- No GitLab token on the box. Start at https://gitlab.com/projects/new#import_project → **Repository by URL**: https://github.com/nbkdevs/bjs-menu.git → namespace **nbkdevs**, project slug **bjs-menu**, Public.
  Or create a PAT (api + write_repository) at https://gitlab.com/-/user_settings/personal_access_tokens and run:
  `git -C /workspace/softrank/bjs-menu push https://oauth2:<PAT>@gitlab.com/nbkdevs/bjs-menu.git main` (a new project gets created on push; then set it to Public).
- **After import:** replace README.md with `/workspace/softrank/bjs-menu/mirrors/gitlab/README.md` (Web IDE, one commit). Its one link is the bare URL https://bjsmenus.com/.
- **Settings → General:** Description "Unofficial BJ's Restaurant meal builder, nutrition library and offline finder". Project avatar: `/workspace/softrank/bjs-menu/store-graphics/launch/logo-512x512.png`.
- **Expected URL:** https://gitlab.com/nbkdevs/bjs-menu (Nofollow)
