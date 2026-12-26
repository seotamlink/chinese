// Dữ liệu luyện thanh điệu. Chọn chữ chỉ có một cách đọc phổ biến để giọng máy không đọc nhầm.
export const TONES = {
  1: { name: 'Thanh 1', mark: 'ā', shape: 'cao và ngang', tip: 'Gần thanh ngang tiếng Việt nhưng cao hơn, giữ đều đến hết.', path: 'M4 8 L56 8' },
  2: { name: 'Thanh 2', mark: 'á', shape: 'đi lên', tip: 'Gần thanh sắc nhưng đi lên từ từ, không bật mạnh.', path: 'M4 24 L56 6' },
  3: { name: 'Thanh 3', mark: 'ǎ', shape: 'xuống thấp', tip: 'Gần thanh hỏi. Điều cần nghe là đoạn thấp, trầm. Trong câu thường không vòng lên.', path: 'M4 24 L26 36 L56 14' },
  4: { name: 'Thanh 4', mark: 'à', shape: 'rơi mạnh từ cao', tip: 'Không giống thanh huyền: bắt đầu cao rồi rơi nhanh, dứt khoát.', path: 'M4 6 L56 36' },
};

// [chữ, pinyin, thanh]
export const SINGLES = [
  ['妈', 'mā', 1], ['麻', 'má', 2], ['马', 'mǎ', 3], ['骂', 'mà', 4],
  ['八', 'bā', 1], ['拔', 'bá', 2], ['靶', 'bǎ', 3], ['爸', 'bà', 4],
  ['汤', 'tāng', 1], ['糖', 'táng', 2], ['躺', 'tǎng', 3], ['烫', 'tàng', 4],
  ['衣', 'yī', 1], ['姨', 'yí', 2], ['椅', 'yǐ', 3], ['意', 'yì', 4],
  ['猪', 'zhū', 1], ['竹', 'zhú', 2], ['煮', 'zhǔ', 3], ['住', 'zhù', 4],
  ['千', 'qiān', 1], ['钱', 'qián', 2], ['浅', 'qiǎn', 3], ['欠', 'qiàn', 4],
  ['飞', 'fēi', 1], ['肥', 'féi', 2], ['匪', 'fěi', 3], ['费', 'fèi', 4],
  ['青', 'qīng', 1], ['晴', 'qíng', 2], ['请', 'qǐng', 3], ['庆', 'qìng', 4],
  ['汪', 'wāng', 1], ['王', 'wáng', 2], ['网', 'wǎng', 3], ['忘', 'wàng', 4],
  ['锅', 'guō', 1], ['国', 'guó', 2], ['果', 'guǒ', 3], ['过', 'guò', 4],
  ['书', 'shū', 1], ['赎', 'shú', 2], ['鼠', 'shǔ', 3], ['树', 'shù', 4],
  ['诗', 'shī', 1], ['十', 'shí', 2], ['使', 'shǐ', 3], ['事', 'shì', 4],
];

// Từ hai âm tiết cho đủ kiểu kết hợp: [từ, pinyin, nghĩa]
export const PAIRS = {
  '1-1': [['今天', 'jīntiān', 'hôm nay'], ['飞机', 'fēijī', 'máy bay'], ['咖啡', 'kāfēi', 'cà phê']],
  '1-2': [['中国', 'Zhōngguó', 'Trung Quốc'], ['非常', 'fēicháng', 'rất'], ['今年', 'jīnnián', 'năm nay']],
  '1-3': [['机场', 'jīchǎng', 'sân bay'], ['身体', 'shēntǐ', 'cơ thể'], ['喝水', 'hē shuǐ', 'uống nước']],
  '1-4': [['工作', 'gōngzuò', 'làm việc'], ['高兴', 'gāoxìng', 'vui'], ['车站', 'chēzhàn', 'bến xe']],
  '2-1': [['明天', 'míngtiān', 'ngày mai'], ['房间', 'fángjiān', 'căn phòng'], ['时间', 'shíjiān', 'thời gian']],
  '2-2': [['学习', 'xuéxí', 'học tập'], ['足球', 'zúqiú', 'bóng đá'], ['银行', 'yínháng', 'ngân hàng']],
  '2-3': [['苹果', 'píngguǒ', 'quả táo'], ['牛奶', 'niúnǎi', 'sữa bò'], ['啤酒', 'píjiǔ', 'bia']],
  '2-4': [['学校', 'xuéxiào', 'trường học'], ['颜色', 'yánsè', 'màu sắc'], ['牛肉', 'niúròu', 'thịt bò']],
  '3-1': [['老师', 'lǎoshī', 'thầy cô giáo'], ['北京', 'Běijīng', 'Bắc Kinh'], ['手机', 'shǒujī', 'điện thoại']],
  '3-2': [['美国', 'Měiguó', 'nước Mỹ'], ['可能', 'kěnéng', 'có thể'], ['旅行', 'lǚxíng', 'du lịch']],
  '3-4': [['考试', 'kǎoshì', 'thi'], ['米饭', 'mǐfàn', 'cơm'], ['请问', 'qǐngwèn', 'xin hỏi']],
  '4-1': [['大家', 'dàjiā', 'mọi người'], ['上班', 'shàngbān', 'đi làm'], ['电梯', 'diàntī', 'thang máy']],
  '4-2': [['去年', 'qùnián', 'năm ngoái'], ['大学', 'dàxué', 'đại học'], ['问题', 'wèntí', 'câu hỏi']],
  '4-3': [['电脑', 'diànnǎo', 'máy tính'], ['汉语', 'Hànyǔ', 'tiếng Hán'], ['下午', 'xiàwǔ', 'buổi chiều']],
  '4-4': [['电视', 'diànshì', 'tivi'], ['再见', 'zàijiàn', 'tạm biệt'], ['现在', 'xiànzài', 'bây giờ']],
};

