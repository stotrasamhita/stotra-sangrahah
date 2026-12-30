#!/usr/bin/env python3
"""Check the tables of indices/ (what a stotra is recited for, when, and where) and print them as readable lists.

  python3 scripts/phala.py                     check all three: every stotra is in stotras.tex, every quote is in its file
  python3 scripts/phala.py --list              indices/phala.tsv by heading (Markdown); also: kala --list, kshetra --list
"""
import collections, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import indices

HEADINGS = [('santana', 'सन्तानम्', 'children'), ('bala', 'बालरक्षा', "children's health and protection"), ('vivaha', 'विवाहः सौभाग्यं च', 'marriage and married life'),
    ('arogya', 'आरोग्यम् आयुश्च', 'health and long life'), ('vidya', 'विद्या वाक् च', 'learning and speech'), ('dhana', 'धनम् ऐश्वर्यं च', 'wealth; freedom from debt'),
    ('jaya', 'जयः', 'victory'), ('bhaya', 'भयनिवृत्तिः', 'protection in danger, travel, captivity, bad dreams'), ('graha', 'ग्रहपीडानिवृत्तिः', 'planets and eclipses'),
    ('vighna', 'विघ्ननिवृत्तिः कार्यसिद्धिश्च', 'no obstacles; success in a task'), ('pitr', 'पितरः', 'the ancestors'), ('anta', 'अन्तकालः', 'the hour of death'),
    ('papa', 'पापक्षयः', 'sins removed; forgiveness'), ('moksha', 'भक्तिर्मोक्षश्च', 'devotion and liberation')]
KALA = [('pratah', 'प्रातः', 'morning'), ('snana', 'स्नानकालः', 'bathing'), ('yatra', 'यात्रारम्भः', 'setting out on a journey'), ('vivaha', 'विवाहमहोत्सवः', 'a wedding'),
    ('shraddha', 'श्राद्धम्', 'śrāddha: Mahālaya and the days of the ancestors'),
    ('ravi', 'भानुवासरः', 'Sunday'), ('soma', 'सोमवासरः', 'Monday'), ('mangala', 'भौमवासरः', 'Tuesday'), ('budha', 'बुधवासरः', 'Wednesday'), ('guru', 'गुरुवासरः', 'Thursday'),
    ('shukra', 'भृगुवासरः', 'Friday'), ('shani', 'स्थिरवासरः', 'Saturday'),
    ('chaturthi', 'चतुर्थी', 'caturthī'), ('panchami', 'पञ्चमी', 'pañcamī'), ('saptami', 'सप्तमी', 'saptamī'), ('ashtami', 'अष्टमी', 'aṣṭamī'), ('ekadashi', 'एकादशी', 'ekādaśī'),
    ('dvadashi', 'द्वादशी', 'dvādaśī'), ('trayodashi', 'त्रयोदशी', 'trayodaśī'), ('pradosha', 'प्रदोषः', 'pradoṣa'), ('pushya', 'पुष्यनक्षत्रम्', 'the nakṣatra Puṣya'), ('grahana', 'ग्रहणम्', 'an eclipse'),
    ('ramanavami', 'श्रीरामनवमी', 'Rāmanavamī: Caitra, śukla 9'), ('shankara', 'श्रीशङ्करजयन्ती', 'Śaṅkara-jayantī: Vaiśākha, śukla 5'), ('nrisimha', 'श्रीनृसिंहजयन्ती', 'Nṛsiṃha-jayantī: Vaiśākha, śukla 14'), ('dashahara', 'गङ्गादशहरा', 'Gaṅgā-daśaharā: Jyeṣṭha, śukla 10'),
    ('vyasa', 'व्यासपूर्णिमा', 'Vyāsa-pūrṇimā: Āṣāḍha, full moon'), ('hayagriva', 'श्रीहयग्रीवजयन्ती', 'Hayagrīva-jayantī: Śrāvaṇa, full moon'), ('janmashtami', 'श्रीकृष्णजन्माष्टमी', 'Kṛṣṇa-janmāṣṭamī: Śrāvaṇa, kṛṣṇa 8'), ('vinayaka', 'श्रीविनायकचतुर्थी', 'Vināyaka-caturthī: Bhādrapada, śukla 4'),
    ('navaratri', 'शरन्नवरात्रम्', 'Śarannavarātra: Āśvina, śukla 1–9'), ('sarasvati', 'सरस्वतीपूजा', 'Sarasvatī-pūjā: in Śarannavarātra'), ('annabhisheka', 'अन्नाभिषेकः', 'Annābhiṣeka: Āśvina, full moon'), ('tula', 'तुलास्नानम्', 'Tulā-snāna: the solar month of Tulā'), ('kamakshi', 'श्रीकामाक्ष्याविर्भावः', 'Kāmākṣī’s day: Tulā, Pūrvaphalgunī'),
    ('dhanvantari', 'श्रीधन्वन्तरिजयन्ती', 'Dhanvantari-jayantī: Āśvina, kṛṣṇa 13'), ('dipavali', 'दीपावली', 'Dīpāvalī: Āśvina, kṛṣṇa 14 and 30'), ('karttika', 'कार्त्तिकमासः', 'Kārttika: the month'), ('skanda', 'स्कन्दषष्ठी', 'Skanda-ṣaṣṭhī: Kārttika, śukla 6'), ('tulasi', 'तुलसीविवाहः', 'Tulasī-vivāha: Kārttika, śukla 12'),
    ('margashirsha', 'मार्गशीर्षमासः', 'Mārgaśīrṣa: the month, and Dhanurmāsa'), ('ratha', 'रथसप्तमी', 'Ratha-saptamī: Māgha, śukla 7'), ('shivaratri', 'महाशिवरात्रिः', 'Mahāśivarātri: Māgha, kṛṣṇa 14')]
