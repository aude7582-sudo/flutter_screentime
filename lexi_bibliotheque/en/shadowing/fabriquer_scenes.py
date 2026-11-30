"""Scènes de Shadowing (anglais) jouées par les profs de Léxi.
Chaque scène : 2 personnages, des répliques [qui, anglais, français].
Lance : python3 fabriquer_scenes.py → scenes.json
"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))


def sc(titre, emoji, a, b, lignes):
    return {'titre': titre, 'emoji': emoji, 'profs': [a, b],
            'lignes': [{'qui': q, 'en': e, 'fr': f} for q, e, f in lignes]}


NIVEAUX = [
 ('facile', 'Facile', [
  sc('Nice to meet you', '👋', 'kenza', 'kevin', [
   ('kevin', 'Hi! My name is Kevin. What\'s your name?', 'Salut ! Je m\'appelle Kevin. Comment tu t\'appelles ?'),
   ('kenza', 'Hello Kevin! I\'m Kenza. Nice to meet you.', 'Bonjour Kevin ! Je suis Kenza. Enchantée.'),
   ('kevin', 'Nice to meet you too. Where are you from?', 'Enchanté aussi. Tu viens d\'où ?'),
   ('kenza', 'I\'m from Abidjan. And you?', 'Je viens d\'Abidjan. Et toi ?'),
   ('kevin', 'I\'m from Bouaké. How old are you?', 'Je viens de Bouaké. Tu as quel âge ?'),
   ('kenza', 'I\'m eighteen. I\'m a student.', 'J\'ai dix-huit ans. Je suis étudiante.'),
   ('kevin', 'Me too! See you tomorrow, Kenza.', 'Moi aussi ! À demain, Kenza.'),
   ('kenza', 'See you tomorrow!', 'À demain !'),
  ]),
  sc('At the market', '🛒', 'kenza', 'kevin', [
   ('kenza', 'Good morning! How much are the mangoes?', 'Bonjour ! Combien coûtent les mangues ?'),
   ('kevin', 'They are five hundred francs for three.', 'Elles sont à cinq cents francs les trois.'),
   ('kenza', 'Okay. I\'d like six mangoes, please.', 'D\'accord. Je voudrais six mangues, s\'il vous plaît.'),
   ('kevin', 'Here you are. Anything else?', 'Voilà. Autre chose ?'),
   ('kenza', 'Yes, some bananas, please.', 'Oui, des bananes, s\'il vous plaît.'),
   ('kevin', 'That\'s one thousand five hundred francs.', 'Ça fait mille cinq cents francs.'),
   ('kenza', 'Here you go. Thank you very much!', 'Tenez. Merci beaucoup !'),
   ('kevin', 'You\'re welcome. Have a nice day!', 'De rien. Bonne journée !'),
  ]),
  sc('My family', '👨‍👩‍👧', 'lexi', 'koko', [
   ('koko', 'Léxi, do you have brothers and sisters?', 'Léxi, tu as des frères et sœurs ?'),
   ('lexi', 'Yes! I have two sisters and one brother.', 'Oui ! J\'ai deux sœurs et un frère.'),
   ('koko', 'Wow! What\'s your brother\'s name?', 'Waouh ! Comment s\'appelle ton frère ?'),
   ('lexi', 'His name is Max. He is very funny.', 'Il s\'appelle Max. Il est très drôle.'),
   ('koko', 'And your mother? What does she do?', 'Et ta mère ? Que fait-elle ?'),
   ('lexi', 'She is a teacher. She loves books.', 'Elle est enseignante. Elle adore les livres.'),
   ('koko', 'I love books too!', 'J\'adore les livres aussi !'),
  ]),
  sc('What time is it?', '⏰', 'lexi', 'koko', [
   ('lexi', 'Koko, what time is it?', 'Koko, quelle heure est-il ?'),
   ('koko', 'It\'s seven o\'clock.', 'Il est sept heures.'),
   ('lexi', 'Oh no! I\'m late for school!', 'Oh non ! Je suis en retard pour l\'école !'),
   ('koko', 'Hurry up! Take your bag.', 'Dépêche-toi ! Prends ton sac.'),
   ('lexi', 'Where is my phone?', 'Où est mon téléphone ?'),
   ('koko', 'It\'s on the table.', 'Il est sur la table.'),
   ('lexi', 'Thanks, Koko! Bye!', 'Merci, Koko ! Au revoir !'),
  ]),
 ]),
 ('intermediaire', 'Intermédiaire', [
  sc('On the phone', '📞', 'zeynab', 'abdul', [
   ('abdul', 'Hello, can I speak to Zeynab, please?', 'Allô, puis-je parler à Zeynab, s\'il vous plaît ?'),
   ('zeynab', 'Speaking! Who\'s calling?', 'C\'est moi ! Qui est à l\'appareil ?'),
   ('abdul', 'It\'s Abdul. Are you free this Saturday?', 'C\'est Abdul. Tu es libre ce samedi ?'),
   ('zeynab', 'I think so. Why?', 'Je crois que oui. Pourquoi ?'),
   ('abdul', 'We\'re going to the beach in Grand-Bassam. Would you like to come?', 'On va à la plage à Grand-Bassam. Tu veux venir ?'),
   ('zeynab', 'I\'d love to! What time are you leaving?', 'Avec plaisir ! Vous partez à quelle heure ?'),
   ('abdul', 'At nine in the morning. I\'ll pick you up.', 'À neuf heures du matin. Je passe te chercher.'),
   ('zeynab', 'Perfect. See you on Saturday!', 'Parfait. À samedi !'),
  ]),
  sc('At the restaurant', '🍽️', 'zeynab', 'doudou', [
   ('doudou', 'Good evening! Are you ready to order?', 'Bonsoir ! Vous êtes prête à commander ?'),
   ('zeynab', 'Yes. I\'d like the grilled fish with attiéké, please.', 'Oui. Je voudrais le poisson braisé avec de l\'attiéké, s\'il vous plaît.'),
   ('doudou', 'Good choice. And to drink?', 'Bon choix. Et comme boisson ?'),
   ('zeynab', 'A glass of bissap juice, please.', 'Un verre de jus de bissap, s\'il vous plaît.'),
   ('doudou', 'Would you like a dessert?', 'Vous voulez un dessert ?'),
   ('zeynab', 'No, thank you. Can I have the bill, please?', 'Non, merci. Je peux avoir l\'addition, s\'il vous plaît ?'),
   ('doudou', 'Of course. You can pay by mobile money.', 'Bien sûr. Vous pouvez payer par mobile money.'),
  ]),
  sc('Last weekend', '🎉', 'zeynab', 'abdul', [
   ('zeynab', 'What did you do last weekend?', 'Qu\'est-ce que tu as fait le week-end dernier ?'),
   ('abdul', 'I went to my cousin\'s wedding. It was amazing!', 'Je suis allé au mariage de mon cousin. C\'était génial !'),
   ('zeynab', 'Really? Did you dance a lot?', 'Vraiment ? Tu as beaucoup dansé ?'),
   ('abdul', 'All night! And you?', 'Toute la nuit ! Et toi ?'),
   ('zeynab', 'I stayed at home and watched a series.', 'Je suis restée à la maison et j\'ai regardé une série.'),
   ('abdul', 'Was it good?', 'C\'était bien ?'),
   ('zeynab', 'Yes, but I was tired on Monday!', 'Oui, mais j\'étais fatiguée lundi !'),
  ]),
  sc('Asking the way', '🗺️', 'abdul', 'doudou', [
   ('abdul', 'Excuse me, how do I get to the post office?', 'Excusez-moi, comment aller à la poste ?'),
   ('doudou', 'Go straight on and turn left at the roundabout.', 'Allez tout droit et tournez à gauche au rond-point.'),
   ('abdul', 'Is it far from here?', 'C\'est loin d\'ici ?'),
   ('doudou', 'No, it\'s about five minutes on foot.', 'Non, c\'est à environ cinq minutes à pied.'),
   ('abdul', 'Is it next to the bank?', 'C\'est à côté de la banque ?'),
   ('doudou', 'Yes, it\'s opposite the pharmacy.', 'Oui, c\'est en face de la pharmacie.'),
   ('abdul', 'Thank you so much!', 'Merci beaucoup !'),
  ]),
 ]),
 ('difficile', 'Difficile', [
  sc('Job interview', '💼', 'letty', 'narcisse', [
   ('narcisse', 'Good morning, Letty. Please, have a seat.', 'Bonjour Letty. Asseyez-vous, je vous en prie.'),
   ('letty', 'Thank you. I\'m very happy to be here.', 'Merci. Je suis très heureuse d\'être ici.'),
   ('narcisse', 'Could you tell me a little about yourself?', 'Pourriez-vous me parler un peu de vous ?'),
   ('letty', 'I\'ve been working in marketing for three years.', 'Je travaille dans le marketing depuis trois ans.'),
   ('narcisse', 'Why do you want to join our company?', 'Pourquoi voulez-vous rejoindre notre entreprise ?'),
   ('letty', 'Because I admire your projects, and I\'d like to grow with your team.', 'Parce que j\'admire vos projets et j\'aimerais évoluer avec votre équipe.'),
   ('narcisse', 'What would you say is your greatest strength?', 'Quelle serait votre plus grande qualité ?'),
   ('letty', 'I\'m organised, and I never give up.', 'Je suis organisée et je n\'abandonne jamais.'),
   ('narcisse', 'Great. We\'ll let you know by Friday.', 'Très bien. Nous vous répondrons d\'ici vendredi.'),
  ]),
  sc('A travel problem', '✈️', 'letty', 'narcisse', [
   ('letty', 'Excuse me, my flight to Accra has been cancelled.', 'Excusez-moi, mon vol pour Accra a été annulé.'),
   ('narcisse', 'I\'m sorry about that. Let me check the next flight.', 'J\'en suis désolé. Laissez-moi vérifier le prochain vol.'),
   ('letty', 'I have an important meeting tomorrow morning.', 'J\'ai une réunion importante demain matin.'),
   ('narcisse', 'There\'s a flight at eleven tonight. Would that suit you?', 'Il y a un vol à vingt-trois heures. Cela vous conviendrait ?'),
   ('letty', 'Yes, that would be perfect. What about my luggage?', 'Oui, ce serait parfait. Et mes bagages ?'),
   ('narcisse', 'It will be transferred automatically.', 'Ils seront transférés automatiquement.'),
   ('letty', 'Thank you for your help.', 'Merci pour votre aide.'),
  ]),
  sc('Giving your opinion', '💬', 'letty', 'narcisse', [
   ('narcisse', 'Do you think students should use phones at school?', 'Tu penses que les élèves devraient utiliser leur téléphone à l\'école ?'),
   ('letty', 'In my opinion, phones can be useful for learning.', 'À mon avis, les téléphones peuvent être utiles pour apprendre.'),
   ('narcisse', 'I see your point, but they can also be a distraction.', 'Je comprends, mais ils peuvent aussi distraire.'),
   ('letty', 'That\'s true. Maybe we need clear rules.', 'C\'est vrai. Il faut peut-être des règles claires.'),
   ('narcisse', 'I agree. For example, no social media during lessons.', 'Je suis d\'accord. Par exemple, pas de réseaux sociaux en cours.'),
   ('letty', 'Exactly. Apps like Léxi could help!', 'Exactement. Des applis comme Léxi pourraient aider !'),
  ]),
  sc('When I was a child', '🧒', 'letty', 'narcisse', [
   ('letty', 'When I was a child, I used to climb mango trees.', 'Quand j\'étais enfant, je grimpais aux manguiers.'),
   ('narcisse', 'Really? I used to play football in the street every evening.', 'Vraiment ? Moi, je jouais au foot dans la rue tous les soirs.'),
   ('letty', 'Did your parents let you stay out late?', 'Tes parents te laissaient rentrer tard ?'),
   ('narcisse', 'No! My mother always called me before it got dark.', 'Non ! Ma mère m\'appelait toujours avant la nuit.'),
   ('letty', 'Mine too. Those were good times.', 'La mienne aussi. C\'était le bon temps.'),
   ('narcisse', 'If I could go back, I would do it all again.', 'Si je pouvais revenir en arrière, je referais tout.'),
  ]),
 ]),
 ('expert', 'Expert', [
  sc('The negotiation', '🤝', 'malika', 'malik', [
   ('malik', 'Thank you for coming. Shall we get straight to the point?', 'Merci d\'être venue. On va droit au but ?'),
   ('malika', 'Please. We\'re interested in your offer, but the price is a little high.', 'Je vous en prie. Votre offre nous intéresse, mais le prix est un peu élevé.'),
   ('malik', 'I understand. What figure did you have in mind?', 'Je comprends. Quel montant aviez-vous en tête ?'),
   ('malika', 'If you could lower it by ten percent, we would sign today.', 'Si vous pouviez le baisser de dix pour cent, nous signerions aujourd\'hui.'),
   ('malik', 'Ten percent is a lot. How about seven, with faster delivery?', 'Dix pour cent, c\'est beaucoup. Que diriez-vous de sept, avec une livraison plus rapide ?'),
   ('malika', 'That sounds reasonable. Let\'s meet halfway at eight.', 'Cela semble raisonnable. Coupons la poire en deux : huit.'),
   ('malik', 'Deal. I\'ll have the contract ready by this afternoon.', 'Marché conclu. Le contrat sera prêt cet après-midi.'),
  ]),
  sc('Public speaking', '🎤', 'karine', 'sagesse', [
   ('sagesse', 'Karine, you look nervous. Is it your speech?', 'Karine, tu as l\'air nerveuse. C\'est ton discours ?'),
   ('karine', 'Yes. Never have I spoken in front of so many people.', 'Oui. Jamais je n\'ai parlé devant autant de monde.'),
   ('sagesse', 'Remember: the audience wants you to succeed.', 'Souviens-toi : le public veut que tu réussisses.'),
   ('karine', 'What if I forget what I have to say?', 'Et si j\'oublie ce que je dois dire ?'),
   ('sagesse', 'Then pause, breathe, and look at your notes. Silence is powerful.', 'Alors fais une pause, respire et regarde tes notes. Le silence est puissant.'),
   ('karine', 'You\'re right. What really matters is the message.', 'Tu as raison. Ce qui compte vraiment, c\'est le message.'),
   ('sagesse', 'Exactly. Now go and make them remember you.', 'Exactement. Maintenant va, et marque-les.'),
  ]),
  sc('A difficult decision', '🤔', 'malika', 'malik', [
   ('malika', 'I\'ve been offered a job in London, but I\'m not sure I should take it.', 'On m\'a proposé un poste à Londres, mais je ne sais pas si je dois l\'accepter.'),
   ('malik', 'That\'s a great opportunity. What\'s holding you back?', 'C\'est une belle opportunité. Qu\'est-ce qui te retient ?'),
   ('malika', 'My family. Had I received it five years ago, I wouldn\'t have hesitated.', 'Ma famille. Si je l\'avais reçu il y a cinq ans, je n\'aurais pas hésité.'),
   ('malik', 'Granted, it\'s far. That said, you could come back often.', 'Certes, c\'est loin. Cela dit, tu pourrais revenir souvent.'),
   ('malika', 'True. And it would only be for two years.', 'C\'est vrai. Et ce ne serait que pour deux ans.'),
   ('malik', 'All things considered, I think you\'d regret saying no.', 'Tout bien considéré, je crois que tu regretterais de dire non.'),
  ]),
  sc('The news', '📰', 'karine', 'sagesse', [
   ('karine', 'Did you hear? It is said that the new bridge will open next month.', 'Tu as entendu ? On dit que le nouveau pont ouvrira le mois prochain.'),
   ('sagesse', 'I\'ll believe it when I see it. It was supposed to open last year.', 'J\'y croirai quand je le verrai. Il devait ouvrir l\'année dernière.'),
   ('karine', 'Apparently, the delays were caused by heavy rains.', 'Apparemment, les retards ont été causés par de fortes pluies.'),
   ('sagesse', 'That makes sense. Still, traffic in the city is a nightmare.', 'Ça se comprend. Mais la circulation en ville est un cauchemar.'),
   ('karine', 'Once it opens, it should cut travel time in half.', 'Une fois ouvert, il devrait diviser le temps de trajet par deux.'),
   ('sagesse', 'Let\'s hope so. Fingers crossed!', 'Espérons-le. Croisons les doigts !'),
  ]),
 ]),
]


def main():
    doc = {'langue': 'en', 'niveaux': [{'id': i, 'nom': n, 'scenes': s} for i, n, s in NIVEAUX]}
    json.dump(doc, open(os.path.join(ICI, 'scenes.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(sum(len(n[2]) for n in NIVEAUX), 'scènes,', sum(len(s['lignes']) for n in NIVEAUX for s in n[2]), 'répliques')


if __name__ == '__main__':
    main()