// Hai thanh 3 liền nhau: âm đầu đọc thành thanh 2. [từ, viết, đọc, nghĩa]
export const SANDHI3 = [
  ['你好', 'nǐ hǎo', '2-3', 'xin chào'], ['很好', 'hěn hǎo', '2-3', 'rất tốt'], ['可以', 'kěyǐ', '2-3', 'có thể'],
  ['水果', 'shuǐguǒ', '2-3', 'hoa quả'], ['手表', 'shǒubiǎo', '2-3', 'đồng hồ đeo tay'], ['洗手', 'xǐ shǒu', '2-3', 'rửa tay'],
  ['老虎', 'lǎohǔ', '2-3', 'con hổ'], ['小狗', 'xiǎo gǒu', '2-3', 'chó con'],
  ['老师', 'lǎoshī', '3-1', 'thầy cô giáo'], ['美国', 'Měiguó', '3-2', 'nước Mỹ'], ['米饭', 'mǐfàn', '3-4', 'cơm'], ['手机', 'shǒujī', '3-1', 'điện thoại'],
];

// 不 và 一 đổi thanh. [từ, đọc đúng của chữ đầu, pinyin đọc, nghĩa, lý do]
export const BUYI = [
  ['不去', 'bú', 'bú qù', 'không đi', '去 là thanh 4'], ['不是', 'bú', 'bú shì', 'không phải', '是 là thanh 4'],
  ['不对', 'bú', 'bú duì', 'không đúng', '对 là thanh 4'], ['不要', 'bú', 'bú yào', 'không cần', '要 là thanh 4'],
  ['不吃', 'bù', 'bù chī', 'không ăn', '吃 là thanh 1'], ['不来', 'bù', 'bù lái', 'không đến', '来 là thanh 2'],
  ['不好', 'bù', 'bù hǎo', 'không tốt', '好 là thanh 3'], ['不忙', 'bù', 'bù máng', 'không bận', '忙 là thanh 2'],
  ['一个', 'yí', 'yí gè', 'một cái', '个 vốn là thanh 4'], ['一样', 'yí', 'yíyàng', 'giống nhau', '样 là thanh 4'],
  ['一次', 'yí', 'yí cì', 'một lần', '次 là thanh 4'], ['一共', 'yí', 'yígòng', 'tổng cộng', '共 là thanh 4'],
  ['一天', 'yì', 'yì tiān', 'một ngày', '天 là thanh 1'], ['一年', 'yì', 'yì nián', 'một năm', '年 là thanh 2'],
  ['一起', 'yì', 'yìqǐ', 'cùng nhau', '起 là thanh 3'], ['一杯', 'yì', 'yì bēi', 'một cốc', '杯 là thanh 1'],
];

export const DAYS = [
  { title: 'Làm quen bốn thanh', learn: 'Nghe hướng đi của giọng trước, chưa cần nhớ nghĩa: ngang, lên, trầm, rơi.', kind: 'single', tones: [1, 2, 3, 4] },
  { title: 'Thanh 1 và thanh 4', learn: 'Cả hai đều bắt đầu cao. Thanh 1 giữ ngang, thanh 4 rơi xuống ngay.', kind: 'single', tones: [1, 4] },
  { title: 'Thanh 2 và thanh 3', learn: 'Cặp khó nhất. Thanh 2 đi lên liền. Thanh 3 xuống trầm trước.', kind: 'single', tones: [2, 3] },
  { title: 'Hai thanh 3 đứng cạnh nhau', learn: 'Viết 3-3 nhưng đọc 2-3. 你好 viết nǐ hǎo, đọc là ní hǎo.', kind: 'sandhi' },
  { title: '不 và 一 đổi thanh', learn: 'Trước thanh 4, đọc bú và yí. Trước thanh 1, 2, 3, đọc bù và yì. 一 đứng riêng hoặc trong số đếm vẫn là yī.', kind: 'buyi' },
  { title: 'Thanh điệu trong từ hai âm', learn: 'Nghe cả từ rồi chọn cặp thanh. Từ trong đời thật hầu hết có hai âm.', kind: 'pair' },
  { title: 'Kiểm tra lại', learn: 'Trộn âm đơn và từ hai âm, rồi so với điểm ngày đầu.', kind: 'final' },
];