KSHETRA = [('tirumala', 'तिरुमला (वेङ्कटाचलः)', 'Tirumala'), ('kanchi', 'काञ्चीपुरम्', 'Kāñcīpuram'), ('kashi', 'काशी', 'Kāśī'), ('srirangam', 'श्रीरङ्गम्', 'Śrīraṅgam'), ('guruvayur', 'गुरुवातपुरम्', 'Guruvāyūr'),
    ('madurai', 'मधुरा (हालास्यम्)', 'Madurai'), ('chidambaram', 'चिदम्बरम्', 'Cidambaram'), ('trichy', 'त्रिशिरःपुरम्', 'Tiruccirāppaḷḷi'), ('vaidyanatha', 'वैद्यनाथक्षेत्रम्', 'Vaidīśvaraṉ Kōyil'), ('virinchipuram', 'विरिञ्चिपुरम्', 'Viriñcipuram'),
    ('tiruchendur', 'जयन्तीपुरम्', 'Tiruccendūr'), ('shabarimala', 'शबरिगिरिः', 'Śabarimala'), ('shringeri', 'शृङ्गगिरिः', 'Śṛṅgeri'), ('kashmira', 'काश्मीरशारदापीठम्', 'Śāradāpīṭha, Kāśmīra'), ('villiputtur', 'श्रीधन्विपुरम्', 'Śrīvilliputtūr'),
    ('setu', 'सेतुः (रामेश्वरम्)', 'Rāmeśvaram'), ('visalur', 'तिरुविशनल्लूर्', 'Tiruviśanallūr'), ('prayaga', 'प्रयागः', 'Prayāga'), ('nadi', 'नदीतीराणि', 'the banks of rivers'), ('bahu', 'अनेकक्षेत्राणि', 'many places in one stotra')]
TABLES = {'phala': HEADINGS, 'kala': KALA, 'kshetra': KSHETRA}
TITLES = {'phala': ('फलसूची', 'which stotra for what'), 'kala': ('कालसूची', 'which stotra when'), 'kshetra': ('क्षेत्रसूची', 'the stotras of each kṣetra')}
EVIDENCE = {'verse', 'prayer', 'story', 'custom'}


