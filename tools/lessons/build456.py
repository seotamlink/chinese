#!/usr/bin/env python3
"""Tạo data/lessons/hsk4.json, hsk5.json, hsk6.json và xếp lại data/vocab/hsk4-6.json theo bài.
Nội dung trong hsk4_data_*.py, hsk5_data_*.py, hsk6_data_*.py do Gemini soạn. Chạy: python3 tools/lessons/build456.py"""
import json
import pathlib
import re
import sys
import unicodedata

sys.path.insert(0, str(pathlib.Path(__file__).parent))

ROOT = pathlib.Path(__file__).resolve().parents[2]

# Load vocab dictionaries across HSK 1-6 + HSK 7-9 for 100% accurate Pinyin & Vietnamese gloss
VOCAB_DICT = {}
for lv in ["1", "2", "3", "4", "5", "6", "7-9"]:
    p = ROOT / f"data/vocab/hsk{lv}.json"
    if not p.exists():
        continue
    d = json.loads(p.read_text(encoding="utf-8"))
    for w in d.get("words", []) + d.get("extra", []):
        VOCAB_DICT.setdefault(w["hanzi"], (w["pinyin"], w["meaning_vi"]))

# Extra spoken/workplace/proper-noun tokens used in dialogues & drills
EXTRA_TOKENS = {
    "阿南": ("Ānán", "A Nam (tên riêng)"),
    "小月": ("Xiǎoyuè", "Tiểu Nguyệt (tên riêng)"),
    "李经理": ("Lǐ jīnglǐ", "Giám đốc Lý"),
    "周经理": ("Zhōu jīnglǐ", "Giám đốc Châu"),
    "张总": ("Zhāng zǒng", "Tổng giám đốc Trương"),
    "王": ("Wáng", "họ Vương"),
    "李": ("Lǐ", "họ Lý"),
    "周": ("Zhōu", "họ Châu"),
    "北京": ("Běijīng", "Bắc Kinh"),
    "上海": ("Shànghǎi", "Thượng Hải"),
    "越南": ("Yuènán", "Việt Nam"),
    "河内": ("Hénèi", "Hà Nội"),
    "中国": ("Zhōngguó", "Trung Quốc"),
    "中文": ("Zhōngwén", "tiếng Trung"),
    "汉语": ("Hànyǔ", "tiếng Hán, tiếng Trung"),
    "英语": ("Yīngyǔ", "tiếng Anh"),
    "周六": ("zhōuliù", "thứ Bảy"),
    "周日": ("zhōurì", "Chủ nhật"),
    "下周": ("xià zhōu", "tuần sau"),
    "下个月": ("xià ge yuè", "tháng sau"),
    "今晚": ("jīnwǎn", "tối nay"),
    "后天": ("hòutiān", "ngày kia"),
    "您好": ("nín hǎo", "xin chào (kính trọng)"),
    "你好": ("nǐ hǎo", "xin chào"),
    "谢谢": ("xièxie", "cảm ơn"),
    "不好意思": ("bù hǎoyìsi", "xin lỗi, ngại quá"),
    "对不起": ("duìbuqǐ", "xin lỗi"),
    "没关系": ("méi guānxi", "không sao đâu"),
    "没问题": ("méi wèntí", "không vấn đề gì"),
    "好久不见": ("hǎojiǔ bújiàn", "lâu quá không gặp"),
    "哪里": ("nǎlǐ", "đâu có (khiêm tốn)"),
    "哈哈": ("hāhā", "ha ha"),
    "哎呀": ("āiyā", "ối trời, ây da"),
    "哎": ("āi", "này, ê"),
    "哦": ("ò", "ồ, à"),
    "啦": ("la", "(trợ từ ngữ khí thân mật)"),
    "对了": ("duìle", "à đúng rồi"),
    "没错": ("méicuò", "đúng vậy, chuẩn luôn"),
    "一会儿": ("yíhuìr", "một lát"),
    "一下儿": ("yíxiàr", "một chút"),
    "一点儿": ("yìdiǎnr", "một chút"),
    "有点儿": ("yǒudiǎnr", "hơi"),
    "点儿": ("diǎnr", "chút"),
    "这份": ("zhè fèn", "bản này, phần này"),
    "这件": ("zhè jiàn", "việc này, chiếc này"),
    "这家": ("zhè jiā", "quán/công ty này"),
    "那家": ("nà jiā", "quán/công ty đó"),
    "哪家": ("nǎ jiā", "công ty/quán nào"),
    "哪": ("nǎ", "nào"),
    "每": ("měi", "mỗi"),
    "两": ("liǎng", "hai (trước lượng từ)"),
    "一": ("yī", "một"),
    "二": ("èr", "hai"),
    "三": ("sān", "ba"),
    "四": ("sì", "bốn"),
    "五": ("wǔ", "năm"),
    "六": ("liù", "sáu"),
    "七": ("qī", "bảy"),
    "八": ("bā", "tám"),
    "九": ("jiǔ", "chín"),
    "十": ("shí", "mười"),
    "二十": ("èrshí", "20"),
    "第一": ("dì-yī", "thứ nhất"),
    "第二": ("dì-èr", "thứ hai"),
    "一刻": ("yí kè", "15 phút"),
    "一步": ("yí bù", "một bước"),
    "家里": ("jiālǐ", "trong nhà"),
    "楼下": ("lóuxià", "dưới lầu"),
    "桌上": ("zhuōshang", "trên bàn"),
    "桌面": ("zhuōmiàn", "mặt bàn, màn hình chính"),
    "城外": ("chéngwài", "ngoại thành"),
    "市中心": ("shìzhōngxīn", "trung tâm thành phố"),
    "周边": ("zhōubiān", "xung quanh, lân cận"),
    "外面": ("wàimiàn", "bên ngoài"),
    "这里": ("zhèlǐ", "ở đây"),
    "那里": ("nàlǐ", "ở đó"),
    "这儿": ("zhèr", "chỗ này"),
    "这边": ("zhèbiān", "bên này"),
    "哪儿": ("nǎr", "ở đâu"),
    "会议室": ("huìyìshì", "phòng họp"),
    "咖啡馆": ("kāfēiguǎn", "quán cà phê"),
    "地铁站": ("dìtiězhàn", "ga tàu điện"),
    "白开水": ("báikāishuǐ", "nước lọc"),
    "笔记本": ("bǐjìběn", "laptop, sổ tay"),
    "电子邮件": ("diànzǐ yóujiàn", "email"),
    "邮箱": ("yóuxiāng", "hộp thư email"),
    "报价单": ("bàojiàdān", "bảng báo giá"),
    "样品": ("yàngpǐn", "hàng mẫu"),
    "方案": ("fāng'àn", "phương án"),
    "流程": ("liúchéng", "quy trình"),
    "进度": ("jìndù", "tiến độ"),
    "细节": ("xìjié", "chi tiết"),
    "团队": ("tuánduì", "đội ngũ, team"),
    "成本": ("chéngběn", "chi phí"),
    "效果": ("xiàoguǒ", "hiệu quả"),
    "优势": ("yōushì", "ưu thế"),
    "交货": ("jiāohuò", "giao hàng"),
    "发货": ("fāhuò", "gửi hàng, giao hàng"),
    "签字": ("qiānzì", "ký tên"),
    "谈": ("tán", "đàm phán, bàn"),
    "成": ("chéng", "thành công"),
    "聊聊": ("liáoliao", "trò chuyện chút"),
    "聊": ("liáo", "trò chuyện"),
    "聊天": ("liáotiān", "tán gẫu"),
    "按时": ("ànshí", "đúng hạn"),
    "提前": ("tíqián", "sớm hơn, đẩy sớm"),
    "保证": ("bǎozhèng", "đảm bảo"),
    "推进": ("tuījìn", "thúc đẩy tiến độ"),
    "可行": ("kěxíng", "khả thi"),
    "合理": ("hélǐ", "hợp lý"),
    "明显": ("míngxiǎn", "rõ rệt"),
    "专业": ("zhuānyè", "chuyên nghiệp"),
    "冷静": ("lěngjìng", "bình tĩnh"),
    "坦诚": ("tǎnchéng", "thẳng thắn"),
    "沟通": ("gōutōng", "giao tiếp, trao đổi"),
    "赢得": ("yíngdé", "giành được"),
    "信任": ("xìnrèn", "niềm tin"),
    "流畅": ("liúchàng", "trôi chảy"),
    "流利": ("liúlì", "trôi chảy, lưu loát"),
    "好用": ("hǎoyòng", "dễ dùng"),
    "好喝": ("hǎohē", "ngon (đồ uống)"),
    "好看": ("hǎokàn", "đẹp"),
    "好吃": ("hǎochī", "ngon (đồ ăn)"),
    "吃饭": ("chīfàn", "ăn cơm"),
    "早饭": ("zǎofàn", "bữa sáng"),
    "午饭": ("wǔfàn", "bữa trưa"),
    "晚饭": ("wǎnfàn", "bữa tối"),
    "刷牙": ("shuāyá", "đánh răng"),
    "洗脸": ("xǐliǎn", "rửa mặt"),
    "收拾": ("shōushi", "thu dọn"),
    "早晨": ("zǎochén", "buổi sáng"),
    "节奏": ("jiézòu", "nhịp độ"),
    "房租": ("fángzū", "tiền thuê nhà"),
    "堵车": ("dǔchē", "kẹt xe"),
    "信号": ("xìnhào", "tín hiệu, sóng"),
    "快递": ("kuàidì", "chuyển phát nhanh"),
    "追": ("zhuī", "đuổi theo, thu hồi"),
    "慌": ("huāng", "hoảng, cuống"),
    "糟糕": ("zāogāo", "nguy rồi, hỏng rồi"),
    "拖": ("tuō", "trì hoãn, kéo dài"),
    "把握": ("bǎwò", "nắm bắt"),
    "开口": ("kāikǒu", "mở miệng nói"),
    "勇敢": ("yǒnggǎn", "dũng cảm"),
    "外语": ("wàiyǔ", "ngoại ngữ"),
    "口语": ("kǒuyǔ", "khẩu ngữ, kỹ năng nói"),
    "生词": ("shēngcí", "từ mới"),
    "录音": ("lùyīn", "file ghi âm"),
    "对话": ("duìhuà", "hội thoại"),
    "查收": ("cháshōu", "kiểm tra nhận"),
    "收到": ("shōudào", "đã nhận được"),
    "辛苦": ("xīnkǔ", "vất vả"),
    "加油": ("jiāyóu", "cố lên"),
    "放松": ("fàngsōng", "thư giãn"),
    "在意": ("zàiyì", "để ý, bận tâm"),
    "差点儿": ("chàdiǎnr", "suýt nữa"),
    "幸好": ("xìnghǎo", "may mà"),
    "确实": ("quèshí", "quả thật"),
    "长期": ("chángqī", "lâu dài"),
    "难得": ("nándé", "hiếm có"),
    "实际": ("shíjì", "thực tế"),
    "轻松": ("qīngsōng", "nhẹ nhàng"),
    "自信": ("zìxìn", "tự tin"),
    "紧张": ("jǐnzhāng", "căng thẳng, hồi hộp"),
    "进步": ("jìnbù", "tiến bộ"),
    "效率": ("xiàolǜ", "hiệu suất"),
    "招待": ("zhāodài", "đón tiếp"),
    "态度": ("tàidu", "thái độ"),
    "表达": ("biǎodá", "diễn đạt"),
    "看法": ("kànfǎ", "quan điểm"),
    "想法": ("xiǎngfǎ", "ý tưởng, suy nghĩ"),
    "主意": ("zhǔyi", "ý hay, sáng kiến"),
    "意见": ("yìjiàn", "ý kiến"),
    "建议": ("jiànyì", "đề xuất"),
    "计划": ("jìhuà", "kế hoạch"),
    "报告": ("bàogào", "báo cáo"),
    "资料": ("zīliào", "tài liệu"),
    "文件": ("wénjiàn", "tệp, văn kiện"),
    "合同": ("hétong", "hợp đồng"),
    "客户": ("kèhù", "khách hàng"),
    "项目": ("xiàngmù", "dự án"),
    "产品": ("chǎnpǐn", "sản phẩm"),
    "市场": ("shìchǎng", "thị trường"),
    "质量": ("zhìliàng", "chất lượng"),
    "价格": ("jiàgé", "giá cả"),
    "服务": ("fúwù", "dịch vụ"),
    "任务": ("rènwu", "nhiệm vụ"),
    "错误": ("cuòwù", "lỗi sai"),
    "办法": ("bànfǎ", "cách, biện pháp"),
    "急事": ("jíshì", "việc gấp"),
    "加班": ("jiābān", "tăng ca"),
    "出差": ("chūchāi", "đi công tác"),
    "出门": ("chūmén", "ra khỏi nhà"),
    "出发": ("chūfā", "xuất phát"),
    "逛街": ("guàngjiē", "dạo phố"),
    "散步": ("sànbù", "đi dạo"),
    "跑步": ("pǎobù", "chạy bộ"),
    "上班": ("shàngbān", "đi làm"),
    "下班": ("xiàbān", "tan làm"),
    "开会": ("kāihuì", "họp"),
    "回家": ("huíjiā", "về nhà"),
    "回去": ("huíqù", "quay về"),
    "回来": ("huílai", "quay lại, về"),
    "进来": ("jìnlai", "đi vào"),
    "出去": ("chūqù", "đi ra ngoài"),
    "上去": ("shàngqù", "đi lên"),
    "下去": ("xiàqù", "đi xuống, tiếp tục"),
    "上来": ("shànglái", "lên đây"),
    "过来": ("guòlái", "lại đây"),
    "过去": ("guòqù", "qua đó, quá khứ"),
    "出来": ("chūlái", "ra ngoài, nhận ra"),
    "起来": ("qǐlái", "lên, nhớ ra"),
    "看起来": ("kàn qǐlái", "trông có vẻ"),
    "听起来": ("tīng qǐlái", "nghe có vẻ"),
    "说话": ("shuōhuà", "nói chuyện"),
    "睡觉": ("shuìjiào", "đi ngủ"),
    "打电话": ("dǎ diànhuà", "gọi điện thoại"),
    "下雨": ("xiàyǔ", "trời mưa"),
    "大雨": ("dàyǔ", "mưa to"),
    "有空": ("yǒukòng", "có thời gian rảnh"),
    "商量": ("shāngliang", "thương lượng, bàn bạc"),
    "修改": ("xiūgǎi", "chỉnh sửa"),
    "确认": ("quèrèn", "xác nhận"),
    "生产": ("shēngchǎn", "sản xuất"),
    "说明": ("shuōmíng", "giải thích, trình bày"),
    "重新": ("chóngxīn", "làm lại"),
    "同时": ("tóngshí", "đồng thời"),
    "坚持": ("jiānchí", "kiên trì"),
    "联系": ("liánxì", "liên hệ"),
    "安排": ("ānpái", "sắp xếp"),
    "合作": ("hézuò", "hợp tác"),
    "成功": ("chénggōng", "thành công"),
    "感谢": ("gǎnxiè", "cảm ơn"),
    "仔细": ("zǐxì", "cẩn thận, kỹ lưỡng"),
    "完全": ("wánquán", "hoàn toàn"),
    "自然": ("zìrán", "tự nhiên"),
    "随便": ("suíbiàn", "tự nhiên, tùy ý"),
    "随时": ("suíshí", "bất cứ lúc nào"),
    "偶尔": ("ǒu'ěr", "thỉnh thoảng"),
    "为了": ("wèile", "để, vì"),
    "不过": ("búguò", "nhưng mà, tuy nhiên"),
    "因为": ("yīnwèi", "bởi vì"),
    "所以": ("suǒyǐ", "cho nên"),
    "但是": ("dànshì", "nhưng mà"),
    "虽然": ("suīrán", "tuy rằng"),
    "还有": ("háiyǒu", "còn có, thêm nữa"),
    "已经": ("yǐjīng", "đã"),
    "正在": ("zhèngzài", "đang"),
    "一直": ("yìzhí", "suốt, luôn"),
    "马上": ("mǎshàng", "ngay lập tức"),
    "肯定": ("kěndìng", "chắc chắn"),
    "一定": ("yídìng", "nhất định"),
    "应该": ("yīnggāi", "nên"),
    "可以": ("kěyǐ", "có thể"),
    "可能": ("kěnéng", "có lẽ"),
    "必须": ("bìxū", "bắt buộc phải"),
    "需要": ("xūyào", "cần"),
    "喜欢": ("xǐhuan", "thích"),
    "希望": ("xīwàng", "hy vọng"),
    "觉得": ("juéde", "cảm thấy"),
    "认为": ("rènwéi", "cho rằng"),
    "听说": ("tīngshuō", "nghe nói"),
    "放心": ("fàngxīn", "yên tâm"),
    "担心": ("dānxīn", "lo lắng"),
    "开心": ("kāixīn", "vui vẻ"),
    "高兴": ("gāoxìng", "vui mừng"),
    "舒服": ("shūfu", "thoải mái"),
    "热闹": ("rènao", "náo nhiệt"),
    "安静": ("ānjìng", "yên tĩnh"),
    "安全": ("ānquán", "an toàn"),
    "健康": ("jiànkāng", "khỏe mạnh"),
    "重要": ("zhòngyào", "quan trọng"),
    "方便": ("fāngbiàn", "tiện lợi"),
    "便宜": ("piányi", "rẻ"),
    "容易": ("róngyì", "dễ"),
    "简单": ("jiǎndān", "đơn giản"),
    "清楚": ("qīngchu", "rõ ràng"),
    "明白": ("míngbai", "hiểu rõ"),
    "特别": ("tèbié", "đặc biệt"),
    "比较": ("bǐjiào", "khá"),
    "非常": ("fēicháng", "vô cùng"),
    "大概": ("dàgài", "khoảng, đại khái"),
    "几乎": ("jīhū", "hầu như"),
    "越来越": ("yuèláiyuè", "càng ngày càng"),
    "只要": ("zhǐyào", "chỉ cần"),
    "只有": ("zhǐyǒu", "chỉ có"),
    "不但": ("búdàn", "không những"),
    "而且": ("érqiě", "mà còn"),
    "除了": ("chúle", "ngoài... ra"),
    "以外": ("yǐwài", "trở ra"),
    "关于": ("guānyú", "về (vấn đề)"),
    "根据": ("gēnjù", "căn cứ theo"),
    "如果": ("rúguǒ", "nếu như"),
    "或者": ("huòzhě", "hoặc là"),
    "还是": ("háishi", "hay là"),
    "然后": ("ránhòu", "sau đó"),
    "最后": ("zuìhòu", "cuối cùng"),
    "以前": ("yǐqián", "trước đây"),
    "以后": ("yǐhòu", "sau này"),
    "时候": ("shíhou", "lúc, khi"),
    "现在": ("xiànzài", "bây giờ"),
    "刚才": ("gāngcái", "vừa nãy"),
    "今天": ("jīntiān", "hôm nay"),
    "明天": ("míngtiān", "ngày mai"),
    "昨天": ("zuótiān", "hôm qua"),
    "明年": ("míngnián", "năm sau"),
    "每天": ("měitiān", "mỗi ngày"),
    "上午": ("shàngwǔ", "buổi sáng"),
    "下午": ("xiàwǔ", "buổi chiều"),
    "早上": ("zǎoshang", "sáng sớm"),
    "晚上": ("wǎnshang", "buổi tối"),
    "周末": ("zhōumò", "cuối tuần"),
    "时间": ("shíjiān", "thời gian"),
    "小时": ("xiǎoshí", "tiếng đồng hồ"),
    "分钟": ("fēnzhōng", "phút"),
    "半年": ("bàn nián", "nửa năm"),
    "几天": ("jǐ tiān", "vài ngày"),
    "上次": ("shàng cì", "lần trước"),
    "下次": ("xià cì", "lần sau"),
    "这次": ("zhè cì", "lần này"),
    "一次": ("yí cì", "một lần"),
    "一起": ("yìqǐ", "cùng nhau"),
    "大家": ("dàjiā", "mọi người"),
    "别人": ("biérén", "người khác"),
    "自己": ("zìjǐ", "tự mình"),
    "家人": ("jiārén", "người nhà"),
    "朋友": ("péngyou", "bạn bè"),
    "同事": ("tóngshì", "đồng nghiệp"),
    "经理": ("jīnglǐ", "giám đốc"),
    "服务员": ("fúwùyuán", "nhân viên phục vụ"),
    "医生": ("yīshēng", "bác sĩ"),
    "司机": ("sījī", "tài xế"),
    "中介": ("zhōngjiè", "môi giới"),
    "客人": ("kèrén", "khách"),
    "人们": ("rénmen", "mọi người"),
    "我们": ("wǒmen", "chúng tôi"),
    "你们": ("nǐmen", "các bạn"),
    "他们": ("tāmen", "họ"),
    "什么": ("shénme", "cái gì"),
    "怎么": ("zěnme", "sao, thế nào"),
    "怎么样": ("zěnmeyàng", "thế nào"),
    "为什么": ("wèishénme", "tại sao"),
    "多少": ("duōshao", "bao nhiêu"),
    "这个": ("zhège", "cái này"),
    "那个": ("nàge", "cái kia"),
    "这些": ("zhèxiē", "những thứ này"),
    "一些": ("yìxiē", "một ít"),
    "东西": ("dōngxi", "đồ đạc"),
    "事情": ("shìqing", "công việc, chuyện"),
    "问题": ("wèntí", "vấn đề"),
    "地方": ("dìfang", "nơi, chỗ"),
    "公司": ("gōngsī", "công ty"),
    "办公室": ("bàngōngshì", "văn phòng"),
    "医院": ("yīyuàn", "bệnh viện"),
    "机场": ("jīchǎng", "sân bay"),
    "酒店": ("jiǔdiàn", "khách sạn"),
    "餐厅": ("cāntīng", "nhà hàng"),
    "饭馆": ("fànguǎn", "quán ăn"),
    "超市": ("chāoshì", "siêu thị"),
    "公园": ("gōngyuán", "công viên"),
    "银行": ("yínháng", "ngân hàng"),
    "房子": ("fángzi", "ngôi nhà"),
    "房间": ("fángjiān", "căn phòng"),
    "桌子": ("zhuōzi", "cái bàn"),
    "电脑": ("diànnǎo", "máy tính"),
    "手机": ("shǒujī", "điện thoại"),
    "眼镜": ("yǎnjìng", "kính mắt"),
    "眼睛": ("yǎnjing", "đôi mắt"),
    "头发": ("tóufa", "tóc"),
    "衣服": ("yīfu", "quần áo"),
    "水果": ("shuǐguǒ", "hoa quả"),
    "西瓜": ("xīguā", "dưa hấu"),
    "咖啡": ("kāfēi", "cà phê"),
    "绿茶": ("lǜchá", "trà xanh"),
    "牛奶": ("niúnǎi", "sữa bò"),
    "饮料": ("yǐnliào", "đồ uống"),
    "蛋糕": ("dàngāo", "bánh ngọt"),
    "电影": ("diànyǐng", "phim ảnh"),
    "音乐": ("yīnyuè", "âm nhạc"),
    "天气": ("tiānqì", "thời tiết"),
    "风景": ("fēngjǐng", "phong cảnh"),
    "交通": ("jiāotōng", "giao thông"),
    "地铁": ("dìtiě", "tàu điện ngầm"),
    "公交车": ("gōngjiāochē", "xe buýt"),
    "自行车": ("zìxíngchē", "xe đạp"),
    "飞机": ("fēijī", "máy bay"),
    "航班": ("hángbān", "chuyến bay"),
    "楼梯": ("lóutī", "cầu thang"),
    "电梯": ("diàntī", "thang máy"),
    "洗手间": ("xǐshǒujiān", "nhà vệ sinh"),
    "身体": ("shēntǐ", "sức khỏe"),
    "名字": ("míngzi", "tên"),
    "活动": ("huódòng", "hoạt động"),
    "文化": ("wénhuà", "văn hóa"),
    "环境": ("huánjìng", "môi trường"),
    "生活": ("shēnghuó", "cuộc sống"),
    "工作": ("gōngzuò", "công việc"),
    "学习": ("xuéxí", "học tập"),
    "旅游": ("lǚyóu", "du lịch"),
    "锻炼": ("duànliàn", "tập thể dục"),
    "休息": ("xiūxi", "nghỉ ngơi"),
    "准备": ("zhǔnbèi", "chuẩn bị"),
    "介绍": ("jièshào", "giới thiệu"),
    "告诉": ("gàosu", "nói cho biết"),
    "帮助": ("bāngzhù", "giúp đỡ"),
    "帮忙": ("bāngmáng", "giúp một tay"),
    "找到": ("zhǎodào", "tìm thấy"),
    "记得": ("jìde", "nhớ"),
    "忘记": ("wàngjì", "quên"),
    "认识": ("rènshi", "quen biết"),
    "欢迎": ("huānyíng", "hoan nghênh"),
    "客气": ("kèqi", "khách sáo"),
    "继续": ("jìxù", "tiếp tục"),
    "开始": ("kāishǐ", "bắt đầu"),
    "结束": ("jiéshù", "kết thúc"),
    "完成": ("wánchéng", "hoàn thành"),
    "决定": ("juédìng", "quyết định"),
    "选择": ("xuǎnzé", "lựa chọn"),
    "参加": ("cānjiā", "tham gia"),
    "了解": ("liǎojiě", "hiểu rõ"),
    "相信": ("xiāngxìn", "tin tưởng"),
    "同意": ("tóngyì", "đồng ý"),
    "影响": ("yǐngxiǎng", "ảnh hưởng"),
    "解决": ("jiějué", "giải quyết"),
    "照顾": ("zhàogu", "chăm sóc"),
    "检查": ("jiǎnchá", "kiểm tra"),
    "练习": ("liànxí", "luyện tập"),
    "复习": ("fùxí", "ôn tập"),
    "提高": ("tígāo", "nâng cao"),
    "发现": ("fāxiàn", "phát hiện"),
    "打扫": ("dǎsǎo", "dọn dẹp"),
    "举办": ("jǔbàn", "tổ chức"),
    "举行": ("jǔxíng", "tổ chức"),
    "感冒": ("gǎnmào", "bị cảm"),
    "发烧": ("fāshāo", "bị sốt"),
    "迟到": ("chídào", "đến muộn"),
    "起飞": ("qǐfēi", "cất cánh"),
    "请假": ("qǐngjià", "xin nghỉ phép"),
    "见面": ("jiànmiàn", "gặp mặt"),
    "爬山": ("páshān", "leo núi"),
    "上网": ("shàngwǎng", "lên mạng"),
    "新闻": ("xīnwén", "tin tức"),
    "消息": ("xiāoxi", "tin nhắn, tin tức"),
    "邮件": ("yóujiàn", "email"),
    "信心": ("xìnxīn", "sự tự tin"),
    "感兴趣": ("gǎn xìngqù", "có hứng thú"),
    "不": ("bù", "không"),
    "没": ("méi", "không, chưa"),
    "没有": ("méiyǒu", "không có"),
    "很": ("hěn", "rất"),
    "太": ("tài", "quá"),
    "真": ("zhēn", "thật là"),
    "最": ("zuì", "nhất"),
    "更": ("gèng", "càng"),
    "都": ("dōu", "đều"),
    "也": ("yě", "cũng"),
    "还": ("hái", "vẫn, còn"),
    "就": ("jiù", "liền, đã (sớm)"),
    "才": ("cái", "mới (muộn)"),
    "又": ("yòu", "lại (đã lặp)"),
    "再": ("zài", "lại (sắp lặp)"),
    "刚": ("gāng", "vừa mới"),
    "早": ("zǎo", "sớm"),
    "晚": ("wǎn", "muộn"),
    "先": ("xiān", "trước tiên"),
    "只": ("zhǐ", "chỉ"),
    "别": ("bié", "đừng"),
    "多": ("duō", "nhiều"),
    "少": ("shǎo", "ít"),
    "大": ("dà", "to, lớn"),
    "小": ("xiǎo", "nhỏ"),
    "好": ("hǎo", "tốt, xong"),
    "新": ("xīn", "mới"),
    "旧": ("jiù", "cũ"),
    "快": ("kuài", "nhanh"),
    "慢": ("màn", "chậm"),
    "冷": ("lěng", "lạnh"),
    "热": ("rè", "nóng"),
    "忙": ("máng", "bận"),
    "累": ("lèi", "mệt"),
    "贵": ("guì", "đắt"),
    "难": ("nán", "khó"),
    "远": ("yuǎn", "xa"),
    "近": ("jìn", "gần"),
    "高": ("gāo", "cao"),
    "低": ("dī", "thấp"),
    "长": ("cháng", "dài"),
    "短": ("duǎn", "ngắn"),
    "胖": ("pàng", "béo, mập"),
    "瘦": ("shòu", "gầy"),
    "甜": ("tián", "ngọt"),
    "绿": ("lǜ", "xanh lá"),
    "美": ("měi", "đẹp"),
    "吵": ("chǎo", "ồn ào"),
    "滑": ("huá", "trơn"),
    "紧": ("jǐn", "gấp, chặt"),
    "错": ("cuò", "sai, nhầm"),
    "对": ("duì", "đúng; đối với"),
    "行": ("xíng", "được, ổn"),
    "的": ("de", "của (trợ từ)"),
    "得": ("de", "(bổ ngữ trình độ)"),
    "地": ("de", "(trợ từ trạng ngữ)"),
    "了": ("le", "rồi, đã"),
    "着": ("zhe", "đang (trạng thái)"),
    "过": ("guo", "đã từng; qua"),
    "吗": ("ma", "không? (câu hỏi)"),
    "呢": ("ne", "thế, nhỉ, kìa"),
    "吧": ("ba", "nhé, đi"),
    "啊": ("a", "à, nhé"),
    "把": ("bǎ", "đem, lấy (câu chữ 把)"),
    "被": ("bèi", "bị (câu bị động)"),
    "比": ("bǐ", "so với"),
    "跟": ("gēn", "cùng với"),
    "和": ("hé", "và"),
    "在": ("zài", "ở, tại"),
    "从": ("cóng", "từ"),
    "到": ("dào", "đến, tới"),
    "离": ("lí", "cách (khoảng cách)"),
    "给": ("gěi", "cho"),
    "向": ("xiàng", "hướng về"),
    "连": ("lián", "ngay cả"),
    "是": ("shì", "là"),
    "有": ("yǒu", "có"),
    "去": ("qù", "đi"),
    "来": ("lái", "đến"),
    "回": ("huí", "về"),
    "说": ("shuō", "nói"),
    "讲": ("jiǎng", "giảng, trình bày"),
    "听": ("tīng", "nghe"),
    "看": ("kàn", "xem, nhìn"),
    "看看": ("kànkan", "xem thử"),
    "做": ("zuò", "làm"),
    "做好": ("zuòhǎo", "làm xong"),
    "坐": ("zuò", "ngồi, đi (xe)"),
    "站": ("zhàn", "đứng"),
    "走": ("zǒu", "đi bộ, rời đi"),
    "吃": ("chī", "ăn"),
    "喝": ("hē", "uống"),
    "买": ("mǎi", "mua"),
    "卖": ("mài", "bán"),
    "用": ("yòng", "dùng"),
    "带": ("dài", "mang theo"),
    "拿": ("ná", "cầm, lấy"),
    "放": ("fàng", "đặt, để"),
    "找": ("zhǎo", "tìm"),
    "等": ("děng", "đợi"),
    "见": ("jiàn", "gặp"),
    "问": ("wèn", "hỏi"),
    "请": ("qǐng", "mời, xin"),
    "让": ("ràng", "để, bảo"),
    "帮": ("bāng", "giúp"),
    "发": ("fā", "gửi"),
    "点": ("diǎn", "giờ; gọi món; điểm"),
    "关": ("guān", "tắt, đóng"),
    "开": ("kāi", "mở, bật"),
    "换": ("huàn", "đổi"),
    "穿": ("chuān", "mặc"),
    "骑": ("qí", "đạp xe, cưỡi"),
    "搬": ("bān", "chuyển"),
    "接": ("jiē", "đón, nghe máy"),
    "选": ("xuǎn", "chọn"),
    "签": ("qiān", "ký"),
    "剪": ("jiǎn", "cắt"),
    "笑": ("xiào", "cười"),
    "跳": ("tiào", "nhảy"),
    "陪": ("péi", "đi cùng, ở bên"),
    "刷": ("shuā", "quẹt (thẻ), đánh (răng)"),
    "试": ("shì", "thử"),
    "试试": ("shìshi", "thử xem"),
    "想": ("xiǎng", "muốn, nghĩ"),
    "要": ("yào", "muốn, phải"),
    "会": ("huì", "biết, sẽ"),
    "能": ("néng", "có thể"),
    "该": ("gāi", "nên"),
    "得_děi": ("děi", "phải"),
    "怕": ("pà", "sợ"),
    "懂": ("dǒng", "hiểu"),
    "完": ("wán", "xong"),
    "忘": ("wàng", "quên"),
    "差": ("chà", "kém, thiếu"),
    "学": ("xué", "học"),
    "玩": ("wán", "chơi"),
    "住": ("zhù", "sống, ở"),
    "谈": ("tán", "bàn, nói chuyện"),
    "个": ("gè", "cái (lượng từ chung)"),
    "套": ("tào", "căn, bộ (lượng từ)"),
    "份": ("fèn", "bản, phần"),
    "件": ("jiàn", "chiếc, việc"),
    "台": ("tái", "chiếc (máy móc)"),
    "辆": ("liàng", "chiếc (xe)"),
    "杯": ("bēi", "cốc, ly"),
    "本": ("běn", "cuốn, quyển"),
    "座": ("zuò", "tòa, ngôi (thành phố)"),
    "遍": ("biàn", "lượt, lần"),
    "顿": ("dùn", "bữa (cơm)"),
    "次": ("cì", "lần"),
    "位": ("wèi", "vị (lịch sự cho người)"),
    "层": ("céng", "tầng"),
    "年": ("nián", "năm"),
    "天": ("tiān", "ngày"),
    "周": ("zhōu", "tuần"),
    "月": ("yuè", "tháng"),
    "号": ("hào", "ngày (dương lịch)"),
    "上": ("shàng", "trên, lên"),
    "下": ("xià", "dưới, xuống"),
    "里": ("lǐ", "bên trong"),
    "前": ("qián", "trước"),
    "后": ("hòu", "sau"),
    "人": ("rén", "người"),
    "水": ("shuǐ", "nước"),
    "茶": ("chá", "trà"),
    "菜": ("cài", "món ăn"),
    "书": ("shū", "sách"),
    "钱": ("qián", "tiền"),
    "车": ("chē", "xe"),
    "门": ("mén", "cửa"),
    "路": ("lù", "đường"),
    "家": ("jiā", "nhà"),
    "事": ("shì", "việc"),
    "话": ("huà", "lời nói"),
    "题": ("tí", "câu hỏi, đề"),
    "词": ("cí", "từ vựng"),
    "包": ("bāo", "túi, ba lô"),
    "灯": ("dēng", "đèn"),
    "伞": ("sǎn", "ô, dù"),
    "一把": ("yì bǎ", "một chiếc (ô)"),
    "一半": ("yíbàn", "một nửa"),
    "这": ("zhè", "này"),
    "那": ("nà", "kia, vậy thì"),
    "我": ("wǒ", "tôi"),
    "你": ("nǐ", "bạn"),
    "您": ("nín", "ngài (kính trọng)"),
    "他": ("tā", "anh ấy"),
    "她": ("tā", "cô ấy"),
    "它": ("tā", "nó"),
    "谁": ("shéi", "ai"),
    "几": ("jǐ", "mấy"),
    "半": ("bàn", "rưỡi, nửa"),
    "段": ("duàn", "đoạn, khoảng"),
    "眼": ("yǎn", "cái nhìn, mắt"),
    "假": ("jià", "phép, kỳ nghỉ"),
    "星期天": ("xīngqītiān", "Chủ nhật"),
    "星期六": ("xīngqīliù", "thứ Bảy"),
    "极了": ("jíle", "cực kỳ, vô cùng"),
    "多了": ("duō le", "hơn nhiều"),
    "得_mức": ("de", "(bổ ngữ)"),
    "烦": ("fán", "phiền"),
    "麻烦": ("máfan", "làm phiền"),
    "顺便": ("shùnbiàn", "tiện thể"),
    "顺": ("shùn", "thuận"),
    "顺利": ("shùnlì", "thuận lợi"),
    "试一试": ("shìyíshì", "thử xem"),
    "下来": ("xiàlái", "tiếp tục xuống"),
    "慢慢": ("mànmàn", "từ từ, dần dần"),
    "好好": ("hǎohāo", "thật tốt, tử tế"),
    "A：": ("A:", "Người nói A"),
    "B：": ("B:", "Người nói B"),
    "一定要": ("yídìng yào", "nhất định phải"),
    "就会": ("jiù huì", "thì sẽ"),
    "最大": ("zuì dà", "lớn nhất"),
    "照相机": ("zhàoxiàngjī", "máy ảnh"),
    "行李箱": ("xínglixiāng", "vali hành lý"),
}

