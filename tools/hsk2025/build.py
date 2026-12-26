#!/usr/bin/env python3
"""Xếp lại từ vựng theo đề cương thi HSK 11/2025 và tạo câu luyện đã tách từ.
Nguồn: dữ liệu gốc trong git (BASE), tools/build/syl2025.json (cấp 1-3) và
drkameleon/complete-hsk-vocabulary (cấp 4-9, độ thông dụng) đặt ở /tmp/complete.json.
Mã từ (id) giữ nguyên để không mất tiến độ người học."""
import json, re, subprocess, collections, unicodedata, sys
from pypinyin import pinyin, Style
BASE = 'b01d75f'
LV = ['1', '2', '3', '4', '5', '6', '7-9']
git = lambda p: json.loads(subprocess.check_output(['git', 'show', f'{BASE}:{p}']))
files = {l: git(f'data/vocab/hsk{l}.json') for l in LV}
syl = json.load(open('tools/build/syl2025.json'))
cmpl = json.load(open('/tmp/complete.json'))

def ex(s):
    a = [x.strip() for x in s.split('|')]
    return {'zh': a[0], 'pinyin': a[1], 'vi': a[2]}
EX = {
 '边':'我家在学校那边。|wǒ jiā zài xuéxiào nàbiān.|Nhà tôi ở phía bên trường học.',
 '大':'这个房间很大。|zhège fángjiān hěn dà.|Căn phòng này rất to.',
 '歌':'我喜欢听中文歌。|wǒ xǐhuan tīng Zhōngwén gē.|Tôi thích nghe nhạc tiếng Trung.',
 '姐姐':'我姐姐是老师。|wǒ jiějie shì lǎoshī.|Chị gái tôi là giáo viên.',
 '觉得':'我觉得中文很好听。|wǒ juéde Zhōngwén hěn hǎotīng.|Tôi thấy tiếng Trung rất hay.',
 '冷':'今天很冷。|jīntiān hěn lěng.|Hôm nay rất lạnh.',
 '零':'现在八点零五分。|xiànzài bā diǎn líng wǔ fēn.|Bây giờ là tám giờ lẻ năm phút.',
 '米饭':'我想吃米饭。|wǒ xiǎng chī mǐfàn.|Tôi muốn ăn cơm.',
 '前':'他三天前来了。|tā sān tiān qián lái le.|Anh ấy đến từ ba ngày trước.',
 '它们':'我有两只猫，它们很小。|wǒ yǒu liǎng zhī māo, tāmen hěn xiǎo.|Tôi có hai con mèo, chúng rất nhỏ.',
 '问':'我想问老师。|wǒ xiǎng wèn lǎoshī.|Tôi muốn hỏi thầy giáo.',
 '学校':'我的学校很大。|wǒ de xuéxiào hěn dà.|Trường của tôi rất to.',
 '一':'我有一个弟弟。|wǒ yǒu yí gè dìdi.|Tôi có một em trai.',
 '椅子':'这把椅子很贵。|zhè bǎ yǐzi hěn guì.|Cái ghế này rất đắt.',
 '这里':'我在这里工作。|wǒ zài zhèlǐ gōngzuò.|Tôi làm việc ở đây.',
 '坐':'请坐这儿。|qǐng zuò zhèr.|Mời ngồi đây.',
 '饭馆':'这家饭馆的菜很好吃。|zhè jiā fànguǎn de cài hěn hǎochī.|Món ăn ở quán này rất ngon.',
 '飞':'小鸟会飞。|xiǎo niǎo huì fēi.|Chim nhỏ biết bay.',
 '红茶':'我想喝一杯红茶。|wǒ xiǎng hē yì bēi hóngchá.|Tôi muốn uống một cốc hồng trà.',
 '路':'这条路很长。|zhè tiáo lù hěn cháng.|Con đường này rất dài.',
 '旅游':'我想去中国旅游。|wǒ xiǎng qù Zhōngguó lǚyóu.|Tôi muốn đi du lịch Trung Quốc.',
 '没意思':'这个电影没意思。|zhège diànyǐng méi yìsi.|Phim này chán.',
 '那么':'今天没有昨天那么冷。|jīntiān méiyǒu zuótiān nàme lěng.|Hôm nay không lạnh bằng hôm qua.',
 '那样':'我不想那样做。|wǒ bù xiǎng nàyàng zuò.|Tôi không muốn làm như vậy.',
 '前面':'学校在前面。|xuéxiào zài qiánmiàn.|Trường học ở phía trước.',
 '商场':'我们去商场买衣服。|wǒmen qù shāngchǎng mǎi yīfu.|Chúng tôi đi trung tâm thương mại mua quần áo.',
 '上来':'你快上来吧。|nǐ kuài shànglái ba.|Bạn mau lên đây đi.',
 '上去':'我们坐电梯上去吧。|wǒmen zuò diàntī shàngqù ba.|Chúng ta đi thang máy lên đi.',
 '时':'我上学时喜欢踢足球。|wǒ shàngxué shí xǐhuan tī zúqiú.|Hồi đi học tôi thích đá bóng.',
 '万':'这个手机一万块。|zhège shǒujī yí wàn kuài.|Điện thoại này mười nghìn tệ.',
 '下来':'他从楼上下来了。|tā cóng lóushàng xiàlái le.|Anh ấy từ trên lầu xuống rồi.',
 '下去':'我们走下去吧。|wǒmen zǒu xiàqù ba.|Chúng ta đi bộ xuống đi.',
 '药店':'药店在医院旁边。|yàodiàn zài yīyuàn pángbiān.|Hiệu thuốc ở cạnh bệnh viện.',
 '爷爷':'我爷爷八十岁了。|wǒ yéye bāshí suì le.|Ông nội tôi tám mươi tuổi rồi.',
 '阴':'今天是阴天。|jīntiān shì yīntiān.|Hôm nay trời âm u.',
 '游':'他游得很快。|tā yóu de hěn kuài.|Anh ấy bơi rất nhanh.',
 '右':'请往右走。|qǐng wǎng yòu zǒu.|Xin đi về bên phải.',
 '右边':'书店在银行右边。|shūdiàn zài yínháng yòubian.|Hiệu sách ở bên phải ngân hàng.',
 '这样':'你可以这样写。|nǐ kěyǐ zhèyàng xiě.|Bạn có thể viết như thế này.',
 '周':'我下周去北京。|wǒ xià zhōu qù Běijīng.|Tuần sau tôi đi Bắc Kinh.',
 '没事儿':'没事儿，你别忙。|méishìr, nǐ bié máng.|Không sao, bạn đừng bận tâm.',
}
# Từ có trong đề cương mới mà dữ liệu gốc thiếu
NEW = [
 ('你好','nǐ hǎo','cụm từ','xin chào',1,'你好，我叫小月。|nǐ hǎo, wǒ jiào Xiǎoyuè.|Xin chào, tôi tên là Tiểu Nguyệt.'),
 ('这个','zhège','đại từ','cái này',1,'这个多少钱？|zhège duōshao qián?|Cái này bao nhiêu tiền?'),
 ('那个','nàge','đại từ','cái kia',1,'我想买那个杯子。|wǒ xiǎng mǎi nàge bēizi.|Tôi muốn mua cái cốc kia.'),
 ('哪个','nǎge','đại từ','cái nào',1,'你喜欢哪个？|nǐ xǐhuan nǎge?|Bạn thích cái nào?'),
 ('勺子','sháozi','danh từ','cái thìa, muỗng',3,'请给我一个勺子。|qǐng gěi wǒ yí gè sháozi.|Cho tôi xin một cái thìa.'),
 ('数学','shùxué','danh từ','môn toán',3,'我的数学不太好。|wǒ de shùxué bú tài hǎo.|Tôi học toán không giỏi lắm.'),
 ('冰激凌','bīngjīlíng','danh từ','kem',3,'孩子们都喜欢吃冰激凌。|háizi men dōu xǐhuan chī bīngjīlíng.|Bọn trẻ đều thích ăn kem.'),
 ('电子书','diànzǐshū','danh từ','sách điện tử',3,'我常常看电子书。|wǒ chángcháng kàn diànzǐshū.|Tôi thường đọc sách điện tử.'),
 ('红绿灯','hónglǜdēng','danh từ','đèn giao thông',3,'前面有一个红绿灯。|qiánmiàn yǒu yí gè hónglǜdēng.|Phía trước có một cột đèn giao thông.'),
 ('差点儿','chàdiǎnr','phó từ','suýt nữa',4,'我今天差点儿迟到。|wǒ jīntiān chàdiǎnr chídào.|Hôm nay tôi suýt đến muộn.'),
 ('健身房','jiànshēnfáng','danh từ','phòng tập gym',4,'我每天去健身房。|wǒ měitiān qù jiànshēnfáng.|Ngày nào tôi cũng đến phòng gym.'),
 ('结账','jiézhàng','động từ','thanh toán, tính tiền',4,'服务员，我要结账。|fúwùyuán, wǒ yào jiézhàng.|Phục vụ ơi, tính tiền cho tôi.'),
 ('老虎','lǎohǔ','danh từ','con hổ',4,'动物园里有两只老虎。|dòngwùyuán lǐ yǒu liǎng zhī lǎohǔ.|Trong sở thú có hai con hổ.'),
 ('嗯','ǹg','thán từ','ừ, vâng',4,'嗯，我知道了。|ǹg, wǒ zhīdào le.|Ừ, tôi biết rồi.'),
 ('亚洲','Yàzhōu','danh từ','châu Á',4,'越南在亚洲。|Yuènán zài Yàzhōu.|Việt Nam ở châu Á.'),
]
# HSK 1 học theo chủ đề; cấp khác xếp theo độ thông dụng
THEMES = '''Chào hỏi: 你好 你 我 是 您 再见 谢谢 不客气
Giới thiệu tên: 叫 什么 名字 他 她 吗 不 谁
Mọi người: 我们 你们 他们 她们 们 也 都 的
Nói tiếng Trung: 中国 国 人 中文 汉语 说 会 汉字
Số đếm 1-8: 一 二 三 四 五 六 七 八
Số đếm và tuổi: 九 十 零 两 百 千 几 岁
Mua bán: 多少 钱 块 元 买 卖 贵 便宜
Gia đình: 家 家人 爸爸 妈妈 哥哥 姐姐 弟弟 妹妹
Có và không có: 有 没有 个 口 儿子 女儿 孩子 小朋友
Cái này, cái kia: 这 那 哪 这个 那个 哪个 这些 那些
Ở đâu: 在 哪儿 这儿 那儿 哪里 这里 那里 哪些
Ngày tháng: 今天 明天 昨天 现在 年 月 日 号
Tuần và năm: 星期 星期天 星期日 今年 明年 去年 天 第
Mấy giờ: 点 分 分钟 半 一半 小时 时间 时候
Các buổi trong ngày: 早 早上 上午 中午 下午 晚 晚上 白天
Ăn và uống: 吃 喝 饭 米饭 水 茶 牛奶 想
Món ăn: 菜 面条儿 面包 包子 饺子 鸡蛋 水果 苹果
Bữa cơm: 早饭 午饭 晚饭 做 做饭 好吃 饭店 杯子
Đi lại: 去 来 回 到 坐 车 火车 飞机
Xe cộ: 出租车 开车 开 怎么 走 找 等 一下
Bốn kỹ năng: 听 读 写 看 听见 看见 见 问
Trường học: 学校 学生 老师 同学 学习 学 上课 下课
Các bậc học: 小学 小学生 中学 中学生 大学 大学生 上学 课
Sách vở: 书 本 读书 字 问题 书店 说话 请问
Đi làm: 工作 公司 上班 下班 忙 休息 先生 女士
Tình cảm: 爱 喜欢 觉得 知道 认识 朋友 男朋友 女朋友
Tính chất: 好 大 小 多 少 新 好看 漂亮
Mức độ: 很 太 真 非常 一点儿 有点儿 高兴 冷
Thêm bớt: 些 一些 有些 有的 还 再 和 只
Thời tiết: 天气 热 下雨 雨 雪 呢 吧 了
Ngủ nghỉ: 起床 睡觉 睡 玩儿 好玩儿 正在 男 女
Sức khỏe: 医院 医生 病 生病 看病 对不起 没关系 没事儿
Điện thoại: 电话 打电话 手机 喂 电脑 电视 电影 电影院
Mua sắm: 商店 超市 店 东西 衣服 件 穿 给
Nhờ vả: 请 要 不要 可以 能 事 怎么样 对
Vị trí: 上 下 里 外 外边 前 后 边
Trong nhà: 房间 桌子 椅子 住 这边 那边 它 它们
Thú cưng và âm nhạc: 猫 狗 唱 歌 好听 大家 一下儿'''

