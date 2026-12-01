// ============================================================
// SHADOWING EN VIDÉO : vraies vidéos VOA Learning English (domaine public)
// La vidéo en haut, le texte en bas qui s'allume au rythme de la vidéo,
// ◀ ⏯ ▶ par réplique, Auto scroll, et 🎤 Shadow pour vérifier.
// Données : lexi_bibliotheque/<langue>/shadowing/videos.json
// ============================================================

class _LxsVideos extends StatefulWidget {
  const _LxsVideos({super.key, required this.langue, required this.retour});
  final String langue;
  final VoidCallback retour;

  @override
  State<_LxsVideos> createState() => _LxsVideosState();
}

class _LxsVideosState extends State<_LxsVideos> {
  final stt.SpeechToText _stt = stt.SpeechToText();
  bool _sttPret = false;
  bool _charge = false;
  Map _data = {};
  int _niv = 0;
  int? _lecon; // leçon ouverte
  VideoPlayerController? _ctrl;
  bool _pret = false;
  bool _erreur = false;
  int _ligne = -1; // réplique qui s'affiche
  int? _arretA; // on met en pause à la fin de cette réplique (mode Shadow / ◀ ▶)
  bool _autoScroll = true;
  bool _ecoute = false;
  int? _score;
  List<bool> _motsOk = [];
  Map<String, List<int>> _reussies = {};
  final Map<int, GlobalKey> _cles = {};
  double _pos = 0;

  String get _cleSave => 'lexi_shadow_video_' + widget.langue;

  @override
  void initState() {
    super.initState();
    _charger();
  }

  @override
  void dispose() {
    _ctrl?.removeListener(_suivre);
    _ctrl?.dispose();
    try {
      _stt.cancel();
    } catch (_) {}
    super.dispose();
  }

  Future<void> _charger() async {
    try {
      final pr = await SharedPreferences.getInstance();
      final brut = pr.getString(_cleSave);
      if (brut != null) {
        final m = jsonDecode(brut) as Map<String, dynamic>;
        _reussies = m.map((k, v) =>
            MapEntry(k, (v as List).map((e) => (e as num).toInt()).toList()));
      }
    } catch (_) {}
    try {
      final r = await http
          .get(Uri.parse(_lxtBase + widget.langue + '/shadowing/videos.json'));
      if (r.statusCode == 200) {
        _data = jsonDecode(utf8.decode(r.bodyBytes)) as Map;
      }
    } catch (_) {}
    if (mounted) setState(() => _charge = true);
  }

  Future<void> _sauver() async {
    try {
      final pr = await SharedPreferences.getInstance();
      await pr.setString(_cleSave, jsonEncode(_reussies));
    } catch (_) {}
  }

  List get _niveaux => (_data['niveaux'] as List?) ?? [];
  List get _lecons => (_niveaux[_niv] as Map)['lecons'] as List;
  Map get _l => _lecons[_lecon!] as Map;
  List get _lignes => _l['lignes'] as List;
  String _cle(int l) => '$_niv/$l';

  double? _deb(int i) => ((_lignes[i] as Map)['debut'] as num?)?.toDouble();
  double? _fin(int i) => ((_lignes[i] as Map)['fin'] as num?)?.toDouble();

  // ------------------------------------------------------------ vidéo

  Future<void> _ouvrir(int i) async {
    _ctrl?.removeListener(_suivre);
    await _ctrl?.dispose();
    _cles.clear();
    setState(() {
      _lecon = i;
      _ctrl = null;
      _pret = false;
      _erreur = false;
      _ligne = -1;
      _arretA = null;
      _score = null;
      _motsOk = [];
    });
    try {
      final c = VideoPlayerController.networkUrl(Uri.parse(_l['video'].toString()));
      _ctrl = c;
      await c.initialize();
      c.addListener(_suivre);
      final d = _deb(0);
      if (d != null) await c.seekTo(_ms(d - 0.4));
      if (mounted) setState(() => _pret = true);
    } catch (_) {
      if (mounted) setState(() => _erreur = true);
    }
  }

  Duration _ms(double s) =>
      Duration(milliseconds: (s < 0 ? 0 : s * 1000).round());

