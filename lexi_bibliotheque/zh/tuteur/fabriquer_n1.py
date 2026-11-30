"""Tuteur Léxi — MANDARIN (chinois simplifié), niveau 1 (Débutant, HSK 1 / A1).
Les champs 'en' contiennent la phrase en chinois (format commun des leçons).
Pour les exercices « remettre dans l'ordre », les mots sont séparés par des espaces.
Pour « traduire », on accepte les caractères OU le pinyin sans tons.
Lance : python3 fabriquer_n1.py → programme.json, n1/l01…l10.json, n1/examen.json
"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))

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

TITRES = [
 ('你好！Se présenter', '我叫…, 我是…', 'salutations, prénom'),
 ('你是哪国人？', 'phrase avec 是, la question 吗', 'pays et nationalités'),
 ('我的家', '的, 有 / 没有', 'la famille'),
 ('数字和时间', 'nombres, 几点？', 'l\'heure, les jours'),
 ('我的一天', 'ordre : qui + quand + quoi', 'la routine'),
 ('工作和学习', 'en / 在 (lieu)', 'métiers'),
 ('在市场', '多少钱？, 要', 'nourriture et prix'),
 ('我喜欢…', '喜欢, 会', 'goûts et loisirs'),
 ('现在', '在 + verbe (en train de)', 'ce qu\'on fait maintenant'),
 ('昨天', '了 (action finie)', 'raconter sa journée'),
]

PROGRAMME = {
 'langue': 'zh', 'nom': 'Mandarin', 'reference': 'HSK 1 / CECRL A1',
 'niveaux': [
  {'niveau': 1, 'nom': 'Débutant', 'cecrl': 'A1 (HSK 1)', 'profs': ['kenza', 'kevin', 'lexi', 'koko'],
   'langue_prof': 'En français, avec chaque mot chinois, son pinyin et sa traduction.',
   'lecons': [{'n': i + 1, 'titre': t, 'grammaire': g, 'theme': th} for i, (t, g, th) in enumerate(TITRES)]},
 ],
 'placement': {'regle': 'Pour commencer au niveau N (N>1), il faut réussir l\'examen du niveau N-1 (9/12).',
               'fichiers': {'2': 'n1/examen.json'}},
}

LECONS = [
 dict(objectifs=['Dire bonjour et au revoir', 'Dire son prénom'],
  resume='你好 nǐ hǎo = bonjour. 我叫 Awa wǒ jiào Awa = je m\'appelle Awa. 再见 zàijiàn = au revoir.',
  devoir='Dis à voix haute : 你好！我叫 … 。认识你很高兴！',
  etapes=[
   E('Bienvenue en chinois ! Le chinois s\'écrit avec des caractères. Sous chaque mot tu verras le pinyin (la prononciation en lettres). Le chinois a 4 tons : la voix monte, descend… écoute bien le prof ! Bonjour = 你好 (nǐ hǎo).',
     '你好！', [('你好！', 'Bonjour !'), ('再见！', 'Au revoir !'), ('谢谢！', 'Merci !')]),
   V(('你好', 'bonjour', 'nǐ hǎo'), ('再见', 'au revoir', 'zài jiàn'), ('谢谢', 'merci', 'xiè xie'), ('我', 'je, moi', 'wǒ'),
     ('你', 'tu, toi', 'nǐ'), ('叫', 's\'appeler', 'jiào'), ('什么', 'quoi', 'shén me'), ('名字', 'prénom, nom', 'míng zi')),
   E('Pour dire ton nom : 我叫 Awa (wǒ jiào Awa) = je m\'appelle Awa. Pour demander : 你叫什么名字？(nǐ jiào shénme míngzi ?) = comment t\'appelles-tu ? En chinois, le mot interrogatif reste à sa place, pas d\'inversion.',
     '我叫 Awa。', [('你叫什么名字？', 'Comment t\'appelles-tu ?'), ('我叫 Kevin。', 'Je m\'appelle Kevin.')]),
   D(('prof', '你好！我叫 Kenza。你叫什么名字？', 'Bonjour ! Je m\'appelle Kenza. Comment t\'appelles-tu ?'),
     ('eleve', '你好！我叫 Awa。', 'Bonjour ! Je m\'appelle Awa.'),
     ('prof', '认识你很高兴！', 'Ravie de te connaître !'),
     ('eleve', '我也很高兴。再见！', 'Moi aussi. Au revoir !')),
   Q('« 谢谢 » (xiè xie) veut dire…', ['bonjour', 'merci', 'au revoir'], 1, '谢谢 = merci.'),
   Q('« Je m\'appelle » se dit…', ['我是', '我叫', '你叫'], 1, '我叫 wǒ jiào.'),
   O('我 叫 Kevin', 'Je m\'appelle Kevin'),
   T('Bonjour !', '你好', 'ni hao', 'nihao'),
   L('再见！', ['Au revoir !', 'Merci !', 'Bonjour !'], 0),
   R('你好！我叫 Léxi。', 'Bonjour ! Je m\'appelle Léxi.'),
  ]),
 dict(objectifs=['Dire d\'où on vient', 'Poser une question avec 吗'],
  resume='我是科特迪瓦人 = je suis ivoirien(ne). 你是中国人吗？= es-tu chinois(e) ?',
  devoir='Écris la nationalité de 3 personnes : « 她是法国人 ».',
  etapes=[
   E('Pour dire « je suis » + nationalité : 我是 (wǒ shì) + pays + 人 (rén, personne). 科特迪瓦 (Kētèdíwǎ) = Côte d\'Ivoire. 我是科特迪瓦人 = je suis ivoirien(ne).',
     '我是科特迪瓦人。', [('他是中国人。', 'Il est chinois.'), ('她是法国人。', 'Elle est française.')]),
   V(('是', 'être', 'shì'), ('人', 'personne', 'rén'), ('中国', 'Chine', 'Zhōng guó'), ('法国', 'France', 'Fǎ guó'),
     ('科特迪瓦', 'Côte d\'Ivoire', 'Kē tè dí wǎ'), ('他', 'il', 'tā'), ('她', 'elle', 'tā'), ('吗', '(question oui/non)', 'ma')),
   E('Pour poser une question oui/non, on ajoute simplement 吗 (ma) à la fin. 你是中国人吗？= Es-tu chinois ? Réponse : 是 (oui) ou 不是 (bù shì, non).',
     '你是中国人吗？', [('不是，我是科特迪瓦人。', 'Non, je suis ivoirien.'), ('她是老师吗？', 'Est-elle professeure ?')]),
   D(('prof', '你是中国人吗？', 'Es-tu chinois ?'),
     ('eleve', '不是，我是科特迪瓦人。', 'Non, je suis ivoirien.'),
     ('prof', '你会说中文吗？', 'Tu parles chinois ?'),
     ('eleve', '会一点儿！', 'Un petit peu !')),
   Q('Pour faire une question oui/non, on ajoute…', ['吗 à la fin', '什么 au début', '是 à la fin'], 0, '吗 (ma) à la fin.'),
   Q('« 不是 » veut dire…', ['oui', 'non (ce n\'est pas)', 'merci'], 1, '不 = négation.'),
   O('我 是 科特迪瓦 人', 'Je suis ivoirien(ne)'),
   T('Il est chinois.', '他是中国人', 'ta shi zhongguo ren', 'ta shi zhongguoren'),
   L('你是法国人吗？', ['Es-tu français ?', 'Comment t\'appelles-tu ?', 'Où habites-tu ?'], 0),
   R('我是科特迪瓦人。', 'Je suis ivoirien(ne).'),
  ]),
 dict(objectifs=['Présenter sa famille', 'Utiliser 的 et 有'],
  resume='我的妈妈 = ma mère. 我有两个姐姐 = j\'ai deux grandes sœurs. 没有 = ne pas avoir.',
  devoir='Présente 4 personnes de ta famille : « 这是我的爸爸 ».',
  etapes=[
   E('Pour « mon / ma » : 我的 (wǒ de) + nom. 我的妈妈 = ma mère. 你的 = ton / ta. Avec la famille proche on peut enlever 的 : 我妈妈.',
     '这是我的妈妈。', [('这是我爸爸。', 'Voici mon père.'), ('你的哥哥很高。', 'Ton grand frère est grand.')]),
   V(('爸爸', 'papa', 'bà ba'), ('妈妈', 'maman', 'mā ma'), ('哥哥', 'grand frère', 'gē ge'), ('姐姐', 'grande sœur', 'jiě jie'),
     ('弟弟', 'petit frère', 'dì di'), ('妹妹', 'petite sœur', 'mèi mei'), ('有', 'avoir', 'yǒu'), ('没有', 'ne pas avoir', 'méi yǒu')),
   E('« Avoir » = 有 (yǒu). La négation est spéciale : 没有 (méi yǒu). Pour compter des personnes : 两个 (liǎng ge) = deux, 一个 = un. 个 est un « classificateur ».',
     '我有两个姐姐。', [('你有哥哥吗？', 'As-tu un grand frère ?'), ('我没有弟弟。', 'Je n\'ai pas de petit frère.')]),
   D(('prof', '你有哥哥吗？', 'As-tu un grand frère ?'),
     ('eleve', '有，我有一个哥哥和两个妹妹。', 'Oui, j\'ai un grand frère et deux petites sœurs.'),
     ('prof', '你哥哥叫什么名字？', 'Comment s\'appelle ton grand frère ?'),
     ('eleve', '他叫 Yao。', 'Il s\'appelle Yao.')),
   Q('« Je n\'ai pas » se dit…', ['不有', '没有', '有不'], 1, 'La négation de 有 est 没有.'),
   Q('« 妹妹 » =', ['petite sœur', 'grande sœur', 'maman'], 0, '妹妹 mèimei = petite sœur.'),
   O('这 是 我的 妈妈', 'Voici ma mère'),
   T('J\'ai un grand frère.', '我有一个哥哥', '我有哥哥', 'wo you yi ge gege', 'wo you gege'),
   L('我没有弟弟。', ['Je n\'ai pas de petit frère.', 'J\'ai un petit frère.', 'Mon frère est petit.'], 0),
   R('我有一个哥哥。', 'J\'ai un grand frère.'),
  ]),
 dict(objectifs=['Compter jusqu\'à 99', 'Dire l\'heure et les jours'],
  resume='一 二 三… 现在几点？— 八点。今天星期一。',
  devoir='Écris l\'heure de 3 moments de ta journée : « 七点 ».',
  etapes=[
   E('Les nombres : 一 yī, 二 èr, 三 sān, 四 sì, 五 wǔ, 六 liù, 七 qī, 八 bā, 九 jiǔ, 十 shí. Ensuite c\'est logique : 十一 = 11, 二十 = 20, 二十五 = 25.',
     '一 二 三', [('十', 'dix'), ('二十', 'vingt'), ('九十九', 'quatre-vingt-dix-neuf')]),
   V(('点', 'heure (pour l\'heure)', 'diǎn'), ('半', 'demi', 'bàn'), ('现在', 'maintenant', 'xiàn zài'), ('今天', 'aujourd\'hui', 'jīn tiān'),
     ('星期一', 'lundi', 'xīng qī yī'), ('星期五', 'vendredi', 'xīng qī wǔ'), ('星期天', 'dimanche', 'xīng qī tiān'), ('几', 'combien (petit nombre)', 'jǐ')),
   E('L\'heure : 现在几点？(xiànzài jǐ diǎn ?) = quelle heure est-il ? → 八点 (8 h), 八点半 (8 h 30). Les jours : 星期 + numéro ! 星期一 = lundi (jour 1), 星期二 = mardi… sauf dimanche : 星期天.',
     '现在八点半。', [('今天星期五。', 'Aujourd\'hui c\'est vendredi.'), ('现在几点？', 'Quelle heure est-il ?')]),
   D(('prof', '现在几点？', 'Quelle heure est-il ?'),
     ('eleve', '现在十点。', 'Il est dix heures.'),
     ('prof', '今天星期几？', 'Quel jour sommes-nous ?'),
     ('eleve', '今天星期四。', 'Aujourd\'hui c\'est jeudi.')),
   Q('« 八点半 » =', ['8 h 30', '8 h 15', '9 h 30'], 0, '半 = et demie.'),
   Q('« Mercredi » (jour 3) se dit…', ['星期三', '星期天', '星期五'], 0, '星期 + 三.'),
   O('今天 星期一', 'Aujourd\'hui c\'est lundi'),
   T('Il est neuf heures.', '九点', '现在九点', 'jiu dian', 'xianzai jiu dian'),
   L('现在一点半。', ['Il est une heure et demie.', 'Il est onze heures.', 'Il est midi.'], 0),
   R('现在几点？现在八点。', 'Quelle heure est-il ? Il est huit heures.'),
  ]),
 dict(objectifs=['Raconter sa journée', 'Placer le moment avant le verbe'],
  resume='我七点吃早饭 = je prends le petit-déjeuner à 7 h. Le moment se place AVANT le verbe.',
  devoir='Écris 4 phrases sur ta journée : qui + quand + quoi.',
  etapes=[
   E('Bonne nouvelle : en chinois, les verbes ne se conjuguent pas ! 我吃, 你吃, 他吃 : toujours 吃 (manger). Règle d\'ordre : QUI + QUAND + QUOI. 我七点吃早饭 = je mange le petit-déjeuner à 7 h.',
     '我七点吃早饭。', [('我下午学习。', 'J\'étudie l\'après-midi.'), ('我们晚上吃饭。', 'Nous mangeons le soir.')]),
   V(('吃', 'manger', 'chī'), ('早饭', 'petit-déjeuner', 'zǎo fàn'), ('学习', 'étudier', 'xué xí'), ('工作', 'travailler', 'gōng zuò'),
     ('睡觉', 'dormir', 'shuì jiào'), ('听', 'écouter', 'tīng'), ('上午', 'le matin', 'shàng wǔ'), ('晚上', 'le soir', 'wǎn shang')),
   E('Le moment va toujours avant le verbe, jamais à la fin comme en français : 我晚上听音乐 = le soir j\'écoute de la musique.',
     '我晚上听音乐。', [('他上午工作。', 'Il travaille le matin.'), ('我十点睡觉。', 'Je dors à 10 h.')]),
   D(('prof', '你几点吃早饭？', 'À quelle heure prends-tu le petit-déjeuner ?'),
     ('eleve', '我六点半吃早饭。', 'Je prends le petit-déjeuner à six heures et demie.'),
     ('prof', '你下午学习吗？', 'Tu étudies l\'après-midi ?'),
     ('eleve', '学习。我也听音乐。', 'Oui. J\'écoute aussi de la musique.')),
   Q('« Ils mangent » =', ['他们吃', '他们吃了们', '他们吃们'], 0, 'Le verbe ne change jamais.'),
   Q('Où va « 晚上 » (le soir) ?', ['avant le verbe', 'à la fin', 'au tout début seulement'], 0, 'qui + quand + quoi.'),
   O('我 晚上 听 音乐', 'Le soir j\'écoute de la musique'),
   T('J\'étudie le matin.', '我上午学习', 'wo shangwu xuexi'),
   L('我十点睡觉。', ['Je dors à 10 h.', 'Je mange à 10 h.', 'Il est 10 h.'], 0),
   R('我七点吃早饭。', 'Je prends le petit-déjeuner à 7 h.'),
  ]),
 dict(objectifs=['Parler des métiers', 'Dire où on habite avec 在'],
  resume='我妈妈是医生。我住在阿比让 = j\'habite à Abidjan. 你做什么工作？',
  devoir='Écris le métier de 3 personnes et où elles habitent.',
  etapes=[
   E('Métier : 是 + métier. 我妈妈是医生 = ma mère est médecin. Pour demander : 你做什么工作？(nǐ zuò shénme gōngzuò ?) = quel est ton travail ?',
     '我爸爸是老师。', [('我是学生。', 'Je suis élève / étudiant.'), ('她是医生。', 'Elle est médecin.')]),
   V(('老师', 'professeur', 'lǎo shī'), ('医生', 'médecin', 'yī shēng'), ('学生', 'élève, étudiant', 'xué sheng'), ('住', 'habiter', 'zhù'),
     ('在', 'à, dans (lieu)', 'zài'), ('阿比让', 'Abidjan', 'Ā bǐ ràng'), ('学校', 'école', 'xué xiào'), ('医院', 'hôpital', 'yī yuàn')),
   E('Pour le lieu : 在 (zài) + lieu, placé AVANT le verbe. 他在医院工作 = il travaille à l\'hôpital. Mais « habiter » : 我住在阿比让.',
     '我住在阿比让。', [('她在学校工作。', 'Elle travaille à l\'école.'), ('你住在哪儿？', 'Où habites-tu ?')]),
   D(('prof', '你妈妈做什么工作？', 'Que fait ta mère ?'),
     ('eleve', '她是医生，在医院工作。', 'Elle est médecin, elle travaille à l\'hôpital.'),
     ('prof', '你呢？', 'Et toi ?'),
     ('eleve', '我是学生。我住在阿比让。', 'Je suis étudiant. J\'habite à Abidjan.')),
   Q('« 老师 » =', ['professeur', 'médecin', 'élève'], 0, '老师 lǎoshī.'),
   Q('« Il travaille à l\'hôpital » =', ['他工作在医院', '他在医院工作', '在他医院工作'], 1, '在 + lieu avant le verbe.'),
   O('我 住 在 阿比让', 'J\'habite à Abidjan'),
   T('Je suis élève.', '我是学生', 'wo shi xuesheng'),
   L('她在学校工作。', ['Elle travaille à l\'école.', 'Elle est malade.', 'Elle habite à Abidjan.'], 0),
   R('我是学生。我住在阿比让。', 'Je suis étudiant. J\'habite à Abidjan.'),
  ]),
 dict(objectifs=['Acheter au marché', 'Demander le prix'],
  resume='多少钱？= combien ? 我要两个芒果 = je veux deux mangues. 太贵了！= trop cher !',
  devoir='Écris 4 choses que tu veux acheter : « 我要… ».',
  etapes=[
   E('Pour le prix : 多少钱？(duōshao qián ?) = combien ça coûte ? Pour acheter : 我要 (wǒ yào) = je veux. 我要两个芒果 = je veux deux mangues.',
     '这个多少钱？', [('我要米饭。', 'Je veux du riz.'), ('太贵了！', 'C\'est trop cher !')]),
   V(('多少钱', 'combien (prix)', 'duō shao qián'), ('要', 'vouloir', 'yào'), ('米饭', 'riz', 'mǐ fàn'), ('鱼', 'poisson', 'yú'),
     ('鸡', 'poulet', 'jī'), ('芒果', 'mangue', 'máng guǒ'), ('贵', 'cher', 'guì'), ('便宜', 'bon marché', 'pián yi')),
   E('« 太…了 » (tài… le) = trop… ! 太贵了 = trop cher ! Pour négocier : 便宜一点儿吧 (piányi yìdiǎnr ba) = un peu moins cher, s\'il te plaît.',
     '太贵了！便宜一点儿吧。', [('鱼很便宜。', 'Le poisson est bon marché.'), ('我不要鸡。', 'Je ne veux pas de poulet.')]),
   D(('autre', '你好！你要什么？', 'Bonjour ! Que voulez-vous ?'),
     ('eleve', '我要三个芒果。多少钱？', 'Je veux trois mangues. Combien ?'),
     ('autre', '五百块。', 'Cinq cents.'),
     ('eleve', '好，谢谢！', 'D\'accord, merci !')),
   Q('« 多少钱？ » veut dire…', ['Combien ça coûte ?', 'Qu\'est-ce que c\'est ?', 'Tu veux quoi ?'], 0, '钱 = argent.'),
   Q('« 便宜 » =', ['cher', 'bon marché', 'bon'], 1, '便宜 piányi.'),
   O('我 要 两个 芒果', 'Je veux deux mangues'),
   T('C\'est trop cher !', '太贵了', 'tai gui le'),
   L('我要鱼和米饭。', ['Je veux du poisson et du riz.', 'Je n\'aime pas le poisson.', 'Le riz est cher.'], 0),
   R('这个多少钱？', 'Combien coûte ceci ?'),
  ]),
 dict(objectifs=['Dire ce qu\'on aime', 'Dire ce qu\'on sait faire avec 会'],
  resume='我喜欢足球 = j\'aime le football. 我不喜欢… 我会游泳 = je sais nager.',
  devoir='Écris 3 choses que tu aimes et une chose que tu sais faire.',
  etapes=[
   E('« Aimer » = 喜欢 (xǐhuan). 我喜欢足球 = j\'aime le football. Négation : 不 (bù) avant le verbe : 我不喜欢 = je n\'aime pas.',
     '我喜欢足球。', [('我喜欢跳舞。', 'J\'aime danser.'), ('我不喜欢鱼。', 'Je n\'aime pas le poisson.')]),
   V(('喜欢', 'aimer', 'xǐ huan'), ('足球', 'football', 'zú qiú'), ('跳舞', 'danser', 'tiào wǔ'), ('唱歌', 'chanter', 'chàng gē'),
     ('游泳', 'nager', 'yóu yǒng'), ('音乐', 'musique', 'yīn yuè'), ('会', 'savoir faire', 'huì'), ('很', 'très', 'hěn')),
   E('« Savoir faire » (appris) = 会 (huì). 我会游泳 = je sais nager. 你会唱歌吗？= tu sais chanter ?',
     '我会游泳。', [('你会说中文吗？', 'Tu sais parler chinois ?'), ('我不会跳舞。', 'Je ne sais pas danser.')]),
   D(('prof', '你喜欢什么？', 'Qu\'est-ce que tu aimes ?'),
     ('eleve', '我很喜欢跳舞和听音乐。', 'J\'aime beaucoup danser et écouter de la musique.'),
     ('prof', '你会游泳吗？', 'Tu sais nager ?'),
     ('eleve', '会！我也喜欢足球。', 'Oui ! J\'aime aussi le football.')),
   Q('« Je n\'aime pas » =', ['我没喜欢', '我不喜欢', '我喜欢不'], 1, '不 avant le verbe.'),
   Q('« 我会游泳 » =', ['Je sais nager', 'J\'aime nager', 'Je nage maintenant'], 0, '会 = savoir faire.'),
   O('我 很 喜欢 音乐', 'J\'aime beaucoup la musique'),
   T('J\'aime danser.', '我喜欢跳舞', 'wo xihuan tiaowu'),
   L('我不喜欢唱歌。', ['Je n\'aime pas chanter.', 'J\'aime chanter.', 'Je sais chanter.'], 0),
   R('我喜欢足球，我会游泳。', 'J\'aime le football, je sais nager.'),
  ]),
 dict(objectifs=['Dire ce qu\'on fait maintenant', 'Utiliser 在 + verbe'],
  resume='我在学习 = je suis en train d\'étudier. 你在做什么？她在吃饭。',
  devoir='Écris ce que font 4 personnes en ce moment : « 妈妈在… ».',
  etapes=[
   E('Pour « être en train de » : 在 (zài) + verbe. 我在学习 = je suis en train d\'étudier. Pas de terminaison, juste 在 !',
     '我在学习中文。', [('她在吃饭。', 'Elle est en train de manger.'), ('我们在说话。', 'Nous sommes en train de parler.')]),
   V(('做', 'faire', 'zuò'), ('吃饭', 'manger (un repas)', 'chī fàn'), ('看电视', 'regarder la télé', 'kàn diàn shì'), ('说话', 'parler', 'shuō huà'),
     ('玩', 'jouer', 'wán'), ('睡觉', 'dormir', 'shuì jiào'), ('现在', 'maintenant', 'xiàn zài'), ('呢', 'et… ? (question)', 'ne')),
   E('« 你在做什么？» (nǐ zài zuò shénme ?) = qu\'est-ce que tu fais ? Et pour renvoyer la question : 你呢？= et toi ?',
     '你在做什么？', [('我在看电视。', 'Je regarde la télé.'), ('我弟弟在睡觉。', 'Mon petit frère dort.')]),
   D(('prof', '你好！你在做什么？', 'Salut ! Qu\'est-ce que tu fais ?'),
     ('eleve', '我在学习中文。', 'J\'étudie le chinois.'),
     ('prof', '你妹妹呢？', 'Et ta petite sœur ?'),
     ('eleve', '她在玩。', 'Elle joue.')),
   Q('« Elle est en train de manger » =', ['她在吃饭', '她吃饭在', '她是吃饭'], 0, '在 + verbe.'),
   Q('« 你呢？» =', ['Et toi ?', 'Qui es-tu ?', 'Où es-tu ?'], 0, '呢 renvoie la question.'),
   O('我 在 学习 中文', 'J\'étudie le chinois (maintenant)'),
   T('Je regarde la télé.', '我在看电视', 'wo zai kan dianshi'),
   L('爸爸在工作。', ['Papa est en train de travailler.', 'Papa dort.', 'Papa est à la maison.'], 0),
   R('我在学习中文。', 'Je suis en train d\'étudier le chinois.'),
  ]),
 dict(objectifs=['Raconter ce qu\'on a fait hier', 'Utiliser 了 pour une action finie'],
  resume='昨天我去了市场 = hier je suis allé au marché. 我吃了鱼。没去 = je ne suis pas allé.',
  devoir='Raconte ta journée d\'hier en 4 phrases avec 了.',
  etapes=[
   E('Pas de conjugaison au passé : on met 昨天 (hier) et on ajoute 了 (le) après le verbe pour dire que c\'est fini. 我去了市场 = je suis allé au marché.',
     '昨天我去了市场。', [('我吃了鱼。', 'J\'ai mangé du poisson.'), ('她看了电视。', 'Elle a regardé la télé.')]),
   V(('昨天', 'hier', 'zuó tiān'), ('去', 'aller', 'qù'), ('了', '(action finie)', 'le'), ('市场', 'marché', 'shì chǎng'),
     ('看', 'regarder, voir', 'kàn'), ('电影', 'film', 'diàn yǐng'), ('朋友', 'ami', 'péng you'), ('没', 'ne… pas (passé)', 'méi')),
   E('La négation au passé : 没 (méi) + verbe, SANS 了. 我没去 = je ne suis pas allé.',
     '我昨天没去学校。', [('他没吃饭。', 'Il n\'a pas mangé.'), ('你去了吗？', 'Tu y es allé ?')]),
   D(('prof', '你昨天做了什么？', 'Qu\'as-tu fait hier ?'),
     ('eleve', '我和妈妈去了市场。', 'Je suis allé au marché avec maman.'),
     ('prof', '你吃了什么？', 'Qu\'as-tu mangé ?'),
     ('eleve', '我吃了 attiéké 和鱼。很好吃！', 'J\'ai mangé de l\'attiéké et du poisson. Très bon !')),
   Q('Pour une action finie, on ajoute…', ['了 après le verbe', '在 avant le verbe', '吗 à la fin'], 0, '了 = action finie.'),
   Q('« Je ne suis pas allé » =', ['我不去了', '我没去', '我没去了'], 1, '没 + verbe, sans 了.'),
   O('昨天 我 去了 市场', 'Hier je suis allé au marché'),
   T('J\'ai mangé du poisson.', '我吃了鱼', 'wo chi le yu'),
   L('昨天我看了电影。', ['Hier j\'ai vu un film.', 'Ce soir je vais au cinéma.', 'J\'aime les films.'], 0),
   R('昨天我去了市场。', 'Hier je suis allé au marché.'),
  ]),
]

EXAMEN = [
 Q('« Bonjour » =', ['再见', '你好', '谢谢'], 1, '你好 nǐ hǎo.'),
 Q('« Je m\'appelle Awa » =', ['我叫 Awa', '我有 Awa', '你叫 Awa'], 0, '我叫.'),
 Q('Question oui/non : on ajoute…', ['吗', '呢', '了'], 0, '吗 à la fin.'),
 Q('« Je n\'ai pas de frère » =', ['我不有哥哥', '我没有哥哥', '我有没哥哥'], 1, '没有.'),
 Q('« 八点半 » =', ['8 h 30', '8 h', '9 h 30'], 0, '半 = demie.'),
 Q('« Je mange à 7 h » =', ['我吃七点', '我七点吃', '七点吃我'], 1, 'qui + quand + quoi.'),
 Q('« Elle travaille à l\'école » =', ['她在学校工作', '她工作在学校', '她学校在工作'], 0, '在 + lieu avant le verbe.'),
 Q('« 多少钱？» =', ['Combien ça coûte ?', 'Qu\'est-ce que c\'est ?', 'Tu veux quoi ?'], 0, '钱 = argent.'),
 Q('« Je sais nager » =', ['我喜欢游泳', '我会游泳', '我在游泳'], 1, '会 = savoir faire.'),
 Q('« Je suis en train d\'étudier » =', ['我在学习', '我学习了', '我会学习'], 0, '在 + verbe.'),
 Q('« Hier je suis allé au marché » =', ['昨天我去市场了', '昨天我去了市场', 'Les deux sont justes'], 2, '了 après le verbe ou en fin de phrase.'),
 T('J\'aime la musique.', '我喜欢音乐', 'wo xihuan yinyue'),
]


def main():
    json.dump(PROGRAMME, open(os.path.join(ICI, 'programme.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    d = os.path.join(ICI, 'n1')
    os.makedirs(d, exist_ok=True)
    for i, l in enumerate(LECONS, start=1):
        doc = {'id': 'zh-n1-l%02d' % i, 'langue': 'zh', 'niveau': 1, 'lecon': i, 'cecrl': 'A1', 'titre': TITRES[i - 1][0], **l}
        json.dump(doc, open(os.path.join(d, 'l%02d.json' % i), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump({'id': 'zh-n1-examen', 'langue': 'zh', 'niveau': 1, 'reussite': 9, 'etapes': EXAMEN},
              open(os.path.join(d, 'examen.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(LECONS), 'leçons de mandarin (niveau 1)')


if __name__ == '__main__':
    main()
