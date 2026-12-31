#!/usr/bin/env python3
"""Indices of स्तोत्रमहोदधिः, from the stotra files listed in stotras.tex.

  python3 scripts/indices.py            write stotra-data.tex and indices-data.tex (read by stotramahodadhi-itihaasa.tex)
  python3 scripts/indices.py --report   what was worked out here and not taken from the metadata, and where the two differ

The metadata block of a file wins. Where it is silent: the metre is scanned (chandas.py), the source and the author
are read from the closing line, the deity is the group in stotras.tex, and the categories come from the title.
"""
import collections, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import chandas

NARACHA = 'पञ्चचामरम् (नाराचम्)'    # one metre, two names
MIXED = 'नानावृत्तानि'
NOT_VERSE = {'NamaRamayanam', 'GitaGovindam', 'sita-vivaha-churnika', 'DhyanaShloka', 'NityaShloka'}    # songs, prose and collections: their few verses do not name the metre
CHANDAS = {'Anushtup': 'अनुष्टुप्', 'Vasantatilaka': 'वसन्ततिलका', 'Bhujanga Prayatam': 'भुजङ्गप्रयातम्', 'Shardulavikriditam': 'शार्दूलविक्रीडितम्',
    'Naracha': NARACHA, 'Panchachamara': NARACHA, 'Totakam': 'तोटकम्', 'Shikharini': 'शिखरिणी', 'Upajati': 'उपजातिः', 'Sragdhara': 'स्रग्धरा',
    'Trishtup': 'त्रिष्टुप्', 'Pramanika': 'प्रमाणिका', 'Pushpitagra': 'पुष्पिताग्रा', 'Sragvini': 'स्रग्विणी', 'Shravanabharanam': 'श्रवणाभरणम्', 'Arya': 'आर्या',
    'Bala': 'उपजातिः', 'Drutavilambitam': 'द्रुतविलम्बितम्', 'Charana Shringa Rahita': 'चरणशृङ्गरहितम्',
    'Indravajra': 'इन्द्रवज्रा', 'Aupacchandasikam': 'औपच्छन्दसिकम्', 'Dodhakam': 'दोधकम्', 'Mattamayuram': 'मत्तमयूरम्', 'Induvadana': 'इन्दुवदना', 'Charchari': 'चर्चरी', 'Giti': 'गीतिः'}
DEITY = {'Shiva': 'शिवः', 'Shakti': 'शक्तिः', 'Krishna': 'कृष्णः', 'Rama': 'रामः', 'Surya': 'सूर्यः', 'Venkatesha': 'वेङ्कटेशः', 'Ganesha': 'गणेशः', 'Saraswati': 'सरस्वती',
    'Vishnu': 'विष्णुः', 'Lakshmi': 'लक्ष्मीः', 'Hanuman': 'हनूमान्', 'Subrahmanya': 'सुब्रह्मण्यः', 'Shasta': 'शास्ता', 'Navagraha': 'नवग्रहाः', 'Dakshinamurti': 'दक्षिणामूर्तिः',
    'Chandra': 'नवग्रहाः', 'Angaraka': 'नवग्रहाः', 'Budha': 'नवग्रहाः', 'Brihaspati': 'नवग्रहाः', 'Shukra': 'नवग्रहाः', 'Shanaishchara': 'नवग्रहाः', 'Rahu': 'नवग्रहाः',
    'Ketu': 'नवग्रहाः', 'Ganga': 'नद्यः', 'Narmada': 'नद्यः', 'Sita': 'सीता', 'Guruvayupurisha': 'कृष्णः', 'Nataraja': 'शिवः', 'Guru': 'गुरवः', 'Adi Shankaracharya': 'गुरवः',
    'Guru Parampara': 'गुरवः', 'Gayatri': 'गायत्री', 'Yama': 'यमः', 'Nrisimha': 'नृसिंहः', 'Hayagriva': 'हयग्रीवः', 'Goda': 'गोदा', 'Kubera': 'कुबेरः', 'Paramatma': 'परब्रह्म',
    'Svadha': 'अन्ये', 'Bharata Mata': 'अन्ये', 'Others': 'अन्ये'}
