# Tạo data/lessons/hsk*.json từ hsk1.py, hsk2.py: tra pinyin, nghĩa từng từ và báo từ lạ.
import json, pathlib, re, sys, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import hsk1, hsk2, hsk3
R = pathlib.Path(__file__).resolve().parents[2]
# Nghĩa dùng trong bài HSK 3, rõ hơn nghĩa vắn tắt trong danh sách từ
FIX = {'把':'(đưa đồ vật lên trước động từ)','被':'bị','关':'đóng, tắt','牛':'con bò','米':'mét; gạo','总':'luôn, tổng','极':'cực kỳ','差':'thiếu, kém','角':'hào (1/10 tệ)','照':'chụp, soi','老':'già, cũ','行':'được, ổn','干':'làm','可':'nhưng','节':'tiết, ngày lễ','子':'(hậu tố)','员':'nhân viên (hậu tố)','加':'thêm, cộng','起':'dậy, lên','电':'điện, pin','刮':'(gió) thổi','做客':'đến chơi nhà','办':'làm, giải quyết','为':'vì, cho','饱':'no','最后':'cuối cùng','句':'câu','花园':'vườn hoa'}
D, V = {}, {}
def load(lv, L):
    # Bài học lấy từ theo thứ tự trong data/vocab. HSK 1 chia đều 20 từ, từ HSK 2 theo danh sách words của từng bài.
    f = R/f'data/vocab/hsk{lv}.json'; d = json.loads(f.read_text())
    if 'words' in L[0]:
        if lv == 3:
            for w in d['words']: w['meaning_vi'] = FIX.get(w['hanzi'], w['meaning_vi'])
        by = {w['hanzi']: w for w in d['words']}
        order = [(l, h) for l in L for h in l['words'].split()]
        assert sorted(h for _, h in order) == sorted(by), 'thiếu, thừa hoặc trùng từ'
        d['words'] = [{**by[h], 'topic': l['topic']} for l, h in order]
        f.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
        V[lv] = [[by[h] for h in l['words'].split()] for l in L]
    else: V[lv] = [d['words'][k*20:k*20+20] for k in range(len(L))]
    for w in d['words']: pass
    for k, ws in enumerate(V[lv], 1):
        for w in ws: D.setdefault(w['hanzi'], (w['pinyin'], w['meaning_vi'], lv*100+k))
for lv, m in ((1, hsk1), (2, hsk2), (3, hsk3)): load(lv, m.L)
X = {'杯':('bēi','cốc, ly'),'客气':('kèqi','khách sáo'),'生':('shēng','sinh, nảy ra'),'气':('qì','hơi, sự giận'),'找到':('zhǎodào','tìm thấy'),'红':('hóng','đỏ'),'话':('huà','lời nói'),'钟':('zhōng','giờ, tiếng đồng hồ'),'加油':('jiāyóu','cố lên'),'第二':('dì-èr','thứ hai'),'成功':('chénggōng','thành công'),'道理':('dàolǐ','lý lẽ'),'敢':('gǎn','dám'),'量词':('liàngcí','lượng từ'),'小月':('Xiǎoyuè','tên riêng'),'小明':('Xiǎomíng','tên riêng'),'小南':('Xiǎonán','tên riêng'),'阿南':('Ānán','A Nam, tên riêng'),'小雪':('Xiǎoxuě','tên riêng'),'小白':('Xiǎobái','tên riêng'),'小黑':('Xiǎohēi','tên riêng'),'王':('Wáng','họ Vương'),'李':('Lǐ','họ Lý'),'北京':('Běijīng','Bắc Kinh'),
 '越南':('Yuènán','Việt Nam'),'您好':('nín hǎo','xin chào (kính trọng)'),'吃饭':('chī fàn','ăn cơm'),'家里':('jiāli','trong nhà'),'没':('méi','không, chưa'),'A':('A',''),'B':('B',''),'老板':('lǎobǎn','ông chủ'),'店员':('diànyuán','người bán hàng'),
 '前边':('qiánbian','phía trước'),'后边':('hòubian','phía sau'),'里边':('lǐbian','bên trong'),'下边':('xiàbian','bên dưới'),'上边':('shàngbian','bên trên'),'阮':('Ruǎn','họ Nguyễn'),'李明':('Lǐ Míng','tên riêng'),'怕':('pà','sợ'),'换':('huàn','đổi'),'放':('fàng','đặt, để'),'刚':('gāng','vừa mới'),'或者':('huòzhě','hoặc'),'用':('yòng','dùng, cần'),'祝':('zhù','chúc'),'地方':('dìfang','nơi, chỗ'),'对了':('duìle','à này, đúng rồi'),'天天':('tiāntiān','ngày ngày'),'听说':('tīngshuō','nghe nói'),'周六':('zhōuliù','thứ Bảy'),'才':('cái','mới (muộn)'),'不是':('bú shì','không phải là'),'学生':('xuésheng','học sinh, sinh viên')}
