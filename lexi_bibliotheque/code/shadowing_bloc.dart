
// ===========================================================================
// SHADOWING LÉXI : des scènes de dialogue jouées par les profs (chacun sa
// voix). Le mot dit s'allume en orange, le texte défile tout seul, et 🎤
// Shadow fait répéter la phrase (micro speech_to_text, mot par mot).
// Scènes lues sur GitHub : lexi_bibliotheque/<langue>/shadowing/scenes.json

List<Map<String, String>>? _lxsVoixTel;

/// Met la voix d'un prof (homme / femme, hauteur) sur le moteur de voix.
Future<void> _lxsVoixProf(FlutterTts tts, String prof, String langue) async {
  final p = _lxtProfs.firstWhere((x) => x[0] == prof,
      orElse: () => _lxtProfs.first);
  final femme = p[4] == 'f';
  final reglage = _lxtVoixProfs[prof] ?? [femme ? 1.1 : 0.9, 1.0, '', ''];
  try {
    await tts.setLanguage(langue);
    await tts.setPitch((reglage[0] as num).toDouble());
    await tts.setSpeechRate(0.42 * (reglage[1] as num).toDouble());
  } catch (_) {}
  if (_lxsVoixTel == null) {
    final l = <Map<String, String>>[];
    try {
      final v = await tts.getVoices;
      for (final x in (v as List? ?? [])) {
        if (x is Map) {
          l.add({
            'name': (x['name'] ?? '').toString(),
            'locale': (x['locale'] ?? '').toString(),
          });
        }
      }
    } catch (_) {}
    _lxsVoixTel = l;
  }
  final norme = langue.toLowerCase().replaceAll('_', '-');
  final voix = _lxsVoixTel!
      .where((v) => v['locale']!.toLowerCase().replaceAll('_', '-') == norme)
      .toList();
  if (voix.isEmpty) return;
  Map<String, String>? choix;
  final gb = langue.toLowerCase().contains('gb');
  for (final code
      in (gb ? (femme ? _lxGbFemmes : _lxGbHommes) : reglage[2] as String)
          .split(',')) {
    if (code.isEmpty) continue;
    for (final v in voix) {
      final n = v['name']!.toLowerCase();
      if (n.contains('-x-' + code) && n.contains('local')) choix ??= v;
    }
    for (final v in voix) {
      if (v['name']!.toLowerCase().contains('-x-' + code)) choix ??= v;
    }
    if (choix != null) break;
  }
  choix ??= voix.firstWhere((v) {
    final n = v['name']!.toLowerCase();
    return femme
        ? n.contains('female')
        : (n.contains('male') && !n.contains('female'));
  }, orElse: () => voix[femme ? 0 : (voix.length > 1 ? 1 : 0)]);
  try {
    await tts.setVoice({'name': choix['name']!, 'locale': choix['locale']!});
  } catch (_) {}
}

class _LxShadowing extends StatefulWidget {
  const _LxShadowing({super.key, required this.langue});
  final String langue;

  @override
  State<_LxShadowing> createState() => _LxShadowingState();
}

class _LxShadowingState extends State<_LxShadowing> {
  final FlutterTts _tts = FlutterTts();
  final stt.SpeechToText _stt = stt.SpeechToText();
  bool _sttPret = false;
  bool _charge = false;
  bool _absent = false;
  List<dynamic> _niveaux = [];
  Map<String, List<int>> _reussies = {}; // "niveau/scene" -> répliques réussies
  bool _sons = true;

  int? _niv; // niveau ouvert
  int? _sc; // scène ouverte
  int _ligne = 0; // réplique en cours
  bool _joue = false; // lecture automatique en cours
  bool _parle = false; // la voix parle
  bool _autoScroll = true;
  bool _ecoute = false; // micro ouvert
  int _motDebut = -1; // mot en cours (position dans le texte)
  int _motFin = -1;
  List<bool> _motsOk = []; // résultat du micro pour la réplique en cours
  int? _score;
  String _entendu = '';
  Timer? _bouche;
  bool _ouverte = false;
  final Map<int, GlobalKey> _cles = {};
  bool _videos = false; // onglet 🎬 Vidéos
  // 🔒 Vidéos verrouillées (mise à jour à venir). Passer à true pour rouvrir.
  static const bool _videosOuvertes = false;