  void _suivre() {
    final c = _ctrl;
    if (c == null || !mounted || _lecon == null) return;
    final p = c.value.position.inMilliseconds / 1000.0;
    var l = -1;
    for (var i = 0; i < _lignes.length; i++) {
      final d = _deb(i), f = _fin(i);
      if (d != null && f != null && p >= d - 0.05 && p < f + 0.25) {
        l = i;
        break;
      }
    }
    if (_arretA != null) {
      final f = _fin(_arretA!);
      if (f != null && p >= f + 0.15 && c.value.isPlaying) {
        c.pause();
        final fini = _arretA!;
        _arretA = null;
        if (_shadowApres == fini) {
          _shadowApres = null;
          _ecouter(fini);
        }
      }
    }
    // On ne garde que les moments où ils parlent : on saute le générique,
    // la musique et les explications entre les répliques.
    if (c.value.isPlaying && _arretA == null && l < 0 && _lignes.isNotEmpty) {
      double? prochain;
      for (var i = 0; i < _lignes.length; i++) {
        final d = _deb(i);
        if (d != null && d > p) {
          prochain = d;
          break;
        }
      }
      if (prochain != null) {
        if (prochain - p > 0.6 && !_saute) {
          _saute = true;
          c.seekTo(_ms(prochain - 0.2)).whenComplete(() => _saute = false);
        }
      } else {
        c.pause();
        c.seekTo(_ms((_deb(0) ?? 0) - 0.2));
        setState(() => _ligne = 0);
        return;
      }
    }
    if (l != _ligne || (p - _pos).abs() > 0.08) {
      final change = l != _ligne && l >= 0;
      setState(() {
        _pos = p;
        if (l >= 0) _ligne = l;
      });
      if (change) _defiler();
    }
  }

