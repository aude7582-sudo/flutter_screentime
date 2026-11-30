"""Aligne le texte des dialogues VOA sur les mots horodatés (Whisper) de la vidéo.
Entrée : voa_brut.json  {n: {titre, url, video, lines:[{qui,en}], mots:[[mot, debut, fin], ...]}}
Sortie : videos.json pour l'onglet 🎬 Vidéos du Shadowing.
Lance : python3 aligner_videos.py
"""
import json, os, re, difflib
ICI = os.path.dirname(os.path.abspath(__file__))

def norm(m):
    return re.sub(r"[^a-z0-9']", '', m.lower().replace('’', "'"))

def aligner(lignes, mots):
    # tokens du texte, avec le numéro de la réplique
    ref, qui = [], []
    for i, l in enumerate(lignes):
        for m in l['en'].split():
            t = norm(m)
            if t:
                ref.append(t); qui.append(i)
    hyp = [norm(m[0]) for m in mots]
    sm = difflib.SequenceMatcher(None, ref, hyp, autojunk=False)
    temps = [None] * len(ref)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            temps[a + k] = (mots[b + k][1], mots[b + k][2])
    res = []
    for i in range(len(lignes)):
        t = [temps[k] for k in range(len(ref)) if qui[k] == i and temps[k]]
        total = sum(1 for k in range(len(ref)) if qui[k] == i)
        if total and len(t) >= max(1, total * 0.5):
            res.append((round(t[0][0], 2), round(t[-1][1], 2)))
        else:
            res.append(None)
    # garder l'ordre croissant (on enlève les horaires incohérents)
    dernier = -1
    for i, r in enumerate(res):
        if r and (r[0] < dernier - 0.5 or r[1] - r[0] > 25):
            res[i] = None
        elif r:
            dernier = r[1]
    return res

def main():
    brut = json.load(open(os.path.join(ICI, 'voa_brut.json'), encoding='utf-8'))
    lecons = []
    for n in sorted(brut, key=int):
        L = brut[n]
        if not L.get('mots'):
            continue
        t = aligner(L['lines'], L['mots'])
        lignes = []
        for l, r in zip(L['lines'], t):
            if r:
                lignes.append({'qui': l['qui'], 'en': l['en'], 'debut': r[0], 'fin': r[1]})
        if len(lignes) >= max(3, 0.6 * len(L['lines'])):
            d = {'n': int(n), 'titre': L['titre'], 'video': L['video'], 'page': 'https://learningenglish.voanews.com' + L['url'], 'lignes': lignes}
            if L.get('titre_fr'): d['titre_fr'] = L['titre_fr']
            lecons.append(d)
        print(n, L['titre'], len(lignes), '/', len(L['lines']))
    doc = {'source': 'VOA Learning English — Let\'s Learn English',
           'credit': 'Vidéos : VOA Learning English (learningenglish.voanews.com), domaine public.',
           'niveaux': [{'nom': 'Let\'s Learn English 1', 'court': 'Niveau 1', 'lecons': lecons}]}
    json.dump(doc, open(os.path.join(ICI, 'videos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(lecons), 'vidéos')

if __name__ == '__main__':
    main()