D0 = {'别':('bié','đừng'),'一起':('yìqǐ','cùng nhau')}
NUM = {'零':0,'一':1,'二':2,'三':3,'四':4,'五':5,'六':6,'七':7,'八':8,'九':9}
bad, late = set(), {}
def info(t, k):
    if t in X: return [t, *X[t]]
    if t in D:
        if D[t][2] > k: late.setdefault(k, {})[t] = 1
        return [t, D[t][0], D[t][1]]
    if len(t) == 2 and t[0] == t[1] and t[0] in D: return [t, D[t[0]][0] + ''.join(c for c in unicodedata.normalize('NFD', D[t[0]][0]) if not unicodedata.combining(c)), f'{D[t[0]][1].split(";")[0].split(",")[0]} thử một chút']
    if t in D0: return [t, *D0[t]]
    if re.fullmatch('[零一二三四五六七八九十百千]+', t):
        p = ('' if '十' in t and '百' not in t else ' ').join(D[c][0] for c in t).replace('yī bǎi', 'yì bǎi').replace('yī qiān', 'yì qiān')
        if not re.search('[十百千]', t): v = 'năm ' + ''.join(str(NUM[c]) for c in t)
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
    if m: return [t, ' '.join(D[c][0] for c in m[1]).replace(' ', '') + 'yuè', f"tháng {info(m[1],999)[2] if len(m[1])>1 or m[1]=='十' else NUM[m[1]]}"]
    bad.add(t); return [t, '?', '?']
P = set('。，！？、：“”…（）—') | {'……'}
PY = {'。':'.','，':',','！':'!','？':'?','、':',','：':':','“':' “','”':'”','…':'…','……':'…','（':' (','）':')'}
def sent(s, k, vi=None):
    T = [[t] if t in P else ['__'] if t == '__' else info(t, k) for t in s.split()]
    for a, b in zip(T, T[1:]):
        if a[0] in ('不', '一') and len(b) > 1:
            m = re.search('[āēīōūǖáéíóúǘǎěǐǒǔǚàèìòùǜ]', b[1].split()[0]); four = (m and m[0] in 'àèìòùǜ') or b[0] == '个'
            if a[0] == '不': a[1] = 'bú' if four else 'bù'
            elif b[0] not in ('月', '号', '点', '班'): a[1] = 'yí' if four else 'yì'
    py = ''
    for t in T: py += PY[t[0]] if t[0] in P else ' ' + (t[1] if len(t) > 1 else '__')
    py = py.replace('“ ', '“').replace('( ', '(')
    py = re.sub(r'(^|[.!?] )(\w)', lambda m: m[1]+m[2].upper(), py.strip())
    py = re.sub('íè', "í'è", py)
    r = {'zh': ''.join(t[0] for t in T), 'py': py, 't': T}
    if vi: r['vi'] = vi
    return r
for lv, m in ((1, hsk1), (2, hsk2), (3, hsk3)):
  L, bad, late = m.L, set(), {}
  out = []
  for n, l in enumerate(L, 1):
      k = lv*100 + n
      for q in l['f']:
          assert q[2] in q[1].split() and len(set(q[1].split())) == 3 and q[0].split().count('__') == 1, q
      for vi, z, alts in l['o'] :
          base = sorted(x for x in z.split() if x not in P)
          for a in alts: assert sorted(x for x in a.split() if x not in P) == base, (z, a)
      out.append({'id': n, 'title': l['vi'], 'zh': l['zh'], 'goal': l['goal'], 'listen': 4 if lv == 1 else 6, 'words': [w['id'] for w in V[lv][n-1]],
        'grammar': [{'title': a, 'pattern': b, 'explain': c, 'ex': [sent(z, k, v) for z, v in e]} for a, b, c, e in l['g']],
        'dialog': {'scene': l['d'][0], 'lines': [{'who': ''.join(w.split()), **sent(z, k, v)} for w, z, v in l['d'][1]]},
        'tf': [{**sent(z, k), 'ok': o, 'why': y} for z, o, y in l['tf']],
        'fill': [{**sent(z, k, v), 'options': [info(x, k)[:2] for x in o.split()], 'answer': a, 'why': y} for z, o, a, v, y in l['f']],
        'order': [{**sent(z, k, v), 'alts': [''.join(a.split()) for a in A]} for v, z, A in l['o']],
        'translate': [{**sent(z, k, v), 'alts': [{x: y for x, y in sent(a, k).items() if x != 't'} for a in A]} for v, z, A in l['t']],
        'write': {'prompt': l['w'][0], 'sample': sent(l['w'][1], k)}})
      out[-1]['ahead'] = [info(t, 999) for t in late.get(k, {})]
  assert not bad, bad
  used = {}
  for n,l in enumerate(out,1):
      k = lv*100 + n
      txt = [t[0] for part in [e for g in l['grammar'] for e in g['ex']] + l['dialog']['lines'] + l['fill'] + l['order'] + l['translate'] for t in part['t']]
      miss = [w['hanzi'] for w in V[lv][n-1] if w['hanzi'] not in ''.join(txt)]
      print(lv, n, l['title'], '| dùng trước:', ''.join(x[0]+' ' for x in l['ahead']), '| chưa xuất hiện:', ' '.join(miss))
  (R/'data/lessons').mkdir(exist_ok=True)
  (R/f'data/lessons/hsk{lv}.json').write_text(json.dumps({'level': lv, 'lessons': out}, ensure_ascii=False, separators=(',', ':')))
