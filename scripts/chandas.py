#!/usr/bin/env python3
"""Name the metre of each verse of a stotra file by its laghu/guru pattern.

  python3 scripts/chandas.py stotras/krishna/*.tex     metres of each file, and the lines that do not scan
"""
import collections, re, sys

VOWEL = {**dict.fromkeys('अइउऋऌ', 'L'), **dict.fromkeys('आईऊॠएऐओऔ', 'G')}
MATRA = {**dict.fromkeys('िुृॢ', 'L'), **dict.fromkeys('ाीूॄेैोौ', 'G')}
CONS = set('कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहळ')
# pattern of a pada (the last syllable is free): name
SAMA = {
    'LGLGGLLGLGG': 'उपेन्द्रवज्रा', 'GGLGGLLGLGG': 'इन्द्रवज्रा', 'GLGGGLGLLGG': 'स्वागता', 'GLGLLLGLGLG': 'रथोद्धता',
    'GGGGGLGGLGG': 'शालिनी', 'LGLGGLLGLGLG': 'वंशस्थम्', 'GGLGGLLGLGLG': 'इन्द्रवंशा', 'LGGLGGLGGLGG': 'भुजङ्गप्रयातम्',
    'LLGLLGLLGLLG': 'तोटकम्', 'GLGGLGGLGGLG': 'स्रग्विणी', 'LLLGLLGLLGLG': 'द्रुतविलम्बितम्', 'GGGLLLLGLGLGG': 'प्रहर्षिणी',
    'LGLGLLLLGLGLG': 'रुचिरा', 'LLGLGLLLGLGLG': 'मञ्जुभाषिणी', 'GGLGLLLGLLGLGG': 'वसन्ततिलका', 'LLLLLLGGGLGGLGG': 'मालिनी',
    'LGLGLGLGLGLGLGLG': 'पञ्चचामरम्', 'LGLGLGLG': 'प्रमाणिका', 'LGGGGGLLLLLGGLLLG': 'शिखरिणी', 'LGLLLGLGLLLGLGGLG': 'पृथ्वी',
    'GGGGLLLLLGGLGGLGG': 'मन्दाक्रान्ता', 'LLLLLGGGGGLGLLGLG': 'हरिणी', 'GGGLLGLGLLLGGGLGGLG': 'शार्दूलविक्रीडितम्',
    'GGGGLGGLLLLLLGGLGGLGG': 'स्रग्धरा', 'GLLGLGLLLGLLLGLLLG': 'नर्कुटकम्?', 'GGLLGGLLGG': 'मत्ता?', 'GLLGLLGLLGG': 'दोधकम्',
    'GGGGGLLGGLLGG': 'मत्तमयूरम्', 'GLLLGLLLGLLLGG': 'इन्दुवदना', 'GLGLLGLGLLGLGLLGLG': 'चर्चरी', 'GLGLGLGLGLGLGLG': 'तूणकम्'}
ARDHA = {('LLLLLLGLGLGG', 'LLLLGLLGLGLGG'): 'पुष्पिताग्रा', ('LLGLLGLGLG', 'LLGGLLGLGLG'): 'वियोगिनी',
         ('LLGLLGLGLGG', 'LLGGLLGLGLGG'): 'औपच्छन्दसिकम्'}
JATI = {'उपेन्द्रवज्रा', 'इन्द्रवज्रा'}, {'वंशस्थम्', 'इन्द्रवंशा'}


def weights(text):
    """L/G per syllable; a pada is scanned on its own, with the consonants that end it."""
    t = re.sub(r'\\\w+\*?(\[.*?\])?|[^\u0900-\u097f]', '', text)
    out, pend, i = [], 0, 0          # pend: consonants since the last vowel
    def close(n):
        if out and n >= 2: out[-1] = 'G'
    while i < len(t):
        c = t[i]
        if c in VOWEL: close(pend); out.append(VOWEL[c]); pend = 0
        elif c in CONS:
            pend += 1
            if i + 1 < len(t) and t[i + 1] == '़': i += 1
            n = t[i + 1] if i + 1 < len(t) else ''
            if n == '्': i += 1
            else:
                close(pend); pend = 0
                if n in MATRA and n: out.append(MATRA[n]); i += 1
                else: out.append('L')
        elif c in 'ंः' and out: out[-1] = 'G'
        elif c == 'ॐ': close(pend); out.append('G'); pend = 0
        i += 1
    if pend and out: out[-1] = 'G'
    return ''.join(out)


