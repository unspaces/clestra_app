"""Bundle the Agent Knowledge store into one JSON file for the browser view (store.html).
usage: python3 -I knowledge-wiki/tools/build_store_bundle.py
writes knowledge-wiki/store/bundle.json = {"updated": ISO date, "files": {"<path>": "<text>"}}"""
import json, os, glob, datetime
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'store')
files = {}
for p in sorted(glob.glob(os.path.join(ROOT, '**', '*.md'), recursive=True)):
    rel = os.path.relpath(p, ROOT).replace(os.sep, '/')
    files[rel] = open(p, encoding='utf-8').read()
out = {'updated': datetime.date.today().isoformat(), 'files': files}
with open(os.path.join(ROOT, 'bundle.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
print(len(files), 'files,', os.path.getsize(os.path.join(ROOT, 'bundle.json')), 'bytes')