def squash(t): return re.sub(r'[\s~\u200b-\u200d]+', ' ', t.replace('\u200c', '').replace('\u200d', '')).strip()


def load(table='phala'):
    """rows (dicts) and errors"""
    stotras = {os.path.basename(f): indices.parts(f) for f in indices.files()}
    rows, errors, seen = [], [], set()
    for n, l in enumerate(open(f'indices/{table}.tsv', encoding='utf-8'), 1):
        if l.startswith('#') or not l.strip(): continue
        c = l.rstrip('\n').split('|')
        if len(c) != 6: errors.append(f'{n}: {len(c)} fields'); continue
        x = dict(zip(('name', 'heading', 'main', 'evidence', 'quote', 'note'), c)); name, _, part = x['name'].partition(':')
        if name not in stotras: errors.append(f'{n}: {name} is not in stotras.tex'); continue
        if x['heading'] not in {h[0] for h in TABLES[table]} or x['evidence'] not in EVIDENCE or x['main'] not in ('', '*'): errors.append(f'{n}: bad heading, evidence or mark')
        if x['evidence'] in ('verse', 'prayer') and not x['quote'] or x['evidence'] == 'custom' and x['quote']: errors.append(f'{n}: {name}: quote and evidence do not go together')
        ps = [(ref, indices.title(t)) for ref, t in stotras[name]
              if part in (indices.title(t) or '') and squash(x['quote']) in squash(re.sub(r'(?<!\\)%.*', '', t))]
        if not ps: errors.append(f'{n}: {name}: not in the file: {x["quote"] or part}'); continue
        x['ref'], x['title'] = ps[0]
        if not x['title']: errors.append(f'{n}: {name} has no title to link to'); continue
        if (x['ref'], x['heading']) in seen: errors.append(f'{n}: {x["ref"]} twice under {x["heading"]}')
        seen.add((x['ref'], x['heading'])); rows.append(x)
    return rows, errors


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    names = [a for a in sys.argv[1:] if a in TABLES]
    if '--list' in sys.argv:
        n = (names or ['phala'])[0]; rows, errors = load(n)
        if errors: sys.exit('\n'.join(errors))
        say = {'phala': 'chiefly for this', 'kala': 'chiefly for this time', 'kshetra': 'the stotra of this place'}[n]
        print(f'# {TITLES[n][0]}: {TITLES[n][1]}\n')
        print(f'Made by `python3 scripts/phala.py {n} --list > indices/{n}.md` from `indices/{n}.tsv`; correct the table, not this page.\n')
        print(f'**Bold**: {say} (an editorial judgement, not shown in the book). Every quote is from the stotra as printed. '
              'No label: a verse or the closing line says so. *prayer*: the stotra asks for it. *story*: told of the stotra. *custom*: in use, with no verse behind it.')
        for key, sa, en in TABLES[n]:
            r = [x for x in rows if x['heading'] == key]
            print(f'\n## {sa} ({en}): {len(r)}\n')
            for x in sorted(r, key=lambda x: (x['main'] != '*', x['evidence'] in ('custom', 'story'))):
                t = f"**{x['title']}**" if x['main'] else x['title']
                print(f"- {t}{'' if x['evidence'] == 'verse' else ' *' + x['evidence'] + '*'}{': ' + x['quote'].rstrip('-') if x['quote'] else ''}{' (' + x['note'] + ')' if x['note'] else ''}")
    else:
        for n in names or TABLES:
            rows, errors = load(n)
            if errors: sys.exit('\n'.join(errors))
            c = collections.Counter(x['evidence'] for x in rows)
            print(f'{n}:', len(rows), 'entries,', len({x['ref'] for x in rows}), 'stotras;', dict(c))
            print('  ', ', '.join(f"{k} {sum(x['heading'] == k for x in rows)}" for k, _, _ in TABLES[n]))
