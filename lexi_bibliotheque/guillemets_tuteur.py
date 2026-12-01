"""Met entre « » les mots de la langue étudiée dans les explications en français
du Tuteur, pour que l'appli les lise avec la bonne voix (et pas la voix française).
À relancer après chaque génération de leçons : python3 guillemets_tuteur.py
"""
import json, os, re, glob
ICI = os.path.dirname(os.path.abspath(__file__))

# Mots qui existent aussi en français : on ne les entoure pas.
FRANCAIS = set('''a à as au aux an ce ces de des du en est et il ils elle elles je tu nous vous on me te se ma mon ta ton sa son
ses mes tes pas plus que qui pour par sur dans avec sans ou où si ne y le la les un une dit dire mais or car donc
fin bus date note page parent client direct question sort cool super radio taxi piano photo menu table village
chance image police animal tennis football film hotel hôtel info me no se come pour pain ami bon''' .split())

MOT = r"[A-Za-zÀ-ÿ']+"

def entourer(fr, cibles):
    # morceaux déjà entre « » : on ne touche pas
    parts = re.split(r'(«[^»]*»)', fr)
    out = []
    for p in parts:
        if p.startswith('«'):
            dedans = p[1:-1]
            cible = re.search(r'[\u4e00-\u9fff]', dedans) or any(
                w.lower().strip("'") in cibles for w in re.findall(MOT, dedans))
            # « … » en français (ex. « mon / ma ») : guillemets simples ‹ ›,
            # pour que l'appli le lise avec la voix française.
            out.append(p if cible else '‹' + dedans + '›'); continue
        # chinois : chaque suite de caractères chinois
        p = re.sub(r'([一-鿿][一-鿿，。！？、 ]*[一-鿿])|([一-鿿])',
                   lambda m: '« ' + m.group(0).strip() + ' »', p)
        def rep(m):
            w = m.group(0)
            return '« ' + w + ' »' if w.lower() in cibles else w
        p = re.sub(r"(?<![«\w])" + MOT + r"(?![\w»])", rep, p)
        out.append(p)
    r = ''.join(out)
    # « a » « b » collés → « a b »
    for _ in range(3):
        r = re.sub(r'« ([^»]+) » « ([^»]+) »', r'« \1 \2 »', r)
    return r

def textes_cibles(o, acc):
    # tous les textes dans la langue étudiée : champs 'en' et réponses attendues
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('en', 'reponses', 'modele') :
                if isinstance(v, str): acc.append(v)
                elif isinstance(v, list): acc += [x for x in v if isinstance(x, str)]
            else:
                textes_cibles(v, acc)
    elif isinstance(o, list):
        for x in o: textes_cibles(x, acc)
    return acc

def cibles_de(lecon, etape):
    textes = textes_cibles(lecon.get('etapes', []), [])
    mots = set()
    for t in textes:
        for w in re.findall(MOT, t):
            lw = w.lower().strip("'")
            if len(lw) >= 2 and lw not in FRANCAIS:
                mots.add(lw)
    return mots

def main():
    n = 0
    for f in glob.glob(os.path.join(ICI, '*', 'tuteur', 'n*', '*.json')) + \
             glob.glob(os.path.join(ICI, '*', 'programme_ivoirien', '*', '*.json')):
        d = json.load(open(f, encoding='utf-8'))
        if not isinstance(d, dict) or 'etapes' not in d:
            continue
        change = False
        for e in d['etapes']:
            if e.get('type') == 'explication' and e.get('fr'):
                nv = entourer(e['fr'], cibles_de(d, e))
                if nv != e['fr']:
                    e['fr'] = nv; change = True
        if change:
            json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            n += 1
    print(n, 'fichiers mis à jour')

if __name__ == '__main__':
    main()