# Also index single characters from writing/characters-hsk*.json if present as fallback
CHAR_DICT = {}
for lv in ["1", "2", "3", "4", "5", "6", "7-9"]:
    p = ROOT / f"data/writing/characters-hsk{lv}.json"
    if p.exists():
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            items = d if isinstance(d, list) else d.get("characters", d.get("chars", []))
            for c in items:
                hz = c.get("hanzi") or c.get("char")
                py = c.get("pinyin")
                vi = c.get("meaning_vi") or c.get("vi")
                if hz and py and vi:
                    CHAR_DICT.setdefault(hz, (py, vi))
        except Exception:
            pass

EXTRA_TOKENS.update({
    "林": ("Lín", "họ Lâm"),
    "陈": ("Chén", "họ Trần"),
    "张": ("Zhāng", "họ Trương; tờ, chiếc"),
    "王老师": ("Wáng lǎoshī", "Thầy/Cô Vương"),
    "林老师": ("Lín lǎoshī", "Cô/Thầy Lâm"),
    "陈医生": ("Chén yīshēng", "Bác sĩ Trần"),
    "林总": ("Lín zǒng", "Tổng giám đốc Lâm"),
    "陈总": ("Chén zǒng", "Tổng giám đốc Trần"),
    "张经理": ("Zhāng jīnglǐ", "Giám đốc Trương"),
    "陈经理": ("Chén jīnglǐ", "Giám đốc Trần"),
    "王经理": ("Wáng jīnglǐ", "Giám đốc Vương"),
    "刘经理": ("Liú jīnglǐ", "Giám đốc Lưu"),
    "小美": ("Xiǎoměi", "Tiểu Mỹ (tên riêng)"),
    "老王": ("Lǎo Wáng", "Anh/Ông Vương"),
    "老李": ("Lǎo Lǐ", "Anh/Ông Lý"),
    "小李": ("Xiǎo Lǐ", "Tiểu Lý"),
    "小王": ("Xiǎo Wáng", "Tiểu Vương"),
    "小张": ("Xiǎo Zhāng", "Tiểu Trương"),
    "济南": ("Jǐnán", "Tế Nam (thành phố)"),
    "海南": ("Hǎinán", "Hải Nam"),
    "西安": ("Xī'ān", "Tây An"),
    "深圳": ("Shēnzhèn", "Thâm Quyến"),
    "广州": ("Guǎngzhōu", "Quảng Châu"),
    "胡志明市": ("Húzhìmíngshì", "TP. Hồ Chí Minh"),
    "胡志明": ("Húzhìmíng", "Hồ Chí Minh"),
    "微信": ("Wēixìn", "WeChat"),
    "支付宝": ("Zhīfùbǎo", "Alipay"),
    "京剧": ("Jīngjù", "Kinh kịch"),
    "四合院": ("sìhéyuàn", "tứ hợp viện"),
    "草船借箭": ("cǎochuán-jièjiàn", "Thuyền cỏ mượn tên (điển cố Tam Quốc)"),
    "寒暄": ("hánxuān", "hàn huyên, chào hỏi xã giao"),
    "款待": ("kuǎndài", "chiêu đãi, tiếp đãi nồng hậu"),
    "共事": ("gòngshì", "cùng làm việc, cộng sự"),
    "不堪设想": ("bùkān-shèxiǎng", "hậu quả khôn lường, không dám tưởng tượng nổi"),
    "质优价廉": ("zhìyōu-jiàlián", "chất lượng tốt giá cả phải chăng"),
    "结算": ("jiésuàn", "thanh toán, quyết toán"),
    "阐明": ("chǎnmíng", "trình bày sáng rõ, làm sáng tỏ"),
    "说服力": ("shuōfúlì", "sức thuyết phục"),
    "称心如意": ("chènxīn-rúyì", "vừa lòng đẹp ý, toại nguyện"),
    "胸怀": ("xiōnghuái", "tấm lòng, khí độ, hoài bão"),
    "不言而喻": ("bùyán'éryù", "hiển nhiên, không cần nói cũng hiểu"),
    "全力以赴": ("quánlì-yǐfù", "dốc toàn lực, hết mình"),
    "变被动为主动": ("biàn bèidòng wéi zhǔdòng", "chuyển bị động thành chủ động"),
    "当务之急": ("dāngwùzhījí", "việc cấp bách hàng đầu"),
    "无可厚非": ("wúkě-hòufēi", "không có gì đáng chê trách"),
    "精益求精": ("jīngyì-qiújīng", "không ngừng hoàn thiện, cầu toàn"),
    "想方设法": ("xiǎngfāng-shèfǎ", "tìm mọi cách, xoay xở đủ đường"),
    "爱不释手": ("àibúshìshǒu", "thích mê không nỡ rời tay"),
    "聚精会神": ("jùjīng-huìshén", "tập trung cao độ, toàn tâm toàn ý"),
    "总而言之": ("zǒng'éryánzhī", "nói tóm lại"),
    "归根到底": ("guīgēn-dàodǐ", "suy cho cùng, rốt cuộc"),
    "动不动": ("dòngbudòng", "hở chút là, động tí là"),
    "巴不得": ("bābude", "chỉ mong sao, nóng lòng muốn"),
    "算得上": ("suàndeshàng", "có thể coi là, xứng đáng là"),
    "不由得": ("bùyóude", "không kìm được, bất giác"),
    "一分钱一分货": ("yì fēn qián yì fēn huò", "tiền nào của nấy"),
    "朝三暮四": ("zhāosān-mùsì", "sớm nắng chiều mưa, thay đổi thất thường"),
    "纸上谈兵": ("zhǐshàng-tánbīng", "nói suông trên giấy"),
    "活到老": ("huó dào lǎo", "sống đến già"),
    "学到老": ("xué dào lǎo", "học đến già"),
    "讨价还价": ("tǎojià-huánjià", "mặc cả, trả giá"),
    "一方面": ("yì fāngmiàn", "một mặt"),
    "另一方面": ("lìng yì fāngmiàn", "mặt khác"),
    "之所以": ("zhī suǒyǐ", "sở dĩ, nguyên nhân là"),
    "不得不": ("bùdébù", "không thể không, đành phải"),
    "来得及": ("láidejí", "kịp lúc"),
    "来不及": ("láibují", "không kịp"),
    "受不了": ("shòubuliǎo", "không chịu nổi"),
    "不见得": ("bújiànde", "chưa chắc đã"),
    "了不起": ("liǎobuqǐ", "giỏi giang, phi thường"),
    "无所谓": ("wúsuǒwèi", "sao cũng được, không quan trọng"),
    "不管": ("bùguǎn", "bất kể, dù cho"),
    "无论": ("wúlùn", "bất luận, dù"),
    "既然": ("jìrán", "đã... (thì)"),
    "哪怕": ("nǎpà", "cho dù, dù có"),
    "宁可": ("nìngkě", "thà rằng"),
    "与其": ("yǔqí", "thay vì"),
    "不如": ("bùrú", "chi bằng, không bằng"),
    "否则": ("fǒuzé", "nếu không thì"),
    "竟然": ("jìngrán", "không ngờ lại, thế mà lại"),
    "居然": ("jūrán", "không ngờ lại"),
    "果然": ("guǒrán", "quả nhiên"),
    "难怪": ("nánguài", "thảo nào, chả trách"),
    "何必": ("hébì", "cần gì phải"),
    "何况": ("hékuàng", "huống hồ là"),
    "多亏": ("duōkuī", "may nhờ có"),
    "仿佛": ("fǎngfú", "dường như, tựa như"),
    "毕竟": ("bìjìng", "suy cho cùng, rốt cuộc"),
    "简直": ("jiǎnzhí", "quả thực, đúng là"),
    "万一": ("wànyī", "nhỡ đâu, vạn nhất"),
    "干脆": ("gāncuì", "dứt khoát, thẳng thắn"),
    "明明": ("míngmíng", "rõ ràng là"),
    "倒是": ("dàoshì", "trái lại, ngược lại, thực ra"),
    "从而": ("cóng'ér", "từ đó, qua đó"),
    "因而": ("yīn'ér", "do đó, vì vậy"),
    "因此": ("yīncǐ", "vì vậy, do đó"),
    "于是": ("yúshì", "thế là"),
    "此外": ("cǐwài", "ngoài ra"),
    "以及": ("yǐjí", "cũng như, và"),
    "针对": ("zhēnduì", "nhằm vào, đối với"),
    "对于": ("duìyú", "đối với"),
    "按照": ("ànzhào", "dựa theo, tuân theo"),
    "由于": ("yóuyú", "do, bởi vì"),
    "究竟": ("jiūjìng", "rốt cuộc"),
    "到底": ("dàodǐ", "rốt cuộc, đến cùng"),
    "千万": ("qiānwàn", "nhất định, tuyệt đối (đừng)"),
    "恐怕": ("kǒngpà", "e rằng, sợ rằng"),
    "仍然": ("réngrán", "vẫn còn"),
    "极其": ("jíqí", "vô cùng, cực kỳ"),
    "尤其": ("yóuqí", "đặc biệt là"),
    "往往": ("wǎngwǎng", "thường hay (theo quy luật)"),
    "竟然": ("jìngrán", "không ngờ lại"),
    "从来": ("cónglái", "từ trước tới nay"),
    "原本": ("yuánběn", "vốn dĩ"),
    "本来": ("běnlái", "vốn dĩ, lẽ ra"),
    "原来": ("yuánlái", "hóa ra; ban đầu"),
    "另外": ("lìngwài", "ngoài ra, khác"),
    "接着": ("jiēzhe", "tiếp theo, ngay sau đó"),
    "不仅": ("bùjǐn", "không chỉ"),
    "任何": ("rènhé", "bất kỳ"),
    "至少": ("zhìshǎo", "ít nhất"),
    "暂时": ("zànshí", "tạm thời"),
    "百分之": ("bǎifēnzhī", "phần trăm (%)"),
    "趟": ("tàng", "chuyến (lượng từ)"),
    "场": ("chǎng", "trận, buổi (lượng từ)"),
    "幅": ("fú", "bức (tranh)"),
    "串": ("chuàn", "chùm, chuỗi"),
    "项": ("xiàng", "hạng mục, mục"),
    "笔": ("bǐ", "khoản (tiền, giao dịch)"),
    "套": ("tào", "bộ, căn"),
    "既": ("jì", "vừa (既…又…)"),
    "挺": ("tǐng", "khá là"),
    "值": ("zhí", "đáng giá"),
    "满": ("mǎn", "đầy, đủ mức"),
    "剩": ("shèng", "còn thừa lại"),
    "靠": ("kào", "dựa vào"),
    "催": ("cuī", "giục, thúc"),
    "递": ("dì", "đưa, chuyển"),
    "赚": ("zhuàn", "kiếm (tiền)"),
    "赚钱": ("zhuànqián", "kiếm tiền"),
    "打折": ("dǎzhé", "giảm giá"),
    "打招呼": ("dǎ zhāohu", "chào hỏi"),
    "开玩笑": ("kāi wánxiào", "nói đùa"),
    "发脾气": ("fā píqi", "nổi nóng"),
    "吵架": ("chǎojià", "cãi nhau"),
    "操心": ("cāoxīn", "lo lắng, bận tâm"),
    "熬夜": ("áoyè", "thức khuya"),
    "辞职": ("cízhí", "từ chức, nghỉ việc"),
    "结账": ("jiézhàng", "thanh toán, tính tiền"),
    "预订": ("yùdìng", "đặt trước"),
    "占线": ("zhànxiàn", "máy bận"),
    "迷路": ("mílù", "lạc đường"),
    "理发": ("lǐfà", "cắt tóc"),
    "抽烟": ("chōuyān", "hút thuốc"),
    "失眠": ("shīmián", "mất ngủ"),
    "过敏": ("guòmǐn", "dị ứng"),
    "减肥": ("jiǎnféi", "giảm cân"),
    "节食": ("jiéshí", "ăn kiêng"),
    "刷卡": ("shuākǎ", "quẹt thẻ"),
    "现金": ("xiànjīn", "tiền mặt"),
    "零钱": ("língqián", "tiền lẻ"),
    "打工": ("dǎgōng", "đi làm thêm, làm thuê"),
    "上班族": ("shàngbānzú", "dân văn phòng"),
    "研究生": ("yánjiūshēng", "nghiên cứu sinh, cao học"),
    "普通话": ("pǔtōnghuà", "tiếng Phổ thông"),
    "第一印象": ("dì-yī yìnxiàng", "ấn tượng đầu tiên"),
    "发自内心": ("fāzì nèixīn", "xuất phát từ tận đáy lòng"),
    "百分之八十": ("bǎifēnzhī bāshí", "80%"),
    "百分之九十": ("bǎifēnzhī jiǔshí", "90%"),
    "百分之六十": ("bǎifēnzhī liùshí", "60%"),
    "百分之七十": ("bǎifēnzhī qīshí", "70%"),
    "百分之五十": ("bǎifēnzhī wǔshí", "50%"),
    "百分之百": ("bǎifēnzhī bǎi", "100%"),
    "百分之二十": ("bǎifēnzhī èrshí", "20%"),
    "百分之三十": ("bǎifēnzhī sānshí", "30%"),
    "每当": ("měidāng", "mỗi khi"),
    "一辈子": ("yíbèizi", "cả đời"),
    "不耐烦": ("bú nàifán", "thiếu kiên nhẫn"),
    "忍不住": ("rěnbuzhù", "không nhịn được"),
    "想不到": ("xiǎngbudào", "không ngờ tới"),
    "没想到": ("méi xiǎngdào", "không ngờ rằng"),
    "舍不得": ("shěbude", "không nỡ"),
    "大不了": ("dàbuliǎo", "cùng lắm thì"),
    "好不容易": ("hǎobù róngyì", "khó khăn lắm mới"),
    "说不定": ("shuōbudìng", "biết đâu, có thể"),
    "差不多": ("chàbuduō", "xấp xỉ, gần như"),
    "怪不得": ("guàibude", "thảo nào"),
    "看不起": ("kànbuqǐ", "coi thường"),
    "对不起": ("duìbuqǐ", "xin lỗi"),
    "对得起": ("duìdeqǐ", "xứng đáng với"),
    "划得来": ("huádelái", "đáng tiền, có lợi"),
    "合算": ("hésuàn", "hợp lý, đáng giá"),
    "性价比": ("xìngjiàbǐ", "tỉ lệ hiệu năng/giá thành"),
    "竞争力": ("jìngzhēnglì", "năng lực cạnh tranh"),
    "抗压": ("kàngyā", "chịu áp lực"),
    "执行力": ("zhíxínglì", "năng lực thực thi"),
    "短视频": ("duǎn shìpín", "video ngắn"),
    "人工智能": ("réngōng zhìnéng", "trí tuệ nhân tạo (AI)"),
    "新能源": ("xīn néngyuán", "năng lượng mới"),
    "可持续": ("kě chíxù", "bền vững"),
    "老实": ("lǎoshi", "thật thà, ngoan ngoãn"),
    "坦率": ("tǎnshuài", "thẳng thắn"),
    "周到": ("zhōudào", "chu đáo"),
    "小气": ("xiǎoqi", "keo kiệt"),
    "大度": ("dàdù", "rộng lượng"),
    "从容": ("cóngróng", "thong dong, bình tĩnh"),
    "踏实": ("tāshi", "vững tâm, chắc chắn"),
    "靠谱": ("kàopǔ", "đáng tin cậy"),
    "划算": ("huásuàn", "có lợi, hời"),
    "熬": ("áo", "chịu đựng, thức"),
    "拼": ("pīn", "cố hết sức"),
    "抢": ("qiǎng", "tranh, giành"),
    "挤": ("jǐ", "chen chúc, chật"),
    "退": ("tuì", "trả lại, lùi"),
    "赔": ("péi", "bồi thường, lỗ"),
    "赢": ("yíng", "thắng"),
    "输": ("shū", "thua"),
    "赚": ("zhuàn", "kiếm lời"),
    "省": ("shěng", "tiết kiệm; tỉnh"),
    "扔": ("rēng", "vứt, ném"),
    "擦": ("cā", "lau, chùi"),
    "脱": ("tuō", "cởi ra"),
    "戴": ("dài", "đeo, đội"),
    "躺": ("tǎng", "nằm"),
    "响": ("xiǎng", "reo, vang"),
    "赶": ("gǎn", "vội, kịp"),
    "照": ("zhào", "soi, chiếu, chụp"),
    "推": ("tuī", "đẩy, tung ra"),
    "拉": ("lā", "kéo"),
    "抓": ("zhuā", "nắm bắt, bắt"),
    "扶": ("fú", "đỡ, dìu"),
    "背": ("bēi", "cõng; học thuộc"),
    "摇": ("yáo", "lắc, vẫy"),
    "拍": ("pāi", "chụp, quay, vỗ"),
    "拦": ("lán", "chặn lại"),
    "系": ("jì", "thắt, buộc"),
    "插": ("chā", "cắm, xen vào"),
    "装": ("zhuāng", "đựng, giả vờ, lắp"),
    "抄": ("chāo", "chép"),
    "绕": ("rào", "đi vòng"),
    "闯": ("chuǎng", "xông vào, vượt (đèn đỏ)"),
    "尽": ("jìn", "hết mức, tận lực"),
    "凭": ("píng", "dựa vào"),
    "受": ("shòu", "chịu, nhận"),
    "提": ("tí", "nêu lên, nhắc, xách"),
    "改": ("gǎi", "sửa, đổi"),
    "填": ("tián", "điền vào"),
    "交": ("jiāo", "nộp, giao, kết bạn"),
    "留": ("liú", "ở lại, giữ lại"),
    "养": ("yǎng", "nuôi, trồng"),
    "治": ("zhì", "chữa trị, trị"),
    "救": ("jiù", "cứu"),
    "收": ("shōu", "nhận, thu lại"),
    "查": ("chá", "tra cứu, kiểm tra"),
    "算": ("suàn", "tính toán, coi như"),
    "评": ("píng", "đánh giá, bình chọn"),
    "逗": ("dòu", "trêu chọc, làm vui"),
    "戒": ("jiè", "cai, bỏ"),
    "涨": ("zhǎng", "tăng (giá, nước)"),
    "跌": ("diē", "giảm, ngã"),
    "降": ("jiàng", "giảm xuống, hạ"),
    "冻": ("dòng", "đóng băng, lạnh cóng"),
    "漏": ("lòu", "rò rỉ, sót"),
    "锁": ("suǒ", "khóa"),
    "断": ("duàn", "đứt, gãy"),
    "喊": ("hǎn", "hô, gọi to"),
    "哭": ("kū", "khóc"),
    "骂": ("mà", "mắng"),
    "骗": ("piàn", "lừa"),
    "偷": ("tōu", "trộm"),
    "丢": ("diū", "mất, đánh rơi"),
    "苦": ("kǔ", "đắng, cực khổ"),
    "咸": ("xián", "mặn"),
    "辣": ("là", "cay"),
    "淡": ("dàn", "nhạt"),
    "厚": ("hòu", "dày"),
    "薄": ("báo", "mỏng"),
    "轻": ("qīng", "nhẹ"),
    "重": ("zhòng", "nặng"),
    "暗": ("àn", "tối"),
    "亮": ("liàng", "sáng"),
    "深": ("shēn", "sâu, đậm"),
    "浅": ("qiǎn", "nông, nhạt"),
    "干": ("gān", "khô; làm"),
    "湿": ("shī", "ẩm ướt"),
    "软": ("ruǎn", "mềm"),
    "硬": ("yìng", "cứng"),
    "丑": ("chǒu", "xấu"),
    "穷": ("qióng", "nghèo"),
    "富": ("fù", "giàu"),
    "弱": ("ruò", "yếu"),
    "强": ("qiáng", "mạnh"),
    "真": ("zhēn", "thật"),
    "假": ("jiǎ", "giả; kỳ nghỉ"),
    "各": ("gè", "mỗi, các"),
    "其": ("qí", "nó, của nó"),
    "以": ("yǐ", "lấy, để"),
    "所": ("suǒ", "(trợ từ 所+V)"),
    "而": ("ér", "mà, nhưng"),
    "将": ("jiāng", "sẽ; đem"),
    "与": ("yǔ", "với, và"),
    "却": ("què", "lại, nhưng"),
    "仍": ("réng", "vẫn"),
    "并": ("bìng", "và; (không) hề"),
    "且": ("qiě", "vả lại"),
    "若": ("ruò", "nếu"),
    "则": ("zé", "thì"),
    "之": ("zhī", "của (văn viết)"),
    "于": ("yú", "ở, tại, đối với"),
    "及": ("jí", "và, kịp"),
    "由": ("yóu", "do, bởi"),
    "令": ("lìng", "khiến cho"),
    "使": ("shǐ", "khiến cho"),
    "为": ("wèi", "vì, làm"),
    "成": ("chéng", "thành"),
    "得": ("de", "(trợ từ / được)"),
    "过": ("guò", "qua, đã từng"),
    "起": ("qǐ", "lên, bắt đầu"),
    "住": ("zhù", "sống; (bổ ngữ chắc chắn)"),
    "掉": ("diào", "mất, đi (bổ ngữ)"),
    "光": ("guāng", "hết sạch; chỉ; ánh sáng"),
    "死": ("sǐ", "chết; cực kỳ (bổ ngữ)"),
    "极": ("jí", "cực kỳ"),
    "挺": ("tǐng", "khá"),
    "颇": ("pō", "khá là"),
    "稍": ("shāo", "hơi, chút"),
    "暂": ("zàn", "tạm"),
    "终": ("zhōng", "cuối cùng"),
    "咱": ("zán", "chúng ta"),
    "咱们": ("zánmen", "chúng ta"),
    "俩": ("liǎ", "hai người"),
    "咱俩": ("zánliǎ", "hai đứa mình"),
    "人家": ("rénjiā", "người ta"),
    "彼此": ("bǐcǐ", "lẫn nhau"),
    "各位": ("gèwèi", "các vị, quý vị"),
    "对方": ("duìfāng", "đối phương"),
    "双方": ("shuāngfāng", "hai bên"),
    "大伙儿": ("dàhuǒr", "mọi người"),
    "平时": ("píngshí", "ngày thường"),
    "当初": ("dāngchū", "lúc ban đầu"),
    "如今": ("rújīn", "ngày nay"),
    "目前": ("mùqián", "hiện tại"),
    "至今": ("zhìjīn", "cho tới nay"),
    "从此": ("cóngcǐ", "từ đó về sau"),
    "随时": ("suíshí", "bất cứ lúc nào"),
    "及时": ("jíshí", "kịp thời"),
    "按时": ("ànshí", "đúng giờ, đúng hạn"),
    "准时": ("zhǔnshí", "đúng giờ"),
    "提前": ("tíqián", "sớm hơn dự kiến"),
    "推迟": ("tuīchí", "hoãn lại"),
    "延长": ("yáncháng", "kéo dài"),
    "期间": ("qījiān", "trong thời gian"),
    "年底": ("niándǐ", "cuối năm"),
    "月底": ("yuèdǐ", "cuối tháng"),
    "礼拜天": ("lǐbàitiān", "Chủ nhật"),
    "寒假": ("hánjià", "kỳ nghỉ đông"),
    "暑假": ("shǔjià", "kỳ nghỉ hè"),
    "除夕": ("Chúxī", "đêm giao thừa"),
    "春节": ("Chūnjié", "Tết Nguyên Đán"),
    "国庆节": ("Guóqìngjié", "Quốc khánh"),
    "百": ("bǎi", "trăm"),
    "千": ("qiān", "nghìn"),
    "万": ("wàn", "vạn (10 nghìn)"),
    "亿": ("yì", "trăm triệu"),
    "零": ("líng", "số không, lẻ"),
    "双": ("shuāng", "đôi, cặp"),
    "堆": ("duī", "đống"),
    "群": ("qún", "đàn, nhóm"),
    "批": ("pī", "lô, đợt"),
    "届": ("jiè", "khóa, kỳ"),
    "支": ("zhī", "chiếc, cây"),
    "根": ("gēn", "sợi, cây"),
    "颗": ("kē", "viên, hạt"),
    "首": ("shǒu", "bài (thơ, nhạc)"),
    "座": ("zuò", "tòa, ngọn"),
    "扇": ("shàn", "cánh (cửa)"),
    "顿": ("dùn", "bữa, trận"),
    "阵": ("zhèn", "cơn, đợt"),
    "壶": ("hú", "ấm (trà)"),
    "袋": ("dài", "túi, bịch"),
    "盒": ("hé", "hộp"),
    "瓶": ("píng", "chai, bình"),
    "碗": ("wǎn", "bát, chén"),
    "盘": ("pán", "đĩa"),
    "张": ("zhāng", "tờ, chiếc"),
    "页": ("yè", "trang (sách)"),
    "篇": ("piān", "bài (viết)"),
    "部": ("bù", "bộ (phim, máy)"),
    "家": ("jiā", "nhà, công ty"),
    "间": ("jiān", "gian, căn"),
    "名": ("míng", "người (lượng từ trang trọng)"),
    "岁": ("suì", "tuổi"),
    "米": ("mǐ", "mét; gạo"),
    "公里": ("gōnglǐ", "km"),
    "公斤": ("gōngjīn", "kg"),
    "平方": ("píngfāng", "mét vuông"),
    "块": ("kuài", "tệ, miếng"),
    "毛": ("máo", "hào; lông"),
    "分": ("fēn", "phút; điểm; xu; chia"),
    "秒": ("miǎo", "giây"),
    "之": ("zhī", "của"),
    "嘛": ("ma", "mà (trợ từ ngữ khí)"),
    "呗": ("bei", "thôi chứ sao (khẩu ngữ)"),
    "呀": ("ya", "nhỉ, à, nha"),
    "哇": ("wa", "oa, quá"),
    "嗯": ("èn", "ừm, vâng"),
    "嘿": ("hēi", "này, hê"),
    "喂": ("wèi", "a lô"),
    "哈哈": ("hāhā", "ha ha"),
})

