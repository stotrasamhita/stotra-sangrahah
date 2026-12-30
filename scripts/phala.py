#!/usr/bin/env python3
"""Check indices/phala.tsv and print it as a readable list.

  python3 scripts/phala.py             check only: every stotra is in stotras.tex, every quote is in its file
  python3 scripts/phala.py --list      the list, by heading (Markdown)
"""
import collections, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import indices

HEADINGS = [('santana', 'सन्तानम्', 'children'), ('bala', 'बालरक्षा', "children's health and protection"), ('vivaha', 'विवाहः सौभाग्यं च', 'marriage and married life'),
    ('arogya', 'आरोग्यम् आयुश्च', 'health and long life'), ('vidya', 'विद्या वाक् च', 'learning and speech'), ('dhana', 'धनम् ऐश्वर्यं च', 'wealth; freedom from debt'),
    ('jaya', 'जयः', 'victory'), ('bhaya', 'भयनिवृत्तिः', 'protection: danger, travel, captivity, bad dreams'), ('graha', 'ग्रहपीडानिवृत्तिः', 'planets and eclipses'),
    ('vighna', 'विघ्ननिवृत्तिः कार्यसिद्धिश्च', 'no obstacles; success in a task'), ('pitr', 'पितरः', 'the ancestors'), ('anta', 'अन्तकालः', 'the hour of death'),
    ('papa', 'पापक्षयः', 'sins removed; forgiveness'), ('moksha', 'भक्तिर्मोक्षश्च', 'devotion and liberation')]
EVIDENCE = {'verse', 'prayer', 'story', 'custom'}


def squash(t): return re.sub(r'[\s~\u200b-\u200d]+', ' ', t.replace('\u200c', '').replace('\u200d', '')).strip()


def load():
    """rows (dicts) and errors"""
    stotras = {os.path.basename(f): indices.parts(f) for f in indices.files()}
    rows, errors, seen = [], [], set()
    for n, l in enumerate(open('indices/phala.tsv', encoding='utf-8'), 1):
        if l.startswith('#') or not l.strip(): continue
        c = l.rstrip('\n').split('|')
        if len(c) != 6: errors.append(f'{n}: {len(c)} fields'); continue
        x = dict(zip(('name', 'heading', 'main', 'evidence', 'quote', 'note'), c)); name, _, part = x['name'].partition(':')
        if name not in stotras: errors.append(f'{n}: {name} is not in stotras.tex'); continue
        if x['heading'] not in {h[0] for h in HEADINGS} or x['evidence'] not in EVIDENCE or x['main'] not in ('', '*'): errors.append(f'{n}: bad heading, evidence or mark')
        if (x['evidence'] in ('verse', 'prayer')) != bool(x['quote']): errors.append(f'{n}: {name}: quote and evidence do not go together')
        ps = [(ref, indices.title(t)) for ref, t in stotras[name]
              if part in (indices.title(t) or '') and squash(x['quote']) in squash(re.sub(r'(?<!\\)%.*', '', t))]
        if not ps: errors.append(f'{n}: {name}: not in the file: {x["quote"] or part}'); continue
        x['ref'], x['title'] = ps[0]
        if (x['ref'], x['heading']) in seen: errors.append(f'{n}: {x["ref"]} twice under {x["heading"]}')
        seen.add((x['ref'], x['heading'])); rows.append(x)
    return rows, errors


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    rows, errors = load()
    if errors: sys.exit('\n'.join(errors))
    if '--list' in sys.argv:
        print('# फलसूची: which stotra for what\n')
        print('Made by `python3 scripts/phala.py --list > indices/phala.md` from `indices/phala.tsv`; correct the table, not this page.\n')
        print('**Bold**: chiefly for this (an editorial judgement, not shown in the book). Plain: promises it among other things. Every quote is from the stotra as printed. '
              'No label: the phalaśruti says so. *prayer*: the stotra asks for it. *story*: told of the stotra. *custom*: in use, with no verse behind it.')
        for key, sa, en in HEADINGS:
            r = [x for x in rows if x['heading'] == key]
            print(f'\n## {sa} ({en}): {len(r)}\n')
            for x in sorted(r, key=lambda x: (x['main'] != '*', x['evidence'] in ('custom', 'story'))):
                t = f"**{x['title']}**" if x['main'] else x['title']
                print(f"- {t}{'' if x['evidence'] == 'verse' else ' *' + x['evidence'] + '*'}{': ' + x['quote'].rstrip('-') if x['quote'] else ''}{' (' + x['note'] + ')' if x['note'] else ''}")
    else:
        c = collections.Counter(x['evidence'] for x in rows)
        print(len(rows), 'entries,', len({x['ref'] for x in rows}), 'stotras;', dict(c))
        print(', '.join(f"{k} {sum(x['heading'] == k for x in rows)}" for k, _, _ in HEADINGS))
