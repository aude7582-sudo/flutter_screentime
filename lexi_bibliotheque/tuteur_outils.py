"""Outils communs pour écrire les leçons du Tuteur Léxi (espagnol, portugais, mandarin…).
Les champs 'en' contiennent la phrase dans la langue étudiée (format commun du Tuteur).
"""
import json, os

def E(fr, en='', ex=None):
    d = {'type': 'explication', 'fr': fr, 'en': en}
    if ex: d['exemples'] = [{'en': a, 'fr': b} for a, b in ex]
    return d
def V(*m): return {'type': 'vocabulaire', 'mots': [{'en': a, 'fr': b, 'pron': c} for a, b, c in m]}
def D(*l): return {'type': 'dialogue', 'lignes': [{'qui': q, 'en': a, 'fr': b} for q, a, b in l]}
def Q(q, c, b, e): return {'type': 'qcm', 'question': q, 'choix': c, 'bonne': b, 'explication': e}
def O(en, fr): return {'type': 'ordre', 'en': en, 'fr': fr}
def T(fr, *r): return {'type': 'traduire', 'fr': fr, 'reponses': list(r)}
def R(en, fr): return {'type': 'repeter', 'en': en, 'fr': fr}
def L(en, c, b): return {'type': 'ecoute', 'en': en, 'choix': c, 'bonne': b}
def DICTEE(en, fr): return {'type': 'dictee', 'en': en, 'fr': fr, 'bareme': 20}
def REDAC(sujet, consignes, mots, modele):
    return {'type': 'redaction', 'sujet': sujet, 'consignes': consignes, 'mots': mots, 'modele': modele}

def lecon(titre, grammaire, theme, objectifs, resume, devoir, *etapes):
    return dict(titre=titre, grammaire=grammaire, theme=theme, objectifs=objectifs,
                resume=resume, devoir=devoir, etapes=list(etapes))

NIVEAUX = {
 1: ('Débutant', ['kenza', 'kevin', 'lexi', 'koko']),
 2: ('Intermédiaire', ['zeynab', 'abdul', 'doudou']),
 3: ('Difficile', ['letty', 'narcisse']),
 4: ('Avancé', ['karine', 'sagesse']),
 5: ('Expert', ['malika', 'malik']),
}

def ecrire(ici, langue, niveau, cecrl, langue_prof, lecons, examen):
    """Écrit n<niveau>/lXX.json + examen.json et ajoute le niveau dans programme.json."""
    d = os.path.join(ici, 'n%d' % niveau)
    os.makedirs(d, exist_ok=True)
    for i, l in enumerate(lecons, start=1):
        doc = {'id': '%s-n%d-l%02d' % (langue, niveau, i), 'langue': langue, 'niveau': niveau,
               'lecon': i, 'cecrl': cecrl, 'titre': l['titre'], 'objectifs': l['objectifs'],
               'resume': l['resume'], 'devoir': l['devoir'], 'etapes': l['etapes']}
        for e in l['etapes']:
            if e['type'] in ('qcm', 'ecoute'):
                assert 0 <= e['bonne'] < len(e['choix']), (langue, niveau, i, e)
        json.dump(doc, open(os.path.join(d, 'l%02d.json' % i), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for e in examen:
        if e['type'] == 'qcm': assert 0 <= e['bonne'] < len(e['choix']), e
    json.dump({'id': '%s-n%d-examen' % (langue, niveau), 'langue': langue, 'niveau': niveau,
               'reussite': 9, 'etapes': examen},
              open(os.path.join(d, 'examen.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    p = os.path.join(ici, 'programme.json')
    prog = json.load(open(p, encoding='utf-8'))
    nom, profs = NIVEAUX[niveau]
    entree = {'niveau': niveau, 'nom': nom, 'cecrl': cecrl, 'profs': profs, 'langue_prof': langue_prof,
              'lecons': [{'n': i + 1, 'titre': l['titre'], 'grammaire': l['grammaire'], 'theme': l['theme']}
                         for i, l in enumerate(lecons)]}
    prog['niveaux'] = sorted([n for n in prog['niveaux'] if n['niveau'] != niveau] + [entree],
                             key=lambda n: n['niveau'])
    fichiers = prog.setdefault('placement', {}).setdefault('fichiers', {})
    fichiers[str(niveau + 1)] = 'n%d/examen.json' % niveau
    if niveau == 5: fichiers.pop('6', None)
    json.dump(prog, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(langue, 'niveau', niveau, ':', len(lecons), 'leçons + examen')