PUNCT = set("。，！？、：“”…（）—《》；·")
PY_PUNCT = {
    "。": ".", "，": ",", "！": "!", "？": "?", "、": ",", "：": ":",
    "“": " “", "”": "”", "…": "…", "（": " (", "）": ")",
    "《": " «", "》": "»", "；": ";", "—": " — ", "·": "·",
}

missing_tokens = set()


def lookup_exact(tok):
    if tok in EXTRA_TOKENS:
        return [tok, EXTRA_TOKENS[tok][0], EXTRA_TOKENS[tok][1]]
    if tok in VOCAB_DICT:
        return [tok, VOCAB_DICT[tok][0], VOCAB_DICT[tok][1]]
    if tok in CHAR_DICT:
        return [tok, CHAR_DICT[tok][0], CHAR_DICT[tok][1]]
    return None


def lookup(tok):
    res = lookup_exact(tok)
    if res:
        return res
    # Pure ASCII / digits / percent (e.g. "20", "80%", "HSK", "AI", "30")
    if re.fullmatch(r"[A-Za-z0-9%.\-+/:]+", tok):
        return [tok, tok, tok]
    # AA reduplication (e.g. 聊聊, 试试, 看看)
    if len(tok) == 2 and tok[0] == tok[1]:
        base = lookup_exact(tok[0])
        if base:
            py2 = "".join(c for c in unicodedata.normalize("NFD", base[1]) if not unicodedata.combining(c))
            return [tok, base[1] + py2, base[2].split(";")[0].split(",")[0] + " một chút"]
    # AABB / ABAB or compound decomposition via longest-match over known tokens
    if len(tok) >= 2:
        parts = []
        i = 0
        ok = True
        while i < len(tok):
            hit = None
            for L in range(min(4, len(tok) - i), 0, -1):
                sub = tok[i:i + L]
                if sub == tok:
                    continue
                found = lookup_exact(sub)
                if found:
                    hit = found
                    i += L
                    break
            if not hit:
                ok = False
                break
            parts.append(hit)
        if ok and parts:
            py = " ".join(p[1] for p in parts)
            vi = " ".join(p[2].split(";")[0].split(",")[0] for p in parts)
            return [tok, py, vi]
    missing_tokens.add(tok)
    return [tok, "?", "?"]


