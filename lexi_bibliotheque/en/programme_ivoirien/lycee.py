"""Outil commun pour les leçons du lycée (2nde, 1ère, Tle).
Chaque unité : grammaire, vocabulaire, un texte à lire (phrase par phrase, avec
traduction), questions de compréhension, exercices, dictée et essai (type BAC).
"""
import json, os
from fabriquer_6e import E, V, D, Q, O, T, R, L, DICTEE, REDAC


def U(theme, objectifs, gram, vocab, texte, questions, ordre, traduire, ecoute, repeter, dictee, redac, devoir=''):
    """gram = (explication fr, phrase en, [(ex en, ex fr), ...])
    vocab = [(en, fr), ...]
    texte = [(phrase en, phrase fr), ...]
    questions = [(question, [choix], bonne, explication), ...]
    """
    etapes = [
        E(gram[0], gram[1], gram[2]),
        V(*[(a, b, '') for a, b in vocab]),
        E('Lis le texte phrase par phrase. Touche une phrase pour l\'écouter.', '', None),
        D(*[('autre', a, b) for a, b in texte]),
    ]
    etapes += [Q(*q) for q in questions]
    etapes += [O(*ordre), T(traduire[0], *traduire[1:]), L(*ecoute), R(*repeter), DICTEE(*dictee), REDAC(*redac)]
    return dict(theme=theme, titre=theme, objectifs=objectifs,
                resume=gram[1] + ' — ' + ' / '.join(a for a, _ in vocab[:4]),
                devoir=devoir or 'Relis le texte à voix haute et apprends le vocabulaire.',
                etapes=etapes)


def ecrire(ici, classe, lecons, examen=None):
    d = os.path.join(ici, classe)
    os.makedirs(d, exist_ok=True)
    for i, l in enumerate(lecons, start=1):
        doc = {'id': 'en-ci-%s-l%02d' % (classe, i), 'langue': 'en', 'classe': classe, 'lecon': i, **l}
        json.dump(doc, open(os.path.join(d, 'l%02d.json' % i), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    idx = {'classe': classe, 'lecons': [{'n': i, 'theme': l['theme'], 'titre': l['titre']} for i, l in enumerate(lecons, 1)]}
    if examen:
        idx['examen'] = examen
    json.dump(idx, open(os.path.join(d, 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(lecons), 'leçons de', classe)
