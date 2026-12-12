# BJ’s Meal Builder (Android)

Flutter Android app for [BJ's menu](https://bjsmenus.com/) — **Meal Builder** and **Nutrition** only. No prices.

## Features

- **Meal Builder** — pick a main, add sides / drinks / desserts, live totals for calories, protein, carbs, fat, sodium, plus allergen notes
- **Nutrition** — searchable, filterable guide of published nutrition figures; add items to your meal
- **Offline** — menu data is baked into `assets/data/items.json` (183 items from the site)

## Run

```bash
flutter pub get
flutter run
```

## Data

`assets/data/items.json` mirrors the site Meal Builder catalog (nutrition only — no prices). Refresh it from the site’s `meal-builder.js` when the menu changes.

## Elsewhere

- Amazon Appstore: [BJ's Meal Builder - Nutrition Totals](https://www.amazon.com/dp/B0HM7JW9ZD)
- Packages: [npm](https://www.npmjs.com/package/bjs-menu-nutrition) · [PyPI](https://pypi.org/project/bjs-menu-nutrition/) · [crates.io](https://crates.io/crates/bjs-menu-nutrition) · [pub.dev](https://pub.dev/packages/bjs_menu_nutrition) · [NuGet](https://www.nuget.org/packages/BjsMenu.Nutrition) · [RubyGems](https://rubygems.org/gems/bjs_menu_nutrition) · [Packagist](https://packagist.org/packages/bjsmenus/bjs-menu-nutrition) · [Docker Hub](https://hub.docker.com/r/iamnazzal/bjs-menu-nutrition)
- [Hugging Face Space](https://huggingface.co/spaces/iamnazzal/bjs-meal-builder) · [ClawHub skill](https://clawhub.ai/nbkdevs/restaurant-meal-nutrition-planner) · [Context7 docs](https://context7.com/llmstxt/bjsmenus_llms_txt)
- Single-file offline finder: [Macro Goal Meal Finder release](https://github.com/nbkdevs/bjs-menu/releases/tag/finder-v1.0.0)
- VS Code extension source: [vscode/](vscode/) · Firefox theme: [themes/firefox-chocolate-chunk/](themes/firefox-chocolate-chunk/) · Snap: [snap/snapcraft.yaml](snap/snapcraft.yaml)
