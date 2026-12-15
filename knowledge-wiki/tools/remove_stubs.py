#!/usr/bin/env python3
"""Remove MOVED TO stubs from store/entities and repoint every [[old-slug]] link
in the store to the slug the content moved to. Run after the organizers."""
import os, re, glob

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'store')


def main():
    moves = {}
    for f in glob.glob(os.path.join(ROOT, 'entities', '*.md')):
        t = open(f, encoding='utf-8').read()
        body = re.sub(r'^---\n.*?\n---\n?', '', t, flags=re.S).strip()
        m = re.match(r'MOVED TO \[\[([a-z0-9-]+)\]\]\s*$', body)
        if m:
            moves[os.path.basename(f)[:-3]] = m.group(1)
    # follow chains
    def final(s):
        seen = set()
        while s in moves and s not in seen:
            seen.add(s)
            s = moves[s]
        return s
    moves = {k: final(v) for k, v in moves.items()}
    for k, v in moves.items():
        assert os.path.exists(os.path.join(ROOT, 'entities', v + '.md')), (k, v)
    changed = 0
    for f in glob.glob(os.path.join(ROOT, '**', '*.md'), recursive=True):
        if os.path.basename(f)[:-3] in moves and '/entities/' in f:
            continue
        t = open(f, encoding='utf-8').read()
        n = t
        for old, new in moves.items():
            n = re.sub(r'\[\[' + re.escape(old) + r'(\|[^\]]*)?\]\]', lambda m: '[[' + new + (m.group(1) or '') + ']]', n)
        if n != t:
            open(f, 'w', encoding='utf-8').write(n)
            changed += 1
    for old in moves:
        os.remove(os.path.join(ROOT, 'entities', old + '.md'))
    print('stubs removed:', moves, '| files repointed:', changed)


if __name__ == '__main__':
    main()