  void _defiler() {
    if (!_autoScroll) return;
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final ctx = _cles[_ligne]?.currentContext;
      if (ctx != null) {
        Scrollable.ensureVisible(ctx,
            alignment: 0.1, duration: const Duration(milliseconds: 350));
      }
    });
  }

  Future<void> _jouerLigne(int i, {bool arret = true}) async {
    final c = _ctrl;
    final d = _deb(i);
    if (c == null || d == null) return;
    if (_shadowApres != null && _shadowApres != i) _shadowApres = null;
    setState(() {
      _ligne = i;
      _pos = d;
      _score = null;
      _motsOk = [];
      _arretA = arret ? i : null;
    });
    _defiler();
    await c.seekTo(_ms(d - 0.15));
    await c.play();
  }

  void _lecturePause() {
    final c = _ctrl;
    if (c == null) return;
    if (c.value.isPlaying) {
      c.pause();
    } else {
      _arretA = null;
      _shadowApres = null;
      c.play();
    }
    setState(() {});
  }

  void _aller(int delta) {
    if (_lignes.isEmpty) return;
    var i = (_ligne < 0 ? 0 : _ligne) + delta;
    if (i < 0) i = 0;
    if (i >= _lignes.length) i = _lignes.length - 1;
    _jouerLigne(i);
  }

  // ------------------------------------------------------------ micro

  int? _shadowApres;
  bool _saute = false;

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

  // 🎤 Shadow : la vidéo joue la réplique, s'arrête, puis le micro s'ouvre.
  void _shadow() {
    if (_ecoute) {
      try {
        _stt.stop();
      } catch (_) {}
      return;
    }
    final i = _ligne < 0 ? 0 : _ligne;
    _shadowApres = i;
    _jouerLigne(i);
  }

  Future<void> _ecouter(int i) async {
    setState(() => _ecoute = true);
    List<String>? props;
    try {
      if (!_sttPret) _sttPret = await _stt.initialize();
      if (_sttPret) {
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
          localeId: _lxVoixLangue(widget.langue).replaceAll('-', '_'),
          listenFor: const Duration(seconds: 15),
          pauseFor: const Duration(seconds: 3),
        );
        props = await fin.future.timeout(const Duration(seconds: 20),
            onTimeout: () => dernier.isEmpty ? null : dernier);
      }
    } catch (_) {}
    if (!mounted) return;
    if (props == null || props.isEmpty) {
      setState(() => _ecoute = false);
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(
          content:
              Text('Je n\'ai rien entendu. Réessaie en parlant près du micro 🎤')));
      return;
    }
    final attendu = _mots((_lignes[i] as Map)['en'].toString());
    var meilleur = <bool>[];
    var mieux = -1;
    for (final p in props) {
      final ok = _comparer(attendu, _mots(p));
      final n = ok.where((b) => b).length;
      if (n > mieux) {
        mieux = n;
        meilleur = ok;
      }
    }
    final score = attendu.isEmpty ? 0 : (100 * mieux / attendu.length).round();
    if (score >= 80) {
      final l = _reussies[_cle(_lecon!)] ?? <int>[];
      if (!l.contains(i)) l.add(i);
      _reussies[_cle(_lecon!)] = l;
      await _sauver();
    }
    try {
      const FlutterScreentime().lexiSon(score >= 80 ? 'bon' : 'faux');
    } catch (_) {}
    setState(() {
      _ecoute = false;
      _score = score;
      _motsOk = meilleur;
    });
  }

  // ------------------------------------------------------------ écrans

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

  Widget _credit(_LxtCouleurs c) => Padding(
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 6),
        child: Text(
            (_data['credit'] ??
                    'Vidéos : VOA Learning English (learningenglish.voanews.com)')
                .toString(),
            textAlign: TextAlign.center,
            style: TextStyle(color: c.gris, fontSize: 11)),
      );

  Widget _liste(_LxtCouleurs c) {
    final niv = _niveaux[_niv] as Map;
    return Column(children: [
      _entete(c, '🎬 ' + niv['nom'].toString(), widget.retour),
      if (_niveaux.length > 1)
        SizedBox(
          height: 44,
          child: ListView(
            scrollDirection: Axis.horizontal,
            padding: const EdgeInsets.symmetric(horizontal: 16),
            children: [
              for (var n = 0; n < _niveaux.length; n++)
                Padding(
                  padding: const EdgeInsets.only(right: 8),
                  child: ChoiceChip(
                    label: Text((_niveaux[n] as Map)['court']?.toString() ??
                        'Niveau ${n + 1}'),
                    selected: n == _niv,
                    onSelected: (_) => setState(() => _niv = n),
                  ),
                ),
            ],
          ),
        ),
      Expanded(
        child: ListView(
          padding: const EdgeInsets.fromLTRB(16, 8, 16, 16),
          children: [
            for (var i = 0; i < _lecons.length; i++)
              () {
                final x = _lecons[i] as Map;
                final total = (x['lignes'] as List).length;
                final faites = (_reussies[_cle(i)] ?? const <int>[]).length;
                return GestureDetector(
                  onTap: () => _ouvrir(i),
                  child: Container(
                    margin: const EdgeInsets.only(bottom: 10),
                    padding: const EdgeInsets.all(12),
                    decoration: BoxDecoration(
                      color: c.carte,
                      borderRadius: BorderRadius.circular(18),
                      border: Border.all(
                          color: total > 0 && faites == total
                              ? _LxtCouleurs.vert
                              : c.bord),
                    ),
                    child: Row(children: [
                      Container(
                        width: 54,
                        height: 54,
                        decoration: BoxDecoration(
                          color: _LxtCouleurs.violet.withOpacity(0.12),
                          borderRadius: BorderRadius.circular(14),
                        ),
                        alignment: Alignment.center,
                        child: Text('${x['n'] ?? i + 1}',
                            style: const TextStyle(
                                color: _LxtCouleurs.violet,
                                fontSize: 20,
                                fontWeight: FontWeight.w900)),
                      ),
                      const SizedBox(width: 12),
                      Expanded(
                        child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Text(x['titre'].toString(),
                                  style: TextStyle(
                                      color: c.texte,
                                      fontSize: 16,
                                      fontWeight: FontWeight.w800)),
                              if (x['titre_fr'] != null)
                                Text(x['titre_fr'].toString(),
                                    style:
                                        TextStyle(color: c.gris, fontSize: 13)),
                              const SizedBox(height: 4),
                              Text('$faites / $total répliques réussies',
                                  style: TextStyle(
                                      color: faites == total && total > 0
                                          ? _LxtCouleurs.vert
                                          : c.gris,
                                      fontSize: 12,
                                      fontWeight: FontWeight.w700)),
                            ]),
                      ),
                      const Icon(Icons.play_circle_fill_rounded,
                          color: _LxtCouleurs.orange, size: 34),
                    ]),
                  ),
                );
              }(),
            _credit(c),
          ],
        ),
      ),
    ]);
  }

  // Le texte de la réplique : les mots s'allument au rythme de la vidéo.
  Widget _texte(_LxtCouleurs c, int i) {
    final l = _lignes[i] as Map;
    final mots = l['en'].toString().split(' ');
    final enCours = i == _ligne;
    final d = _deb(i), f = _fin(i);
    var allumes = 0;
    if (enCours && d != null && f != null && f > d) {
      final total = mots.fold<int>(0, (s, m) => s + m.length + 1);
      final frac = ((_pos - d) / (f - d)).clamp(0.0, 1.0);
      var cumul = 0;
      for (final m in mots) {
        cumul += m.length + 1;
        if (cumul / total <= frac + 0.02) allumes++;
      }
    }
    final ok = enCours && _motsOk.length == _mots(l['en'].toString()).length
        ? _motsOk
        : const <bool>[];
    var k = 0;
    return Text.rich(TextSpan(children: [
      for (var j = 0; j < mots.length; j++)
        () {
          Color col = enCours
              ? (j < allumes ? _LxtCouleurs.orange : c.texte)
              : c.texte.withOpacity(0.75);
          if (ok.isNotEmpty && _mots(mots[j]).isNotEmpty) {
            col = ok[k] ? _LxtCouleurs.vert : _LxtCouleurs.rouge;
            k += _mots(mots[j]).length;
          }
          return TextSpan(
              text: mots[j] + (j < mots.length - 1 ? ' ' : ''),
              style: TextStyle(
                  color: col,
                  fontSize: enCours ? 19 : 16,
                  fontWeight: enCours ? FontWeight.w800 : FontWeight.w600,
                  height: 1.35));
        }(),
    ]));
  }

  Widget _lecteur(_LxtCouleurs c) {
    final x = _l;
    final c2 = _ctrl;
    final reussies = _reussies[_cle(_lecon!)] ?? const <int>[];
    return Column(children: [
      _entete(c, x['titre'].toString(), () async {
        _ctrl?.removeListener(_suivre);
        await _ctrl?.pause();
        setState(() => _lecon = null);
      }),
      AspectRatio(
        aspectRatio: _pret && c2 != null ? c2.value.aspectRatio : 16 / 9,
        child: Container(
          color: Colors.black,
          child: _erreur
              ? const Center(
                  child: Padding(
                  padding: EdgeInsets.all(16),
                  child: Text(
                      'La vidéo ne se charge pas. Vérifie ta connexion internet 📶',
                      textAlign: TextAlign.center,
                      style: TextStyle(color: Colors.white)),
                ))
              : (!_pret || c2 == null)
                  ? const Center(
                      child:
                          CircularProgressIndicator(color: _LxtCouleurs.orange))
                  : GestureDetector(
                      onTap: _lecturePause,
                      child: Stack(fit: StackFit.expand, children: [
                        VideoPlayer(c2),
                        if (!c2.value.isPlaying)
                          const Center(
                              child: Icon(Icons.play_circle_fill_rounded,
                                  color: Colors.white70, size: 64)),
                        Align(
                          alignment: Alignment.bottomCenter,
                          child: VideoProgressIndicator(c2,
                              allowScrubbing: false,
                              colors: const VideoProgressColors(
                                  playedColor: _LxtCouleurs.orange)),
                        ),
                      ]),
                    ),
        ),
      ),
      Expanded(
        child: ListView(
          padding: const EdgeInsets.fromLTRB(16, 12, 16, 12),
          children: [
            for (var i = 0; i < _lignes.length; i++)
              Container(
                key: _cles.putIfAbsent(i, () => GlobalKey()),
                margin: const EdgeInsets.only(bottom: 8),
                padding: const EdgeInsets.all(10),
                decoration: BoxDecoration(
                  color: i == _ligne
                      ? _LxtCouleurs.orange.withOpacity(0.10)
                      : Colors.transparent,
                  borderRadius: BorderRadius.circular(14),
                ),
                child: InkWell(
                  onTap: () => _jouerLigne(i),
                  child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Row(children: [
                          Text((_lignes[i] as Map)['qui'].toString(),
                              style: const TextStyle(
                                  color: _LxtCouleurs.violet,
                                  fontWeight: FontWeight.w900,
                                  fontSize: 13)),
                          if (reussies.contains(i))
                            const Padding(
                              padding: EdgeInsets.only(left: 6),
                              child: Icon(Icons.check_circle,
                                  color: _LxtCouleurs.vert, size: 16),
                            ),
                        ]),
                        const SizedBox(height: 2),
                        _texte(c, i),
                        if ((_lignes[i] as Map)['fr'] != null && i == _ligne)
                          Padding(
                            padding: const EdgeInsets.only(top: 4),
                            child: Text((_lignes[i] as Map)['fr'].toString(),
                                style: TextStyle(
                                    color: c.gris,
                                    fontSize: 13,
                                    fontStyle: FontStyle.italic)),
                          ),
                        if (i == _ligne && _score != null)
                          Padding(
                            padding: const EdgeInsets.only(top: 4),
                            child: Text(
                                _score! >= 80
                                    ? '🎉 Bravo ! $_score %'
                                    : '💪 $_score % — réessaie !',
                                style: TextStyle(
                                    color: _score! >= 80
                                        ? _LxtCouleurs.vert
                                        : _LxtCouleurs.orange,
                                    fontWeight: FontWeight.w800)),
                          ),
                      ]),
                ),
              ),
            _credit(c),
          ],
        ),
      ),
      // Barre de commandes comme Speakfox
      Container(
        padding: const EdgeInsets.fromLTRB(10, 8, 10, 10),
        decoration: BoxDecoration(
          color: c.carte,
          border: Border(top: BorderSide(color: c.bord)),
        ),
        child: SafeArea(
          top: false,
          child: Row(
            mainAxisAlignment: MainAxisAlignment.spaceEvenly,
            children: [
              _bouton(
                  c,
                  Icons.format_line_spacing_rounded,
                  'Auto',
                  _autoScroll,
                  () => setState(() => _autoScroll = !_autoScroll)),
              _bouton(c, Icons.skip_previous_rounded, '', false, () => _aller(-1)),
              _bouton(
                  c,
                  (c2 != null && c2.value.isPlaying)
                      ? Icons.pause_rounded
                      : Icons.play_arrow_rounded,
                  '',
                  true,
                  _lecturePause),
              _bouton(c, Icons.skip_next_rounded, '', false, () => _aller(1)),
              _bouton(c, _ecoute ? Icons.hearing_rounded : Icons.mic_rounded,
                  _ecoute ? '…' : 'Shadow', _ecoute, _shadow),
            ],
          ),
        ),
      ),
    ]);
  }

  Widget _bouton(_LxtCouleurs c, IconData ic, String txt, bool actif,
          VoidCallback f) =>
      GestureDetector(
        onTap: f,
        child: Container(
          padding: EdgeInsets.symmetric(horizontal: txt.isEmpty ? 12 : 14, vertical: 10),
          decoration: BoxDecoration(
            color: actif ? _LxtCouleurs.violet : c.doux,
            borderRadius: BorderRadius.circular(16),
          ),
          child: Row(mainAxisSize: MainAxisSize.min, children: [
            Icon(ic, color: actif ? Colors.white : _LxtCouleurs.violet, size: 24),
            if (txt.isNotEmpty) ...[
              const SizedBox(width: 4),
              Text(txt,
                  style: TextStyle(
                      color: actif ? Colors.white : _LxtCouleurs.violet,
                      fontWeight: FontWeight.w800)),
            ],
          ]),
        ),
      );

  @override
  Widget build(BuildContext context) {
    final c = _LxtCouleurs();
    if (!_charge) {
      return Container(
          color: c.fond,
          child: const Center(
              child: CircularProgressIndicator(color: _LxtCouleurs.orange)));
    }
    if (_niveaux.isEmpty) {
      return Container(
        color: c.fond,
        child: Column(children: [
          _entete(c, '🎬 Vidéos', widget.retour),
          Expanded(
            child: Center(
              child: Text('Les vidéos arrivent bientôt dans cette langue 🦊',
                  style: TextStyle(color: c.gris, fontSize: 16)),
            ),
          ),
        ]),
      );
    }
    return Container(
        color: c.fond, child: _lecon == null ? _liste(c) : _lecteur(c));
  }
}