READINGS = [
    (r"(?P<x>传)下来", "chuán"), (r"去(?P<x>干)吧", "gàn"), (r"(?P<x>数)年", "shù"), (r"(?P<x>当)成", "dàng"),
    (r"(?:转化|更|拆解|被动|依据|作|数据)(?P<x>为)(?:机遇|关键|切实|主动|依据)", "wéi"),
]


def build_sent(s, vi=None):
    tokens = []
    # Also gracefully split any accidentally attached punctuation
    raw_list = []
    for chunk in s.split():
        if chunk == "__":
            raw_list.append("__")
            continue
        buf = ""
        for ch in chunk:
            if ch in PUNCT:
                if buf:
                    raw_list.append(buf)
                    buf = ""
                raw_list.append(ch)
            else:
                buf += ch
        if buf:
            raw_list.append(buf)

    for raw in raw_list:
        if raw in PUNCT:
            tokens.append([raw])
        elif raw == "__":
            tokens.append(["__"])
        else:
            tokens.append(lookup(raw))

    # Chữ nhiều âm: sửa theo ngữ cảnh (?P<x>…) là chữ cần sửa
    zh = "".join(t[0] for t in tokens)
    for rx, reading in READINGS:
        for m in re.finditer(rx, zh):
            pos = 0
            for t in tokens:
                if pos == m.start("x") and t[0] == m["x"] and len(t) > 1:
                    t[1] = reading
                pos += len(t[0])

    # Tone sandhi for 不 and 一
    for a, b in zip(tokens, tokens[1:]):
        if a[0] in ("不", "一") and len(b) > 1:
            first_syl = b[1].split()[0]
            m = re.search("[āēīōūǖáéíóúǘǎěǐǒǔǚàèìòùǜ]", first_syl)
            is_fourth = (m and m.group(0) in "àèìòùǜ") or b[0] == "个"
            if a[0] == "不":
                a[1] = "bú" if is_fourth else "bù"
            elif b[0] not in ("月", "号", "点", "班"):
                a[1] = "yí" if is_fourth else "yì"

    py = ""
    for t in tokens:
        if t[0] in PUNCT:
            py += PY_PUNCT[t[0]]
        else:
            py += " " + (t[1] if len(t) > 1 else "__")
    py = py.replace("“ ", "“").replace("( ", "(").replace("« ", "«").strip()
    py = re.sub(r"(^|[.!?] )(\w)", lambda m: m.group(1) + m.group(2).upper(), py)
    py = py.replace("íè", "í'è")
    out = {"zh": "".join(t[0] for t in tokens), "py": py, "t": tokens}
    if vi:
        out["vi"] = vi
    return out


