import re, sys, json
us = open(sys.argv[1]).read()
comps = [l.strip() for l in open(sys.argv[2]) if '/' in l]

def section(name):
    i = us.index(f'In-memory {name} stats')
    j = us.find('In-memory', i + 10)
    return us[i:j if j > 0 else len(us)]

def secs(t):
    p = [int(x) for x in t.split(':')]
    s = 0
    for x in p: s = s * 60 + x
    return s

def parse(sec):
    d = {}
    for m in re.finditer(r'package=(\S+) totalTimeUsed="([^"]+)" lastTimeUsed="([^"]+)".*?appLaunchCount=(\d+)', sec):
        d[m[1]] = dict(t=secs(m[2]), last=m[3][:10], n=int(m[4]))
    return d

mo, yr = parse(section('monthly')), parse(section('yearly'))
out = []
for c in comps:
    pkg = c.split('/')[0]
    m, y = mo.get(pkg, {}), yr.get(pkg, {})
    out.append(dict(comp=c, pkg=pkg, mn=m.get('n', 0), mt=m.get('t', 0) // 60,
                    yn=y.get('n', 0), last=y.get('last', '-')))
out.sort(key=lambda r: (-r['mn'], -r['yn']))
for r in out:
    print(f"{r['mn']:4d} {r['mt']:5d}m {r['yn']:5d} {r['last']}  {r['comp']}")
json.dump(out, open(sys.argv[3], 'w'), ensure_ascii=False, indent=1)
