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
    paths = {}
    for f in indices.files():
        f = f if isinstance(f, str) else f[0]
        p = f if f.endswith('.tex') else f + '.tex'
        paths[os.path.basename(p)[:-4]] = p
    rows, errors, seen = [], [], set()
    for n, l in enumerate(open('indices/phala.tsv', encoding='utf-8'), 1):
        if l.startswith('#') or not l.strip(): continue
        c = l.rstrip('\n').split('|')
        if len(c) != 6: errors.append(f'{n}: {len(c)} fields'); continue
        name, head, main, ev, quote, note = c
        if name not in paths: errors.append(f'{n}: {name} is not in stotras.tex'); continue
        if head not in {h[0] for h in HEADINGS} or ev not in EVIDENCE or main not in ('', '*'): errors.append(f'{n}: bad heading, evidence or mark')
        if (name, head) in seen: errors.append(f'{n}: {name} twice under {head}')
        seen.add((name, head))
        text = squash(re.sub(r'(?<!\\)%.*', '', open(paths[name], encoding='utf-8').read()))
        if (ev in ('verse', 'prayer')) != bool(quote): errors.append(f'{n}: {name}: quote and evidence do not go together')
        if quote and squash(quote) not in text: errors.append(f'{n}: {name}: not in the file: {quote}')
        rows.append(c + [paths[name]])
    return rows, errors


def title(path):
    if 'NityaShloka' in path: return 'नित्यश्लोकाः'    # a collection: its first title is not its name
    t = open(path, encoding='utf-8').read()
    m = re.search(r'\\(?:sect|chapt|chapter|section|dnsub)\*?\{(.*?)\}', t)
    return indices.strip(m.group(1)) if m else os.path.basename(path)[:-4]


if __name__ == '__main__':
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    rows, errors = load()
    if errors: sys.exit('\n'.join(errors))
    if '--list' in sys.argv:
        print('# फलसूची: which stotra for what (draft)\n')
        print('Made by `python3 scripts/phala.py --list > indices/phala.md` from `indices/phala.tsv`; correct the table, not this page.\n')
        print('**Bold**: chiefly for this (an editorial judgement). Plain: promises it among other things. Every quote is from the stotra as printed. '
              'No label: the phalaśruti says so. *prayer*: the stotra asks for it. *story*: told of the stotra. *custom*: in use, with no verse behind it.')
        for key, sa, en in HEADINGS:
            r = [x for x in rows if x[1] == key]
            print(f'\n## {sa} ({en}): {len(r)}\n')
            for x in sorted(r, key=lambda x: (x[2] != '*', x[3] in ('custom', 'story'))):
                ev = '' if x[3] == 'verse' else f' *{x[3]}*'
                print(f"- {'**' + title(x[6]) + '**' if x[2] else title(x[6])}{ev}{': ' + x[4].rstrip('-') if x[4] else ''}{' (' + x[5] + ')' if x[5] else ''}")
    else:
        c = collections.Counter(x[3] for x in rows)
        print(len(rows), 'entries,', len({x[0] for x in rows}), 'stotras;', dict(c))
        print(', '.join(f'{k} {sum(x[1] == k for x in rows)}' for k, _, _ in HEADINGS))
