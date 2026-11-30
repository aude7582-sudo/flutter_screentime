"""Programme ivoirien d'anglais — classe de 6e (thèmes officiels DPFC).
Une leçon par thème, au même format que les leçons du Tuteur, + 2 types d'étapes :
  dictee    : le prof lit un texte, l'élève l'écrit ; note sur 20 (mots justes)
  redaction : sujet, consignes, mots utiles et un modèle de réponse
Lance : python3 fabriquer_6e.py → 6e/l01.json … l08.json
"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))


def E(fr, en='', ex=None):
    d = {'type': 'explication', 'fr': fr, 'en': en}
    if ex: d['exemples'] = [{'en': a, 'fr': b} for a, b in ex]
    return d

def V(*mots):
    return {'type': 'vocabulaire', 'mots': [{'en': a, 'fr': b, 'pron': c} for a, b, c in mots]}

def D(*lignes):
    return {'type': 'dialogue', 'lignes': [{'qui': q, 'en': a, 'fr': b} for q, a, b in lignes]}

def Q(question, choix, bonne, explication):
    return {'type': 'qcm', 'question': question, 'choix': choix, 'bonne': bonne, 'explication': explication}

def O(en, fr):
    return {'type': 'ordre', 'en': en, 'fr': fr}

def T(fr, *reponses):
    return {'type': 'traduire', 'fr': fr, 'reponses': list(reponses)}

def R(en, fr):
    return {'type': 'repeter', 'en': en, 'fr': fr}

def L(en, choix, bonne):
    return {'type': 'ecoute', 'en': en, 'choix': choix, 'bonne': bonne}

def DICTEE(texte, fr):
    return {'type': 'dictee', 'en': texte, 'fr': fr, 'bareme': 20}

def REDAC(sujet, consignes, mots, modele):
    return {'type': 'redaction', 'sujet': sujet, 'consignes': consignes, 'mots': mots, 'modele': modele}


LECONS = [
 dict(theme='At school', titre='At school — Greetings, the classroom, school things',
  objectifs=['Saluer le professeur et les camarades', 'Nommer les objets de la classe', 'Compter de 1 à 20'],
  resume='Good morning, teacher! — Sit down, please. — This is a pen / These are books. — Numbers: one, two, three … twenty.',
  devoir='Écris 10 objets de ton cartable en anglais avec leur nombre : « two pens, one ruler… ».',
  etapes=[
   E('Bienvenue en classe d\'anglais ! Le matin, on salue le professeur : « Good morning, teacher! ». Le professeur répond : « Good morning, class! Sit down, please. »',
     'Good morning, teacher!', [('Good morning, teacher!', 'Bonjour, Madame / Monsieur !'), ('Stand up, please.', 'Levez-vous, s\'il vous plaît.'), ('Sit down, please.', 'Asseyez-vous, s\'il vous plaît.')]),
   V(('a pen', 'un stylo', 'è pèn'), ('a pencil', 'un crayon', 'è pèn-sil'), ('a ruler', 'une règle', 'è rou-leur'), ('a book', 'un livre', 'è bouk'),
     ('a copybook', 'un cahier', 'è ko-pi-bouk'), ('a schoolbag', 'un cartable', 'è skoul-bag'), ('the blackboard', 'le tableau', 'ze blak-bord'), ('a desk', 'une table-banc', 'è dèsk')),
   E('Pour montrer un objet : « This is a pen » (c\'est un stylo). Pour plusieurs objets : « These are pens » (ce sont des stylos). Au pluriel, on ajoute souvent -s.',
     'This is a book. These are books.', [('This is a ruler.', 'C\'est une règle.'), ('These are pencils.', 'Ce sont des crayons.')]),
   D(('prof', 'Good morning, class!', 'Bonjour, la classe !'),
     ('eleve', 'Good morning, teacher!', 'Bonjour, Madame !'),
     ('prof', 'Awa, what is this?', 'Awa, qu\'est-ce que c\'est ?'),
     ('eleve', 'It\'s a ruler.', 'C\'est une règle.'),
     ('prof', 'Very good! How many pens have you got?', 'Très bien ! Combien de stylos as-tu ?'),
     ('eleve', 'I\'ve got three pens.', 'J\'ai trois stylos.')),
   Q('Comment dit-on « Asseyez-vous » ?', ['Stand up', 'Sit down', 'Come in'], 1, '« Sit down » = asseyez-vous. « Stand up » = levez-vous.'),
   Q('« These are ___ . »', ['book', 'a book', 'books'], 2, 'Après « these are », le nom est au pluriel : books.'),
   O('This is my new schoolbag', 'C\'est mon nouveau cartable'),
   T('J\'ai deux crayons et une règle.', 'I have two pencils and a ruler.', 'I\'ve got two pencils and a ruler.', 'I have got two pencils and a ruler.'),
   L('Open your books, please.', ['Ouvrez vos livres, s\'il vous plaît.', 'Fermez la porte.', 'Écrivez au tableau.'], 0),
   R('Good morning, teacher! I\'ve got a pen and a ruler.', 'Bonjour, Madame ! J\'ai un stylo et une règle.'),
   DICTEE('This is my classroom. There are forty pupils. I have got a schoolbag, two pens and a ruler.',
          'Voici ma salle de classe. Il y a quarante élèves. J\'ai un cartable, deux stylos et une règle.'),
   REDAC('My classroom', 'Écris 4 à 5 phrases pour présenter ta salle de classe : combien d\'élèves, ce qu\'il y a dedans, ce que tu as dans ton cartable.',
         ['There is / There are', 'pupils', 'desks', 'blackboard', 'I have got'],
         'My classroom is big. There are fifty pupils and twenty-five desks. There is a big blackboard. I have got a schoolbag, three pens and a ruler. I like my classroom.'),
  ]),
 dict(theme='At home', titre='At home — My family, my house, the kitchen',
  objectifs=['Présenter sa famille', 'Décrire sa maison', 'Nommer les objets de la cuisine'],
  resume='This is my father / my mother. I have got two brothers. There are three rooms in my house. In the kitchen there is a pot.',
  devoir='Dessine ton arbre généalogique et écris le nom de chaque personne en anglais (father, mother, sister…).',
  etapes=[
   E('Pour présenter ta famille : « This is my father » (voici mon père). Avec « have got », tu dis ce que tu as : « I have got two sisters ».',
     'This is my mother.', [('This is my father.', 'Voici mon père.'), ('I have got one brother.', 'J\'ai un frère.')]),
   V(('father', 'père', 'fâ-zeur'), ('mother', 'mère', 'ma-zeur'), ('brother', 'frère', 'bra-zeur'), ('sister', 'sœur', 'sis-teur'),
     ('grandmother', 'grand-mère', 'grand-ma-zeur'), ('uncle', 'oncle', 'an-keul'), ('bedroom', 'chambre', 'bèd-roum'), ('kitchen', 'cuisine', 'kit-chin')),
   E('Pour décrire la maison : « There is » + un seul objet, « There are » + plusieurs. Exemple : « There is a kitchen. There are two bedrooms. »',
     'There are three rooms in my house.', [('There is a big yard.', 'Il y a une grande cour.'), ('There are two bedrooms.', 'Il y a deux chambres.')]),
   D(('prof', 'Kevin, tell me about your family.', 'Kevin, parle-moi de ta famille.'),
     ('eleve', 'I have got a father, a mother and two sisters.', 'J\'ai un père, une mère et deux sœurs.'),
     ('prof', 'What is your father\'s job?', 'Quel est le métier de ton père ?'),
     ('eleve', 'He is a driver.', 'Il est chauffeur.'),
     ('prof', 'And where do you live?', 'Et où habites-tu ?'),
     ('eleve', 'I live in Yopougon, in a small house.', 'J\'habite à Yopougon, dans une petite maison.')),
   Q('« There ___ two bedrooms in my house. »', ['is', 'are', 'am'], 1, 'Deux chambres = pluriel → there are.'),
   Q('La sœur de ta mère est ta…', ['aunt', 'uncle', 'cousin'], 0, 'aunt = tante ; uncle = oncle.'),
   O('My mother is in the kitchen', 'Ma mère est dans la cuisine'),
   T('J\'ai un frère et deux sœurs.', 'I have got one brother and two sisters.', 'I have one brother and two sisters.', 'I\'ve got one brother and two sisters.', 'I have a brother and two sisters.'),
   L('My grandmother lives in the village.', ['Ma grand-mère habite au village.', 'Mon grand-père travaille en ville.', 'Ma tante cuisine.'], 0),
   R('This is my family. I love my mother and my father.', 'Voici ma famille. J\'aime ma mère et mon père.'),
   DICTEE('My name is Fanta. I live with my parents. We have got a small house with two bedrooms and a kitchen.',
          'Je m\'appelle Fanta. J\'habite avec mes parents. Nous avons une petite maison avec deux chambres et une cuisine.'),
   REDAC('My family', 'Présente ta famille en 5 phrases : le nom de chaque personne, son âge ou son métier, et où vous habitez.',
         ['This is', 'He is / She is', 'I have got', 'years old', 'We live in'],
         'My name is Koffi. I am eleven years old. I have got a father, a mother and one sister. My father is a teacher and my mother is a trader. We live in Bouaké.'),
  ]),
 dict(theme='Time and date', titre='Time and date — The date, the time, the timetable',
  objectifs=['Dire la date', 'Dire l\'heure', 'Lire un emploi du temps'],
  resume='What day is it today? — It\'s Monday. What time is it? — It\'s eight o\'clock. We have English on Tuesday.',
  devoir='Recopie ton emploi du temps de la semaine en anglais (jours + matières).',
  etapes=[
   E('Les jours de la semaine s\'écrivent avec une MAJUSCULE en anglais : Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.',
     'Today is Monday.', [('What day is it today?', 'Quel jour sommes-nous ?'), ('It\'s Friday.', 'C\'est vendredi.')]),
   V(('Monday', 'lundi', 'man-dé'), ('Tuesday', 'mardi', 'tious-dé'), ('Wednesday', 'mercredi', 'ouènz-dé'), ('Thursday', 'jeudi', 'zeurz-dé'),
     ('o\'clock', 'heure(s) pile', 'o-klok'), ('half past', 'et demie', 'haf past'), ('a timetable', 'un emploi du temps', 'è taïm-téï-beul'), ('a subject', 'une matière', 'è sab-djèkt')),
   E('Pour l\'heure : « It\'s seven o\'clock » = il est 7 h. « Half past seven » = 7 h 30. « Quarter past seven » = 7 h 15.',
     'It\'s half past seven.', [('It\'s eight o\'clock.', 'Il est huit heures.'), ('It\'s quarter past ten.', 'Il est dix heures et quart.')]),
   D(('prof', 'What time is it, Aya?', 'Quelle heure est-il, Aya ?'),
     ('eleve', 'It\'s ten o\'clock.', 'Il est dix heures.'),
     ('prof', 'What subject have we got now?', 'Quelle matière avons-nous maintenant ?'),
     ('eleve', 'We have got Maths.', 'Nous avons maths.'),
     ('prof', 'And when do we have English?', 'Et quand avons-nous anglais ?'),
     ('eleve', 'On Tuesday and Thursday.', 'Le mardi et le jeudi.')),
   Q('Comment écrit-on « mercredi » ?', ['wednesday', 'Wednesday', 'Wensday'], 1, 'Majuscule et un « d » muet : Wednesday.'),
   Q('« Half past eight » =', ['8 h 30', '8 h 15', '7 h 30'], 0, 'half past = et demie.'),
   O('We have English on Monday', 'Nous avons anglais le lundi'),
   T('Il est neuf heures.', 'It\'s nine o\'clock.', 'It is nine o\'clock.', 'It\'s nine.'),
   L('School starts at half past seven.', ['L\'école commence à 7 h 30.', 'L\'école finit à 7 h.', 'Le cours dure une heure.'], 0),
   R('Today is Monday. It\'s eight o\'clock.', 'Aujourd\'hui c\'est lundi. Il est huit heures.'),
   DICTEE('Today is Wednesday. School starts at half past seven. We have English at ten o\'clock.',
          'Aujourd\'hui c\'est mercredi. L\'école commence à sept heures et demie. Nous avons anglais à dix heures.'),
   REDAC('My school day', 'Raconte ta journée d\'école en 5 phrases : l\'heure où tu te lèves, où l\'école commence, tes matières, l\'heure où tu rentres.',
         ['I get up at', 'School starts at', 'We have', 'o\'clock', 'I go home at'],
         'I get up at six o\'clock. School starts at half past seven. On Monday we have English, Maths and French. I eat at twelve o\'clock. I go home at five o\'clock.'),
  ]),
 dict(theme='Jobs and occupations', titre='Jobs — Jobs and occupations, tools, workplaces',
  objectifs=['Nommer les métiers', 'Dire où travaille quelqu\'un', 'Dire avec quel outil'],
  resume='He is a doctor. He works in a hospital. A farmer works in a field with a machete.',
  devoir='Interroge 3 personnes de ta famille sur leur métier et écris : « My uncle is a … He works in a … ».',
  etapes=[
   E('Pour un métier, on met toujours « a » ou « an » : « She is a nurse » (elle est infirmière), « He is an engineer ».',
     'She is a teacher.', [('He is a farmer.', 'Il est cultivateur.'), ('She is a nurse.', 'Elle est infirmière.')]),
   V(('a doctor', 'un médecin', 'è dok-teur'), ('a nurse', 'un(e) infirmier(e)', 'è neurss'), ('a farmer', 'un cultivateur', 'è far-meur'), ('a trader', 'un(e) commerçant(e)', 'è tréï-deur'),
     ('a tailor', 'un couturier', 'è téï-leur'), ('a driver', 'un chauffeur', 'è draï-veur'), ('a hospital', 'un hôpital', 'è hos-pi-tal'), ('a field', 'un champ', 'è fild')),
   E('Pour dire où quelqu\'un travaille : « He works in a hospital ». Attention au -s : he works, she works.',
     'She works at the market.', [('A teacher works in a school.', 'Un enseignant travaille dans une école.'), ('A farmer works in a field.', 'Un cultivateur travaille dans un champ.')]),
   D(('prof', 'What does your mother do?', 'Que fait ta mère ?'),
     ('eleve', 'She is a trader.', 'Elle est commerçante.'),
     ('prof', 'Where does she work?', 'Où travaille-t-elle ?'),
     ('eleve', 'She works at Adjamé market.', 'Elle travaille au marché d\'Adjamé.'),
     ('prof', 'And what do you want to be?', 'Et toi, que veux-tu devenir ?'),
     ('eleve', 'I want to be a doctor.', 'Je veux devenir médecin.')),
   Q('« She ___ in a hospital. »', ['work', 'works', 'working'], 1, 'she → works (avec -s).'),
   Q('Un « tailor » utilise…', ['a sewing machine', 'a machete', 'a car'], 0, 'Le couturier utilise une machine à coudre.'),
   O('My father is a farmer', 'Mon père est cultivateur'),
   T('Elle est infirmière.', 'She is a nurse.', 'She\'s a nurse.'),
   L('He works in a garage.', ['Il travaille dans un garage.', 'Il travaille dans un champ.', 'Il est au marché.'], 0),
   R('I want to be a teacher.', 'Je veux devenir enseignant.'),
   DICTEE('My uncle is a farmer. He works in a field. He grows cocoa and coffee.',
          'Mon oncle est cultivateur. Il travaille dans un champ. Il cultive le cacao et le café.'),
   REDAC('My dream job', 'Écris 5 phrases sur le métier que tu veux faire plus tard : le métier, où on travaille, ce qu\'on fait, pourquoi tu l\'aimes.',
         ['I want to be', 'works in', 'helps', 'because', 'I like'],
         'I want to be a doctor. A doctor works in a hospital. He helps sick people. I like this job because I want to help my country. I must work hard at school.'),
  ]),
 dict(theme='Clothes and colours', titre='Clothes and colours — Clothes, colours, buying clothes',
  objectifs=['Nommer les vêtements', 'Dire les couleurs', 'Acheter un vêtement'],
  resume='I am wearing a blue shirt. How much is this dress? — It\'s five thousand francs.',
  devoir='Décris en anglais ce que tu portes aujourd\'hui : « I am wearing… ».',
  etapes=[
   E('En anglais, la couleur se place AVANT le vêtement : « a red dress » (une robe rouge), « blue trousers » (un pantalon bleu).',
     'a red dress', [('a white shirt', 'une chemise blanche'), ('black shoes', 'des chaussures noires')]),
   V(('a shirt', 'une chemise', 'è cheurt'), ('a dress', 'une robe', 'è drèss'), ('trousers', 'un pantalon', 'traou-zeurz'), ('shoes', 'des chaussures', 'chouz'),
     ('a uniform', 'un uniforme', 'è you-ni-form'), ('red', 'rouge', 'rèd'), ('blue', 'bleu', 'blou'), ('green', 'vert', 'grin')),
   E('Pour acheter : « How much is this shirt? » (combien coûte cette chemise ?). « Can I try it on? » (je peux l\'essayer ?).',
     'How much is it?', [('How much is this dress?', 'Combien coûte cette robe ?'), ('It\'s too expensive!', 'C\'est trop cher !')]),
   D(('autre', 'Good morning! Can I help you?', 'Bonjour ! Je peux vous aider ?'),
     ('eleve', 'Yes, please. I want a white shirt for school.', 'Oui, s\'il vous plaît. Je veux une chemise blanche pour l\'école.'),
     ('autre', 'Here it is. It\'s four thousand francs.', 'La voici. C\'est quatre mille francs.'),
     ('eleve', 'Can I try it on?', 'Je peux l\'essayer ?'),
     ('autre', 'Of course!', 'Bien sûr !'),
     ('eleve', 'It\'s perfect. I\'ll take it.', 'Elle est parfaite. Je la prends.')),
   Q('Comment dit-on « une robe verte » ?', ['a dress green', 'a green dress', 'a greens dress'], 1, 'La couleur avant le nom, et jamais de -s.'),
   Q('« How much is it? » veut dire…', ['Combien ça coûte ?', 'Quelle taille ?', 'C\'est à qui ?'], 0, 'How much = combien (prix).'),
   O('I am wearing a blue uniform', 'Je porte un uniforme bleu'),
   T('Je veux des chaussures noires.', 'I want black shoes.', 'I want some black shoes.'),
   L('This dress is too expensive.', ['Cette robe est trop chère.', 'Cette robe est trop grande.', 'Cette robe est jolie.'], 0),
   R('How much is this shirt, please?', 'Combien coûte cette chemise, s\'il vous plaît ?'),
   DICTEE('At school, we wear a uniform. The boys wear a blue shirt and the girls wear a blue dress.',
          'À l\'école, nous portons un uniforme. Les garçons portent une chemise bleue et les filles une robe bleue.'),
   REDAC('Going to the market', 'Écris un petit dialogue (6 répliques) entre toi et un vendeur de vêtements au marché.',
         ['Can I help you?', 'I want', 'How much is', 'francs', 'Can I try it on?'],
         'Seller: Good morning! Can I help you? — Me: Yes, I want a red dress. — Seller: Here it is. — Me: How much is it? — Seller: It\'s six thousand francs. — Me: OK, I\'ll take it. Thank you!'),
  ]),
 dict(theme='Food and drinks', titre='Food and drinks — Meals, fruit and vegetables, recipes',
  objectifs=['Nommer les repas et les boissons', 'Dire ce qu\'on aime manger', 'Lire une recette simple'],
  resume='For breakfast I eat bread. I like attiéké with fish. I don\'t like okra. Wash, cut, cook.',
  devoir='Écris ton plat préféré et 4 ingrédients en anglais.',
  etapes=[
   E('Les 3 repas : breakfast (petit-déjeuner), lunch (déjeuner), dinner (dîner). Pour dire ce que tu aimes : « I like… », et ce que tu n\'aimes pas : « I don\'t like… ».',
     'I like rice.', [('I like fish.', 'J\'aime le poisson.'), ('I don\'t like okra.', 'Je n\'aime pas le gombo.')]),
   V(('breakfast', 'petit-déjeuner', 'brèk-fast'), ('lunch', 'déjeuner', 'lanch'), ('dinner', 'dîner', 'di-neur'), ('rice', 'riz', 'raïss'),
     ('fish', 'poisson', 'fich'), ('a mango', 'une mangue', 'è man-go'), ('a tomato', 'une tomate', 'è to-mâ-to'), ('water', 'eau', 'oua-teur')),
   E('Dans une recette, on donne des ordres avec l\'impératif : on commence directement par le verbe. « Wash the tomatoes. Cut the onions. Cook for twenty minutes. »',
     'Wash the tomatoes.', [('Cut the onions.', 'Coupe les oignons.'), ('Add some salt.', 'Ajoute du sel.')]),
   D(('prof', 'What do you eat for breakfast?', 'Que manges-tu au petit-déjeuner ?'),
     ('eleve', 'I eat bread and I drink tea.', 'Je mange du pain et je bois du thé.'),
     ('prof', 'What is your favourite food?', 'Quel est ton plat préféré ?'),
     ('eleve', 'I love attiéké with grilled fish!', 'J\'adore l\'attiéké avec du poisson braisé !'),
     ('prof', 'Me too! And do you like vegetables?', 'Moi aussi ! Et tu aimes les légumes ?'),
     ('eleve', 'Yes, I like tomatoes and carrots.', 'Oui, j\'aime les tomates et les carottes.')),
   Q('Le repas du soir s\'appelle…', ['breakfast', 'lunch', 'dinner'], 2, 'dinner = dîner.'),
   Q('« I ___ like okra. »', ['don\'t', 'doesn\'t', 'not'], 0, 'Avec I : don\'t.'),
   O('I eat rice for lunch', 'Je mange du riz au déjeuner'),
   T('J\'aime les mangues.', 'I like mangoes.', 'I love mangoes.'),
   L('Cut the onions and add some salt.', ['Coupe les oignons et ajoute du sel.', 'Lave les tomates.', 'Fais cuire le riz.'], 0),
   R('My favourite food is attiéké with fish.', 'Mon plat préféré est l\'attiéké avec du poisson.'),
   DICTEE('For lunch, my mother cooks rice with peanut sauce. I drink water. I like mangoes and bananas.',
          'Au déjeuner, ma mère prépare du riz avec de la sauce arachide. Je bois de l\'eau. J\'aime les mangues et les bananes.'),
   REDAC('My favourite meal', 'Décris ton repas préféré en 5 phrases : ce que c\'est, les ingrédients, qui le prépare, quand tu le manges.',
         ['My favourite meal is', 'It is made with', 'cooks', 'I eat it', 'delicious'],
         'My favourite meal is foutou with seed sauce. It is made with plantain, cassava and palm nuts. My grandmother cooks it on Sunday. I eat it with my family. It is delicious!'),
  ]),
 dict(theme='Health and environment', titre='Health — The body, hygiene, water and diseases',
  objectifs=['Nommer les parties du corps', 'Donner des conseils d\'hygiène', 'Parler de l\'eau et des maladies'],
  resume='I have got a headache. Wash your hands before eating. Drink clean water. Malaria is a common disease.',
  devoir='Écris 5 règles d\'hygiène en anglais pour ta classe.',
  etapes=[
   E('Pour dire où on a mal : « I have got a headache » (j\'ai mal à la tête), « I have got a stomach ache » (j\'ai mal au ventre).',
     'I have got a headache.', [('My leg hurts.', 'J\'ai mal à la jambe.'), ('I am sick.', 'Je suis malade.')]),
   V(('the head', 'la tête', 'ze hèd'), ('the hand', 'la main', 'ze hand'), ('the teeth', 'les dents', 'ze tiz'), ('the stomach', 'le ventre', 'ze sta-mak'),
     ('soap', 'savon', 'sôp'), ('clean water', 'eau propre', 'klin oua-teur'), ('malaria', 'paludisme', 'ma-lè-ria'), ('a mosquito', 'un moustique', 'è mos-ki-to')),
   E('Pour donner un conseil, on utilise l\'impératif ou « You must » : « Wash your hands with soap. » « You must sleep under a mosquito net. »',
     'Wash your hands with soap.', [('Brush your teeth every day.', 'Brosse-toi les dents tous les jours.'), ('Don\'t drink dirty water.', 'Ne bois pas d\'eau sale.')]),
   D(('prof', 'What\'s wrong, Moussa?', 'Qu\'est-ce qui ne va pas, Moussa ?'),
     ('eleve', 'I have got a fever and a headache.', 'J\'ai de la fièvre et mal à la tête.'),
     ('prof', 'Maybe it\'s malaria. You must go to the hospital.', 'C\'est peut-être le paludisme. Tu dois aller à l\'hôpital.'),
     ('eleve', 'OK. How can I avoid malaria?', 'D\'accord. Comment éviter le paludisme ?'),
     ('prof', 'Sleep under a mosquito net and keep your yard clean.', 'Dors sous une moustiquaire et garde ta cour propre.')),
   Q('« Brush your ___ every morning. »', ['tooths', 'teeth', 'teeths'], 1, 'tooth → teeth (pluriel irrégulier).'),
   Q('Le paludisme est transmis par…', ['a mosquito', 'a dog', 'a fish'], 0, 'Le moustique transmet le paludisme (malaria).'),
   O('Wash your hands before eating', 'Lave-toi les mains avant de manger'),
   T('J\'ai mal au ventre.', 'I have got a stomach ache.', 'I have a stomach ache.', 'I\'ve got a stomach ache.', 'My stomach hurts.'),
   L('Don\'t drink dirty water.', ['Ne bois pas d\'eau sale.', 'Bois beaucoup d\'eau.', 'Lave l\'eau.'], 0),
   R('You must sleep under a mosquito net.', 'Tu dois dormir sous une moustiquaire.'),
   DICTEE('Malaria is a common disease. Mosquitoes carry it. Sleep under a mosquito net and drink clean water.',
          'Le paludisme est une maladie fréquente. Les moustiques le transmettent. Dors sous une moustiquaire et bois de l\'eau propre.'),
   REDAC('A clean school', 'Écris 5 conseils pour garder l\'école propre et éviter les maladies.',
         ['You must', 'Don\'t', 'Wash', 'rubbish', 'clean'],
         'Wash your hands with soap. Don\'t throw rubbish on the ground. You must clean the classroom every day. Drink clean water. Keep the toilets clean.'),
  ]),
 dict(theme='Sports and games', titre='Sports and games — Sport, the CAN, traditional games',
  objectifs=['Parler de son sport préféré', 'Parler de la CAN', 'Expliquer un jeu traditionnel'],
  resume='I can play football. My favourite sport is basketball. Côte d\'Ivoire won the CAN in 2024. Awalé is a traditional game.',
  devoir='Explique en 3 phrases anglaises les règles d\'un jeu que tu joues dans ta cour.',
  etapes=[
   E('Avec « can », on dit ce qu\'on sait faire : « I can swim » (je sais nager), « I can\'t run fast » (je ne cours pas vite). Après can, le verbe ne change jamais.',
     'I can play football.', [('She can run fast.', 'Elle court vite.'), ('I can\'t swim.', 'Je ne sais pas nager.')]),
   V(('football', 'football', 'fout-bol'), ('basketball', 'basket', 'bas-kèt-bol'), ('a team', 'une équipe', 'è tim'), ('a match', 'un match', 'è match'),
     ('to win', 'gagner', 'tou ouin'), ('to lose', 'perdre', 'tou louz'), ('a player', 'un joueur', 'è pléï-eur'), ('a cup', 'une coupe', 'è kap')),
   E('Pour parler d\'un grand événement passé : « Côte d\'Ivoire won the CAN in 2024 » (la Côte d\'Ivoire a gagné la CAN en 2024). « won » est le passé de « win ».',
     'Côte d\'Ivoire won the CAN.', [('The Elephants won the cup.', 'Les Éléphants ont gagné la coupe.'), ('Everybody was happy.', 'Tout le monde était content.')]),
   D(('prof', 'What is your favourite sport?', 'Quel est ton sport préféré ?'),
     ('eleve', 'Football! I play every Saturday.', 'Le foot ! Je joue tous les samedis.'),
     ('prof', 'Did you watch the CAN in 2024?', 'Tu as regardé la CAN en 2024 ?'),
     ('eleve', 'Yes! Côte d\'Ivoire won the cup!', 'Oui ! La Côte d\'Ivoire a gagné la coupe !'),
     ('prof', 'Do you know any traditional games?', 'Tu connais des jeux traditionnels ?'),
     ('eleve', 'Yes, I can play awalé with my grandfather.', 'Oui, je sais jouer à l\'awalé avec mon grand-père.')),
   Q('« She can ___ very fast. »', ['runs', 'run', 'running'], 1, 'Après can : verbe simple, sans -s.'),
   Q('Le passé de « win » est…', ['winned', 'won', 'wan'], 1, 'win → won (verbe irrégulier).'),
   O('My favourite sport is basketball', 'Mon sport préféré est le basket'),
   T('Je sais jouer au football.', 'I can play football.'),
   L('Our team won the match.', ['Notre équipe a gagné le match.', 'Notre équipe a perdu.', 'Le match est demain.'], 0),
   R('Sport is good for our health.', 'Le sport est bon pour notre santé.'),
   DICTEE('Sport is good for our health. I play football with my friends every Saturday. We love the Elephants.',
          'Le sport est bon pour notre santé. Je joue au foot avec mes amis tous les samedis. Nous aimons les Éléphants.'),
   REDAC('My favourite sport', 'Écris 5 phrases sur ton sport ou ton jeu préféré : ce que c\'est, avec qui tu joues, quand, et pourquoi tu l\'aimes.',
         ['My favourite sport is', 'I play with', 'every', 'I can', 'because'],
         'My favourite sport is football. I play with my friends every Saturday afternoon. I can run fast and I can score goals. I like football because it is fun. My favourite player is from Côte d\'Ivoire.'),
 ]),
]


def main():
    d = os.path.join(ICI, '6e')
    os.makedirs(d, exist_ok=True)
    for i, l in enumerate(LECONS, start=1):
        doc = {'id': 'en-ci-6e-l%02d' % i, 'langue': 'en', 'classe': '6e', 'lecon': i, **l}
        json.dump(doc, open(os.path.join(d, 'l%02d.json' % i), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump({'classe': '6e', 'lecons': [{'n': i, 'theme': l['theme'], 'titre': l['titre']} for i, l in enumerate(LECONS, 1)]},
              open(os.path.join(d, 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(LECONS), 'leçons de 6e')


if __name__ == '__main__':
    main()