ALIAS = {'玩': '玩儿', '没事': '没事儿', '一下': '一下儿', '有时': '有时候'}
target = {}
freq = {}
for w in cmpl:
    freq[w['simplified']] = w['frequency']
    for l in w['level']:
        if l.startswith('newest-'): target[w['simplified']] = min(int(l[7:]), 7)
PY = {}
for l, v in syl.items():
    for hz, p, _ in v:
        target[hz] = int(l); PY[hz] = p.split('/')[0].replace('’', "'")
for a, b in ALIAS.items():
    if a in target: target[b] = target.pop(a); PY.pop(a, None)
    freq.setdefault(b, freq.get(a, 99999))
PY['一下儿'] = 'yíxiàr'
# Cách đọc nhẹ cũng đúng khi gõ pinyin
ALT = {'学生': 'xuésheng', '大学生': 'dàxuésheng', '中学生': 'zhōngxuésheng', '小学生': 'xiǎoxuésheng', '知道': 'zhīdao'}
strip = lambda s: re.sub(r"[\s'’\-]", '', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c)))
tight = lambda s: re.sub(r"[\s'’\-]", '', s.lower())

by = collections.defaultdict(list)
for i, l in enumerate(LV):
    for w in files[l]['words']: by[w['hanzi']].append((i + 1, w))