TITLE_DEITY = [('सङ्क्षेपरामायण', 'रामः'), ('नृसिंह', 'नृसिंहः'), ('दक्षिणामूर्ति', 'दक्षिणामूर्तिः'), ('धन्वन्तरि', 'धन्वन्तरिः'), ('धन्वन्तर्य', 'धन्वन्तरिः'), ('तुलस', 'तुलसी'), ('महागणपति', 'गणेशः'),
    ('सन्तानगोपाल', 'कृष्णः'), ('शिव', 'शिवः'), ('मातृभूत', 'शिवः'), ('कार्त्तिकेय', 'सुब्रह्मण्यः'), ('अर्धनारीश्वर', 'शिवः'), ('व्यास', 'गुरवः'), ('जगद्गुरु', 'गुरवः'),
    ('गुरुपरम्परा', 'गुरवः'), ('ललिता', 'शक्तिः'), ('सौन्दर्यलहरी', 'शक्तिः'), ('यमभय', 'यमः')]
GROUP = {'ganesha': 'Ganesha', 'venkatesha': 'Venkatesha', 'rama': 'Rama', 'hanuman': 'Hanuman', 'krishna': 'Krishna', 'vishnu': 'Vishnu', 'shiva': 'Shiva', 'guru': 'Guru', 'shakti': 'Shakti',
    'lakshmi': 'Lakshmi', 'saraswati': 'Saraswati', 'subrahmanya': 'Subrahmanya', 'shasta': 'Shasta', 'navagraha': 'Surya', 'nadi': 'Ganga', 'adhyatma-ramayana-stotras': 'Rama'}
SOURCE = {'Ramayanam': 'वाल्मीकिरामायणम्', 'Adhyatma Ramayanam': 'अध्यात्मरामायणम्', 'Ananda Ramayanam': 'आनन्दरामायणम्', 'Mahabharatam': 'महाभारतम्', 'Bhagavatam': 'श्रीमद्भागवतम्',
    'Devi Bhagavatam': 'देवीभागवतम्', 'Skanda Puranam': 'स्कन्दपुराणम्', 'Padma Puranam': 'पद्मपुराणम्', 'Brahmanda Puranam': 'ब्रह्माण्डपुराणम्', 'Brahmavaivarta Puranam': 'ब्रह्मवैवर्तपुराणम्',
    'Bhavishya Puranam': 'भविष्यपुराणम्', 'Bhavishyottara Puranam': 'भविष्योत्तरपुराणम्', 'Agni Puranam': 'अग्निपुराणम्', 'Brahma Puranam': 'ब्रह्मपुराणम्', 'Ganesha Puranam': 'गणेशपुराणम्', 'Narada Puranam': 'नारदपुराणम्',
    'Varaha Puranam': 'वराहपुराणम्', 'Matsya Puranam': 'मत्स्यपुराणम्', 'Sudarshana Samhita': 'सुदर्शनसंहिता', 'Agastyasara Samhita': 'अगस्त्यसारसंहिता', 'Shankara Samhita': 'शङ्करसंहिता',
    'Halasya Mahatmyam': 'हालास्यमाहात्म्यम्', 'Kamakshi Vilasam': 'कामाक्षीविलासः', 'Shakta Pramodam': 'शाक्तप्रमोदः', 'Lalitagama': 'ललितागमः', 'Shiva Rahasyam': 'शिवरहस्यम्', 'Rudrayamala': 'रुद्रयामलम्'}
COLOPHON = [('ध्यात्मरामायणे', 'अध्यात्मरामायणम्'), ('नन्दरामायणे', 'आनन्दरामायणम्'), ('मद्रामायणे', 'वाल्मीकिरामायणम्'), ('वाल्मीकीये', 'वाल्मीकिरामायणम्'), ('महाभारते', 'महाभारतम्'), ('देवीभागवते', 'देवीभागवतम्'), ('मद्भागवते', 'श्रीमद्भागवतम्'),
    ('स्कान्दे', 'स्कन्दपुराणम्'), ('स्कन्दपुराणे', 'स्कन्दपुराणम्'), ('स्कान्दपुराणे', 'स्कन्दपुराणम्'), ('पाद्मे', 'पद्मपुराणम्'), ('पद्मपुराणे', 'पद्मपुराणम्'), ('पाद्मपुराणे', 'पद्मपुराणम्'), ('ब्रह्मवैवर्त', 'ब्रह्मवैवर्तपुराणम्'),
    ('ब्रह्माण्ड', 'ब्रह्माण्डपुराणम्'), ('भविष्योत्तर', 'भविष्योत्तरपुराणम्'), ('भविष्यपुराणे', 'भविष्यपुराणम्'), ('विष्णुपुराणे', 'विष्णुपुराणम्'), ('वामनपुराणे', 'वामनपुराणम्'), ('वराहपुराणे', 'वराहपुराणम्'), ('वाराहपुराणे', 'वराहपुराणम्'),
    ('मत्स्यपुराणे', 'मत्स्यपुराणम्'), ('मात्स्ये', 'मत्स्यपुराणम्'), ('लिङ्गपुराणे', 'लिङ्गपुराणम्'), ('शिवपुराणे', 'शिवपुराणम्'), ('नारदपुराणे', 'नारदपुराणम्'), ('नारदीय', 'नारदपुराणम्'), ('गरुडपुराणे', 'गरुडपुराणम्'),
    ('मार्कण्डेयपुराणे', 'मार्कण्डेयपुराणम्'), ('साम्बपुराणे', 'साम्बपुराणम्'), ('रुद्रयामले', 'रुद्रयामलम्'), ('शिवरहस्ये', 'शिवरहस्यम्')]
