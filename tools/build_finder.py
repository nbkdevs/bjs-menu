#!/usr/bin/env python3
"""Build the single-file Macro Goal Meal Finder (and the VS Code webview copy) from packages/data/menu.json."""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tpl = open(os.path.join(R, 'tools/finder_template.html'), encoding='utf8').read()
data = json.load(open(os.path.join(R, 'packages/data/menu.json'), encoding='utf8'))
slim = {'updated': data['updated'], 'items': [{k: i[k] for k in ('id','name','category','role','cal','protein','carbs','fat','sodium','perSlice','allergens')} for i in data['items']]}
js = json.dumps(slim, separators=(',', ':'), ensure_ascii=False).replace('</', '<\\/')
def build(title, h1, footer):
    return tpl.replace('__TITLE__', title).replace('__H1__', h1).replace('__FOOTER__', footer).replace('__DATA__', js)
html_footer = ('Unofficial; not affiliated with BJ\'s Restaurants, Inc. Nutrition figures as published (menu data ' + data['updated'] +
               '). Full menu with prices and allergen notes: <a href="https://bjsmenus.com/blog/bjs-gluten-free-menu/">BJ\'s gluten free menu</a>.')
open(os.path.join(R, 'html/macro-goal-meal-finder.html'), 'w', encoding='utf8').write(
    build("Macro Goal Meal Finder for BJ's Restaurant (offline)", "Macro Goal Meal Finder", html_footer))
os.makedirs(os.path.join(R, 'vscode/media'), exist_ok=True)
vs_footer = 'Unofficial; not affiliated with BJ\'s Restaurants, Inc. Nutrition figures as published (menu data ' + data['updated'] + '). Works offline.'
open(os.path.join(R, 'vscode/media/totaler.html'), 'w', encoding='utf8').write(
    build("BJ's Meal Totaler", "BJ's Meal Totaler", vs_footer))
print('ok', len(slim['items']))