core = collections.defaultdict(list); extra = collections.defaultdict(list)
for hz, ws in by.items():
    lv = target.get(hz)
    if lv is None:
        for o, w in ws: extra[o].append(w)
        continue
    p = PY.get(hz)
    def rank(t):
        o, w = t
        return (0 if p and tight(w['pinyin']) == tight(p) else 1 if p and strip(w['pinyin']) == strip(p) else 2, 0 if (w.get('example') or {}).get('vi') else 1, abs(o - lv))
    best = min(ws, key=rank)
    for t in ws:
        o, w = t
        if t is best:
            if p and strip(p) == strip(w['pinyin']) and tight(p) != tight(w['pinyin']): w['pinyin_alt'] = w['pinyin']; w['pinyin'] = p
            core[lv].append(w)
        else: extra[max(o, lv)].append(w)
for n, (hz, p, pos, vi, lv, e) in enumerate(NEW, 1):
    assert hz not in by, hz
    core[lv].append({'id': f'x25-{n:04d}', 'hanzi': hz, 'pinyin': p, 'pos': pos, 'meaning_vi': vi, 'example': ex(e)})
order = {}; theme = {}
for line in THEMES.split('\n'):
    t, ws = line.split(': ')
    for hz in ws.split(): order.setdefault(hz, len(order)); theme.setdefault(hz, t)