# the names a listener would look for; speakers inside a purana are in the title already
AUTHOR = {'Prativadibhayankaram Annan': 'प्रतिवादिभयङ्करम् अण्णन्', 'Bilvamangala': 'बिल्वमङ्गलः', 'Jayadeva': 'जयदेवः', 'Vedanta Deshika': 'वेदान्तदेशिकः', 'Varavaramuni': 'वरवरमुनिः', 'Prithivipati Suri': 'पृथिवीपतिसूरिः',
    'Adi Shankaracharya': 'आदिशङ्कराचार्यः', 'Vallabhacharya': 'वल्लभाचार्यः', 'Ramanuja': 'रामानुजाचार्यः', 'Appayya Dikshita': 'अप्पय्यदीक्षितः', 'Patanjali': 'पतञ्जलिः', 'Pushpadanta': 'पुष्पदन्तः',
    'Kalidasa': 'कालिदासः', 'Tulasidas': 'तुलसीदासः', 'Sadashiva Brahmendra': 'सदाशिवब्रह्मेन्द्रः', 'Totakaracharya': 'तोटकाचार्यः', 'Kuresha': 'कूरेशः', 'Budha Kaushika': 'बुधकौशिकः',
    'Nrsimha Bharati': 'नृसिंहभारती', 'Anantarama Dikshita': 'अनन्तरामदीक्षितः', 'Chandrashekharendra Saraswati': 'चन्द्रशेखरेन्द्रसरस्वती', 'Bankim Chandra Chattopadhyay': 'बङ्किमचन्द्रः'}
KIND = [(r'सहस्र-?नाम', 'सहस्रनामस्तोत्राणि'), ('त्रिशती', 'त्रिशती'), (r'शत(दिव्यस्थानीय)?नाम', 'अष्टोत्तरशतनामस्तोत्राणि'), (r'(द्वादश|षोडश|विंशति|महामन्त्र|एकविंशति)-?नाम', 'लघु नामस्तोत्राणि'),
    ('पञ्चरत्न', 'पञ्चरत्नानि'), ('भुजङ्ग', 'भुजङ्गस्तोत्राणि'), ('ष्टकम्', 'अष्टकानि'), ('प्रातः', 'प्रातःस्मरणस्तोत्राणि'), ('दशकम्|पञ्चकम्|शतकम्', 'दशकादीनि'),
    ('कवच|रक्षा', 'कवचानि'), ('सुप्रभात', 'सुप्रभातानि'), ('गद्य|चूर्णिका|दण्डक', 'गद्यानि दण्डकानि च'), ('मङ्गला', 'मङ्गलानि'), ('स्तवः|स्तवराज|स्तवनम्|स्तवम्', 'स्तवाः'), ('स्तुतिः', 'स्तुतयः'),
    ('गीता|उपदेश|ोपदेश|हृदयम्|सम्भाषण|संवाद', 'गीतोपदेशाः')]
# collections: every titled part is indexed under its own name and links to its own place (\label{f:file:2} is the second title)
PARTS = {'NityaShloka': 'नित्यस्मरणानि', 'RogaNivaranaShloka': None}
PART_DEITY = [('हरि', 'विष्णुः'), ('यमधर्म', 'यमः')]
KIND_ORDER = ['नित्यस्मरणानि'] + [k for _, k in KIND] + ['स्तोत्राणि']
AKSHARA = 'अआइईउऊऋॠऌएऐओऔकखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसह'


