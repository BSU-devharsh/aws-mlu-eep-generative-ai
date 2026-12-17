"""Find (and with --fix, escape) currency dollar signs in Markdown prose so MyST dollarmath and Jupyter do not pair
them into inline math. Scans each paragraph left to right the way dollarmath pairs delimiters; skips code fences,
inline code, directive options, and code cells. Usage: check_dollars.py [ROOT] [--fix] [-v]; exits 1 when an unescaped currency sign is found without --fix."""
import json, re, sys, glob
import os
args = [a for a in sys.argv[1:] if not a.startswith('-')]
root = os.path.abspath(args[0] if args else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
fix = '--fix' in sys.argv; verbose = '-v' in sys.argv
MD_DIRECTIVES = {'figure', 'admonition', 'note', 'warning', 'tip', 'important', 'list-table', 'table', 'dropdown',
                 'seealso', 'attention', 'caution', 'danger', 'error', 'hint', 'epigraph', 'sidebar', 'topic',
                 'margin', 'card', 'tab-item', 'exercise', 'solution'}
WORD = re.compile(r'(?<![\\A-Za-z])[A-Za-z]{3,}')

def prose(seg):
    seg = re.sub(r'\\(text|mathrm|operatorname|textrm|mbox)\{[^}]*\}', ' ', seg)
    return bool(WORD.search(seg))

def dollars(p):   # positions of unescaped $ in p
    return [i for i, ch in enumerate(p) if ch == '$' and (i == 0 or p[i - 1] != '\\')]

def scan(par, report, where):
    """par: paragraph text with inline code masked. Returns positions of currency $ to escape."""
    pos = dollars(par); out = []; k = 0
    while k < len(pos):
        i = pos[k]
        if k + 1 < len(pos) and pos[k + 1] == i + 1:          # $$ display math: skip to the closing $$
            j = k + 2
            while j + 1 < len(pos) and pos[j + 1] != pos[j] + 1: j += 1
            k = j + 2; continue
        cand = i + 1 < len(par) and par[i + 1].isdigit()
        nxt = pos[k + 1] if k + 1 < len(pos) else None
        if not cand:
            k += 2; continue                                   # an ordinary math opener and its closer
        if nxt is None or (nxt + 1 < len(par) and par[nxt + 1].isdigit()) or prose(par[i + 1:nxt]):
            out.append(i); k += 1; continue                    # currency: escape it, then judge the next $ afresh
        report['math'].append((where, par[i:nxt + 1][:80]))   # a real math span that starts with a digit
        k += 2
    return out

def process(text, where, report):
    lines = text.split('\n'); fence = None; md_ok = []; mdfence = False
    for ln in lines:
        s = ln.lstrip(); f = re.match(r'(`{3,}|~{3,})(\{([\w-]+)\})?', s)
        if fence is None and f:
            fence = f.group(1); mdfence = bool(f.group(3)) and f.group(3) in MD_DIRECTIVES; md_ok.append(False); continue
        if fence is not None and re.fullmatch(re.escape(fence[0]) + '{%d,}' % len(fence), s.strip()):
            fence = None; md_ok.append(False); continue
        md_ok.append(fence is None or (mdfence and not re.match(r'\s*:[\w-]+:', ln) and not f))
    # paragraphs: runs of eligible non-blank lines
    res = list(lines); k = 0
    while k < len(lines):
        if not md_ok[k] or not lines[k].strip(): k += 1; continue
        j = k
        while j < len(lines) and md_ok[j] and lines[j].strip(): j += 1
        par = '\n'.join(lines[k:j])
        masked = re.sub(r'(`+)(.+?)\1', lambda m: 'x' * len(m.group(0)), par, flags=re.S)
        esc = scan(masked, report, where)
        if esc:
            for i in reversed(esc): par = par[:i] + '\\' + par[i:]
            report['currency'] += [where] * len(esc)
            new = par.split('\n'); res[k:j] = new
        k = j
    return '\n'.join(res)

report = {'currency': [], 'math': []}; changed = []
files = [f for f in glob.glob(root + '/**/*.ipynb', recursive=True) + glob.glob(root + '/**/*.md', recursive=True)
         if not any(x in f for x in ('/_build/', '/.ipynb_checkpoints/', '/node_modules/', '/.git/'))]
for f in sorted(files):
    if f.endswith('.ipynb'):
        nb = json.load(open(f, encoding='utf-8')); dirty = False
        for n, c in enumerate(nb['cells']):
            if c['cell_type'] != 'markdown': continue
            s = ''.join(c['source']); t = process(s, f'{f}#cell{n}', report)
            if t != s: dirty = True; c['source'] = t.splitlines(keepends=True)
        if dirty:
            changed.append(f)
            if fix: json.dump(nb, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); open(f, 'a').write('\n')
    else:
        s = open(f, encoding='utf-8').read(); t = process(s, f, report)
        if t != s:
            changed.append(f)
            if fix: open(f, 'w', encoding='utf-8').write(t)
print(f"currency dollar signs {'escaped' if fix else 'to escape'}: {len(report['currency'])} in {len(changed)} files")
for f in changed: print('  ', f.replace(root + '/', ''), sum(1 for w in report['currency'] if w.split('#')[0] == f))
print('math spans that start with a digit, left alone:', len(report['math']))
if verbose:
    for w, m in report['math']: print('   ', w.replace(root + '/', ''), '|', m.replace('\n', ' '))

sys.exit(1 if report['currency'] and not fix else 0)