c1 = {w['hanzi'] for w in core[1]}
print('chu de du:', [x for x in order if x not in c1], '| chua xep:', [x for x in c1 if x not in order])
for lv in range(1, 8):
    for w in core[lv] + extra[lv]:
        if w['hanzi'] in ALT: w['pinyin_alt'] = ALT[w['hanzi']]
        w.pop('syllabus2025', None); w.pop('syllabus2025_level', None)
        if w['hanzi'] in EX and not (w.get('example') or {}).get('vi'): w['example'] = ex(EX[w['hanzi']])
    core[lv].sort(key=(lambda w: order.get(w['hanzi'], 999)) if lv == 1 else (lambda w: (freq.get(w['hanzi'], 99999), w['id'])))
for w in core[1]:
    if w['hanzi'] in theme: w['topic'] = theme[w['hanzi']]

# ---- Câu luyện: tách từ theo khoảng trắng của pinyin, đối chiếu cách đọc từng chữ ----
allw = collections.defaultdict(list)
for lv in range(1, 8):
    for w in core[lv]: allw[w['hanzi']].insert(0, (lv, w))
    for w in extra[lv]: allw[w['hanzi']].append((lv, w))
HAN = re.compile('[\u3400-\u9fff]')
def reads(c): return {strip(x) for x in pinyin(c, style=Style.NORMAL, heteronym=True, v_to_u=True)[0]} | ({'r'} if c == '儿' else set()) | ({'n', 'ng', 'en'} if c == '嗯' else set())
def seg(zh, py):
    chars = [c for c in zh if HAN.match(c)]
    toks = [t for t in re.split(r'[\s，。？！、,.?!:;：；"“”()（）…\-]+', py) if strip(t)]
    out = []
    def fit(tok, i):
        s = strip(tok); st = {(0, i)}; res = []
        while st:
            n = set()
            for pos, j in st:
                if pos == len(s): res.append(j); continue
                if j < len(chars):
                    for r in reads(chars[j]):
                        if s.startswith(r, pos): n.add((pos + len(r), j + 1))
            st = n
        return res
    def go(k, i):
        if k == len(toks): return [] if i == len(chars) else None
        for j in sorted(set(fit(toks[k], i))):
            r = go(k + 1, j)
            if r is not None: return [(''.join(chars[i:j]), toks[k])] + r
        return None
    return go(0, 0)
