# Status: BJ's Menus (https://bjsmenus.com)

Audited 30 Oct 2026 (Asia/Karachi, PKT). This was a read-only check: nothing was published and nothing was committed to nbkdevs/bjs-menu. Rules: one Chrome theme, one extension (Firefox + Edge) and one skill per project. Browser-store items carry no brand, trademark or place names. Brand names are fine in packages and skills.

## Live

| Platform | Item | Live URL | Target URL | Link placement | Dofollow | Live? | Date | Notes |
|---|---|---|---|---|---|---|---|---|
| Firefox AMO | PlatePlan - Meal Builder (v2.0.0) | https://addons.mozilla.org/en-US/firefox/addon/plateplan-meal-builder/ | https://bjsmenus.com | Homepage + Support site fields (no in-text link) | no (AMO outgoing redirector) | yes (status public, author NBK Devs) | created 14 Oct 2026 12:53 PKT; updated 17 Oct 2026 | Verified through AMO API v5. Repo copy is in browser-extensions/firefox; the zip is releases/extensions/plateplan-firefox.zip. Gecko id `plateplan@example.com` |
| Edge Add-ons | PlatePlan - Meal Builder & Nutrition (v2.0.0) | https://microsoftedge.microsoft.com/addons/detail/gffohanbnhkaccpkheammaojgoekmjjb | https://bjsmenus.com (privacy: https://bjsmenus.com/privacy-policy/) | Publisher website + privacy policy fields | ? (not checked on the rendered page) | yes | about 14 Oct 2026 (lastUpdateDate) | storeProductId 0RDCKG5T7WV2, publisher NBK Devs, verified through the getproductdetailsbycrxid API. Zip: releases/extensions/plateplan-edge.zip |
| Chrome Web Store (theme) | Peach Facet Collage (v2.0.0) | https://chromewebstore.google.com/detail/peach-facet-collage/ejpjgpldgjacfpnebempdmeajfnlmaim | https://bjsmenus.com | Homepage / support field (no text link) | no (CWS rows in the sheet say nofollow) | yes | updated 15 Oct 2026 | The page shows bjsmenus.com and NBK Devs. Zip: releases/extensions/peach-facet-collage-chrome-theme.zip |
| GitHub | `nbkdevs/bjs-menu` (public repo) | https://github.com/nbkdevs/bjs-menu | https://bjsmenus.com | root README anchor "BJ's menu" (About "Website" field is EMPTY) | no (GitHub README links are nofollow) | yes | – | Quick win: set the About website with `gh repo edit nbkdevs/bjs-menu --homepage https://bjsmenus.com` (needs Nazzal's OK) |

The theme and extension slots are full. Do not build more browser-store items.

## Built but not published
- Flutter Android app "BJ's Meal Builder". The package is `com.bjsmenus.bjs_meal_builder` and the icons are in releases/. A signed release APK was built on 30 Oct 2026 (box only, not committed; see the Packages table). I found no Amazon Appstore or Google Play listing (see "Inconclusive" below). The app UI uses "BJ's" brand text. That is allowed for apps under the brief, but Amazon may question a trademark without the owner's permission.

## To build

