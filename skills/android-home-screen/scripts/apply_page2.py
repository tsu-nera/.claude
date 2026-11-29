"""Rebuild only page 2 (screen=1) folders of a Lawnchair backup.

usage: apply_page2.py <current.lawnchairbackup> <spec.json> <apps.json> <out.lawnchairbackup>
spec.json: [["フォルダ名", ["pkg", ...]], ...]   apps.json: output of usage.py
Everything outside page 2 (page 1, page 3+, dock, their folders) is left untouched.
"""
import json, os, re, sqlite3, sys, tempfile, zipfile

cur, spec_path, apps_path, out = sys.argv[1:5]
spec = json.load(open(spec_path))
comp = {}
for a in json.load(open(apps_path)):
    comp.setdefault(a['pkg'], a['comp'])

tmp = tempfile.mkdtemp()
names = zipfile.ZipFile(cur).namelist()
zipfile.ZipFile(cur).extractall(tmp)
db = sqlite3.connect(f'{tmp}/launcher.db')

page2 = [r[0] for r in db.execute('select _id from favorites where container=-100 and screen=1')]
q = ','.join('?' * len(page2))
if page2:
    db.execute(f'delete from favorites where container in ({q}) or _id in ({q})', page2 + page2)

def pkg_of(intent):
    m = re.search(r'component=([^/;]+)/', intent or '')
    return m and m[1]

owned = {pkg_of(r[0]) for r in db.execute('select intent from favorites')} - {None}
taken = {(r[0], r[1]) for r in db.execute('select cellX, cellY from favorites where container=-100 and screen=1')}
nid = (db.execute('select max(_id) from favorites').fetchone()[0] or 0) + 1
cells = [(x, y) for y in range(4, -1, -1) for x in range(4) if (x, y) not in taken]

skipped, placed = [], set()
for (name, pkgs), (x, y) in zip(spec, cells):
    fid = nid; nid += 1
    db.execute('insert into favorites(_id,title,container,screen,cellX,cellY,spanX,spanY,itemType)'
               ' values(?,?,-100,1,?,?,1,1,2)', (fid, name, x, y))
    r = 0
    for p in pkgs:
        if p in owned or p not in comp or p in placed:
            skipped.append(p); continue
        it = ('#Intent;action=android.intent.action.MAIN;category=android.intent.category.LAUNCHER;'
              f'launchFlags=0x10200000;component={comp[p]};end')
        db.execute('insert into favorites(_id,title,intent,container,screen,cellX,cellY,spanX,spanY,itemType,rank)'
                   ' values(?,?,?,?,0,?,?,1,1,0,?)', (nid, p, it, fid, (r % 9) % 3, (r % 9) // 3, r))
        nid += 1; r += 1; placed.add(p)
if len(spec) > len(cells):
    sys.exit(f'too many folders: {len(spec)} > {len(cells)} free cells')
db.commit(); db.close()

with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in names:
        z.write(os.path.join(tmp, n), n)

apps = json.load(open(apps_path))
unplaced = sorted({a['pkg'] for a in apps if a['last'] not in ('-', '1970-01-01')} - owned - placed)
print(json.dumps({'folders': len(spec), 'placed': len(placed),
                  'skipped_owned_or_missing': skipped, 'used_but_unplaced': unplaced}, ensure_ascii=False, indent=1))
