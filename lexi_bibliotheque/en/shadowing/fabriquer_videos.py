"""Fabrique videos.json (onglet 🎬 Vidéos du Shadowing) à partir de voa_brut.json.
voa_brut.json = export du calage fait dans le navigateur (Whisper + alignement du texte) :
  [{n, titre, url, video, l: [[qui, en, debut|null, fin|null], ...]}, ...]
Les répliques sans horaire reçoivent un horaire estimé entre leurs voisines.
Vidéos : VOA Learning English, domaine public (mention obligatoire).
"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))

TITRES_FR = {}  # facultatif : traductions des titres

def plausible(l):
    if l[2] is None or l[3] is None: return False
    mots = max(1, len(l[1].split()))
    d = l[3] - l[2]
    return 0.15 * mots <= d <= 0.55 * mots + 2.5

def estimer(lignes):
    for l in lignes:
        if not plausible(l):
            l[2] = l[3] = None
    n = len(lignes)
    for i in range(n):
        if lignes[i][2] is not None:
            continue
        j = i
        while j < n and lignes[j][2] is None:
            j += 1
        avant = lignes[i - 1][3] if i > 0 and lignes[i - 1][3] is not None else None
        apres = lignes[j][2] if j < n else None
        if avant is None and apres is None:
            return None
        chars = [len(lignes[k][1]) for k in range(i, j)]
        if avant is None:
            avant = max(0.0, apres - 0.07 * sum(chars) - 0.4 * len(chars))
        if apres is None:
            apres = avant + 0.07 * sum(chars) + 0.4 * len(chars)
        t = avant + 0.2
        dispo = max(0.5, apres - avant - 0.2 * (len(chars) + 1))
        for k, c in zip(range(i, j), chars):
            d = min(dispo * c / max(1, sum(chars)), 0.08 * c + 1.0)
            lignes[k][2], lignes[k][3] = round(t, 2), round(t + d, 2)
            t += d + 0.2
    return lignes

def main():
    brut = json.load(open(os.path.join(ICI, 'voa_brut.json'), encoding='utf-8'))
    vus = {}
    for L in brut: vus[L['n']] = L
    brut = list(vus.values())
    lecons = []
    for L in sorted(brut, key=lambda x: x['n']):
        if L.get('err') or not L.get('l'):
            print(L['n'], 'erreur', L.get('err')); continue
        connues = sum(1 for x in L['l'] if x[2] is not None)
        if connues < max(3, 0.5 * len(L['l'])):
            print(L['n'], 'trop peu calé', connues, '/', len(L['l'])); continue
        # On ne garde que les répliques vraiment entendues dans la vidéo :
        # l'appli saute tout le reste (générique, explications, musique).
        lignes = [list(x) for x in L['l'] if plausible(x)]
        if len(lignes) < max(4, 0.6 * len(L['l'])):
            print(L['n'], 'trop peu de répliques sûres', len(lignes), '/', len(L['l'])); continue
        d = {'n': L['n'], 'titre': 'Lesson %d: %s' % (L['n'], L['titre']), 'video': L['video'],
             'page': 'https://learningenglish.voanews.com' + L['url'],
             'lignes': [{'qui': q, 'en': e, 'debut': a, 'fin': b} for q, e, a, b in lignes]}
        if L['n'] in TITRES_FR: d['titre_fr'] = TITRES_FR[L['n']]
        lecons.append(d)
    doc = {'source': "VOA Learning English — Let's Learn English",
           'credit': 'Vidéos : VOA Learning English (learningenglish.voanews.com), domaine public.',
           'niveaux': [{'nom': "Let's Learn English 1", 'court': 'Niveau 1', 'lecons': lecons}]}
    json.dump(doc, open(os.path.join(ICI, 'videos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(lecons), 'vidéos')

if __name__ == '__main__':
    main()