def strip(t): return re.sub(r'\s+', ' ', re.sub(r'\\\w+\*?(\[.*?\])?|[{}]', '', t)).strip()


def files():
    for l in open('stotras.tex', encoding='utf-8'):
        m = re.search(r'\\input\{"?(stotras/.*?)(?:\.tex)?"?\}', re.sub(r'(?<!\\)%.*', '', l))
        if m: yield m[1]


def parts(f):
    """[(reference, text)]: the whole file, or one for each title of a collection"""
    raw = open(f + '.tex', encoding='utf-8').read()
    if os.path.basename(f) not in PARTS: return [(f, raw)]
    ps = re.split(r'(?m)^(?=\\sect\{)', raw)[1:]
    return [(f if n == 1 else f'{f}:{n}', p) for n, p in enumerate(ps, 1)]


def title(raw):
    t = re.sub(r'(?<!\\)%.*', '', raw)
    m = next((m for c in ('sect|chapt', 'dnsub') for m in [re.search(r'\\(?:%s)\{((?:[^{}]|\{[^{}]*\})*)\}' % c, t)] if m), None); return strip(m[1]) if m else None


def entry(f, raw):
    ref, f = f, f.split(':')[0]; name = os.path.basename(f); t = re.sub(r'(?<!\\)%.*', '', raw)
    meta = {k: v.strip() for k, v in re.findall(r'(?m)^% (\w+):\s*(.+)$', raw)}
    if not title(raw): return None
    e = {'file': ref, 'title': title(raw), 'guess': []}
    close = ' '.join(x for x in t.split('\n')[-12:])
    def pick(key, table, other):
        known = [table[v.strip()] for v in meta.get(key, '').split(',') if v.strip() in table]
        if known: return list(dict.fromkeys(known))
        x = other()
        if x: e['guess'].append(key)
        return x
    e['source'] = pick('source', SOURCE, lambda: ['अध्यात्मरामायणम्'] if 'adhyatma-ramayana' in f else next(([n] for w, n in COLOPHON if w in close), []))
    e['author'] = pick('composer', AUTHOR, lambda: ['आदिशङ्कराचार्यः'] if re.search(r'ङ्कराचार्य(विरचित|कृत)|ङ्कराचार्येण|ङ्करभगवत', close) and 'composer' not in meta else [])
    e['deity'] = pick('deity', DEITY, lambda: next(([n] for w, n in (PART_DEITY if name in PARTS else []) + TITLE_DEITY if w in e['title']), None) or [DEITY.get(GROUP.get(f.split('/')[1]), 'अन्ये')])
    vs = [v for v in chandas.verses(raw) if v]; c = collections.Counter(chandas.verse(v) for v in vs); c.pop('त्रिष्टुप्/जगती', None)
    trio = [k for k in ('इन्द्रवज्रा', 'उपेन्द्रवज्रा', 'उपजातिः') if c[k]]
    if len(trio) > 1: n = sum(c.pop(k) for k in trio); c['उपजातिः'] = n
    if c['पञ्चचामरम्']: c[NARACHA] = c.pop('पञ्चचामरम्')
    top = max(((n, k) for k, n in c.items() if k), default=(0, None))
    e['scan'] = top[1] if vs and top[0] >= .6 * len(vs) else MIXED if vs and sum(n for k, n in c.items() if k) >= .7 * len(vs) else None
    if f.split('/')[-1] in NOT_VERSE: e['scan'] = None
    e['seen'] = {k for k in c if k}; e['chandas'] = pick('chandas', CHANDAS, lambda: [e['scan']] if e['scan'] else [])
    e['kind'] = [k for w, k in KIND if re.search(w, e['title'])][:2] or ['स्तोत्राणि']
    if 'शतकम्' in e['title']: e['kind'] = ['दशकादीनि']
    if PARTS.get(name): e['kind'] = [PARTS[name]]
    if any('नाम' in k for k in e['kind']): e['kind'] = e['kind'][:1]
    first = next((v for v in vs if not re.search(r'शुक्लाम्बरधरं|उवाच|ऊचुः', v[0])), None)
    e['first'] = strip(first[0]) if first else None
    return e


