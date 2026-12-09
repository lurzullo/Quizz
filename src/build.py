import json, os
os.makedirs("dist", exist_ok=True)
page = open("src/page.html").read()
for key, f in (("__COUNTRIES__", "countries"), ("__BRANDS__", "brands"), ("__CODE__", "code"), ("__LANGS__", "langs")):
    page = page.replace(key, open(f"src/{f}.json").read().replace("</", "<\\/"))
open("dist/quizz-arena.html", "w").write(page)
head = '<!doctype html>\n<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="mobile-web-app-capable" content="yes"><style>:root{padding:env(safe-area-inset-top,0) 0 env(safe-area-inset-bottom,0)}body{margin:0}[hidden]{display:none!important}</style></head><body>\n'
open("dist/Quizz Arena.html", "w").write(head + page + "\n</body></html>")