sents = {}; bad = []
for lv in range(1, 7):
    L = []
    for w in core[lv]:
        e = w.get('example') or {}
        if not (e.get('zh') and e.get('pinyin') and e.get('vi')) or re.search('[0-9A-Za-z]', e['zh']): continue
        s = seg(e['zh'], e['pinyin'])
        if not s or len(s) < 2 or len(s) > 14: bad.append((lv, e['zh'], e['pinyin'])) if not s else None; continue
        toks = []; mx = 0
        for hz, p in s:
            c = allw.get(hz, []); m = [x for x in c if strip(x[1]['pinyin']) == strip(p)] or c
            if m: mx = max(mx, m[0][0]); toks.append([hz, p, re.split('[;(]', m[0][1]['meaning_vi'])[0].split(',')[0].strip(), m[0][1]['pos'].split(',')[0].strip()])
            else:
                toks.append([hz, p, '', ''])
        L.append({'w': w['id'], 'zh': e['zh'], 'py': e['pinyin'], 'vi': e['vi'], 'max': mx, 't': toks})
    sents[lv] = L
print('cau:', {k: len(v) for k, v in sents.items()}, 'dung cap:', {k: sum(x['max'] <= k for x in v) for k, v in sents.items()}, 'khong tach duoc', len(bad), bad[:8])
import os
os.makedirs('data/sentences', exist_ok=True)
dump = lambda p, o: open(p, 'w').write(json.dumps(o, ensure_ascii=False, separators=(',', ':')))
idx = json.load(open('data/index.json'))
seen = set()
for i, l in enumerate(LV):
    lv = i + 1
    f = {k: v for k, v in files[l].items() if k not in ('words', 'notes', 'target_count', 'count', 'standard')}
    f.update(standard='HSK 3.0, đề cương thi 11/2025', count=len(core[lv]), target_count=len(core[lv]), complete=True,
             notes='Cấp 1-3 theo đại cương thi 11/2025; cấp 4-9 theo drkameleon/complete-hsk-vocabulary (MIT). "extra" là từ ngoài đề cương mới, giữ lại để tra cứu.')
    f['words'] = core[lv]; f['extra'] = extra[lv]
    for w in core[lv] + extra[lv]:
        assert w['id'] not in seen, w['id']; seen.add(w['id'])
    dump(f'data/vocab/hsk{l}.json', f)
    if lv < 7:
        dump(f'data/sentences/hsk{l}.json', {'level': lv, 'sentences': sents[lv]})
        next(x for x in idx['levels'] if str(x['level']) == l)['sentences'] = f'sentences/hsk{l}.json'
old = {w['id'] for l in LV for w in files[l]['words']}
assert old <= seen
json.dump(idx, open('data/index.json', 'w'), ensure_ascii=False, indent=2)
print({l: (len(core[i + 1]), len(extra[i + 1])) for i, l in enumerate(LV)}, 'tong', len(seen), 'goc', len(old))
print('L1 thieu vi du', [w['hanzi'] for w in core[1] + core[2] if not (w.get('example') or {}).get('vi')])
