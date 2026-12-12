# BJ's Menu Tools: meal builder, nutrition library and offline finder

Mirror of [github.com/nbkdevs/bjs-menu](https://github.com/nbkdevs/bjs-menu) on Codeberg. Unofficial tools that total the calories, protein, carbs, fat and sodium of a BJ's Restaurant & Brewhouse meal from the restaurant's published figures. Items with no published value are flagged with "+", never counted as zero.

Every item's calories, macros and allergens are listed in the [BJ's nutrition guide](https://bjsmenus.com/nutrition/).

## What is in this repo

| Folder | What it is |
|---|---|
| `lib/`, `android/` | **BJ's Meal Builder**, a Flutter Android app (live on the Amazon Appstore) |
| `packages/` | The same meal totaler as a library + CLI for npm, PyPI, crates.io, pub.dev, NuGet, RubyGems, Packagist, plus a Docker image and a static Hugging Face Space |
| `vscode/` | **BJ's Meal Totaler** VS Code extension (sidebar meal totaler) |
| `html/macro-goal-meal-finder.html` | Single-file offline page: filter items by calorie, protein and sodium goals and allergens, then build a meal |
| `snap/` | `bjs-meal-totaler` snap (CLI) |
| `skills/` | Agent skill: restaurant meal nutrition planner |
| `browser-extensions/` | PlatePlan meal builder extension (Firefox, Edge) and a Chrome theme |

## Quick start

```bash
npx bjs-menu-nutrition total "2x Avocado Egg Rolls" "Prime Rib"
pip install bjs-menu-nutrition
docker run --rm iamnazzal/bjs-menu-nutrition
```

## Data

183 menu items, 120 with published calories (menu data 2026-10-30). No prices are bundled.

## License

MIT. Unofficial; not affiliated with, endorsed by or sponsored by BJ's Restaurants, Inc.
