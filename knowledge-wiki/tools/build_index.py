#!/usr/bin/env python3
"""Build store/_index.md: the hand-written "Where to start" map followed by a
generated catalog with one line per memory file, grouped under ## headings.

Usage: build_index.py [doctype_modules.json]
The optional JSON maps doctype slugs to their Frappe module (taken from the
eClestra repository); without it DocTypes are listed in one group.
"""
import json, os, re, sys, glob, collections

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'store')
HEAD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index_where_to_start.md')

TYPE_GROUPS = [
    ('회사·사이트·조직·사람', ['company', 'site', 'team_role', 'person']),
    ('시스템·인프라·외부 서비스', ['system']),
    ('eClestra 앱·모듈·화면', ['module']),
    ('제품', ['product']),
    ('업무 프로세스', ['process']),
    ('코드·번호 체계', ['code_scheme', 'metric_definition']),
    ('결정·사건·고객 프로젝트', ['decision', 'event']),
]
CUSTOM_MODULES = {
    'Clestra App': '커스텀 · Clestra App', 'Clestra Selling': '커스텀 · 영업(Clestra Selling)',
    'Clestra Quotation': '커스텀 · 견적(Clestra Quotation)',
    'Clestra Manufacturing': '커스텀 · 제조·포장(Clestra Manufacturing)',
    'Clestra Project': '커스텀 · 프로젝트(Clestra Project)', 'Clestra CRM': '커스텀 · CRM(Clestra CRM)',
    'Clestra Buying': '커스텀 · 구매(Clestra Buying)', 'Clestra Bot': '커스텀 · Clea(Clestra Bot)',
    'One Clestra': '커스텀 · One Clestra 이관', 'Site Operations': '커스텀 · 현장 운영(Site Operations)',
    'Accounting KR': '커스텀 · 한국 회계(Accounting KR)', 'Items': '커스텀 · 품목(Items)',
}


def front(text):
    m = re.match(r'---\n(.*?)\n---\n?', text, re.S)
    if not m:
        return {}, text
    fm = {}
    for line in m.group(1).split('\n'):
        mm = re.match(r'(\w+):\s*(.*)', line)
        if mm and not line.startswith(' '):
            fm[mm.group(1)] = mm.group(2).strip()
        mm = re.match(r'\s+type:\s*(\S+)', line)
        if mm:
            fm['type'] = mm.group(1)
    return fm, text[m.end():]


def one_line(s, limit=160):
    s = s.strip().strip('"').strip("'")
    s = re.sub(r'\s+', ' ', s)
    return s if len(s) <= limit else s[:limit - 1].rstrip() + '…'


def main():
    mods = {}
    if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
        mods = json.load(open(sys.argv[1]))
    ents = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'entities', '*.md'))):
        slug = os.path.basename(f)[:-3]
        fm, body = front(open(f, encoding='utf-8').read())
        if body.strip().startswith('MOVED TO') or fm.get('description', '').startswith('MOVED TO'):
            continue
        ents[slug] = fm
    out = []
    head = open(HEAD, encoding='utf-8').read().rstrip() + '\n'
    out.append(head)
    out.append('\n# 목록(catalog)\n')
    out.append('파일마다 한 줄. 실체 노드는 `entities/<slug>.md`이고 `[[slug]]`로 링크한다. 출처별 파일은 맨 아래에 있다.\n')

    def emit(title, slugs):
        if not slugs:
            return
        out.append(f'\n## {title} ({len(slugs)})\n')
        for s in sorted(slugs):
            out.append(f'- [[{s}]] — {one_line(ents[s].get("description", ""))}')

    for title, types in TYPE_GROUPS:
        emit(title, [s for s, fm in ents.items() if fm.get('type') in types])
    # DocTypes by Frappe module
    dts = [s for s, fm in ents.items() if fm.get('type') == 'doctype']
    groups = collections.defaultdict(list)
    for s in dts:
        mod = mods.get(s)
        if mod in CUSTOM_MODULES:
            groups['DocType · ' + CUSTOM_MODULES[mod]].append(s)
        elif mod:
            groups['DocType · Frappe/ERPNext 기본 모듈(Core·Setup·Stock·Selling·Projects·Manufacturing 등)'].append(s)
        else:
            groups['DocType · 모듈 미확인(2026-12-14 main 커밋에 정의 파일이 없는 것)'].append(s)
    order = sorted(groups, key=lambda g: (0 if '커스텀' in g else 1 if '기본' in g else 2, g))
    for g in order:
        emit(g, groups[g])
    emit('작업 세션(워크스트림)', [s for s, fm in ents.items() if fm.get('type') == 'workstream'])
    emit('문서', [s for s, fm in ents.items() if fm.get('type') == 'document'])
    known = {t for _, ts in TYPE_GROUPS for t in ts} | {'doctype', 'workstream', 'document'}
    emit('기타', [s for s, fm in ents.items() if fm.get('type') not in known])

    out.append('\n## 저장소 안내 파일\n')
    out.append('- `escalations.md` — 순위를 매긴 위험·차단 목록: 보안(일반 서술), 결정 대기, 데이터 불일치, CONFLICT.')
    out.append('- `_schema.md` — 이 저장소의 구조와 작성 규칙(slug, 줄 형식, 시간 규율). 고치지 않는다.')

    def src_title(doc):
        base = re.sub(r'-part\d+$', '', doc)
        fm = ents.get(base)
        part = re.search(r'-part(\d+)$', doc)
        repo = {'repo-doctypes': 'eClestra 저장소의 커스텀 DocType 정의',
                'repo-git-log': 'eClestra 저장소 커밋 기록',
                'repo-hooks': 'eClestra 저장소 hooks.py·patches.txt'}
        name = f'[[{base}]]' if fm else (repo.get(base, base))
        t = one_line(fm.get('description', ''), 70) if fm else base
        return name + (f' {part.group(1)}부' if part else ''), t

    for kind, label, unit in [('relations', '출처별 관계(relations/)', '관계'),
                              ('metrics', '출처별 수치(metrics/)', '수치'),
                              ('open_questions', '출처별 미결 질문(open_questions/)', '질문')]:
        files = sorted(glob.glob(os.path.join(ROOT, kind, '*.md')))
        out.append(f'\n## {label} ({len(files)})\n')
        for f in files:
            doc = os.path.basename(f)[:-3]
            n = sum(1 for l in open(f, encoding='utf-8') if l.strip().startswith(('-', '[[')) or ' | ' in l)
            link, _ = src_title(doc)
            extra = ''
            if kind == 'open_questions':
                k = sum(1 for l in open(f, encoding='utf-8') if '결정 대기' in l)
                extra = f', 그중 결정 대기 {k}' if k else ''
            out.append(f'- `{kind}/{doc}.md` — {link} 자료에서 찾은 {unit} {n}줄{extra}.')
    text = '\n'.join(out).rstrip() + '\n'
    open(os.path.join(ROOT, '_index.md'), 'w', encoding='utf-8').write(text)
    print('wrote _index.md', len(text), 'chars', len(ents), 'entities')


if __name__ == '__main__':
    main()