  String get _locale => _lxVoixLangue(widget.langue);
  String get _cleSave => 'lexi_shadow2_' + widget.langue;

  @override
  void initState() {
    super.initState();
    _tts.setStartHandler(() {
      if (mounted) setState(() => _parle = true);
    });
    _tts.setCompletionHandler(_finReplique);
    _tts.setCancelHandler(() {
      if (mounted) setState(() => _parle = false);
    });
    _tts.setProgressHandler((texte, debut, fin, mot) {
      if (mounted) {
        setState(() {
          _motDebut = debut;
          _motFin = fin;
        });
      }
    });
    _bouche = Timer.periodic(const Duration(milliseconds: 170), (_) {
      if (_parle && mounted) setState(() => _ouverte = !_ouverte);
    });
    _charger();
  }

  @override
  void dispose() {
    _bouche?.cancel();
    _tts.stop();
    try {
      _stt.cancel();
    } catch (_) {}
    super.dispose();
  }

  Future<void> _charger() async {
    await _lxChargerAccent();
    try {
      final pr = await SharedPreferences.getInstance();
      _sons = pr.getBool('lexi_sons') ?? true;
      final brut = pr.getString(_cleSave);
      if (brut != null) {
        final m = jsonDecode(brut) as Map<String, dynamic>;
        _reussies = m.map((k, v) =>
            MapEntry(k, (v as List).map((e) => (e as num).toInt()).toList()));
      }
    } catch (_) {}
    try {
      final r = await http.get(
          Uri.parse(_lxtBase + widget.langue + '/shadowing/scenes.json'));
      if (r.statusCode == 200) {
        _niveaux = (jsonDecode(utf8.decode(r.bodyBytes)) as Map)['niveaux']
            as List<dynamic>;
      } else {
        _absent = true;
      }
    } catch (_) {
      _absent = true;
    }
    if (mounted) setState(() => _charge = true);
  }

  Future<void> _sauver() async {
    try {
      final pr = await SharedPreferences.getInstance();
      await pr.setString(_cleSave, jsonEncode(_reussies));
    } catch (_) {}
  }

  void _son(String type) {
    if (!_sons) return;
    try {
      const FlutterScreentime().lexiSon(type);
    } catch (_) {}
  }

  Map get _scene => ((_niveaux[_niv!] as Map)['scenes'] as List)[_sc!] as Map;
  List get _lignes => _scene['lignes'] as List;
  String _cleScene(int n, int s) => '$n/$s';

  // ------------------------------------------------------------ lecture

  Future<void> _dire(int i) async {
    if (_sc == null || i < 0 || i >= _lignes.length) return;
    final l = _lignes[i] as Map;
    setState(() {
      _ligne = i;
      _motDebut = -1;
      _motFin = -1;
      _motsOk = [];
      _score = null;
      _entendu = '';
    });
    _defiler();
    try {
      await _tts.stop();
      await _lxsVoixProf(_tts, l['qui'].toString(), _locale);
      await _tts.speak(l[widget.langue].toString());
    } catch (_) {}
  }

  void _finReplique() {
    if (!mounted) return;
    setState(() {
      _parle = false;
      _motDebut = -1;
      _motFin = -1;
    });
    if (_joue) {
      if (_ligne + 1 < _lignes.length) {
        Future.delayed(const Duration(milliseconds: 700), () {
          if (mounted && _joue) _dire(_ligne + 1);
        });
      } else {
        setState(() => _joue = false);
      }
    }
  }

  void _lecturePause() {
    if (_joue) {
      _tts.stop();
      setState(() {
        _joue = false;
        _parle = false;
      });
    } else {
      setState(() => _joue = true);
      _dire(_ligne);
    }
  }

  void _aller(int i) {
    if (i < 0 || i >= _lignes.length) return;
    if (_joue) {
      _dire(i);
    } else {
      _tts.stop();
      setState(() {
        _ligne = i;
        _motsOk = [];
        _score = null;
        _entendu = '';
      });
      _defiler();
      _dire(i);
    }
  }