def assign_vocab(level, all_lessons):
    """Assign 100% of HSK level vocab cleanly across the 20 lessons with topic tags."""
    v_path = ROOT / f"data/vocab/hsk{level}.json"
    v_data = json.loads(v_path.read_text(encoding="utf-8"))
    words = v_data["words"]
    by_hz = {w["hanzi"]: w for w in words}
    n_les = len(all_lessons)
    target_per = (len(words) + n_les - 1) // n_les

    lesson_words = [[] for _ in range(n_les)]
    assigned = set()

    # Pass 1: explicit core words in each lesson
    for idx, les in enumerate(all_lessons):
        for hz in les["core"].split():
            if hz in by_hz and hz not in assigned:
                lesson_words[idx].append(by_hz[hz])
                assigned.add(hz)

    # Pass 2: vocab words appearing inside lesson dialogues/grammar/fill
    for idx, les in enumerate(all_lessons):
        blob = " ".join(
            [z for _, _, _, exs in les["g"] for z, _ in exs]
            + [z for _, z, _ in les["d"][1]]
            + [z for z, _, _, _, _ in les["f"]]
        )
        for w in words:
            if w["hanzi"] not in assigned and w["hanzi"] in blob and len(lesson_words[idx]) < target_per:
                lesson_words[idx].append(w)
                assigned.add(w["hanzi"])

    # Pass 3: distribute remaining words evenly across lessons
    remaining = [w for w in words if w["hanzi"] not in assigned]
    for w in remaining:
        smallest_idx = min(range(n_les), key=lambda i: len(lesson_words[i]))
        lesson_words[smallest_idx].append(w)
        assigned.add(w["hanzi"])

    reordered = []
    for idx, les in enumerate(all_lessons):
        for w in lesson_words[idx]:
            reordered.append({**w, "topic": les["topic"]})
    assert len(reordered) == len(words), f"HSK {level} word count mismatch"
    v_data["words"] = reordered
    v_path.write_text(json.dumps(v_data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return [[w["id"] for w in ws] for ws in lesson_words]


def compile_level(level, all_lessons):
    word_ids_per_lesson = assign_vocab(level, all_lessons)
    built = []

    for idx, les in enumerate(all_lessons):
        for q in les["f"]:
            opts = q[1].split()
            assert q[2] in opts and len(set(opts)) == 3 and q[0].split().count("__") == 1, (
                f"Bad fill in HSK {level} lesson {les['id']}: {q}"
            )

        entry = {
            "id": les["id"],
            "title": les["vi"],
            "zh": les["zh"],
            "goal": les["goal"],
            "listen": 6,
            "words": word_ids_per_lesson[idx],
            "grammar": [
                {
                    "title": title,
                    "pattern": pattern,
                    "explain": explain,
                    "ex": [build_sent(z, v) for z, v in exs],
                }
                for title, pattern, explain, exs in les["g"]
            ],
            "dialog": {
                "scene": les["d"][0],
                "lines": [
                    {"who": "".join(who.split()), **build_sent(z, v)}
                    for who, z, v in les["d"][1]
                ],
            },
            "tf": [{**build_sent(z), "ok": ok, "why": why} for z, ok, why in les["tf"]],
            "fill": [
                {
                    **build_sent(z, vi),
                    "options": [lookup(opt)[:2] for opt in opts.split()],
                    "answer": ans,
                    "why": why,
                }
                for z, opts, ans, vi, why in les["f"]
            ],
            "order": [
                {**build_sent(z, vi), "alts": ["".join(a.split()) for a in alts]}
                for vi, z, alts in les["o"]
            ],
            "translate": [
                {
                    **build_sent(z, vi),
                    "alts": [{k: v for k, v in build_sent(a).items() if k != "t"} for a in alts],
                }
                for vi, z, alts in les["t"]
            ],
            "write": {
                "prompt": les["w"][0],
                "sample": build_sent(les["w"][1]),
            },
            "ahead": [],
        }
        built.append(entry)

    out_path = ROOT / f"data/lessons/hsk{level}.json"
    out_path.write_text(
        json.dumps(
            {
                "level": level,
                "lessons": built,
            },
            ensure_ascii=False,
            separators=(",", ":"),
        ),
        encoding="utf-8",
    )
    print(
        f"Built {out_path.name}: {len(built)} lessons, "
        f"{sum(len(x['words']) for x in built)} từ"
    )


def main():
    from hsk4_data_a import LESSONS_1_10 as HSK4_A
    from hsk4_data_b import LESSONS_11_20 as HSK4_B
    from hsk5_data_a import LESSONS_1_10 as HSK5_A
    from hsk5_data_b import LESSONS_11_20 as HSK5_B
    from hsk6_data_a import LESSONS_1_10 as HSK6_A
    from hsk6_data_b import LESSONS_11_20 as HSK6_B

    compile_level(4, HSK4_A + HSK4_B)
    compile_level(5, HSK5_A + HSK5_B)
    compile_level(6, HSK6_A + HSK6_B)

    if missing_tokens:
        print("MISSING TOKENS:", sorted(missing_tokens), file=sys.stderr)
        sys.exit(1)
    print("ALL HSK 4, 5, 6 LESSONS COMPILED WITH 0 MISSING TOKENS!")


if __name__ == "__main__":
    main()