def key(s):
    s = re.sub(r'^(ॐ|श्री-?)\s*', '', s); return [AKSHARA.find(c) if c in AKSHARA else 60 + ord(c) - 0x900 for c in s if '\u0900' <= c <= '\u097f']


def main():
    es = [e for f in files() for e in [entry(*p) for p in parts(f)] if e]
    if '--report' in sys.argv:
        for k in ('chandas', 'source', 'author'):
            print(f'== {k}: worked out for'); [print('  ', e['file'][8:], '→', *e[k]) for e in es if {'author': 'composer'}.get(k, k) in e['guess']]
        print('== metre: metadata and scansion differ'); [print('  ', e['file'][8:], *e['chandas'], '/', e['scan']) for e in es if e['scan'] and 'chandas' not in e['guess'] and e['scan'] not in e['chandas']]
        print('== recorded metre not found in any verse'); [print('  ', e['file'][8:], *e['chandas']) for e in es if e['chandas'] and not e['guess'].count('chandas') and not e['seen'] & set(e['chandas'])]
        print('== no metre'); print('  ', *(e['file'][8:] for e in es if not e['chandas']))
        return
    out = ['% Written by scripts/indices.py: do not edit. Run it again after changing stotras.tex or a metadata block.']
    for e in es:
        m = [', '.join(e['chandas'][:2]), ''.join(e['source'][:1]), ''.join(e['author'][:1])]
        if any(m) and ':' not in e['file']: out.append('\\stotradata{%s}{\\stotraline{%s}{%s}{%s}}' % (e['file'], *m))
    open('stotra-data.tex', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); out = out[:1]
    def index(title, field, order=None, least=1):
        g = collections.defaultdict(list)
        for e in es:
            for v in e[field]: g[v].append(e)
        ks = [k for k in order if k in g] if order else sorted(g, key=lambda k: (k in ('अनुष्टुप्', MIXED), -len(g[k]), key(k)))    # the long अनुष्टुप् list comes last
        out.append('\\stotraindex{%s}{%%' % title)
        for k in ks:
            if len(g[k]) < least: continue
            out.append('\\indexgroup{%s}' % k); out.extend('\\indexentry{%s}{%s}' % (e['title'], e['file']) for e in sorted(g[k], key=lambda e: key(e['title'])))
        out.append('}')
    index('स्तोत्रप्रकारसूची', 'kind', KIND_ORDER); index('देवतासूची', 'deity'); index('छन्दःसूची', 'chandas'); index('मूलग्रन्थसूची', 'source'); index('कविसूची', 'author')
    import phala    # indices/phala.tsv, kala.tsv, kshetra.tsv: what each stotra is recited for, when, and where
    for table, note in (('phala', 'फलश्रुतौ नोक्तम्, आचारात् कथातो वा'), ('kala', 'स्तोत्रे नोक्तम्, आचारात् कथातो वा'), ('kshetra', 'स्तोत्रे नोक्तम्, आचारात् कथातो वा')):
        rows, errors = phala.load(table)
        if errors: sys.exit('\n'.join(errors))
        out.append('\\stotraindex{%s}{%%\n\\indexnote{† %s}' % (phala.TITLES[table][0], note))
        for k, sa, _ in phala.TABLES[table]:
            r = [x for x in rows if x['heading'] == k]
            if not r: sys.exit(f'{table}: nothing under {k}')
            out.append('\\indexgroup{%s}' % sa)
            out.extend('\\indexentry{%s%s}{%s}' % (x['title'], '\\,†' if x['evidence'] in ('custom', 'story') else '', x['ref']) for x in sorted(r, key=lambda x: key(x['title'])))
        out.append('}')
    out.append('\\stotraindex{आद्यपादसूची}{%'); last = ''
    for e in sorted((e for e in es if e['first']), key=lambda e: key(e['first'])):
        w = e['first'].split(); s = ' '.join(w[:4]) if len(' '.join(w[:4])) < 34 else ' '.join(w[:3]); s = s.rstrip('-'); a = re.sub(r'^(ॐ|श्री-?)\s*', '', s)[:1]
        if a != last: out.append('\\indexletter{%s}' % a); last = a
        out.append('\\indexentry{%s}{%s}' % (s, e['file']))
    out.append('}'); open('indices-data.tex', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(len(list(files())), 'files,', len(es), 'titles')


if __name__ == '__main__': main()