  void _defiler() {
    if (!_autoScroll) return;
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final ctx = _cles[_ligne]?.currentContext;
      if (ctx != null) {
        Scrollable.ensureVisible(ctx,
            alignment: 0.15, duration: const Duration(milliseconds: 350));
      }
    });
  }

  // ------------------------------------------------------------ micro

  static List<String> _mots(String t) => t
      .toLowerCase()
      .replaceAll('’', "'")
      .replaceAll(RegExp(r"[^a-z0-9à-ÿ' ]"), ' ')
      .split(RegExp(r'\s+'))
      .where((m) => m.isNotEmpty)
      .toList();

  List<bool> _comparer(List<String> attendu, List<String> dit) {
    final reste = List<String>.from(dit);
    final r = <bool>[];
    for (final m in attendu) {
      final k = reste.indexWhere(
          (d) => d == m || d.replaceAll("'", '') == m.replaceAll("'", ''));
      if (k < 0) {
        r.add(false);
      } else {
        reste.removeAt(k);
        r.add(true);
      }
    }
    return r;
  }

  Future<List<String>?> _micro() async {
    try {
      if (!_sttPret) _sttPret = await _stt.initialize();
      if (!_sttPret) return null;
      final fin = Completer<List<String>?>();
      List<String> dernier = [];
      void finir() {
        if (!fin.isCompleted) fin.complete(dernier.isEmpty ? null : dernier);
      }

      _stt.statusListener = (s) {
        if (s == 'done' || s == 'notListening') {
          Future.delayed(const Duration(milliseconds: 400), finir);
        }
      };
      _stt.errorListener = (_) => finir();
      await _stt.listen(
        onResult: (r) {
          final l = <String>[r.recognizedWords];
          for (final a in r.alternates) {
            if (!l.contains(a.recognizedWords)) l.add(a.recognizedWords);
          }
          dernier = l.where((t) => t.trim().isNotEmpty).toList();
          if (r.finalResult) finir();
        },
        localeId: _locale.replaceAll('-', '_'),
        listenFor: const Duration(seconds: 15),
        pauseFor: const Duration(seconds: 3),
      );
      return await fin.future.timeout(const Duration(seconds: 20),
          onTimeout: () => dernier.isEmpty ? null : dernier);
    } catch (_) {
      return null;
    }
  }

  Future<void> _shadow() async {
    if (_ecoute || _sc == null) return;
    await _tts.stop();
    setState(() {
      _joue = false;
      _parle = false;
      _ecoute = true;
    });
    final props = await _micro();
    if (!mounted) return;
    if (props == null || props.isEmpty) {
      setState(() => _ecoute = false);
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(
          content: Text(
              'Je n\'ai rien entendu. Réessaie en parlant près du micro 🎤')));
      return;
    }
    final attendu = _mots((_lignes[_ligne] as Map)[widget.langue].toString());
    var meilleur = <bool>[];
    var texte = props.first;
    var mieux = -1;
    for (final p in props) {
      final ok = _comparer(attendu, _mots(p));
      final n = ok.where((b) => b).length;
      if (n > mieux) {
        mieux = n;
        meilleur = ok;
        texte = p;
      }
    }
    final score = attendu.isEmpty ? 0 : (100 * mieux / attendu.length).round();
    final reussi = score >= 80;
    if (reussi) {
      final k = _cleScene(_niv!, _sc!);
      final l = _reussies[k] ?? <int>[];
      if (!l.contains(_ligne)) l.add(_ligne);
      _reussies[k] = l;
      await _sauver();
    }
    _son(reussi ? 'bon' : 'faux');
    setState(() {
      _ecoute = false;
      _score = score;
      _motsOk = meilleur;
      _entendu = texte;
    });
  }

  // ------------------------------------------------------------ écrans

  Widget _visage(String prof, double taille, {bool actif = false}) {
    final ouvert = actif && _parle && _ouverte;
    return AnimatedOpacity(
      duration: const Duration(milliseconds: 250),
      opacity: actif ? 1 : 0.45,
      child: AnimatedScale(
        duration: const Duration(milliseconds: 250),
        scale: actif ? 1.0 : 0.86,
        child: _LxtRespire(
          actif: actif && _parle,
          child: Image.network(
              _lxtBase +
                  'profs/' +
                  prof +
                  (ouvert ? '_ouvert' : '_ferme') +
                  '.png',
              height: taille,
              fit: BoxFit.contain,
              gaplessPlayback: true,
              errorBuilder: (c, e, s) =>
                  Text('🦊', style: TextStyle(fontSize: taille * 0.6))),
        ),
      ),
    );
  }

  String _nomProf(String id) => _lxtProfs
      .firstWhere((x) => x[0] == id, orElse: () => _lxtProfs.first)[1]
      .toString();

  Widget _entete(_LxtCouleurs c, String titre, VoidCallback retour) => Padding(
        padding: const EdgeInsets.fromLTRB(4, 4, 16, 4),
        child: Row(children: [
          IconButton(
              icon: Icon(Icons.arrow_back_rounded, color: c.texte),
              onPressed: retour),
          Expanded(
            child: Text(titre,
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
                style: TextStyle(
                    color: c.texte, fontSize: 18, fontWeight: FontWeight.w900)),
          ),
        ]),
      );

  // 1. Les 4 niveaux en carrés
  Widget _ecranNiveaux(_LxtCouleurs c) {
    const emojis = ['🌱', '🌿', '🌳', '🏆'];
    const couleurs = [
      Color(0xFF22C55E),
      Color(0xFF0EA5E9),
      Color(0xFFF97316),
      Color(0xFF8B5CF6)
    ];
    return ListView(padding: const EdgeInsets.fromLTRB(18, 14, 18, 24), children: [
      Text('🗣️ Shadowing',
          textAlign: TextAlign.center,
          style: TextStyle(
              color: c.texte, fontSize: 24, fontWeight: FontWeight.w900)),
      const SizedBox(height: 6),
      Text(
          'Écoute la scène et parle EN MÊME TEMPS que les profs, comme leur ombre. Puis appuie sur 🎤 Shadow pour vérifier.',
          textAlign: TextAlign.center,
          style: TextStyle(color: c.gris, fontSize: 14, height: 1.4)),
      const SizedBox(height: 18),
      // 🔒 Vidéos verrouillées : mettre à true pour rouvrir l'onglet
      if (_videosOuvertes && widget.langue == 'en')
        GestureDetector(
          onTap: () {
            _tts.stop();
            setState(() => _videos = true);
          },
          child: Container(
            margin: const EdgeInsets.only(bottom: 14),
            padding: const EdgeInsets.all(16),
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(22),
              gradient: const LinearGradient(
                  colors: [Color(0xFFE11D48), Color(0xFFF97316)]),
            ),
            child: Row(children: [
              const Text('🎬', style: TextStyle(fontSize: 40)),
              const SizedBox(width: 12),
              Expanded(
                child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Text('Vidéos',
                          style: TextStyle(
                              color: Colors.white,
                              fontSize: 20,
                              fontWeight: FontWeight.w900)),
                      Text('De vraies vidéos avec le texte qui défile',
                          style: TextStyle(
                              color: Colors.white.withOpacity(0.9),
                              fontSize: 13,
                              fontWeight: FontWeight.w600)),
                    ]),
              ),
              const Icon(Icons.play_circle_fill_rounded,
                  color: Colors.white, size: 36),
            ]),
          ),
        ),
      GridView.count(
        crossAxisCount: 2,
        shrinkWrap: true,
        physics: const NeverScrollableScrollPhysics(),
        mainAxisSpacing: 14,
        crossAxisSpacing: 14,
        childAspectRatio: 1,
        children: [
          for (var n = 0; n < _niveaux.length; n++)
            GestureDetector(
              onTap: () => setState(() => _niv = n),
              child: Container(
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(22),
                  gradient: LinearGradient(
                    begin: Alignment.topLeft,
                    end: Alignment.bottomRight,
                    colors: [
                      couleurs[n % 4],
                      couleurs[n % 4].withOpacity(0.72)
                    ],
                  ),
                ),
                child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      Text(emojis[n % 4], style: const TextStyle(fontSize: 40)),
                      const SizedBox(height: 8),
                      Text((_niveaux[n] as Map)['nom'].toString(),
                          style: const TextStyle(
                              color: Colors.white,
                              fontSize: 18,
                              fontWeight: FontWeight.w900)),
                      Text(
                          ((_niveaux[n] as Map)['scenes'] as List)
                                  .length
                                  .toString() +
                              ' scènes',
                          style: TextStyle(
                              color: Colors.white.withOpacity(0.85),
                              fontWeight: FontWeight.w700)),
                    ]),
              ),
            ),
        ],
      ),
    ]);
  }

  // 2. Les scènes du niveau
  Widget _ecranScenes(_LxtCouleurs c) {
    final niv = _niveaux[_niv!] as Map;
    final scenes = niv['scenes'] as List;
    return Column(children: [
      _entete(c, 'Shadowing · ' + niv['nom'].toString(),
          () => setState(() => _niv = null)),
      Expanded(
        child: ListView(
          padding: const EdgeInsets.fromLTRB(16, 4, 16, 24),
          children: [
            for (var s = 0; s < scenes.length; s++)
              () {
                final x = scenes[s] as Map;
                final profs = (x['profs'] as List).map((e) => '$e').toList();
                final total = (x['lignes'] as List).length;
                final faites =
                    (_reussies[_cleScene(_niv!, s)] ?? const <int>[]).length;
                return GestureDetector(
                  onTap: () {
                    _cles.clear();
                    setState(() {
                      _sc = s;
                      _ligne = 0;
                      _joue = false;
                      _motsOk = [];
                      _score = null;
                    });
                  },
                  child: Container(
                    margin: const EdgeInsets.only(bottom: 12),
                    padding: const EdgeInsets.all(12),
                    decoration: BoxDecoration(
                      color: c.carte,
                      borderRadius: BorderRadius.circular(20),
                      border: Border.all(
                          color: faites == total && total > 0
                              ? _LxtCouleurs.vert
                              : c.bord),
                    ),
                    child: Row(children: [
                      SizedBox(
                        width: 86,
                        height: 64,
                        child: Stack(children: [
                          for (var k = 0; k < profs.length && k < 2; k++)
                            Positioned(
                              left: k * 30.0,
                              child: ClipOval(
                                child: Container(
                                  width: 56,
                                  height: 56,
                                  color: _LxtCouleurs.violet.withOpacity(0.15),
                                  child: Image.network(
                                      _lxtBase +
                                          'profs/' +
                                          profs[k] +
                                          '_ferme.png',
                                      fit: BoxFit.cover,
                                      alignment: Alignment.topCenter,
                                      errorBuilder: (a, b, d) =>
                                          const Center(child: Text('🦊'))),
                                ),
                              ),
                            ),
                        ]),
                      ),
                      const SizedBox(width: 8),
                      Expanded(
                        child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(x['emoji'].toString() + '  ' + x['titre'].toString(),
                                  style: TextStyle(
                                      color: c.texte,
                                      fontSize: 16,
                                      fontWeight: FontWeight.w800)),
                              const SizedBox(height: 2),
                              Text(profs.map(_nomProf).join(' & '),
                                  style: TextStyle(color: c.gris, fontSize: 13)),
                              const SizedBox(height: 6),
                              ClipRRect(
                                borderRadius: BorderRadius.circular(6),
                                child: LinearProgressIndicator(
                                  value: total == 0 ? 0 : faites / total,
                                  minHeight: 6,
                                  backgroundColor: c.doux,
                                  color: _LxtCouleurs.orange,
                                ),
                              ),
                            ]),
                      ),
                    ]),
                  ),
                );
              }(),
          ],
        ),
      ),
    ]);
  }

  // Une réplique : le mot dit en orange ; après le micro, vert / rouge.
  Widget _texteReplique(_LxtCouleurs c, int i, String texte, bool enCours) {
    final spans = <TextSpan>[];
    var pos = 0;
    var j = 0;
    for (final m in RegExp(r'\S+').allMatches(texte)) {
      if (m.start > pos) spans.add(TextSpan(text: texte.substring(pos, m.start)));
      final mot = m.group(0)!;
      final propre = _mots(mot);
      Color? fond;
      Color couleur = enCours ? c.texte : c.gris;
      if (enCours && _motDebut >= 0 && m.start <= _motDebut && _motDebut < m.end) {
        fond = _LxtCouleurs.orange;
        couleur = Colors.white;
      } else if (enCours && _motsOk.isNotEmpty && propre.isNotEmpty) {
        var ok = true;
        for (var q = 0; q < propre.length; q++) {
          if (j + q >= _motsOk.length || !_motsOk[j + q]) ok = false;
        }
        couleur = ok ? _LxtCouleurs.vert : _LxtCouleurs.rouge;
      }
      j += propre.length;
      spans.add(TextSpan(
          text: mot,
          style: TextStyle(
              color: couleur,
              backgroundColor: fond,
              fontWeight: enCours ? FontWeight.w800 : FontWeight.w500)));
      pos = m.end;
    }
    if (pos < texte.length) spans.add(TextSpan(text: texte.substring(pos)));
    return RichText(
        text: TextSpan(
            style: TextStyle(fontSize: enCours ? 17.5 : 15.5, height: 1.45),
            children: spans));
  }

  // 3. Le lecteur de la scène
  Widget _ecranScene(_LxtCouleurs c) {
    final x = _scene;
    final profs = (x['profs'] as List).map((e) => '$e').toList();
    final lignes = _lignes;
    final quiParle = (lignes[_ligne] as Map)['qui'].toString();
    final faites = _reussies[_cleScene(_niv!, _sc!)] ?? const <int>[];
    final h = MediaQuery.of(context).size.height;
    return Column(children: [
      _entete(c, 'Shadowing · ' + x['titre'].toString(), () {
        _tts.stop();
        setState(() {
          _sc = null;
          _joue = false;
          _parle = false;
        });
      }),
      // Les deux profs : celui qui parle est en avant et bouge la bouche.
      Container(
        height: h * 0.24,
        margin: const EdgeInsets.symmetric(horizontal: 14),
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(22),
          gradient: const LinearGradient(
            begin: Alignment.topCenter,
            end: Alignment.bottomCenter,
            colors: [Color(0xFF8B5CF6), Color(0xFF4C1D95)],
          ),
        ),
        child: Row(
            mainAxisAlignment: MainAxisAlignment.spaceEvenly,
            crossAxisAlignment: CrossAxisAlignment.end,
            children: [
              for (final p in profs)
                Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                  _visage(p, h * 0.18, actif: p == quiParle),
                  Padding(
                    padding: const EdgeInsets.only(bottom: 6),
                    child: Text(_nomProf(p),
                        style: TextStyle(
                            color: Colors.white
                                .withOpacity(p == quiParle ? 1 : 0.6),
                            fontWeight: FontWeight.w800)),
                  ),
                ]),
            ]),
      ),
      // Le texte qui défile
      Expanded(
        child: ListView(
          padding: const EdgeInsets.fromLTRB(14, 12, 14, 12),
          children: [
            for (var i = 0; i < lignes.length; i++)
              () {
                final l = lignes[i] as Map;
                final enCours = i == _ligne;
                final k = _cles.putIfAbsent(i, () => GlobalKey());
                return GestureDetector(
                  key: k,
                  onTap: () => _aller(i),
                  child: Container(
                    margin: const EdgeInsets.only(bottom: 10),
                    padding: EdgeInsets.all(enCours ? 14 : 8),
                    decoration: enCours
                        ? BoxDecoration(
                            color: c.carte,
                            borderRadius: BorderRadius.circular(16),
                            border: Border.all(
                                color: _LxtCouleurs.orange.withOpacity(0.6),
                                width: 1.5),
                          )
                        : null,
                    child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Row(children: [
                            Text(_nomProf(l['qui'].toString()),
                                style: TextStyle(
                                    color: enCours
                                        ? _LxtCouleurs.violet
                                        : c.gris,
                                    fontSize: 12.5,
                                    fontWeight: FontWeight.w900)),
                            if (faites.contains(i))
                              const Text('  ✅', style: TextStyle(fontSize: 12)),
                          ]),
                          const SizedBox(height: 2),
                          _texteReplique(
                              c, i, l[widget.langue].toString(), enCours),
                          if (enCours) ...[
                            const SizedBox(height: 4),
                            Text(l['fr'].toString(),
                                style: TextStyle(
                                    color: c.gris,
                                    fontSize: 13.5,
                                    fontStyle: FontStyle.italic)),
                            if (_score != null)
                              Padding(
                                padding: const EdgeInsets.only(top: 8),
                                child: Text(
                                    (_score! >= 80
                                            ? (_score! >= 95
                                                ? '🌟 Parfait ! '
                                                : '✅ Bravo ! ')
                                            : '💪 Presque : ') +
                                        '$_score %' +
                                        (_entendu.isEmpty
                                            ? ''
                                            : '  ·  « ' + _entendu + ' »'),
                                    style: TextStyle(
                                        color: _score! >= 80
                                            ? _LxtCouleurs.vert
                                            : _LxtCouleurs.orange,
                                        fontWeight: FontWeight.w800)),
                              ),
                          ],
                        ]),
                  ),
                );
              }(),
          ],
        ),
      ),
      // Les boutons : Auto scroll · ◀ · ⏯ · ▶ · Shadow
      Container(
        margin: const EdgeInsets.fromLTRB(14, 0, 14, 14),
        padding: const EdgeInsets.symmetric(vertical: 8, horizontal: 6),
        decoration: BoxDecoration(
          color: c.carte,
          borderRadius: BorderRadius.circular(22),
          border: Border.all(color: c.bord),
        ),
        child: Row(
            mainAxisAlignment: MainAxisAlignment.spaceAround,
            children: [
              _petitBouton(
                  c,
                  _autoScroll ? Icons.swap_vert_circle : Icons.swap_vert,
                  'Auto scroll',
                  () => setState(() => _autoScroll = !_autoScroll),
                  actif: _autoScroll),
              IconButton(
                  icon: Icon(Icons.chevron_left_rounded,
                      color: c.texte, size: 34),
                  onPressed: _ligne > 0 ? () => _aller(_ligne - 1) : null),
              GestureDetector(
                onTap: _lecturePause,
                child: Container(
                  width: 58,
                  height: 58,
                  decoration: const BoxDecoration(
                      color: _LxtCouleurs.orange, shape: BoxShape.circle),
                  child: Icon(
                      _joue ? Icons.pause_rounded : Icons.play_arrow_rounded,
                      color: Colors.white,
                      size: 36),
                ),
              ),
              IconButton(
                  icon: Icon(Icons.chevron_right_rounded,
                      color: c.texte, size: 34),
                  onPressed: _ligne < lignes.length - 1
                      ? () => _aller(_ligne + 1)
                      : null),
              _petitBouton(c, _ecoute ? Icons.graphic_eq : Icons.mic_rounded,
                  _ecoute ? 'J\'écoute…' : 'Shadow', _shadow,
                  actif: _ecoute),
            ]),
      ),
    ]);
  }

  Widget _petitBouton(
          _LxtCouleurs c, IconData icone, String texte, VoidCallback f,
          {bool actif = false}) =>
      InkWell(
        borderRadius: BorderRadius.circular(14),
        onTap: f,
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 4),
          child: Column(mainAxisSize: MainAxisSize.min, children: [
            Icon(icone,
                color: actif ? _LxtCouleurs.violet : c.texte, size: 26),
            Text(texte,
                style: TextStyle(
                    color: actif ? _LxtCouleurs.violet : c.gris,
                    fontSize: 11,
                    fontWeight: FontWeight.w700)),
          ]),
        ),
      );

  @override
  Widget build(BuildContext context) {
    final c = _LxtCouleurs();
    if (!_charge) {
      return const Center(
          child: CircularProgressIndicator(color: _LxtCouleurs.orange));
    }
    if (_absent || _niveaux.isEmpty) {
      return Center(
        child: Padding(
          padding: const EdgeInsets.all(24),
          child: Text('Le Shadowing arrive bientôt dans cette langue 🦊',
              textAlign: TextAlign.center,
              style: TextStyle(color: c.gris, fontSize: 16)),
        ),
      );
    }
    if (_videos) {
      return _LxsVideos(
          langue: widget.langue,
          retour: () => setState(() => _videos = false));
    }
    return Container(
      color: c.fond,
      child: _niv == null
          ? _ecranNiveaux(c)
          : (_sc == null ? _ecranScenes(c) : _ecranScene(c)),
    );
  }
}