| Platform | Suggested asset | Target URL | Link placement |
|---|---|---|---|
| Amazon Appstore (Fire) | Ship the existing Flutter app (build an APK) as a Fire tablet app. Lead with "independent, not affiliated". New Android-device submissions have ended, but Fire submissions still work (Turbo Luxury ASIN B0HL8FDQLD went live 30 Sep 2026) | https://bjsmenus.com | developer website + in-app link |
| npm | `bjs-menu-nutrition`: a meal totaler. Add items and get calories, protein, carbs, fat and sodium totals. Any item with no published value marks the total "incomplete" and names the item, the same rule as the site's Meal Builder | https://bjsmenus.com/tools/meal-builder/ | `homepage` + README anchor |
| PyPI | `bjs-menu-allergens`: an allergen and dietary filter (gluten-sensitive, contains-X) over a bundled dataset, with a CLI | https://bjsmenus.com/nutrition/ | Homepage + README anchor |
| crates.io | `bjs_menu_compare`: side-by-side nutrition comparison that flags the lowest/highest value per row (same rules as /tools/compare/) | https://bjsmenus.com/tools/compare/ | `homepage` + README |
| pub.dev | `bjs_meal_builder_core`: the Dart model and totaling logic pulled out of the Flutter app (the code already exists in lib/) | https://bjsmenus.com/tools/meal-builder/ | `homepage` + README |
| NuGet | `BjsMenu.MacroGoals`: checks a meal against macro targets (e.g. under 800 kcal, 40 g+ protein) | https://bjsmenus.com/ | `PackageProjectUrl` + README |
| RubyGems | `bjs_menu_sodium`: a sodium/calorie budget planner across a day's meals | https://bjsmenus.com/nutrition/ | `homepage` + README |
| Packagist | `nbkdevs/bjs-menu-nutrition`: PHP port of the totaler, submitted from a root composer.json | https://bjsmenus.com/ | `homepage` + README |
| Docker Hub (iamnazzal) | `iamnazzal/bjs-menu-nutrition`: a small API (POST items, get totals and allergens) plus a static page | https://bjsmenus.com/ | README anchor + OCI url label (dofollow on Hub) |
| HF Space (iamnazzal) | `iamnazzal/bjs-meal-builder`: a static meal-builder page | https://bjsmenus.com/tools/meal-builder/ | README anchor |
| ClawHub (nbkdevs) - the ONE skill | `restaurant-meal-nutrition-planner` (SKILL.md): build a meal under calorie, macro and allergen limits and show totals and missing values. Brand mention allowed | https://bjsmenus.com/tools/meal-builder/ | SKILL.md Links anchor + `metadata.openclaw.homepage` |
| Smithery skills (nbkdevs) | The same SKILL.md. Published 30 Oct 2026 before the shutdown (see Skills below), so this stays as Live | same | SKILL.md anchor (dofollow on Smithery) |
| SourceForge | Mirror project with the app APK + README (project URL field) | https://bjsmenus.com | project homepage field |
| Product Hunt | Launch "BJ's Menu Guide": meal builder + nutrition compare tools | https://bjsmenus.com | product website field |

## Searches and inconclusive results (30 Oct 2026 PKT)
- **Amazon Appstore: inconclusive.** curl searches by developer and keyword hit Amazon's bot interstitial (pages of about 2.3 KB). I did not try to bypass it. WebFetch of the search page came back empty. Web searches and TheGreatApps' NBK Devs Amazon list show no BJ's or PlatePlan app. Amazon developer names vary (Turbo Luxury is listed under "CoreiTalk"), so a check of the Amazon developer console by Nazzal is the only definitive test. The connected Gmail (nbkdevs@gmail.com) has no Amazon app notices. Amazon developer mail seems to go to nazzal5448@gmail.com, which is not connected.
- Google Play: the AppBrain NBK Devs list (11 apps) has no BJ's app. This came from a search snippet, so it may be incomplete.
- Registries, all 404/none: npm (maintainer `iamnazzal.com` has 13 packages, none for BJ's; also checked names bjs-menus, bjs-menu, bjs-meal-builder, bjs-nutrition, plateplan, meal-builder-nutrition), PyPI, crates.io (user nbkdevs only has semax-polska-research-notes), pub.dev, RubyGems (owner iamnazzal has 11 gems, none BJ's), NuGet (owners nbkdevs/iamnazzal, 13 packages, none), Packagist (vendor nbkdevs only ps2-bios-checksum; search "bjsmenus" 0), Docker Hub iamnazzal (15 repos, none), HF iamnazzal (12 Spaces, none).
- ClawHub: I found no nbkdevs BJ's or meal skill in CLI semantic search, and candidate slugs return 404. The API has no per-owner listing, so this is not fully conclusive.
- Smithery: CLI search did not return a nbkdevs meal skill. The same search also misses the known nbkdevs/car-wash-planner, so the search is weak and the result is inconclusive.
- SourceForge: curl got 403 and the profile /u/nbkdevs returned 404 via fetch. The known softrank projects (orefinder, travelpal, abu-dhabi-car-care-guide) are under another account, so a BJ's project could not be ruled out from here.
- Product Hunt: curl got 403, and a web search found no BJ's Menu Guide launch. Inconclusive.
- Tracking sheet (Ultimate Backlinks Sheet, tab Softrank): no BJ's rows.

## Skills (published 2026-10-30, v1.0.1, homepage anchor "BJ's menu")
- ClawHub: https://clawhub.ai/nbkdevs/restaurant-meal-nutrition-planner
- Smithery: https://smithery.ai/skills/nbkdevs/restaurant-meal-nutrition-planner (dofollow)

## Packages built 30 Oct 2026 (PKT): registries now published, see below

