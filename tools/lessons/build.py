# Tạo data/lessons/hsk1.json từ hsk1.py: tra pinyin, nghĩa từng từ và báo từ lạ.
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from hsk1 import L
R = pathlib.Path(__file__).resolve().parents[2]
V = json.loads((R/'data/vocab/hsk1.json').read_text())['words']
D = {w['hanzi']: (w['pinyin'], w['meaning_vi'], i//20+1) for i, w in enumerate(V)}
X = {'小月':('Xiǎoyuè','tên riêng'),'小明':('Xiǎomíng','tên riêng'),'小南':('Xiǎonán','tên riêng'),'阿南':('Ānán','A Nam, tên riêng'),'小雪':('Xiǎoxuě','tên riêng'),'小白':('Xiǎobái','tên riêng'),'小黑':('Xiǎohēi','tên riêng'),'王':('Wáng','họ Vương'),'李':('Lǐ','họ Lý'),'北京':('Běijīng','Bắc Kinh'),
 '越南':('Yuènán','Việt Nam'),'您好':('nín hǎo','xin chào (kính trọng)'),'吃饭':('chī fàn','ăn cơm'),'一起':('yìqǐ','cùng nhau'),'家里':('jiāli','trong nhà'),'没':('méi','không, chưa'),'别':('bié','đừng'),'A':('A',''),'B':('B',''),'老板':('lǎobǎn','ông chủ'),'店员':('diànyuán','người bán hàng'),
 '前边':('qiánbian','phía trước'),'后边':('hòubian','phía sau'),'里边':('lǐbian','bên trong'),'下边':('xiàbian','bên dưới'),'上边':('shàngbian','bên trên'),'不是':('bú shì','không phải là'),'学生':('xuésheng','học sinh, sinh viên')}
NUM = {'零':0,'一':1,'二':2,'三':3,'四':4,'五':5,'六':6,'七':7,'八':8,'九':9}
bad, late = set(), {}
def info(t, k):
    if t in X: return [t, *X[t]]
    if t in D:
        if D[t][2] > k: late.setdefault(k, {})[t] = 1
        return [t, D[t][0], D[t][1]]
    if re.fullmatch('[零一二三四五六七八九十百千]+', t):
        p = ('' if '十' in t and '百' not in t else ' ').join(D[c][0] for c in t).replace('yī bǎi', 'yì bǎi')
        if '十' not in t and '百' not in t: v = 'năm ' + ''.join(str(NUM[c]) for c in t)
        else:
            n = cur = 0
            for c in t:
                if c in NUM: cur = NUM[c]
                else: n += (cur or 1)*{'十':10,'百':100,'千':1000}[c]; cur = 0
            v = str(n + cur)
        return [t, p, v]
    m = re.fullmatch('星期([一二三四五六几])', t)
    if m: return [t, 'xīngqī' + D[m[1]][0], {'一':'thứ Hai','二':'thứ Ba','三':'thứ Tư','四':'thứ Năm','五':'thứ Sáu','六':'thứ Bảy','几':'thứ mấy'}[m[1]]]
    m = re.fullmatch('(十?[一二三四五六七八九]|十[一二]?)月', t)
    if m: return [t, ' '.join(D[c][0] for c in m[1]).replace(' ', '') + 'yuè', f"tháng {info(m[1],99)[2] if len(m[1])>1 or m[1]=='十' else NUM[m[1]]}"]
    bad.add(t); return [t, '?', '?']
P = set('。，！？、：')
def sent(s, k, vi=None):
    T = [[t] if t in P else ['__'] if t == '__' else info(t, k) for t in s.split()]
    for a, b in zip(T, T[1:]):
        if a[0] in ('不', '一') and len(b) > 1:
            m = re.search('[āēīōūǖáéíóúǘǎěǐǒǔǚàèìòùǜ]', b[1].split()[0]); four = (m and m[0] in 'àèìòùǜ') or b[0] == '个'
            if a[0] == '不': a[1] = 'bú' if four else 'bù'
            elif b[0] not in ('月', '号', '点', '年', '岁'): a[1] = 'yí' if four else 'yì'
    py = ''
    for t in T: py += {'。':'.','，':',','！':'!','？':'?','、':',','：':':'}[t[0]] if t[0] in P else ' ' + (t[1] if len(t) > 1 else '__')
    py = re.sub(r'(^|[.!?] )(\w)', lambda m: m[1]+m[2].upper(), py.strip())
    r = {'zh': ''.join(t[0] for t in T), 'py': py, 't': T}
    if vi: r['vi'] = vi
    return r
out = []
for k, l in enumerate(L, 1):
    for q in l['f']:
        assert q[2] in q[1].split() and len(set(q[1].split())) == 3 and q[0].split().count('__') == 1, q
    for vi, z, alts in l['o'] :
        base = sorted(x for x in z.split() if x not in P)
        for a in alts: assert sorted(x for x in a.split() if x not in P) == base, (z, a)
    out.append({'id': k, 'title': l['vi'], 'zh': l['zh'], 'goal': l['goal'], 'words': [w['id'] for w in V[(k-1)*20:k*20]],
      'grammar': [{'title': a, 'pattern': b, 'explain': c, 'ex': [sent(z, k, v) for z, v in e]} for a, b, c, e in l['g']],
      'dialog': {'scene': l['d'][0], 'lines': [{'who': ''.join(w.split()), **sent(z, k, v)} for w, z, v in l['d'][1]]},
      'tf': [{**sent(z, k), 'ok': o, 'why': y} for z, o, y in l['tf']],
      'fill': [{**sent(z, k, v), 'options': [info(x, k)[:2] for x in o.split()], 'answer': a, 'why': y} for z, o, a, v, y in l['f']],
      'order': [{**sent(z, k, v), 'alts': [''.join(a.split()) for a in A]} for v, z, A in l['o']],
      'translate': [{**sent(z, k, v), 'alts': [{x: y for x, y in sent(a, k).items() if x != 't'} for a in A]} for v, z, A in l['t']],
      'write': {'prompt': l['w'][0], 'sample': sent(l['w'][1], k)}})
    out[-1]['ahead'] = [info(t, 99) for t in late.get(k, {})]
assert not bad, bad
used = {}
for k,l in enumerate(out,1):
    txt = [t[0] for part in [e for g in l['grammar'] for e in g['ex']] + l['dialog']['lines'] + l['fill'] + l['order'] + l['translate'] for t in part['t']]
    miss = [w['hanzi'] for w in V[(k-1)*20:k*20] if w['hanzi'] not in ''.join(txt)]
    print(k, l['title'], '| dùng trước:', ''.join(x[0]+' ' for x in l['ahead']), '| chưa xuất hiện:', ' '.join(miss))
(R/'data/lessons').mkdir(exist_ok=True)
(R/'data/lessons/hsk1.json').write_text(json.dumps({'level': 1, 'lessons': out}, ensure_ascii=False, separators=(',', ':')))