def same(w, pat): return len(w) == len(pat) and w[:-1] == pat[:-1]


def sama(w): return next((n for p, n in SAMA.items() if same(w, p)), None)


def anushtubh(w):
    """a half-verse of 16 syllables whose second pada ends L G L x"""
    return len(w) == 16 and w[12:15] == 'LGL'


def loose(w):
    if len(w) in (11, 12) and w[3:4] == 'G' and w[-4:-1] in ('GLG', 'LGL'): return 'त्रिष्टुप्/जगती'


def arya(ws):
    """आर्या and its kin, counted in matras: 30 in the first half and 27 in the second, or the like. 32 and 32 is left alone: it is as often four padas of 16, as in भज गोविन्दम्"""
    if len(ws) == 4: ws = [ws[0] + ws[1], ws[2] + ws[3]]
    if len(ws) == 2: return {(30, 27): 'आर्या', (30, 30): 'गीतिः', (27, 27): 'उपगीतिः', (27, 30): 'उद्गीतिः'}.get(tuple(len(w) + 1 + w[:-1].count('G') for w in ws))


def verse(lines):
    """metre of one verse, given its lines as printed (halves or padas); None if it does not scan"""
    ws = [w for w in map(weights, lines) if w]
    if not ws: return None
    if len(set(map(len, ws))) == 1 and all(sama(w) == 'पञ्चचामरम्' for w in ws): return 'पञ्चचामरम्'    # 16 to a line, like a half-anushtubh
    if len(ws) == 2 and all(sama(w[:16]) == sama(w[16:]) == 'पञ्चचामरम्' for w in ws): return 'पञ्चचामरम्'
    if all(len(w) in (16, 24) and anushtubh(w[-16:]) for w in ws) or sum(map(len, ws)) in (32, 48, 16) and not all(map(sama, ws)) and anushtubh(''.join(ws)[-16:]) and max(map(len, ws)) <= 16:
        return 'अनुष्टुप्'
    padas = []
    for w in ws:                      # a printed half holds two padas of a longer metre
        if sama(w) or len(w) < 21: padas.append(w); continue
        for a in range(8, len(w) - 7):
            if (sama(w[:a]) and sama(w[a:])) or any(same(w[:a], x) and same(w[a:], y) for x, y in ARDHA): padas += [w[:a], w[a:]]; break
        else: padas.append(w)
    for (x, y), n in ARDHA.items():
        if len(padas) >= 2 and all(same(p, (x, y)[k % 2]) for k, p in enumerate(padas)): return n
    names = [sama(p) for p in padas]
    if None not in names:
        if len(set(names)) == 1: return names[0]
        if any(set(names) <= j for j in JATI): return 'उपजातिः'
        if set(names) <= JATI[0] | JATI[1]: return 'उपजातिः'
    if len(padas) >= 3 and all(sama(p) in JATI[0] | JATI[1] or loose(p) for p in padas): return 'त्रिष्टुप्/जगती'
    return arya(ws)


def verses(tex):
    tex = re.sub(r'(?<!\\)%.*', '', tex)
    for m in re.finditer(r'\\(one|two|three|four|five|six)line\w*shloka\*?\s*((?:\{[^{}]*\}\s*)+)', tex):
        yield [l for l in re.findall(r'\{([^{}]*)\}', m[2]) if '॥' not in l]


def main():
    for f in sys.argv[1:]:
        c = collections.Counter(); bad = []
        for v in verses(open(f, encoding='utf-8').read()):
            n = verse(v); c[n] += 1
            if n in (None, 'त्रिष्टुप्/जगती'): bad.append((n, [(l, weights(l)) for l in v]))
        print(f.split('/')[-1], dict(c))
        if len(sys.argv) < 6:
            for n, b in bad: print('   ', n, *(f'\n      {w} {len(w)} {l}' for l, w in b))


if __name__ == '__main__': main()