All in `packages/<registry>/`. Same core in each: the bundled BJ's menu (183 items, 132 with published nutrition) and a meal totaler (calories, protein, carbs, fat, sodium; partial totals flag missing items) with a CLI and unit tests. Every README has a Links section with the anchor [BJ's menu](https://bjsmenus.com/), and every homepage field is https://bjsmenus.com/. Names were checked free on each registry. Publish commands are in each LISTING.md and need Nazzal's OK.

| Registry | Package | Version | Planned URL | Dry-run result |
|---|---|---|---|---|
| npm | `bjs-menu-nutrition` | 1.0.0 | https://www.npmjs.com/package/bjs-menu-nutrition | `npm test` pass; `npm pack --dry-run` OK (6 files, 10.4 kB) |
| PyPI | `bjs-menu-nutrition` | 1.0.0 | https://pypi.org/project/bjs-menu-nutrition/ | pytest 6 pass; `python -m build` sdist + wheel; `twine check` PASSED |
| crates.io | `bjs-menu-nutrition` | 1.0.0 | https://crates.io/crates/bjs-menu-nutrition | `cargo test` 6 pass; `cargo package` verified |
| pub.dev | `bjs_menu_nutrition` | 1.0.0 | https://pub.dev/packages/bjs_menu_nutrition | `dart pub publish --dry-run`: 0 warnings |
| NuGet | `BjsMenu.Nutrition` | 1.0.0 | https://www.nuget.org/packages/BjsMenu.Nutrition | `dotnet test` 5 pass; `dotnet pack` OK (README + LICENSE in nupkg) |
| RubyGems | `bjs_menu_nutrition` | 1.0.0 | https://rubygems.org/gems/bjs_menu_nutrition | minitest 5 pass; `gem build` OK |
| Packagist | `bjsmenus/bjs-menu-nutrition` (root composer.json, psr-4 → packages/packagist/src/) | 1.0.0 | https://packagist.org/packages/bjsmenus/bjs-menu-nutrition | `composer validate --strict` OK; phpunit 5 pass |
| Docker Hub | `iamnazzal/bjs-menu-nutrition` | 1.0.0 | https://hub.docker.com/r/iamnazzal/bjs-menu-nutrition | no Docker daemon on the box; daemonless OCI build (amd64 + arm64) OK, not pushed; `node --test` pass |
| HF Space | `iamnazzal/bjs-meal-builder` (sdk: static) | 1.0.0 | https://huggingface.co/spaces/iamnazzal/bjs-meal-builder | static index.html + menu.json; front-matter checked |
| SourceForge | `bjs-menu-nutrition` | 1.0.0 | https://sourceforge.net/projects/bjs-menu-nutrition/ | description + files plan in packages/sourceforge/PROJECT.md |
| Product Hunt | BJ's Meal Builder | – | – | draft in packages/producthunt/LISTING.md |
| Amazon Appstore | BJ's Meal Builder (`com.bjsmenus.bjs_meal_builder`) | 1.0.0 (1) | – | release APK built and signed with a new upload key; listing in AMAZON_APPSTORE_LISTING.md; screenshots in releases/amazon/screenshots/ |

## Registry packages published 30 Oct 2026 (~18:35–18:40 PKT), v1.0.0

Owner approved publishing. Link checked on the rendered live page; "dofollow" = no nofollow/ugc on the rel attribute.

| Registry | Package | Live URL | HTTP | Link to https://bjsmenus.com/ | Link type |
|---|---|---|---|---|---|
| npm | bjs-menu-nutrition | https://www.npmjs.com/package/bjs-menu-nutrition | 200 (browser) | Homepage sidebar + README anchor | nofollow (sidebar `noopener noreferrer nofollow`, README `nofollow`) |
| PyPI | bjs-menu-nutrition | https://pypi.org/project/bjs-menu-nutrition/ | 200 | Homepage/Documentation project links + README anchor | nofollow |
| crates.io | bjs-menu-nutrition | https://crates.io/crates/bjs-menu-nutrition | 200 | Homepage sidebar + README anchor | **dofollow** sidebar homepage (no rel); README `nofollow noopener noreferrer` |
| pub.dev | bjs_menu_nutrition | https://pub.dev/packages/bjs_menu_nutrition | 200 | Homepage sidebar + README anchor | ugc |
| NuGet | BjsMenu.Nutrition | https://www.nuget.org/packages/BjsMenu.Nutrition | 200 | Project website + README anchor | nofollow (search index/flat container still catching up at check time) |
| RubyGems | bjs_menu_nutrition | https://rubygems.org/gems/bjs_menu_nutrition | 200 | Homepage sidebar | nofollow |
| Docker Hub | iamnazzal/bjs-menu-nutrition:1.0.0, latest (amd64+arm64) | https://hub.docker.com/r/iamnazzal/bjs-menu-nutrition | 200 | Overview = README, anchor "BJ's menu"; OCI url label | **dofollow** (`noopener noreferrer`) |
| Packagist | bjsmenus/bjs-menu-nutrition (root composer.json) | https://packagist.org/packages/submit | – | – | **Blocked:** no Packagist API token on the box (env or ~/.config/composer/auth.json); submit https://github.com/nbkdevs/bjs-menu in the browser |

Docker push: daemonless (go-containerregistry), user iamnazzal. Index digest sha256:06008f9cbea2aa5918f4f12c7d38bf73a3ad9e5cfb410bb89cff7f3666195577 (amd64 sha256:bbed8a6e…, arm64 sha256:b9e2a561…). Hub short description and overview set via the Hub API.

Not uploaded yet (waiting for the owner): HF Space, SourceForge, Product Hunt.

- Packagist: https://packagist.org/packages/bjsmenus/bjs-menu-nutrition (nofollow, live 2026-10-30)

## Update 3 Nov 2026 (PKT)

- **GitHub homepage set**: `gh repo edit --homepage https://bjsmenus.com/` and verified via the API (About "Website" = https://bjsmenus.com/).
- **HF Space live**: https://huggingface.co/spaces/iamnazzal/bjs-meal-builder (sdk static, commit 7b54c9f, RUNNING, HTTP 200). README anchor "BJ's menu" -> https://bjsmenus.com/ renders `rel="nofollow"` (**nofollow**). The app iframe (iamnazzal-bjs-meal-builder.static.hf.space) has the link with no rel, but on the hf.space subdomain.
- **Signed APK verified, no rebuild needed**: /workspace/uploads/bjs-meal-builder-1.0.0-release.apk (59,984,407 bytes). It is identical to build/app/outputs/flutter-apk/app-release.apk, which is gitignored. Package com.bjsmenus.bjs_meal_builder, versionCode 1 / versionName 1.0.0. `apksigner verify`: v2 OK, signer CN=NBK Devs, O=NBK Devs, C=PK. Icons: releases/app_icon_512x512.png and releases/app_icon_114x114.png. Screenshots: releases/amazon/screenshots/ (4 at 1080x1920 + 4 at 800x1280).
- **Tracking sheet: not written.** The brief's sheet (1Z1gOCkS…, tab gid 62226115 "Softrank") is titled "Ultimate Backlinks Sheet for Ore Finder" and has only Ore Finder rows. Drive has no BJ's-specific sheet. Other projects each have their own sheet, so I wrote nothing. The rows are ready in /workspace/softrank/sheet-rows/softrank-rows-2026-10-30.csv, plus the HF Space.


## Smithery check (3 Nov 2026, PKT)

- Smithery entries above that were Live are kept as Live (Nazzal's rule: only pending Smithery entries are removed). As of 3 Nov 2026 every `smithery.ai/skills/...` page, including the whole `/skills` section, returns HTTP 404 "Not found · Smithery" after Smithery's 31 Oct shutdown (https://smithery.ai/future), so the link no longer resolves. Nazzal to decide whether to drop these rows too.


## Link check 4 Nov 2026 (PKT)

Findings only (no sheet):
- LIVE Libraries io (Python Package, Nofollow) https://libraries.io/pypi/bjs-menu-nutrition
- LIVE PyPI Stats (Python Package, Dofollow) https://pypistats.org/packages/bjs-menu-nutrition
- LIVE Docs rs (Rust package, Dofollow) https://docs.rs/bjs-menu-nutrition/latest/bjs_menu_nutrition/index.html
- LIVE NPM io (NPM Package, Dofollow) https://npm.io/package/bjs-menu-nutrition
- socket.dev: Cloudflare 403 from curl, couldn't verify (not added).

## One link per domain (4 Nov 2026, PKT)

Nazzal's rule: log only ONE link per domain. The list above was trimmed to one page per domain (kept: libraries.io PyPI page, docs.rs /latest/<crate>/index.html). Removed:
- LIVE Libraries io (Rust package, Nofollow) https://libraries.io/cargo/bjs-menu-nutrition
- LIVE Docs rs (Rust package, Dofollow) https://docs.rs/crate/bjs-menu-nutrition/latest
- LIVE Libraries io (NPM Package, Nofollow) https://libraries.io/npm/bjs-menu-nutrition
- LIVE Libraries io (Dart Package, Nofollow) https://libraries.io/pub/bjs_menu_nutrition
- LIVE Libraries io (C Package, Nofollow) https://libraries.io/nuget/BjsMenu.Nutrition
- LIVE Libraries io (Ruby Package, Nofollow) https://libraries.io/rubygems/bjs_menu_nutrition
- LIVE Libraries io (Php Package, Nofollow) https://libraries.io/packagist/bjsmenus%2Fbjs-menu-nutrition

## Amazon Appstore submission (4 Nov 2026, PKT)
- Submitted 4 Nov 2026 on the NBK Devs Amazon developer account, with Nazzal's OK. Estimated live by 9 Nov 2026.
- App ID amzn1.devportal.mobileapp.0c08534d059e4118ac6435d4115c2d5c. ASIN pending; URL format https://www.amazon.<tld>/gp/product/<ASIN> (11 TLDs).
- Description has no URL (Nazzal's rule). Privacy URL https://bjsmenus.com/privacy-policy/.
- **Gap:** the support website field was left on the account default, so https://bjsmenus.com/ isn't in it yet. Fix by editing the listing once it is live.
- Status: Pending Review.

## Audit 12 Dec 2026 (PKT): softrank link inventory

Tracking sheet (NEW, created 12 Dec 2026): https://docs.google.com/spreadsheets/d/13e_1k6AgD6kLWRuacViPz6Zpo1VToPCR2hhxoVjIjh4 (tabs: Softrank, Remaining plan, Dead & issues). Platform list, DA, DR and link types copied from the Massar and Bellevue Kitchen sheets. The earlier note that no BJ's sheet existed still holds: Drive had none.

Verified 12 Dec 2026 with curl/API (live = page loads and links to bjsmenus.com):

| Platform | URL | Result | Link type |
|---|---|---|---|
| GitHub | https://github.com/nbkdevs/bjs-menu | live, README + About website link | nofollow |
| npm | https://www.npmjs.com/package/bjs-menu-nutrition | live (registry API, homepage bjsmenus.com) | nofollow |
| PyPI | https://pypi.org/project/bjs-menu-nutrition/ | live (API: Homepage/Documentation) | nofollow |
| crates.io | https://crates.io/crates/bjs-menu-nutrition | live (API homepage) | dofollow (sidebar) |
| docs.rs | https://docs.rs/bjs-menu-nutrition/latest/bjs_menu_nutrition/index.html | live, link no rel | dofollow |
| pub.dev | https://pub.dev/packages/bjs_menu_nutrition | live, rel=ugc | nofollow |
| NuGet | https://www.nuget.org/packages/BjsMenu.Nutrition | live, nofollow | nofollow |
| RubyGems | https://rubygems.org/gems/bjs_menu_nutrition | live, nofollow | nofollow |
| Packagist | https://packagist.org/packages/bjsmenus/bjs-menu-nutrition | live, nofollow | nofollow |
| Docker Hub | https://hub.docker.com/r/iamnazzal/bjs-menu-nutrition | live, no nofollow | dofollow |
| HF Space | https://huggingface.co/spaces/iamnazzal/bjs-meal-builder | live, RUNNING, README anchor | nofollow |
| ClawHub | https://clawhub.ai/nbkdevs/restaurant-meal-nutrition-planner | live, link no rel | dofollow |
| PyPI Stats | https://pypistats.org/packages/bjs-menu-nutrition | live, link no rel | dofollow |
| Libraries.io | https://libraries.io/pypi/bjs-menu-nutrition | logged live 4 Nov; curl 403 today | nofollow |
| npm.io | https://npm.io/package/bjs-menu-nutrition | live, link no nofollow | dofollow |
| jsDelivr | https://www.jsdelivr.com/package/npm/bjs-menu-nutrition | live, rel nofollow | nofollow |
| RubyDoc.info | https://www.rubydoc.info/gems/bjs_menu_nutrition | live, link no rel | dofollow |
| Context7 | https://context7.com/llmstxt/bjsmenus_llms_txt | live, links https://bjsmenus.com/llms.txt | dofollow |
| Chrome Web Store theme | https://chromewebstore.google.com/detail/peach-facet-collage/ejpjgpldgjacfpnebempdmeajfnlmaim | live, shows bjsmenus.com | nofollow |
| Edge Add-ons | https://microsoftedge.microsoft.com/addons/detail/gffohanbnhkaccpkheammaojgoekmjjb | live, privacy URL https://bjsmenus.com/privacy-policy/ | dofollow (sheet convention) |
| Firefox AMO | https://addons.mozilla.org/en-US/firefox/addon/plateplan-meal-builder/ | public, homepage + support = bjsmenus.com | nofollow |
| Amazon Appstore | https://www.amazon.com/dp/B0HM7JW9ZD (11 TLDs, all HTTP 200) | LIVE since 5 Nov 2026 (Amazon email). Page shows only the privacy link https://bjsmenus.com/privacy-policy/ | dofollow (rel noopener) |

Counts: 32 sheet rows Live (22 distinct items, Amazon counted per TLD), 0 pending, 20 empty rows for remaining platforms.

Dead / problems:
- Smithery skill: 404 since the 31 Oct shutdown. Left out of the new sheet.
- SourceForge project bjs-menu-nutrition: 404, never created.
- Product Hunt: no launch found (draft only).
- **Amazon website field is NOT set.** The live page has no developer website link, only the privacy policy link. Massar's Amazon page does show its site link. Needs an edit in the Amazon developer console (Nazzal's OK first).
- piwheels page has no bjsmenus.com link, so not logged. Socket.dev, lib.rs and Libraries.io are bot-blocked from the box.
- Context7: library "BJ's Menu Guide" added 3 Nov 2026 (Context7 email).
- GitLab, Codeberg and Bitbucket: no bjs-menu repo yet.

Remaining platforms and proposed assets are in the sheet tab "Remaining plan" (target pages vary: /, /nutrition/, /tools/meal-builder/, /tools/compare/, /blog/bjs-gluten-free-menu/, /blog/bjs-pizookie-flavors-ranked/).

## Build + publish run, 12 Dec 2026 (PKT)

Nazzal approved building and publishing the remaining links. The box has no browser, so everything that needs a browser sign-in has a ready kit in `submit-kits/` (see submit-kits/README.md).

**Published (live):**
| Platform | URL | Link | Type | Status |
|---|---|---|---|---|
| HTML file (GitHub release) | https://github.com/nbkdevs/bjs-menu/releases/tag/finder-v1.0.0 | "BJ's gluten free menu" → /blog/bjs-gluten-free-menu/ | Nofollow (rel=nofollow checked) | Live |

Assets attached to the release: macro-goal-meal-finder.html, bjs-meal-totaler-1.0.0.vsix, bjs-menu-tools-1.0.0.zip.

**Built and tested, waiting on browser submission:**
- VS Code Marketplace: vscode/release/bjs-meal-totaler-1.0.0.vsix (homepage /tools/meal-builder/). Webview tested headless: 103 items, totals and copy bridge work, 0 JS errors. Kit: submit-kits/vscode-marketplace.md (no VSCE_PAT).
- Open VSX: vscode/release/bjs-meal-totaler-1.0.0-openvsx.vsix (homepage /nutrition/). Kit: submit-kits/open-vsx.md (token + namespace nbkdevs needed).
- Firefox AMO theme "Chocolate Chunk": themes/release/chocolate-chunk-firefox-1.0.0.zip (web-ext lint 0 errors). Kit: submit-kits/firefox-amo-theme.md.
- GitLab / Bitbucket / Codeberg mirrors: mirrors/<host>/README.md. Kits: submit-kits/{gitlab,bitbucket,codeberg}.md (no tokens on the box).
- SourceForge: releases/sourceforge/ (APK not in git + bjs-menu-tools-1.0.0.zip). Kit: submit-kits/sourceforge.md.
- Snap bjs-meal-totaler: snap/snapcraft.yaml (no snapcraft/LXD/login on the box). Kit: submit-kits/snapcraft.md.
- Launch sites: submit-kits/{product-hunt,peerlist,indie-hackers,launching-next,pitchwall,tinylaunch,ui-comet}.md. Graphics are in store-graphics/launch/ (logos 128/240/300/512, gallery 1270x760, 1280x800, 1920x1080, cover 1200x630).
- Amazon website field: submit-kits/amazon-website-field.md.

**Fixed:** the GitHub push now works with the GITHUB_TOKEN env var (scope repo, expires 2027-01-06 UTC). GH_TOKEN is invalid and makes gh fail. Push with:
`git -c credential.helper= -c 'credential.helper=!f(){ echo username=x-access-token; echo "password=$GITHUB_TOKEN"; }; f' push origin main`

Also added: PRIVACY.md (covers the extension, HTML, snap and theme), tools/build_finder.py, tools/cdp.mjs (headless screenshots/tests), tools/make_chocolate_chunk_theme.py, and the README "Elsewhere" section.

## Link rule: homepage only (Nazzal, 12 Dec 2026, 11:40 PKT)

All remaining and in-progress links point to the homepage https://bjsmenus.com/ only. The priority is ranking for "BJ's menu" and similar keywords. The main anchor "BJ's menu" goes only on high-authority dofollow spots; everywhere else gets the naked URL or a related keyword.

| Platform | Target | Anchor / link form | Link type (sheet) |
|---|---|---|---|
| VS Code Marketplace | https://bjsmenus.com/ | homepage field + README "BJ's restaurant menu" | Nofollow (90/92) |
| Open VSX | https://bjsmenus.com/ | homepage field + README "BJ's Brewhouse menu" | – |
| Firefox AMO theme | https://bjsmenus.com/ | homepage + support fields | Nofollow |
| GitLab mirror | https://bjsmenus.com/ | naked URL | Nofollow |
| Bitbucket mirror | https://bjsmenus.com/ | BJ's restaurant menu | Nofollow |
| Codeberg mirror | https://bjsmenus.com/ | BJ's menu with prices | Nofollow |
| SourceForge | https://bjsmenus.com/ | BJ's menu with prices | Nofollow |
| Snap / Snap Updates | https://bjsmenus.com/ | website field (naked URL) | Dofollow, low DA 45 |
| Product Hunt, Peerlist, Launching Next, PitchWall, TinyLaunch | https://bjsmenus.com/ | naked URL | Nofollow / unknown |
| Indie Hackers | https://bjsmenus.com/ | bjsmenus.com | Nofollow |
| UI Comet | https://bjsmenus.com/ | BJ's restaurant menu | Dofollow, low DA 12 |
| Amazon website field | https://bjsmenus.com/ | website field (naked URL) | Dofollow |
| HTML file (GitHub release) | https://bjsmenus.com/ | BJ's menu with prices | Nofollow |

Changes made:
- Kits in submit-kits/ rewritten. The rule note is at the top of each kit, and the table in submit-kits/README.md is updated.
- mirrors/bitbucket and mirrors/codeberg READMEs retargeted. snap/snapcraft.yaml website changed to the homepage. SourceForge PROJECT.md anchor is now "BJ's menu with prices".
- VS Code extension bumped to 1.0.1: homepage https://bjsmenus.com/. vscode/release/bjs-meal-totaler-1.0.1.vsix and vscode/release/bjs-meal-totaler-1.0.1-openvsx.vsix both package cleanly.
- HTML finder footer link retargeted (tools/build_finder.py). Release finder-v1.0.0 notes edited through the API. The assets macro-goal-meal-finder.html and bjs-menu-tools-1.0.0.zip were replaced, and bjs-meal-totaler-1.0.1.vsix was added. Verified live: "BJ's menu with prices" → https://bjsmenus.com/ (nofollow).

Live-row audit (32 rows), checked 12 Dec 2026:
- Every live row links to the homepage https://bjsmenus.com/, except the ones below. No registry patch was needed.
- Context7 https://context7.com/llmstxt/bjsmenus_llms_txt links to https://bjsmenus.com/llms.txt. That is the library's source file, not a page. Changing it would mean re-registering the library against the homepage, which needs the browser. Low DA (37/75).
- Edge privacy URL is https://bjsmenus.com/privacy-policy/ (standing rule: Edge only shows the privacy link).
- Amazon shows only the privacy link. The website field is still not set, and the kit sets it to the homepage.
- The GitHub repo README and About link already point to the homepage with "BJ's menu".

## Logged 12 Dec 2026, 11:55 PKT

| Platform | URL | Target | Link type | Status |
|---|---|---|---|---|
| Firefox AMO theme "Chocolate Chunk" | https://addons.mozilla.org/en-US/firefox/addon/chocolate-chunk-theme/ | https://bjsmenus.com/ (homepage + support fields) | Nofollow | Pending Review |
| VS Code Marketplace "BJ's Meal Totaler" | https://marketplace.visualstudio.com/items?itemName=nbkdevs.bjs-meal-totaler | https://bjsmenus.com/ (1.0.1) | Nofollow | Live |
| Open VSX "BJ's Meal Totaler" | https://open-vsx.org/extension/nbkdevs/bjs-meal-totaler | https://bjsmenus.com/ (1.0.1) | – | Pending Review (upload returned 201; public API still 404; namespace nbkdevs unverified) |

Sheet: Softrank rows 38–40 filled, and the three rows marked done in the Remaining plan tab (column G).

Marketplace version check (curl, 11:55 PKT): the gallery API and the public listing page still report **1.0.0**. That listing links https://bjsmenus.com/tools/meal-builder/, an inner page. Version **1.0.1 is on the server**: the vspackage download for 1.0.1 returns 200, and inside it the homepage is https://bjsmenus.com/ and the README anchor is "BJ's restaurant menu". It is probably still being validated or propagated. Re-check later, and if 1.0.0 stays the public version, look in the publisher portal.

## Logged 12 Dec 2026, 12:10 PKT

| Sheet row | Platform | URL | Target / anchor | Link type | Status |
|---|---|---|---|---|---|
| 34 | GitLab mirror | https://gitlab.com/nbkdevs/bjs-menu | bare URL https://bjsmenus.com/ in the README | Nofollow | Live (verified public via the GitLab API) |
| 35 | Bitbucket mirror | https://bitbucket.org/nbkdevs/bjs-menu | README anchor "BJ's restaurant menu" + Website field, both https://bjsmenus.com/ | Nofollow | Live (verified public via the Bitbucket API) |
| 46 | Product Hunt | https://www.producthunt.com/products/bj-s-meal-builder | primary website https://bjsmenus.com/ | Nofollow | Live (scheduled launch Dec 12, 2026, 12:01am PT). curl got 403, so not re-verified |
| 23 | Amazon Appstore (.com) | https://www.amazon.com/dp/B0HM7JW9ZD | website field https://bjsmenus.com/ | Dofollow | Note added: website field edit submitted, Pending. The live page (amazon.ca) still shows only the privacy link |

## Logged 12 Dec 2026, 12:10 PKT: Peerlist

| Sheet row | Platform | URL | Target | Link type | Status |
|---|---|---|---|---|---|
| 47 | Peerlist | https://peerlist.io/nbkdevs/project/bjs-meal-builder | Project URL https://bjsmenus.com/ (the "Visit" button links to https://bjsmenus.com/?ref=peerlist&utm_source=peerlist) | Nofollow (rel="noopener noreferrer nofollow ugc", checked with curl) | Live |

## Logged 12 Dec 2026, 12:12 PKT: Launching Next and Indie Hackers

| Sheet row | Platform | URL | Target | Link type | Status |
|---|---|---|---|---|---|
| 49 | Launching Next | https://www.launchingnext.com/thanks/?i=199822 (in queue) | https://bjsmenus.com/ | Dofollow (Launching Next says its listings are dofollow) | Pending Review. Submitted free, In Queue, estimated wait 4 months |
| 48 | Indie Hackers | – | – | Nofollow | Skipped. Blocked: "Add a product" (https://www.indiehackers.com/products/new) returns 404 for every account path |

Indie Hackers is also added to the "Dead & issues" tab (row 9). The placeholder row is kept and marked Skipped, not deleted.

## Logged 12 Dec 2026, 12:15 PKT: PitchWall and TinyLaunch

| Sheet / tab | Row | Platform | URL | Target | Link type | Status |
|---|---|---|---|---|---|---|
| Softrank | 50 | PitchWall | https://pitchwall.co/product/bjs-meal-builder (not public yet) | https://bjsmenus.com/ | Dofollow (claimed by PitchWall; claimed DR 70, sheet DR kept at 76) | Pending Review. Submitted free, minimum 30-day review queue |
| Softrank | 51 | TinyLaunch | – | – | – | Skipped (long queue rule) |
| Remaining plan | 18 | TinyLaunch | – | – | – | Skipped (long queue rule) |


## Rule: no long queues (Nazzal, 12 Dec 2026)

Never submit to sites with long review or launch queues (weeks or months), such as Launching Next's free 4-month queue, PitchWall's minimum 30-day review queue, or TinyLaunch scheduled launches. Only use sites where the link goes live right away or within days.
