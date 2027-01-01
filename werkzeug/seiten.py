"""Erzeugt aus wochen.json die Seiten, die Bring einliest: ganze Liste, jeder Artikel, jede Kombination von Gruppen."""
import json,html,pathlib,itertools
R=pathlib.Path(__file__).resolve().parent.parent; B="https://ultrahanni.github.io/Kuechenplaner/"; e=html.escape
def names(x):
    if x["name"]=="Salz und Pfeffer": return ["Salz","Pfeffer"]
    return [(x["amount"].replace(" Stück","")+" "+x["name"].split(",")[0]).strip()]
def write(f,title,items):
    ing=[n for x in items for n in names(x)]
    ld={"@context":"https://schema.org","@type":"Recipe","name":title,"url":B+f,"image":[B+"woche-1.png"],"author":{"@type":"Person","name":"Küchenplaner"},"recipeYield":["2","2 Portionen"],"recipeIngredient":ing,"recipeInstructions":[{"@type":"HowToStep","text":"Einkaufen."}]}
    (R/f).write_text(f'<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{e(title)}</title><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script><style>body{{font:18px/1.6 system-ui;max-width:40rem;margin:2rem auto;padding:0 1rem}}</style></head><body><h1>{e(title)}</h1><ul>{"".join(f"<li>{e(i)}</li>" for i in ing)}</ul><p><a href="./">Zum Küchenplaner</a></p></body></html>')
W=json.load(open(R/"wochen.json"))["weeks"]
# Schutz der Historie: keine frühere Woche darf verschwinden oder andere Gerichte bekommen
import subprocess,sys
g=subprocess.run(["git","-C",str(R),"show","HEAD:wochen.json"],capture_output=True,text=True)
if g.returncode==0 and "--historie-aendern" not in sys.argv:
    now={w["id"]:[d["dish"] for d in w["days"]] for w in W}
    for w in json.loads(g.stdout)["weeks"]:
        if now.get(w["id"])!=[d["dish"] for d in w["days"]]: sys.exit(f"ABBRUCH: {w['id']} fehlt oder hat andere Gerichte. Frühere Wochen nie löschen. Nur bei gewollter Änderung: --historie-aendern")
if len({w["id"] for w in W})!=len(W): sys.exit("ABBRUCH: doppelte id")
# Bewertungen: nur bekannte Gerichte und feste Werte, keine Notizen
B_=json.load(open(R/"bewertungen.json")); known={d["dish"] for w in W for d in w["days"]}
for k,v in B_.items():
    if k not in known or v not in ("Wieder","Ändern","Nie wieder"): sys.exit(f"ABBRUCH: bewertungen.json, Eintrag {k!r}: unbekanntes Gericht oder anderer Wert als Wieder, Ändern, Nie wieder. Notizen gehören nicht hinein.")
for w in W:
    i=w["id"]; S=w["shopping"]; G=list(dict.fromkeys(x["group"] for x in S))
    for old in R.glob(i+"-*.html"): old.unlink()
    write(f"{i}.html","Wocheneinkauf "+w["title"],S)
    for x in S: write(f"{i}-{x['id']}.html",", ".join(names(x)),[x])
    for m in range(1,2**len(G)-1): write(f"{i}-g{m}.html","Einkauf "+w["title"],[x for x in S if m>>G.index(x["group"])&1])
