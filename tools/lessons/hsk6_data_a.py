# Bài học HSK 6, do Gemini soạn. Dựng bằng build456.py

LESSONS_1_10 = [
    dict(
        id=1,
        topic="Ứng xử chân thành & rộng lượng",
        core="启示 巴不得 爽快 宽容 融洽 和睦 天真 和谐 温和 谦虚 诚信 关怀 交际 笑容 打交道 启发 气氛 融合",
        vi="Học từ trẻ nhỏ",
        zh="向孩子学习",
        goal="Làm chủ cấu trúc cảm thán bậc cao 别提多…了, diễn đạt khát khao nóng lòng bằng 巴不得 và vận dụng chuẩn sắc thái bộ từ 爽快 / 宽容 / 融洽 / 和睦 trong giao tiếp chân thành, rộng lượng.",
        g=[
            (
                "Cảm thán mức độ cực đỉnh: 别提多…了",
                "Chủ ngữ + 别提 + 多 + Tính từ / Động từ tâm lý + 了",
                "Cấu trúc nhấn mạnh mức độ cao đến nỗi 'đừng nhắc nữa, không kể xiết...' (vô cùng vui, cực kỳ ấm áp, khỏi phải nói). Rất giàu sắc thái cảm xúc khi chia sẻ trải nghiệm sâu sắc trong khẩu ngữ lẫn diễn thuyết.",
                [
                    ("看到 孩子 们 天真 灿烂 的 笑容 ， 大家 心里 别提 多 温暖 了 。", "Nhìn thấy nụ cười ngây thơ rạng rỡ của bọn trẻ, trong lòng mọi người ấm áp không sao tả xiết."),
                    ("那 场 误会 化解 之后 ， 两 家 人 相处 得 别提 多 融洽 了 。", "Sau khi hiểu lầm ấy được hóa giải, hai gia đình sống với nhau hòa hợp khỏi phải nói."),
                ],
            ),
            (
                "Mong mỏi nóng lòng tột độ: 巴不得",
                "Chủ ngữ + 巴不得 + [Điều mong xảy ra ngay lập tức]",
                "Động từ/phó từ mang sắc thái cực kỳ sinh động ('chỉ mong sao...', 'nóng lòng muốn... ngay lập tức'), thể hiện tâm thế háo hức hết mức đối với điều tốt đẹp hoặc mong sớm vượt qua tình huống khó xử.",
                [
                    ("放假 前 一 天 ， 孩子 们 巴不得 立刻 飞 到 爷爷 奶奶 身边 。", "Một ngày trước kỳ nghỉ, lũ trẻ chỉ mong bay ngay lập tức về bên ông bà."),
                    ("听说 王 老师 要 分享 成长 启示 ， 家长 们 巴不得 提前 一 小时 就 到场 。", "Nghe tin cô Vương sắp chia sẻ những bài học trưởng thành, phụ huynh nóng lòng muốn có mặt sớm hẳn một tiếng."),
                ],
            ),
            (
                "Phong thái ứng xử rộng lượng: 爽快 / 宽容 / 融洽 / 和睦",
                "答应 / 办事 爽快 | 宽容 待人 | 关系 / 气氛 融洽 | 家庭 / 邻里 和睦",
                "爽快 khen tính cách thẳng thắn, dứt khoát không so đo; 宽容 là sự bao dung, độ lượng trước lỗi lầm; 融洽 tả quan hệ hay bầu không khí hòa hợp, gắn kết; 和睦 chuyên dùng cho gia đình, hàng xóm, cộng đồng êm ấm thuận hòa.",
                [
                    ("真正 成熟 的 人 懂得 以 宽容 对待 他人 ， 与 大家 打交道 时 总是 既 诚信 又 爽快 。", "Người thực sự trưởng thành biết lấy lòng bao dung đối đãi mọi người, khi giao thiệp luôn vừa giữ chữ tín vừa thẳng thắn dứt khoát."),
                    ("只要 彼此 少 一点儿 计较 、 多 一 分 关怀 ， 无论 职场 气氛 还是 邻里 关系 都 会 融洽 和睦 。", "Chỉ cần đôi bên bớt một chút so đo, thêm một phần quan tâm, bất kể bầu không khí công sở hay tình làng nghĩa xóm đều sẽ hài hòa êm ấm."),
                ],
            ),
        ],
        d=(
            "Sau buổi tọa đàm giáo dục, cô Vương và Tiểu Nguyệt trò chuyện về câu chuyện hai đứa trẻ nhanh chóng làm hòa, gợi ra bài học sâu sắc cho người lớn.",
            [
                ("王老师", "小月 ， 今天 下午 看到 那 两 个 刚 吵 完 架 的 小朋友 又 笑 着 分享 零食 ， 我 心里 别提 多 感动 了 。", "Tiểu Nguyệt à, chiều nay nhìn thấy hai em nhỏ vừa mới cãi nhau xong lại cười nói chia nhau đồ ăn vặt, trong lòng cô cảm động không tả nổi."),
                ("小月", "是 啊 ！ 孩子 们 的 世界 多 单纯 ， 道歉 时 特别 爽快 ， 转眼 就 把 不 愉快 忘 得 一干二净 。", "Đúng vậy ạ! Thế giới của trẻ con thật thuần khiết, lúc xin lỗi cực kỳ dứt khoát, quay đi quay lại đã quên sạch chuyện không vui."),
                ("王老师", "可 成年 人 在 社交 和 职场 里 往往 顾虑 太 多 ， 一点儿 小 摩擦 就 可能 破坏 原本 融洽 的 气氛 。", "Thế nhưng người lớn trong giao tiếp xã hội và công sở lại hay bận tâm quá nhiều, một chút xích mích nhỏ cũng có thể phá vỡ bầu không khí vốn đang hòa hợp."),
                ("小月", "说 得 太 对 了 。 有 时候 我们 明明 巴不得 尽快 和好 ， 却 因为 放 不 下 面子 迟迟 不 肯 先 开口 。", "Cô nói quá đúng luôn. Có những lúc rõ ràng ta chỉ mong sớm làm lành, nhưng vì không buông được sĩ diện nên cứ chần chừ mãi chẳng chịu mở lời trước."),
                ("王老师", "这 正 是 孩子 给 我们 最 宝贵 的 启示 ： 保持 谦虚 温和 的 心态 ， 以 诚信 和 宽容 与 人 打交道 。", "Đó chính là bài học quý giá nhất trẻ con trao cho chúng ta: giữ tâm thế khiêm tốn ôn hòa, lấy chữ tín và lòng bao dung để giao tiếp với mọi người."),
                ("小月", "今后 我 也 要 把 这 份 启发 带 回 团队 和 家里 ， 只要 大家 互相 关怀 融合 ， 关系 自然 更加 和睦 。", "Từ nay em cũng sẽ mang bài học này về với đội nhóm và gia đình, chỉ cần mọi người quan tâm gắn kết lẫn nhau, quan hệ tự nhiên sẽ thêm êm ấm."),
            ],
        ),
        tf=[
            ("王 老师 觉得 成年 人 比 孩子 更 容易 放下 矛盾 、 迅速 和好 。", False, "Cô Vương nhận xét ngược lại: trẻ con xin lỗi dứt khoát và quên nhanh, còn người lớn hay bận tâm sĩ diện và để xích mích nhỏ phá vỡ bầu không khí hòa hợp."),
            ("小月 认为 有时候 大家 巴不得 尽快 和好 ， 却 因为 面子 不 肯 先 开口 。", True, "Tiểu Nguyệt nói rõ: 有时候我们明明巴不得尽快和好，却因为放不下面子迟迟不肯先开口。"),
        ],
        f=[
            ("听到 团队 获得 年度 奖项 的 消息 ， 大家 __ 多 兴奋 了 ！", "别提 巴不得 宽容", "别提", "Nghe tin đội nhóm giành giải thưởng năm, mọi người phấn khích không sao kể xiết!", "Cấu trúc cảm thán bậc cao 别提多…了."),
            ("忙碌 了 整整 一 个 季度 ， 他 __ 马上 休假 回 家 陪伴 父母 。", "巴不得 融洽 温和", "巴不得", "Bận rộn suốt cả một quý, anh ấy chỉ mong nghỉ phép về nhà bên bố mẹ ngay lập tức.", "Diễn tả tâm thế nóng lòng tột độ dùng 巴不得."),
            ("李 经理 办事 一向 非常 __ ， 只要 条件 合理 ， 当场 就 答应 合作 。", "爽快 和睦 谦虚", "爽快", "Giám đốc Lý làm việc trước giờ rất dứt khoát, chỉ cần điều kiện hợp lý là nhận lời hợp tác ngay tại chỗ.", "Tính cách thẳng thắn, quyết đoán nhanh gọn là 爽快."),
            ("对 他人 多 一 分 理解 与 __ ， 往往 能 化解 许多 不 必要 的 冲突 。", "宽容 启示 气氛", "宽容", "Thêm một phần thấu hiểu và khoan dung với người khác thường giúp hóa giải nhiều xung đột không đáng có.", "Lòng bao dung, rộng lượng là 宽容."),
            ("这 个 社区 邻里 之间 互相 照应 ， 多年 来 一直 非常 __ 。", "和睦 爽快 天真", "和睦", "Hàng xóm trong khu dân cư này luôn quan tâm đỡ đần nhau, bao năm nay vẫn hết sức thuận hòa êm ấm.", "Gia đình, hàng xóm thuận hòa êm ấm dùng 和睦."),
        ],
        o=[
            ("Bầu không khí hôm nay ở buổi họp mặt ấm áp không sao tả xiết.", "今天 聚会 的 气氛 别提 多 温暖 了 。", ["聚会 今天 的 气氛 别提 多 温暖 了 。"]),
            ("Cậu ấy chỉ mong dự án này nhanh chóng bắt đầu triển khai.", "他 巴不得 这 个 项目 马上 开始 实施 。", ["他 巴不得 马上 开始 实施 这 个 项目 。"]),
            ("Cách giao tiếp thẳng thắn và bao dung giúp tập thể thêm hòa hợp.", "爽快 又 宽容 的 沟通 让 团队 更 融洽 。", ["宽容 又 爽快 的 沟通 让 团队 更 融洽 。"]),
            ("Sự ngây thơ của trẻ nhỏ mang lại cho chúng ta bài học sâu sắc.", "孩子 的 天真 给 我们 带来 了 深刻 的 启示 。", []),
        ],
        t=[
            ("Thấy hai gia đình hòa thuận như vậy, tôi vui không sao kể xiết.", "看到 两 家 人 这么 和睦 ， 我 心里 别提 多 高兴 了 。", ["看到 两 家 人 如此 和睦 ， 我 别提 多 高兴 了 。"]),
            ("Mọi người đều nóng lòng muốn sớm được nghe bài chia sẻ của cô ấy.", "大家 都 巴不得 早 点儿 听到 她 的 分享 。", ["大家 巴不得 立刻 听到 她 的 分享 。"]),
            ("Anh ấy làm việc rất dứt khoát và giữ chữ tín.", "他 办事 非常 爽快 ， 而且 很 讲 诚信 。", ["他 做事 既 爽快 又 讲 诚信 。"]),
            ("Sống bao dung với người khác sẽ tạo nên bầu không khí hòa hợp.", "宽容 地 对待 他人 能够 营造 融洽 的 气氛 。", ["宽容 地 对待 别人 能 让 气氛 更 融洽 。"]),
        ],
        w=(
            "Viết 4 câu chia sẻ một bài học về sự chân thành và lòng rộng lượng mà bạn rút ra từ đời sống hoặc trẻ nhỏ (dùng 启示, 别提多…了, 宽容, 融洽).",
            "在 紧张 忙碌 的 现代 社会 里 ， 孩子 们 天真 真诚 的 笑容 往往 给 我们 带来 深刻 的 启示 。 他们 表达 善意 时 总是 格外 爽快 ， 化解 矛盾 后 又 立刻 恢复 融洽 的 关系 ， 让 旁人 看 了 别提 多 感动 了 。 相比 之下 ， 成年 人 在 交际 中 常常 计较 过多 ， 反而 容易 失去 温和 与 和睦 。 如果 我们 能 多 一 分 宽容 与 诚信 ， 无论 家庭 还是 职场 都 会 变 得 更加 和谐 温暖 。",
        ),
    ),
    dict(
        id=2,
        topic="Thấu hiểu & gỡ bỏ khúc mắc",
        core="体谅 不由得 原谅 隐瞒 埋怨 顿时 委屈 误解 心灵 忍受 畅通 感激 灰心 用心 精心 解读 解答 感想",
        vi="Nói sao cho người ta hiểu",
        zh="怎样说别人才理解",
        goal="Diễn đạt cảm xúc dâng trào tự nhiên bằng 不由得, phân biệt chiều sâu 原谅 vs. 体谅 và vận dụng chuẩn 隐瞒 / 埋怨 / 顿时 để tháo gỡ khúc mắc và hàn gắn kết nối.",
        g=[
            (
                "Phản ứng tự nhiên khó kìm nén: 不由得",
                "Chủ ngữ + 不由得 + Động từ / Cụm động từ (cảm xúc, tâm lý)",
                "Phó từ giàu sắc thái văn chương và biểu cảm ('bất giác...', 'không kìm lòng được mà...'), mô tả cảm xúc hay phản ứng bột phát ngoài chủ ý khi chạm sâu vào tâm khảm (不由得 感动, 不由得 想起, 不由得 放慢 脚步).",
                [
                    ("听 完 父亲 多年 来 默默 付出 的 往事 ， 他 不由得 流 下 了 眼泪 。", "Nghe xong chuyện xưa bố âm thầm hy sinh bao năm qua, anh ấy bất giác rơi nước mắt."),
                    ("看到 同事 深夜 还 在 精心 修改 报告 ， 我 不由得 心生 感激 。", "Nhìn thấy đồng nghiệp nửa đêm vẫn cẩn thận chỉnh sửa báo cáo, tôi bất giác dâng lên lòng cảm kích."),
                ],
            ),
            (
                "Phân biệt chiều sâu tâm lý: 原谅 vs. 体谅",
                "原谅 + [Lỗi lầm / Người mắc lỗi] | 体谅 + [Hoàn cảnh / Nỗi vất vả của người khác]",
                "原谅 là 'tha thứ' khi đối phương đã gây ra lỗi lầm; còn 体谅 là 'thấu hiểu, cảm thông' bằng cách đặt mình vào áp lực và hoàn cảnh của người khác (ngay cả khi họ không sai). Dùng đúng 体谅 thể hiện trí tuệ cảm xúc bậc C2.",
                [
                    ("既然 他 已经 诚恳 承认 了 错误 ， 大家 就 宽容 一点儿 ， 原谅 他 吧 。", "Đã vậy anh ấy cũng thành khẩn nhận lỗi rồi, mọi người rộng lượng một chút, tha thứ cho anh ấy đi."),
                    ("陈 医生 每天 连续 接诊 十 几 小时 ， 患者 和 家属 都 很 体谅 他 的 辛苦 。", "Bác sĩ Trần mỗi ngày khám bệnh liên tục mười mấy tiếng, bệnh nhân và người nhà đều rất cảm thông cho nỗi vất vả của ông."),
                ],
            ),
            (
                "Mạch chuyển biến tâm lý: 隐瞒 / 埋怨 / 顿时",
                "隐瞒 + [Sự thật / Nỗi lo] | 埋怨 + [Ai / Điều gì] | 顿时 + [Chuyển biến tức thì]",
                "隐瞒 là cố tình che giấu sự thật (dù vì sợ hãi hay sợ người thân lo lắng); 埋怨 là trách móc, than phiền trong lòng bất mãn; 顿时 là phó từ chỉ sự thay đổi đột ngột, tức thì về tâm trạng hoặc bầu không khí ('lập tức, bỗng chốc').",
                [
                    ("长期 隐瞒 真实 情况 只 会 加深 彼此 的 误解 ， 互相 埋怨 更 解决 不 了 问题 。", "Che giấu tình hình thật quá lâu chỉ càng khoét sâu hiểu lầm giữa đôi bên, trách móc lẫn nhau càng chẳng giải quyết được vấn đề."),
                    ("把 心里 压抑 的 委屈 坦诚 说 出来 后 ， 他 紧绷 的 神经 顿时 放松 了 下来 。", "Sau khi thẳng thắn nói ra nỗi ấm ức đè nén trong lòng, dây thần kinh căng cứng của anh ấy lập tức dịu xuống."),
                ],
            ),
        ],
        d=(
            "Tại phòng khám sau giờ tan ca, A Nam tâm sự với bác sĩ Trần về việc bố anh giấu bệnh không nói, khiến cả nhà suýt hiểu lầm nhau.",
            [
                ("阿南", "陈医生 ， 刚才 看到 父亲 的 检查 报告 ， 我 心里 不由得 又 心疼 又 自责 。", "Bác sĩ Trần, vừa nãy xem kết quả kiểm tra của bố, trong lòng tôi bất giác vừa thương vừa tự trách."),
                ("陈医生", "别 灰心 ， 老人 血压 只是 轻微 波动 。 他 之前 一直 隐瞒 病情 ， 是 怕 耽误 你 的 工作 。", "Đừng nản lòng, huyết áp của cụ chỉ dao động nhẹ thôi. Trước giờ cụ cứ giấu bệnh là vì sợ ảnh hưởng đến công việc của cậu."),
                ("阿南", "我 妻子 还 埋怨 我 最近 经常 加班 、 对 家里 关心 不够 ， 我 当时 觉得 特别 委屈 。", "Vợ tôi còn trách tôi dạo này hay tăng ca, ít quan tâm gia đình, lúc đó tôi thấy vô cùng ấm ức."),
                ("陈医生", "亲人 之间 最 怕 信息 不 畅通 。 与其 各自 默默 忍受 ， 不如 坐 下来 用心 交流 真实 感受 。", "Người thân với nhau sợ nhất là thông tin không thông suốt. Thay vì mỗi người tự âm thầm chịu đựng, chi bằng ngồi xuống trò chuyện thật lòng về cảm xúc của mình."),
                ("阿南", "您 说 得 太 透彻 了 ！ 我 不仅 要 请求 家人 原谅 我 的 疏忽 ， 更 要 学会 体谅 他们 的 担忧 。", "Bác sĩ nói chí lý quá! Tôi không chỉ phải xin người nhà tha thứ cho sự sơ suất của mình, mà còn phải học cách thấu hiểu nỗi lo lắng của họ."),
                ("陈医生", "想 通 了 这 一 点 ， 你 脸上 的 焦虑 顿时 消失 了 不少 。 回家 好好 沟通 ， 心灵 自然 就 近 了 。", "Thông suốt được điểm này, vẻ lo âu trên mặt cậu lập tức tan biến đi nhiều rồi đấy. Về nhà trò chuyện tử tế, tâm hồn tự nhiên sẽ gần nhau lại thôi."),
            ],
        ),
        tf=[
            ("阿南 的 父亲 隐瞒 病情 是 因为 担心 影响 儿子 的 工作 。", True, "Bác sĩ Trần giải thích rõ: 他之前一直隐瞒病情，是怕耽误你的工作。"),
            ("陈 医生 建议 阿南 把 委屈 藏 在 心里 ， 不要 告诉 家人 。", False, "Bác sĩ Trần khuyên không nên âm thầm chịu đựng mà phải ngồi xuống trò chuyện chân thành để thông tin thông suốt."),
        ],
        f=[
            ("读 到 这 封 感人 的 感谢 信 时 ， 她 __ 落下 了 眼泪 。", "不由得 顿时 隐瞒", "不由得", "Khi đọc bức thư cảm ơn xúc động này, cô ấy bất giác rơi nước mắt.", "Cảm xúc bột phát không kìm nén được dùng 不由得."),
            ("大家 都 应该 多 __ 父母 的 良苦 用心 ， 别 动不动 就 发脾气 。", "体谅 埋怨 忍受", "体谅", "Mọi người đều nên thấu hiểu tấm lòng sâu sắc của cha mẹ, đừng hơi một chút là nổi nóng.", "Đặt mình vào hoàn cảnh để thông cảm cho người khác dùng 体谅."),
            ("面对 医生 的 询问 ， 患者 千万 不 能 __ 自己 的 真实 病史 。", "隐瞒 原谅 解答", "隐瞒", "Trước câu hỏi của bác sĩ, bệnh nhân tuyệt đối không được che giấu bệnh sử thật của mình.", "Che giấu sự thật là 隐瞒."),
            ("项目 延期 后 ， 团队 没有 互相 __ ， 而是 一起 冷静 寻找 原因 。", "埋怨 体谅 感激", "埋怨", "Sau khi dự án bị trễ hạn, cả nhóm không hề trách móc nhau mà cùng bình tĩnh tìm nguyên nhân.", "Trách móc, phàn nàn nhau dùng 埋怨."),
            ("听到 误解 彻底 澄清 的 消息 ， 会议室 里 的 紧张 气氛 __ 消失 了 。", "顿时 不由得 灰心", "顿时", "Nghe tin hiểu lầm đã được làm sáng tỏ hoàn toàn, bầu không khí căng thẳng trong phòng họp lập tức tan biến.", "Thay đổi ngay tức khắc dùng 顿时."),
        ],
        o=[
            ("Nghe xong lời giải thích của anh ấy, tôi bất giác thấy nhẹ nhõm hẳn.", "听 完 他 的 解释 ， 我 不由得 轻松 了 许多 。", []),
            ("Người thân với nhau không nên che giấu những nỗi lo thật sự.", "亲人 之间 不 应该 隐瞒 真实 的 担忧 。", []),
            ("Chúng ta nên học cách thấu hiểu nỗi vất vả và áp lực của nhau.", "我们 应该 学会 体谅 彼此 的 辛苦 与 压力 。", ["我们 应该 学会 体谅 彼此 的 压力 与 辛苦 。"]),
            ("Nhận được tin nhắn chân thành, nỗi ấm ức trong lòng cô lập tức tan biến.", "收到 真诚 的 信息 后 ， 她 心里 的 委屈 顿时 消失 了 。", []),
        ],
        t=[
            ("Nhìn thấy cảnh tượng ấm áp này, tôi bất giác nhớ về quê nhà.", "看到 这 温暖 的 画面 ， 我 不由得 想起 了 家乡 。", ["看到 这样 温暖 的 场景 ， 我 不由得 想起 家乡 。"]),
            ("Xin anh tha thứ cho sự sơ suất lần này của tôi.", "请 你 原谅 我 这 次 的 疏忽 。", ["请 原谅 我 这 次 的 失误 。"]),
            ("Đừng lúc nào cũng trách móc người khác, hãy thấu hiểu khó khăn của họ.", "别 总是 埋怨 别人 ， 要 多 体谅 他们 的 困难 。", ["不要 总是 埋怨 别人 ， 应该 体谅 他们 的 难处 。"]),
            ("Sau khi trò chuyện thẳng thắn, hiểu lầm giữa hai người lập tức biến mất.", "坦诚 沟通 之后 ， 两 人 之间 的 误解 顿时 消失 了 。", ["真诚 交流 之后 ， 两 个 人 的 误解 顿时 化解 了 。"]),
        ],
        w=(
            "Viết 4 câu bàn về vai trò của sự thấu hiểu và giao tiếp thẳng thắn trong việc hóa giải hiểu lầm (dùng 体谅, 隐瞒, 埋怨, 顿时).",
            "人 与 人 相处 难免 会 产生 误解 ， 关键 在于 我们 如何 用心 沟通 。 如果 一味 隐瞒 真实 想法 或 互相 埋怨 ， 原本 亲近 的 心灵 只 会 越 走 越 远 。 相反 ， 当 我们 愿意 站 在 对方 角度 去 体谅 彼此 的 难处 时 ， 许多 委屈 与 隔阂 便 会 顿时 化解 。 只有 保持 畅通 而 真诚 的 对话 ， 才 能 让 每 一 段 关系 长久 温暖 。",
        ),
    ),
    dict(
        id=3,
        topic="Ân tình, kỳ vọng & nhờ cậy",
        core="分寸 起码 辜负 期望 拜托 承诺 回报 委托 职责 渴望 信赖 贵重 至关重要 征求 预期 沉重 看重 诚恳",
        vi="Chân tình và chừng mực trong ứng xử",
        zh="真情与分寸",
        goal="Khẳng định quyết tâm và tính tất yếu bằng 非…不可, đánh giá khách quan chừng mực bằng 算得上 và ứng xử chuẩn mực trước ân tình qua 起码 / 辜负 / 期望 / 拜托.",
        g=[
            (
                "Ý chí sắt đá & tính tất yếu: 非…不可",
                "Chủ ngữ + 非 + Động từ / Cụm động từ + 不可",
                "Cấu trúc phủ định kép biểu thị khẳng định cực mạnh ('nhất định phải...', 'không làm không được'). Vừa thể hiện quyết tâm cá nhân không gì lay chuyển, vừa dùng để suy luận hệ quả tất yếu nếu làm trái nguyên tắc.",
                [
                    ("这 份 贵重 的 信赖 来 之 不 易 ， 这 次 任务 我 非 圆满 完成 不可 。", "Sự tin cậy quý giá này có được không hề dễ dàng, nhiệm vụ lần này tôi nhất định phải hoàn thành trọn vẹn."),
                    ("无论 关系 多 好 ， 做事 若 总 不 讲 分寸 ， 迟早 非 伤 了 感情 不可 。", "Bất kể quan hệ thân thiết tới đâu, làm việc mà cứ không giữ chừng mực thì sớm muộn cũng làm tổn thương tình cảm."),
                ],
            ),
            (
                "Đánh giá chín chắn, có chừng mực: 算得上",
                "Chủ ngữ + 算得上 (+ 是) + [Danh từ / Cụm đánh giá]",
                "Nghĩa là 'xứng đáng được coi là...', 'có thể kể là...'. Dùng để đưa ra nhận định khách quan, vừa ghi nhận cao vừa giữ sự điềm đạm, chừng mực thay vì khen ngợi thái quá (dạng phủ định là 算不上).",
                [
                    ("在 行业 内 坚守 诚信 二十 年 ， 周 经理 绝对 算得上 一 位 值得 敬重 的 前辈 。", "Giữ vững chữ tín suốt hai mươi năm trong ngành, Giám đốc Châu tuyệt đối xứng đáng là một bậc tiền bối đáng kính trọng."),
                    ("这份 合作 方案 虽然 算 不 上 完美 ， 但 在 同行 中 已经 算得上 非常 成熟 了 。", "Phương án hợp tác này tuy chưa thể gọi là hoàn hảo, nhưng trong giới cũng đã xứng đáng thuộc hàng rất chín chắn rồi."),
                ],
            ),
            (
                "Chừng mực trong ân tình & nhờ cậy: 起码 / 辜负 / 期望 / 拜托",
                "最 起码 的 + N | 绝 不 辜负 + 期望 / 信赖 | 诚恳 拜托 + [Người]",
                "起码 chỉ giới hạn tối thiểu không được vi phạm; 辜负 là phụ lòng tin cậy hay kỳ vọng; 期望 là sự kỳ vọng trang trọng, sâu nặng; 拜托 là cách nhờ cậy lịch sự nhưng cần gắn với ý thức tôn trọng ranh giới (分寸) và nguyên tắc nghề nghiệp.",
                [
                    ("履行 职业 职责 是 最 起码 的 底线 ， 我们 绝 不 能 辜负 领导 与 客户 的 期望 。", "Thực hiện tròn chức trách nghề nghiệp là lằn ranh tối thiểu, chúng ta tuyệt đối không thể phụ sự kỳ vọng của lãnh đạo và khách hàng."),
                    ("这 件 至关重要 的 协调 工作 我 只 好 拜托 你 多 费心 了 ， 日后 定 当 好好 回报 。", "Công việc điều phối tối quan trọng này tôi đành nhờ cậy bạn lưu tâm giúp đỡ, sau này nhất định sẽ báo đáp xứng đáng."),
                ],
            ),
        ],
        d=(
            "Tại phòng làm việc, A Nam tìm Giám đốc Lý trao đổi về việc một người bạn cũ từng giúp đỡ mình nay nhờ can thiệp vào quy trình duyệt đối tác.",
            [
                ("阿南", "李经理 ， 有 件 事 让 我 心里 挺 沉重 的 ， 想 征求 一下儿 您 的 意见 。", "Giám đốc Lý, có một chuyện khiến lòng tôi khá nặng nề, muốn xin ý kiến tham khảo của anh."),
                ("李经理", "说 吧 ， 你 平时 办事 最 稳重 ， 什么 事 能 让 你 这么 为难 ？", "Cậu nói đi, bình thường cậu làm việc chín chắn nhất, chuyện gì lại khiến cậu khó xử thế?"),
                ("阿南", "早年 帮 过 我 大 忙 的 一 位 朋友 ， 昨天 拜托 我 帮 他 公司 绕过 审核 直接 签约 。", "Một người bạn từng giúp tôi rất nhiều năm xưa, hôm qua nhờ tôi giúp công ty anh ấy bỏ qua khâu thẩm định để ký hợp đồng trực tiếp."),
                ("李经理", "人情 固然 贵重 ， 但 遵守 公平 流程 是 我们 最 起码 的 职责 。 若 越 了 分寸 ， 迟早 非 出 问题 不可 。", "Ân tình đương nhiên quý giá, nhưng tuân thủ quy trình công bằng là chức trách tối thiểu của chúng ta. Nếu vượt quá chừng mực, sớm muộn gì cũng nảy sinh sự cố."),
                ("阿南", "我 也 觉得 绝 不 能 辜负 公司 的 信赖 与 期望 ， 可 又 怕 拒绝 得 太 生硬 伤 了 交情 。", "Tôi cũng thấy tuyệt đối không thể phụ lòng tin cậy và kỳ vọng của công ty, nhưng lại sợ từ chối cứng nhắc quá sẽ làm tổn thương tình bạn."),
                ("李经理", "这 才 算得上 真正 考验 智慧 的 时刻 ： 诚恳 说明 制度 原则 ， 再 用 合规 方式 协助 他 完善 材料 ， 既 守 底线 又 留 真情 。", "Đây mới xứng đáng là thời khắc thực sự thử thách trí tuệ: thành khẩn giải thích nguyên tắc chế độ, rồi hỗ trợ anh ấy hoàn thiện hồ sơ đúng quy định, vừa giữ lằn ranh vừa trọn chân tình."),
            ],
        ),
        tf=[
            ("李 经理 同意 让 阿南 的 朋友 绕过 审核 流程 直接 签约 。", False, "Giám đốc Lý nhấn mạnh tuân thủ quy trình công bằng là chức trách tối thiểu, tuyệt đối không được vượt chừng mực."),
            ("李 经理 建议 阿南 诚恳 说明 原则 ， 并 通过 合规 方式 协助 对方 完善 材料 。", True, "Giám đốc Lý hướng dẫn vừa thành khẩn nêu nguyên tắc vừa giúp bạn hoàn thiện hồ sơ hợp quy để vẹn cả đôi đường."),
        ],
        f=[
            ("这 次 国际 赛事 机会 难得 ， 她 下定 决心 __ 拿下 金牌 不可 。", "非 算得上 起码", "非", "Cơ hội thi đấu quốc tế lần này hiếm có, cô ấy hạ quyết tâm nhất định phải giành huy chương vàng.", "Khuôn cố định 非…不可 diễn tả ý chí tuyệt đối."),
            ("这 家 老字号 餐馆 传承 三 代 ， 在 当地 绝对 __ 一 张 文化 名片 。", "算得上 拜托 辜负", "算得上", "Nhà hàng lâu đời này truyền qua ba thế hệ, tại địa phương tuyệt đối xứng đáng là một tấm danh thiếp văn hóa.", "Đánh giá khách quan, chừng mực dùng 算得上."),
            ("尊重 彼此 的 隐私 是 朋友 之间 最 __ 的 分寸 。", "起码 沉重 贵重", "起码", "Tôn trọng sự riêng tư của nhau là chừng mực tối thiểu giữa bạn bè.", "Mức tối thiểu, căn bản nhất là 起码."),
            ("全体 成员 日夜 拼搏 ， 终于 没有 __ 客户 对 我们 的 高度 期望 。", "辜负 拜托 征求", "辜负", "Toàn thể thành viên nỗ lực ngày đêm, cuối cùng đã không phụ kỳ vọng cao của khách hàng dành cho chúng tôi.", "Phụ lòng kỳ vọng, tin tưởng là 辜负."),
            ("下周 我 出差 期间 ， 这 份 重要 合同 就 __ 你 协助 跟进 了 。", "拜托 期望 回报", "拜托", "Trong thời gian tôi đi công tác tuần tới, bản hợp đồng quan trọng này đành nhờ bạn hỗ trợ theo sát giúp nhé.", "Nhờ cậy một cách lịch sự, chân thành dùng 拜托."),
        ],
        o=[
            ("Vì không phụ sự kỳ vọng của gia đình, tôi nhất định phải cố gắng hết sức.", "为了 不 辜负 家人 的 期望 ， 我 非 全力 拼搏 不可 。", []),
            ("Sự tôn trọng và giữ chữ tín là chừng mực tối thiểu khi làm người.", "尊重 与 守信 是 做人 最 起码 的 分寸 。", ["守信 与 尊重 是 做人 最 起码 的 分寸 。"]),
            ("Vị thầy này xứng đáng là người dẫn đường đáng tin cậy nhất của tôi.", "这 位 老师 算得上 我 最 值得 信赖 的 导师 。", []),
            ("Việc quan trọng này đành phải nhờ bạn hỗ trợ điều phối giúp tôi.", "这 件 重要 的 事 只 好 拜托 你 帮忙 协调 了 。", []),
        ],
        t=[
            ("Nhiệm vụ lần này tôi nhất định phải hoàn thành đúng hạn.", "这 次 任务 我 非 按时 完成 不可 。", ["这 次 的 任务 我 非 准时 完成 不可 。"]),
            ("Anh ấy xứng đáng là chuyên gia ưu tú nhất trong lĩnh vực này.", "他 算得上 这 个 领域 最 优秀 的 专家 。", ["在 这 个 领域 ， 他 算得上 最 出色 的 专家 。"]),
            ("Chúng ta tuyệt đối không được phụ lòng tin cậy của đối tác.", "我们 绝 不 能 辜负 合作 伙伴 的 信赖 。", ["我们 千万 不 能 辜负 伙伴 的 信任 。"]),
            ("Tôn trọng ranh giới của nhau là lễ độ tối thiểu trong giao tiếp.", "尊重 彼此 的 界限 是 交往 中 最 起码 的 礼貌 。", ["尊重 彼此 的 分寸 是 交际 中 最 起码 的 原则 。"]),
        ],
        w=(
            "Viết 4 câu nêu quan điểm của bạn về sự cân bằng giữa ân tình và chừng mực trong cuộc sống và công việc (dùng 分寸, 起码, 辜负, 非…不可).",
            "真挚 的 感情 在 人生 中 至关重要 ， 但 任何 亲密 关系 都 离不开 恰当 的 分寸 。 坚守 原则 与 承诺 是 做人 最 起码 的 底线 ， 绝 不 能 因 人情 而 违背 职责 。 面对 朋友 的 拜托 时 ， 只要 我们 诚恳 沟通 、 实事求是 ， 既 能 回报 善意 又 不 会 辜负 彼此 的 信赖 。 懂得 把 热情 与 理性 结合 起来 ， 这样 的 情谊 才 算得上 长久 而 贵重 。",
        ),
    ),
    dict(
        id=4,
        topic="Bản lĩnh ứng phó & trí tuệ",
        core="倘若 恰巧 正好 摆脱 耗费 留神 策略 危机 艰难 时机 困扰 巧妙 技巧 智力 机制 应对 化解 从容",
        vi="Dùng trí tuệ vượt qua thử thách",
        zh="以智取胜",
        goal="Lập luận giả thiết trang trọng bằng 倘若…那么…, phân biệt tinh vi 恰巧 vs. 正好 và ứng biến sắc bén qua 摆脱 / 耗费 / 留神 trước các tình huống khủng hoảng.",
        g=[
            (
                "Giả thiết chiến lược trang trọng: 倘若…那么…",
                "倘若 + [Điều kiện giả thiết], 那么 + [Hệ quả / Hướng xử lý]",
                "Cặp liên từ văn viết và diễn thuyết bậc cao ('nếu như..., vậy thì...'), sắc thái trang trọng và chặt chẽ hơn 如果…就…. Đặc biệt đắt giá khi phân tích kịch bản rủi ro, lập phương án dự phòng và trình bày chiến lược.",
                [
                    ("倘若 我们 只 靠 盲目 硬 拼 ， 那么 不仅 会 耗费 大量 成本 ， 还 很 难 摆脱 困境 。", "Nếu như chúng ta chỉ lao vào làm liều mù quáng, vậy thì không những tiêu tốn lượng lớn chi phí mà còn rất khó thoát khỏi bế tắc."),
                    ("倘若 在 危机 面前 能 保持 从容 冷静 ， 那么 往往 能 发现 隐藏 的 绝佳 时机 。", "Nếu như trước khủng hoảng vẫn giữ được sự bình tĩnh thong dong, vậy thì thường sẽ phát hiện ra thời cơ tuyệt vời ẩn giấu."),
                ],
            ),
            (
                "Phân biệt tinh vi: 恰巧 vs. 正好",
                "恰巧 + Động từ (tình cờ trùng khớp) | 正好 + Động từ / Tính từ (vừa hay, vừa vặn đúng ý)",
                "恰巧 là phó từ thuần túy nhấn mạnh sự trùng hợp ngẫu nhiên ngoài dự tính ('vừa khéo tình cờ', không làm vị ngữ tả kích thước). 正好 đa năng hơn: vừa chỉ trùng hợp thuận lợi, vừa làm tính từ tả kích cỡ, thời điểm hay mức độ 'vừa khít, vừa đẹp'.",
                [
                    ("我们 正 为 技术 难点 发愁 时 ， 资深 工程师 恰巧 出差 回来 ， 帮 大家 化解 了 难题 。", "Lúc chúng tôi đang đau đầu vì nút thắt kỹ thuật thì kỹ sư kỳ cựu tình cờ đi công tác về, giúp mọi người hóa giải nan đề."),
                    ("你 来 得 正好 ， 这 份 应急 策略 刚 写 完 ， 赶紧 帮 我 审阅 一下儿 。", "Bạn đến vừa đúng lúc lắm, bản chiến lược ứng phó này vừa viết xong, mau giúp tôi xem qua một lượt nhé."),
                ],
            ),
            (
                "Tư duy ứng biến sắc bén: 摆脱 / 耗费 / 留神",
                "摆脱 + [Khó khăn / Bế tắc / Áp lực] | 耗费 + [Thời gian / Tâm sức / Nguồn lực] | 留神 + [Chi tiết / Rủi ro]",
                "摆脱 diễn tả việc thoát ra, rũ bỏ hoàn toàn trạng thái bất lợi; 耗费 là tiêu tốn lượng lớn công sức, thời gian hay tiền bạc (trang trọng hơn 花费); 留神 là để mắt cảnh giác, chú ý kỹ các chi tiết dễ bị bỏ sót.",
                [
                    ("善于 运用 巧妙 策略 的 团队 ， 总是 能 以 最 小 代价 迅速 摆脱 艰难 局面 。", "Đội ngũ giỏi vận dụng chiến lược khéo léo luôn có thể thoát khỏi cục diện gian nan nhanh chóng với cái giá nhỏ nhất."),
                    ("处理 紧急 事务 时 务必 多 留神 关键 细节 ， 避免 在 无效 争论 上 耗费 宝贵 精力 。", "Khi xử lý công việc khẩn cấp nhất thiết phải chú ý kỹ các chi tiết then chốt, tránh tiêu tốn tinh lực quý giá vào những tranh cãi vô ích."),
                ],
            ),
        ],
        d=(
            "Ngay trước ngày hội nghị ra mắt sản phẩm, nhà cung cấp thiết bị gặp sự cố giao hàng. Giám đốc Châu và Tiểu Nguyệt nhanh chóng tìm giải pháp dùng trí hóa giải khủng hoảng.",
            [
                ("小月", "周经理 ， 糟 了 ！ 物流 突发 故障 ， 主 会场 的 演示 设备 明天 上午 可能 到 不 了 。", "Giám đốc Châu, hỏng rồi! Bên vận chuyển đột ngột gặp sự cố, thiết bị trình diễn cho hội trường chính sáng mai có thể không kịp tới."),
                ("周经理", "别 慌 ， 先 深 呼吸 。 倘若 我们 现在 忙 着 互相 指责 ， 那么 只 会 白白 耗费 宝贵 时间 。", "Đừng hoảng, hít thở sâu trước đã. Nếu như lúc này ta cứ mải đổ lỗi cho nhau, vậy thì chỉ phí hoài thời gian quý báu thôi."),
                ("小月", "我 联系 了 两 家 备用 供应商 ， 恰巧 其中 一 家 在 附近 仓库 有 同 款 样机 ， 只是 数量 少 一半 。", "Em đã liên hệ hai nhà cung cấp dự phòng, tình cờ một bên có sẵn máy mẫu cùng dòng ở kho gần đây, chỉ có điều số lượng ít hơn một nửa."),
                ("周经理", "太 好 了 ！ 数量 少 正好 可以 调整 展示 机制 ： 把 单独 体验 改 成 分 批 互动 演示 ， 气氛 反而 更 热烈 。", "Tuyệt quá! Số lượng ít lại vừa hay giúp ta điều chỉnh cơ chế trưng bày: đổi trải nghiệm đơn lẻ sang trình diễn tương tác theo nhóm, không khí trái lại còn sôi nổi hơn."),
                ("小月", "这 招 太 巧妙 了 ！ 不仅 让 我们 顺利 摆脱 危机 ， 还 节省 了 场地 布置 成本 。", "Nước cờ này khéo quá! Không chỉ giúp chúng ta thoát khỏi khủng hoảng êm đẹp mà còn tiết kiệm cả chi phí dàn dựng hội trường."),
                ("周经理", "不过 今晚 调试 时 务必 多 留神 网络 信号 和 电源 接口 ， 以 智 取胜 的 前提 是 细节 万无一失 。", "Tuy nhiên tối nay lúc chạy thử nhất định phải để mắt kỹ tín hiệu mạng và cổng nguồn, tiền đề để lấy trí thắng thế là mọi chi tiết phải tuyệt đối không sơ suất."),
            ],
        ),
        tf=[
            ("备用 供应商 仓库 里 恰巧 有 足够 数量 的 同 款 演示 设备 。", False, "Kho dự phòng tình cờ có máy mẫu cùng dòng nhưng số lượng chỉ bằng một nửa, nên Giám đốc Châu đã đổi cách trưng bày."),
            ("周 经理 通过 把 单独 体验 改为 分 批 互动 演示 ， 巧妙 化解 了 设备 不足 的 危机 。", True, "Giám đốc Châu đổi sang trình diễn tương tác theo đợt, vừa thoát khủng hoảng vừa làm không khí sôi động hơn."),
        ],
        f=[
            ("__ 我们 提前 制定 了 应急 机制 ， 那么 突发 状况 就 不 会 造成 混乱 。", "倘若 恰巧 正好", "倘若", "Nếu như chúng ta xây dựng trước cơ chế ứng phó khẩn cấp, vậy thì tình huống bất ngờ sẽ không gây hỗn loạn.", "Khuôn giả thiết trang trọng 倘若…那么…"),
            ("我 正 想 去 找 王 老师 请教 ， 出门 __ 在 走廊 上 遇见 了 他 。", "恰巧 摆脱 耗费", "恰巧", "Tôi đang định đi tìm thầy Vương thỉnh giáo thì bước ra cửa tình cờ gặp ngay thầy ngoài hành lang.", "Sự trùng hợp ngẫu nhiên ngoài dự tính dùng 恰巧."),
            ("这 件 外套 的 尺码 不 大 不 小 ， 你 穿 上 __ 合适 。", "正好 恰巧 留神", "正好", "Cỡ chiếc áo khoác này không rộng không chật, bạn mặc lên vừa vặn tuyệt đẹp.", "Tả kích cỡ, mức độ vừa vặn chỉ dùng 正好, không dùng 恰巧."),
            ("面对 复杂 难题 ， 换 个 角度 思考 往往 能 帮助 我们 迅速 __ 困扰 。", "摆脱 耗费 留神", "摆脱", "Trước bài toán phức tạp, đổi góc nhìn tư duy thường giúp chúng ta nhanh chóng thoát khỏi nỗi bận tâm.", "Thoát khỏi trạng thái bất lợi, rắc rối là 摆脱."),
            ("谈判 协议 的 每 一 条 细则 都 要 多 __ ， 千万 别 忽略 隐藏 风险 。", "留神 摆脱 耗费", "留神", "Mỗi điều khoản chi tiết của thỏa thuận đàm phán đều phải lưu tâm kỹ, tuyệt đối đừng bỏ sót rủi ro tiềm ẩn.", "Chú ý cẩn trọng, để mắt kỹ chi tiết là 留神."),
        ],
        o=[
            ("Nếu như giữ được cái đầu lạnh, vậy thì khủng hoảng cũng có thể hóa thành cơ hội.", "倘若 保持 冷静 ， 那么 危机 也 能 转化 为 机遇 。", []),
            ("Tình cờ cô ấy cũng đang nghiên cứu kỹ thuật xử lý tình huống này.", "她 恰巧 也 在 研究 这 项 应对 技巧 。", ["恰巧 她 也 在 研究 这 项 应对 技巧 。"]),
            ("Đừng tiêu tốn quá nhiều sức lực vào những việc không mang lại giá trị.", "别 在 没有 价值 的 事情 上 耗费 过多 精力 。", ["不要 在 没有 价值 的 事 上 耗费 太 多 精力 。"]),
            ("Nhờ chiến lược khéo léo, công ty đã nhanh chóng thoát khỏi cục diện khó khăn.", "凭借 巧妙 的 策略 ， 公司 迅速 摆脱 了 艰难 局面 。", []),
        ],
        t=[
            ("Nếu như chúng ta chuẩn bị kỹ, vậy thì chẳng cần phải hoảng loạn.", "倘若 我们 准备 充分 ， 那么 就 不必 慌张 。", ["倘若 我们 提前 准备 好 ， 那么 就 不用 慌张 。"]),
            ("Bạn gọi điện đến vừa đúng lúc, tôi đang cần bàn chuyện này với bạn.", "你 打电话 来 得 正好 ， 我 正 想 跟 你 商量 这 件 事 。", ["你 电话 打 得 正好 ， 我 正 打算 跟 你 聊 这 件 事 。"]),
            ("Làm việc tỉ mỉ phải luôn để mắt tới những chi tiết nhỏ nhất.", "细致 工作 必须 时刻 留神 最 微小 的 细节 。", ["认真 工作 要 随时 留神 最 小 的 细节 。"]),
            ("Cuối cùng anh ấy đã dùng trí tuệ thoát khỏi rắc rối kéo dài.", "他 终于 用 智慧 摆脱 了 长久 的 困扰 。", ["他 最终 凭借 智力 摆脱 了 长期 的 困扰 。"]),
        ],
        w=(
            "Viết 4 câu chia sẻ quan điểm của bạn về bản lĩnh 'lấy trí thắng thế' khi gặp sự cố bất ngờ (dùng 倘若…那么…, 耗费, 摆脱, 留神).",
            "在 充满 变化 的 职场 与 生活 中 ， 突发 危机 往往 考验 着 一 个 人 的 智力 与 格局 。 倘若 遇到 艰难 局面 只 知 情绪 失控 ， 那么 不仅 会 耗费 大量 精力 ， 更 会 错失 化解 问题 的 最佳 时机 。 真正 从容 的 应对 者 会 留神 观察 现场 资源 ， 通过 巧妙 调整 策略 来 迅速 摆脱 困境 。 唯有 把 冷静 思考 与 灵活 技巧 结合 起来 ， 才 能 在 挑战 中 真正 实现 以 智 取胜 。",
        ),
    ),
    dict(
        id=5,
        topic="Học thuật, ngoại ngữ & kỷ luật",
        core="固然 无非 而已 以便 持久 动力 执行 思维 视野 逻辑 思路 认知 原理 理念 巩固 广阔 潜力 理性",
        vi="Ngôn ngữ và tầm vóc tư duy",
        zh="语言与思维格局",
        goal="Lập luận nhượng bộ sắc bén bằng 固然…可…, chắt lọc bản chất vấn đề qua 无非 / 而已 và rèn luyện kỷ luật học thuật dài hạn bằng 以便 / 持久 / 动力 / 执行.",
        g=[
            (
                "Nhượng bộ chín chắn rồi chuyển ngoặt: 固然…可…",
                "A 固然 + [Ưu điểm / Thực tế hiển nhiên], 可 / 但是 + [Yếu tố quyết định hơn]",
                "Cấu trúc lập luận hai mặt bậc C2 ('đành rằng / tuy rằng..., thế nhưng...'), giàu tính học thuật và khách quan hơn 虽然…但是…. Rất hiệu quả khi bảo vệ quan điểm đa chiều hoặc đánh giá công tâm một vấn đề.",
                [
                    ("掌握 大量 词汇 固然 重要 ， 可 真正 领会 语言 背后 的 思维 逻辑 更 为 关键 。", "Nắm vững lượng lớn từ vựng đành rằng quan trọng, nhưng thực sự thấu hiểu logic tư duy phía sau ngôn ngữ còn then chốt hơn."),
                    ("高 强度 突击 固然 能 迅速 提 分 ， 可 若 缺少 持久 练习 ， 知识 很 难 真正 巩固 。", "Ôn cấp tốc cường độ cao tuy có thể nâng điểm nhanh, thế nhưng nếu thiếu rèn luyện bền bỉ thì kiến thức khó lòng thực sự vững chắc."),
                ],
            ),
            (
                "Chắt lọc bản chất & hạ nhẹ mức độ: 无非 / 而已",
                "Chủ ngữ + 无非 + (是) + [Bản chất cốt lõi] (+ 而已)",
                "无非 nghĩa là 'chẳng qua cũng chỉ là...', giúp bóc tách lớp vỏ phức tạp để chỉ thẳng bản chất vấn đề; 而已 đặt cuối câu nghĩa là 'chỉ vậy thôi, không hơn', làm câu văn sắc gọn và giàu tính triết lý. Hai từ hay đi cặp thành `无非…而已`.",
                [
                    ("所有 卓越 学者 的 成长 秘诀 ， 无非 是 保持 好奇 、 坚持 理性 思考 而已 。", "Bí quyết trưởng thành của mọi học giả xuất sắc chẳng qua cũng chỉ là giữ lòng hiếu kỳ và kiên trì tư duy lý tính thế thôi."),
                    ("外语 绝 不 只是 应付 考试 的 工具 而已 ， 它 更 能 打开 一 片 广阔 的 认知 视野 。", "Ngoại ngữ tuyệt đối không chỉ là công cụ đối phó thi cử thế thôi, nó còn mở ra cả một chân trời nhận thức rộng lớn."),
                ],
            ),
            (
                "Kỷ luật học thuật & hành động bền bỉ: 以便 / 持久 / 动力 / 执行",
                "[Hành động chuẩn bị], 以便 + [Mục đích thuận lợi] | 持久 的 动力 | 严格 / 高效 执行",
                "以便 là liên từ văn viết nghĩa là 'nhằm để, để tiện...' (nối vế sau chỉ mục đích tích cực); 持久 là bền bỉ dài lâu; 动力 là động lực nội sinh thúc đẩy tiến lên; 执行 là năng lực thực thi biến ý tưởng thành kết quả thật.",
                [
                    ("每次 精读 学术 文章 后 最 好 梳理 笔记 ， 以便 日后 随时 回顾 思路 与 原理 。", "Sau mỗi lần đọc sâu bài học thuật tốt nhất nên hệ thống hóa ghi chú, nhằm sau này tiện ôn lại mạch tư duy và nguyên lý."),
                    ("明确 的 理念 能 激发 持久 的 学习 动力 ， 而 真正 释放 潜力 的 关键 在于 每日 执行 。", "Triết lý rõ ràng giúp khơi dậy động lực học tập bền bỉ, còn chìa khóa thực sự giải phóng tiềm năng nằm ở sự thực thi mỗi ngày."),
                ],
            ),
        ],
        d=(
            "Tại buổi tọa đàm ngôn ngữ học, A Nam trao đổi với cô Lâm về cách vượt qua ngưỡng trung cấp để đạt tư duy sâu ở trình độ HSK 6.",
            [
                ("阿南", "林老师 ， 很 多 同学 学 到 高级 阶段 容易 遇到 瓶颈 ， 觉得 汉语 语法 太 复杂 ， 您 怎么 看 ？", "Cô Lâm ơi, nhiều bạn học tới trình độ cao cấp rất dễ gặp nút thắt, cảm thấy ngữ pháp tiếng Trung phức tạp quá, cô nghĩ sao ạ?"),
                ("林老师", "语言 规则 固然 精细 ， 可 归根到底 ， 学习 的 难点 无非 是 还 没 转换 思维 模式 而已 。", "Quy tắc ngôn ngữ đành rằng tinh tế, thế nhưng suy đến cùng thì cái khó của việc học chẳng qua chỉ là chưa chuyển đổi mô thức tư duy thôi."),
                ("阿南", "您 的 意思 是 ， 不 能 只 靠 机械 背诵 词语 ， 还 要 深入 理解 背后 的 逻辑 与 文化 理念 ？", "Ý cô là không thể chỉ học thuộc lòng máy móc từng từ ngữ, mà còn phải hiểu sâu logic và quan niệm văn hóa ẩn phía sau ạ?"),
                ("林老师", "正是 如此 ！ 每 多 精通 一 门 语言 ， 我们 的 视野 和 认知 格局 就 会 变 得 更加 广阔 理性 。", "Chính xác là như vậy! Cứ tinh thông thêm một ngôn ngữ, tầm nhìn và tầm vóc nhận thức của chúng ta sẽ trở nên rộng mở và lý tính hơn hẳn."),
                ("阿南", "明白 了 。 我 打算 制定 一 份 每日 精读 与 写作 计划 ， 以便 不断 巩固 表达 能力 。", "Em hiểu rồi ạ. Em dự định lập một kế hoạch đọc sâu và viết lách hằng ngày, nhằm không ngừng củng cố năng lực diễn đạt."),
                ("林老师", "计划 再 完善 也 离不开 持久 的 动力 与 严格 执行 。 坚持 半年 ， 你 会 惊讶 于 自己 的 潜力 。", "Kế hoạch có hoàn thiện đến đâu cũng không thể thiếu động lực bền bỉ và sự thực thi nghiêm túc. Kiên trì nửa năm, em sẽ bất ngờ trước tiềm năng của chính mình đấy."),
            ],
        ),
        tf=[
            ("林 老师 认为 学 好 高级 汉语 靠 机械 背诵 大量 词语 就 足够 了 。", False, "Cô Lâm nhấn mạnh phải chuyển đổi mô thức tư duy và hiểu sâu logic, văn hóa chứ không chỉ học thuộc lòng máy móc."),
            ("阿南 打算 制定 每日 精读 与 写作 计划 ， 以便 巩固 自己 的 表达 能力 。", True, "A Nam chia sẻ rõ: 我打算制定一份每日精读与写作计划，以便不断巩固表达能力。"),
        ],
        f=[
            ("天赋 __ 重要 ， 可 后天 持续 不懈 的 努力 往往 决定 了 最终 高度 。", "固然 无非 以便", "固然", "Thiên phú đành rằng quan trọng, nhưng nỗ lực bền bỉ không ngừng về sau mới thường quyết định tầm cao cuối cùng.", "Nhượng bộ sắc bén mở đầu vế trước của 固然…可…"),
            ("他 提出 这 项 建议 ， __ 是 希望 团队 能 把 思路 理 得 更 清晰 。", "无非 固然 持久", "无非", "Anh ấy đưa ra đề xuất này chẳng qua cũng chỉ mong đội nhóm sắp xếp mạch tư duy rõ ràng hơn thôi.", "Quy gọn về bản chất mục đích dùng 无非."),
            ("失败 只是 成功 路上 的 一 次 提醒 __ ， 绝 不 应该 让 我们 放弃 理想 。", "而已 固然 以便", "而已", "Thất bại chỉ là một lời nhắc nhở trên đường tới thành công mà thôi, tuyệt đối không nên khiến ta từ bỏ lý tưởng.", "Đặt cuối câu mang nghĩa 'chỉ vậy thôi' dùng 而已."),
            ("请 提前 把 会议 资料 发 给 各位 代表 ， __ 大家 做好 充分 讨论 准备 。", "以便 无非 而已", "以便", "Vui lòng gửi trước tài liệu cuộc họp cho các đại biểu, nhằm mọi người chuẩn bị thảo luận thật đầy đủ.", "Nối mục đích thuận lợi phía sau dùng 以便."),
            ("再 宏伟 的 战略 蓝图 ， 如果 缺乏 扎实 的 __ ， 最终 也 只 会 停留 在 纸面 上 。", "执行 动力 视野", "执行", "Bản đồ chiến lược có hùng vĩ đến mấy, nếu thiếu sự thực thi vững chắc thì cuối cùng cũng chỉ nằm trên giấy.", "Biến kế hoạch thành hành động thực tế là 执行."),
        ],
        o=[
            ("Thiên phú tuy đáng quý, nhưng kỷ luật bền bỉ còn quan trọng hơn nhiều.", "天赋 固然 可贵 ， 可 持久 的 纪律 更 重要 。", []),
            ("Bí quyết thành công chẳng qua chỉ là kiên trì suy nghĩ và thực thi mỗi ngày mà thôi.", "成功 的 秘诀 无非 是 每天 坚持 思考 与 执行 而已 。", []),
            ("Tôi ghi chép cẩn thận nhằm tiện củng cố lại mạch tư duy sau này.", "我 认真 做 笔记 ， 以便 日后 巩固 思路 。", []),
            ("Học sâu ngoại ngữ mở ra cho chúng ta chân trời nhận thức rộng lớn.", "深入 学习 外语 为 我们 打开 了 广阔 的 认知 视野 。", []),
        ],
        t=[
            ("Điểm số tuy quan trọng, nhưng năng lực tư duy độc lập còn đáng quý hơn.", "分数 固然 重要 ， 可 独立 思维 能力 更 可贵 。", ["成绩 固然 重要 ， 但 独立 思考 能力 更 宝贵 。"]),
            ("Điều anh ấy muốn chẳng qua chỉ là một lời giải thích chân thành thôi.", "他 想 要 的 无非 是 一 句 真诚 的 解释 而已 。", ["他 想 要 的 无非 是 一 个 真诚 的 说明 而已 。"]),
            ("Tôi tổng hợp các nguyên lý cốt lõi để mọi người tiện áp dụng.", "我 总结 了 核心 原理 ， 以便 大家 运用 。", ["我 整理 了 核心 原理 ， 以便 大家 参考 运用 。"]),
            ("Đam mê thực sự là động lực bền bỉ nhất giúp ta khai phá tiềm năng.", "真正 的 热爱 是 开发 潜力 最 持久 的 动力 。", ["真正 的 热爱 是 激发 潜力 最 持久 的 动力 。"]),
        ],
        w=(
            "Viết 4 câu bàn về mối liên hệ giữa việc học ngoại ngữ trình độ cao với tầm vóc tư duy và tính kỷ luật (dùng 固然…可…, 无非…而已, 以便, 执行).",
            "掌握 外语 的 价值 绝 不 只是 应付 日常 交流 而已 ， 它 更 是 拓宽 思维 格局 的 桥梁 。 背诵 词汇 固然 是 必要 基础 ， 可 真正 决定 表达 深度 的 还是 理性 的 逻辑 与 广阔 的 视野 。 我 习惯 每天 阅读 深度 评论 并 整理 思路 ， 以便 在 实战 沟通 中 灵活 运用 各种 理念 。 归根到底 ， 突破 瓶颈 的 方法 无非 是 保持 持久 动力 并 坚决 执行 而已 。",
        ),
    ),
    dict(
        id=6,
        topic="Hòa nhập công sở & tinh thần nghề nghiệp",
        core="创办 创立 敬业 资深 全力以赴 计较 融入 职务 职位 胜任 担当 团体 团结 考验 才能 崭新 开创 认同",
        vi="Người mới trong công ty",
        zh="公司来了新人",
        goal="Chuyển mạch dứt khoát bằng 就此, phân biệt chuẩn xác 创办 vs. 创立 và xây dựng bản lĩnh hòa nhập, bứt phá công sở với 敬业 / 资深 / 全力以赴 / 计较.",
        g=[
            (
                "Đánh dấu bước ngoặt hoặc khép lại dứt khoát: 就此",
                "[Sự kiện / Quyết định], Chủ ngữ + 就此 + [Khởi đầu mới / Kết thúc hẳn]",
                "Phó từ văn viết và khẩu ngữ lịch sự nghĩa là 'từ đó / nhân đây / dừng tại đây'. Dùng cực chuẩn khi đánh dấu một chương mới bắt đầu (就此 开启, 就此 展开) hoặc khép lại dứt khoát chuyện cũ không bàn thêm (就此 打住, 就此 结束).",
                [
                    ("跨 部门 调任 虽然 充满 考验 ， 但 她 崭新 的 职业 成长 也 就此 开启 。", "Chuyển sang bộ phận mới tuy đầy thử thách, nhưng chặng đường trưởng thành nghề nghiệp hoàn toàn mới của cô ấy cũng từ đó mở ra."),
                    ("既然 双方 已经 达成 共识 ， 之前 的 小 误会 就此 打住 ， 我们 专注 下 一 阶段 吧 。", "Đã vậy hai bên cũng đạt được đồng thuận rồi, hiểu lầm nhỏ trước kia dừng lại ở đây thôi, ta tập trung vào giai đoạn tiếp theo nhé."),
                ],
            ),
            (
                "Phân biệt động từ lập nghiệp: 创办 vs. 创立",
                "创办 + [Thực thể cụ thể: công ty, trường học, tạp chí] | 创立 + [Tổ chức / Thương hiệu / Học thuyết / Hệ thống]",
                "创办 nhấn mạnh việc sáng lập và trực tiếp vận hành một cơ sở cụ thể (创办 公司, 创办 学院); 创立 mang tầm khái quát và trang trọng hơn, dùng được cho cả tổ chức lẫn hệ giá trị trừu tượng như thương hiệu, lý luận, học phái (创立 品牌, 创立 制度).",
                [
                    ("十 年 前 张总 白手起家 创办 了 这 家 高新技术 企业 ， 如今 成果 显著 。", "Mười năm trước Tổng giám đốc Trương tay trắng sáng lập doanh nghiệp công nghệ cao này, đến nay thành quả vô cùng nổi bật."),
                    ("这 支 年轻 团队 不仅 业绩 出色 ， 还 创立 了 一 套 极具 影响力 的 原创 品牌 体系 。", "Đội ngũ trẻ này không chỉ đạt doanh số xuất sắc mà còn gây dựng được một hệ thống thương hiệu nguyên bản có sức ảnh hưởng lớn."),
                ],
            ),
            (
                "Bản lĩnh nghề nghiệp đỉnh cao: 敬业 / 资深 / 全力以赴 / 计较",
                "敬业 精神 | 资深 专家 / 同事 | 全力以赴 + [Làm việc] | 不 计较 个人 得失",
                "敬业 khen tinh thần tận tâm, yêu nghề và có trách nhiệm; 资深 chỉ người thâm niên dày dặn; 全力以赴 là dốc toàn bộ tâm sức không giữ lại; 计较 là so đo tính toán thiệt hơn (dùng ở dạng phủ định 不 计较 để tôn vinh người có tầm vóc).",
                [
                    ("刚 融入 新 团体 时 ， 虚心 向 资深 同事 学习 并 展现 敬业 态度 ， 最 容易 赢得 认同 。", "Khi mới hòa nhập tập thể mới, khiêm tốn học hỏi đồng nghiệp kỳ cựu và thể hiện thái độ tận tụy với nghề là cách dễ giành được sự công nhận nhất."),
                    ("真正 有 担当 的 职场 人 从 不 计较 眼前 小 利 ， 面对 核心 任务 总是 全力以赴 。", "Người làm nghề thực sự có bản lĩnh gánh vác không bao giờ so đo lợi nhỏ trước mắt, đứng trước nhiệm vụ cốt lõi luôn dốc toàn lực."),
                ],
            ),
        ],
        d=(
            "Tiểu Nguyệt vừa chuyển ngang sang phụ trách một nhóm dự án mới toàn nhân sự kỳ cựu, cô gặp Tổng giám đốc Trương xin lời khuyên để nhanh chóng hòa nhập và bứt phá.",
            [
                ("小月", "张总 ， 我 调 到 新 部门 担任 这 个 职务 才 两 周 ， 团队 里 全 是 资深 前辈 ， 压力 真 不 小 。", "Tổng giám đốc Trương, em chuyển sang phòng mới đảm nhận chức vụ này mới hai tuần, trong nhóm toàn tiền bối kỳ cựu nên áp lực thật không nhỏ."),
                ("张总", "别 把 自己 当 成 外人 。 我 当年 创办 这 家 公司 时 ， 也 曾 像 你 一样 在 陌生 领域 摸索 。", "Đừng tự coi mình là người ngoài. Hồi đó lúc tôi sáng lập công ty này, tôi cũng từng dò dẫm trong lĩnh vực xa lạ giống cô vậy."),
                ("小月", "我 担心 自己 提出 新 想法 时 ， 资历 深 的 同事 会 怀疑 我 是否 能 胜任 。", "Em lo lúc mình đề xuất ý tưởng mới, các đồng nghiệp thâm niên sẽ nghi ngờ liệu em có đủ sức đảm đương hay không."),
                ("张总", "赢得 团体 认同 靠 的 不 是 职位 头衔 ， 而是 敬业 精神 与 专业 才能 。 你 要 先 倾听 ， 再 拿 出 扎实 的 成果 。", "Giành được sự công nhận của tập thể không dựa vào chức danh, mà dựa vào tinh thần tận tụy và năng lực chuyên môn. Cô hãy lắng nghe trước, rồi mang ra kết quả vững chắc."),
                ("小月", "您 提醒 得 太 及时 了 ！ 我 不 该 计较 别人 一时 的 态度 ， 而 要 把 精力 全力以赴 投入 到 解决 核心 难题 上 。", "Anh nhắc nhở kịp thời quá! Em không nên so đo thái độ nhất thời của người khác, mà phải dốc toàn lực vào việc giải quyết bài toán cốt lõi."),
                ("张总", "没错 ！ 放下 心理 包袱 ， 从 今天 起 就此 融入 团队 ， 带领 大家 一起 开创 崭新 的 局面 。", "Chuẩn luôn! Gạt bỏ gánh nặng tâm lý, từ hôm nay hãy hòa nhập trọn vẹn vào đội nhóm, dẫn dắt mọi người cùng nhau mở ra cục diện hoàn toàn mới."),
            ],
        ),
        tf=[
            ("张总 认为 在 新 团队 中 只 靠 职位 头衔 就 能 迅速 赢得 资深 同事 的 认同 。", False, "Tổng giám đốc Trương khẳng định rõ muốn được tập thể công nhận phải dựa vào tinh thần tận tụy và năng lực chuyên môn, không phải chức danh."),
            ("小月 决定 不 计较 一时 的 态度 ， 全力以赴 去 解决 团队 的 核心 问题 。", True, "Tiểu Nguyệt quyết tâm: 我不该计较别人一时的态度，而要把精力全力以赴投入到解决核心痛点上。"),
        ],
        f=[
            ("这 次 关键 合作 签约 成功 ， 公司 迈向 国际 市场 的 征程 也 __ 拉开 序幕 。", "就此 创办 资深", "就此", "Thương vụ hợp tác then chốt này ký kết thành công, hành trình tiến ra thị trường quốc tế của công ty cũng từ đó mở màn.", "Đánh dấu bước ngoặt khởi đầu giai đoạn mới dùng 就此."),
            ("经过 多年 筹备 ， 这 位 教育 家 在 家乡 __ 了 一 所 现代 职业 学院 。", "创办 计较 胜任", "创办", "Sau nhiều năm chuẩn bị, nhà giáo dục này đã sáng lập một học viện nghề hiện đại tại quê hương.", "Mở và trực tiếp điều hành một cơ sở cụ thể (trường học, công ty) dùng 创办."),
            ("她 在 金融 分析 领域 深耕 十 五 年 ， 是 业内 公认 的 __ 专家 。", "资深 崭新 团结", "资深", "Cô ấy gắn bó sâu sắc mười lăm năm trong lĩnh vực phân tích tài chính, là chuyên gia kỳ cựu được cả ngành công nhận.", "Người giàu thâm niên, kinh nghiệm dày dặn là 资深."),
            ("无论 任务 多么 艰巨 ， 只要 答应 了 客户 ， 我们 团队 必 定 __ 。", "全力以赴 计较 就此", "全力以赴", "Dù nhiệm vụ có gian nan tới đâu, hễ đã nhận lời với khách hàng thì đội ngũ chúng tôi nhất định sẽ dốc toàn lực.", "Nỗ lực hết sức không giữ lại là 全力以赴."),
            ("成 大事 者 从 不 __ 眼前 的 个人 得失 ， 而是 看重 团队 的 长远 发展 。", "计较 敬业 融入", "计较", "Người làm việc lớn không bao giờ so đo được mất cá nhân trước mắt, mà coi trọng sự phát triển dài hạn của tập thể.", "So đo tính toán thiệt hơn là 计较."),
        ],
        o=[
            ("Với tinh thần tận tụy, cô ấy nhanh chóng giành được sự công nhận của tập thể.", "凭借 敬业 精神 ， 她 迅速 赢得 了 团体 的 认同 。", []),
            ("Người có tầm vóc không so đo lợi ích nhỏ trước mắt.", "有 格局 的 人 从 不 计较 眼前 的 小 利 。", []),
            ("Chúng tôi nhất định sẽ dốc toàn lực để vượt qua thử thách lần này.", "我们 一定 会 全力以赴 通过 这 次 考验 。", ["我们 必定 全力以赴 应对 这 次 考验 。"]),
            ("Hai nhà sáng lập đã gây dựng nên một thương hiệu công nghệ hoàn toàn mới.", "两 位 创始人 创立 了 一 个 崭新 的 科技 品牌 。", []),
        ],
        t=[
            ("Chuyện hiểu lầm trước kia dừng tại đây thôi, chúng ta cùng hướng về phía trước.", "之前 的 误会 就此 打住 ， 我们 一起 向前 看 。", ["过去 的 误会 就此 结束 ， 我们 共同 向前 看 。"]),
            ("Anh ấy sáng lập công ty thiết kế này từ năm năm trước.", "他 五 年 前 创办 了 这 家 设计 公司 。", ["五 年 前 ， 他 创办 了 这 家 设计 公司 。"]),
            ("Làm việc cùng các chuyên gia kỳ cựu giúp tôi trưởng thành rất nhanh.", "与 资深 专家 共事 让 我 成长 得 很 快 。", ["跟 资深 同事 一起 工作 让 我 进步 很 快 。"]),
            ("Dù ở vị trí nào cũng phải tận tụy và dốc toàn lực.", "无论 在 什么 职位 上 都 要 敬业 并 全力以赴 。", ["不管 担任 什么 职务 ， 都 应该 敬业 、 全力以赴 。"]),
        ],
        w=(
            "Viết 4 câu chia sẻ bí quyết giúp một nhân sự mới hòa nhập nhanh và bứt phá trong môi trường làm việc mới (dùng 融入, 资深, 计较, 全力以赴).",
            "以 新人 身份 融入 一 个 成熟 团体 ， 往往 面临 信任 与 能力 的 双重 考验 。 与其 计较 初期 的 质疑 或 委屈 ， 不如 保持 谦虚 敬业 的 心态 ， 主动 向 资深 同事 请教 经验 。 面对 每 一 项 分配 到 手 的 职责 ， 唯有 勇敢 担当 、 全力以赴 交出 优异 成果 ， 才能 证明 自己 真正 胜任 职位 。 当 你 用 实力 赢得 团结 与 认同 时 ， 崭新 的 职业 突围 便 会 就此 开启 。",
        ),
    ),
    dict(
        id=7,
        topic="Tự chủ, bản lĩnh & nắm bắt cơ hội",
        core="并非 致使 进而 挫折 勇于 机遇 顾虑 坚定 坚决 立场 主张 决策 主导 焦虑 筛选 树立 成效 魄力",
        vi="Tự quyết định cuộc đời",
        zh="自己的路自己选",
        goal="Bác bỏ ngộ nhận sắc bén bằng 并非, kết nối hệ quả tiêu cực và bước tiến nâng tầm bằng 致使 / 进而 và khẳng định bản lĩnh tự chủ qua 挫折 / 勇于 / 机遇 / 顾虑.",
        g=[
            (
                "Phủ định sắc bén, bác bỏ định kiến: 并非",
                "Chủ ngữ + 并非 + [Định kiến / Cách hiểu hời hợt], 而是 + [Bản chất sâu xa]",
                "Phó từ phủ định trang trọng bậc C2 ('hoàn toàn không phải là...', nâng cấp của 并不是). Cực kỳ thuyết phục khi đính chính ngộ nhận, phản biện quan điểm phiến diện và khẳng định lập trường độc lập (并非 偶然, 并非 易事).",
                [
                    ("真正 的 成长 并非 一帆风顺 ， 而 是 经历 挫折 后 依然 坚定 自己 的 立场 。", "Trưởng thành đích thực hoàn toàn không phải thuận buồm xuôi gió, mà là sau khi trải qua vấp ngã vẫn kiên định lập trường của mình."),
                    ("他 放弃 稳定 职位 选择 创业 并非 一时 冲动 ， 而 是 反复 筛选 后 的 理性 决策 。", "Anh ấy từ bỏ vị trí ổn định để khởi nghiệp hoàn toàn không phải bốc đồng nhất thời, mà là quyết định lý tính sau khi sàng lọc kỹ lưỡng."),
                ],
            ),
            (
                "Hệ quả bất lợi vs. Bước tiến nâng tầm: 致使 / 进而",
                "[Nguyên nhân] + 致使 + [Hậu quả xấu] | [Nền tảng], 进而 + [Bước tiến tầng cao hơn]",
                "致使 ('khiến cho, dẫn đến') chuyên nối nguyên nhân với hệ quả nghiêm trọng hoặc ngoài mong muốn; trái lại 进而 ('từ đó tiến tới...') biểu thị sự phát triển nối tiếp lên một cấp độ cao hơn, mở rộng thành quả.",
                [
                    ("长期 的 焦虑 与 优柔寡断 往往 会 致使 我们 错失 改变 命运 的 宝贵 机遇 。", "Sự lo âu kéo dài và do dự thiếu quyết đoán thường dẫn đến việc ta bỏ lỡ thời cơ quý giá đổi thay vận mệnh."),
                    ("先 通过 实践 检验 自己 的 主张 ， 进而 形成 独立 判断 ， 才 能 真正 主导 人生 。", "Trước hết dùng thực tiễn kiểm chứng quan điểm của mình, từ đó tiến tới hình thành phán đoán độc lập, mới có thể thực sự làm chủ cuộc đời."),
                ],
            ),
            (
                "Bản lĩnh làm chủ cuộc đời: 挫折 / 勇于 / 机遇 / 顾虑",
                "直面 / 克服 挫折 | 勇于 + [Thử thách / Trách nhiệm] | 把握 机遇 | 消除 顾虑",
                "挫折 chỉ vấp ngã, trắc trở đáng kể; 勇于 ('dám, dũng cảm...') đi trước động từ thể hiện khí phách (勇于 担当, 勇于 突破); 机遇 là thời cơ lớn mang tính bước ngoặt; 顾虑 là nỗi lo ngại, e dè kìm hãm bước chân.",
                [
                    ("不要 因为 害怕 挫折 而 充满 顾虑 ， 勇于 迈出 第一 步 才能 看见 隐藏 的 机遇 。", "Đừng vì sợ vấp ngã mà đầy ắp lo ngại, dũng cảm bước ra bước đầu tiên mới nhìn thấy thời cơ ẩn giấu."),
                    ("在 人生 的 关键 节点 ， 消除 多余 顾虑 、 展现 魄力 坚决 行动 ， 往往 能 收获 显著 成效 。", "Tại những bước ngoặt then chốt của cuộc đời, gạt bỏ lo ngại thừa thãi và thể hiện bản lĩnh hành động kiên quyết thường mang lại thành quả rõ rệt."),
                ],
            ),
        ],
        d=(
            "Đứng trước ngã rẽ lớn giữa công việc ổn định và cơ hội dẫn dắt một dự án đột phá đầy thử thách, A Nam tìm gặp thầy Vương để xin lời khuyên.",
            [
                ("阿南", "王老师 ， 最近 我 收到 一 个 负责 全新 业务 板块 的 邀请 ， 心里 既 兴奋 又 充满 焦虑 。", "Thầy Vương ơi, dạo này em nhận được lời mời phụ trách một mảng kinh doanh hoàn toàn mới, trong lòng vừa phấn khích vừa đầy lo âu."),
                ("王老师", "有 顾虑 很 正常 。 你 担心 的 是 风险 太 高 ， 万一 遇到 挫折 会 影响 现有 发展 吧 ？", "Có băn khoăn là rất bình thường. Em đang lo rủi ro quá cao, nhỡ gặp thất bại sẽ ảnh hưởng đến đà phát triển hiện tại phải không?"),
                ("阿南", "没错 。 身边 好 几 位 朋友 都 劝 我 求 稳 ， 可 我 总 觉得 这样 难得 的 机遇 错过 了 太 可惜 。", "Đúng vậy ạ. Mấy người bạn quanh em đều khuyên nên chọn an toàn, nhưng em cứ thấy cơ hội hiếm có thế này bỏ lỡ thì tiếc quá."),
                ("王老师", "别人 的 建议 并非 绝对 标准 。 过度 迎合 他人 期待 ， 反而 可能 致使 你 失去 对 人生 的 主导 权 。", "Lời khuyên của người khác hoàn toàn không phải chuẩn mực tuyệt đối. Cố làm hài lòng kỳ vọng của người khác quá mức ngược lại có thể khiến em đánh mất quyền làm chủ cuộc đời mình."),
                ("阿南", "您 点醒 了 我 ！ 理性 评估 风险 之后 ， 应该 勇于 做出 自己 的 决策 ， 进而 在 实战 中 检验 能力 。", "Thầy đã làm em tỉnh ngộ! Sau khi đánh giá rủi ro một cách lý tính, em nên dũng cảm đưa ra quyết định của chính mình, từ đó tiến tới kiểm chứng năng lực trong thực chiến."),
                ("王老师", "这 才 是 成熟 的 魄力 。 既然 看准 了 方向 ， 就 树立 坚定 立场 、 坚决 推进 ， 老师 相信 你 一定 能 做出 成效 。", "Đấy mới là khí phách chín chắn. Đã nhìn chuẩn hướng đi rồi thì hãy xác lập lập trường kiên định và quyết liệt triển khai, thầy tin em nhất định sẽ tạo nên thành quả."),
            ],
        ),
        tf=[
            ("王 老师 劝 阿南 听从 朋友 们 的 意见 ， 选择 最 稳妥 的 职位 。", False, "Thầy Vương nhấn mạnh lời khuyên người khác không phải chuẩn tuyệt đối và khuyên A Nam tự chủ quyết định sau khi đánh giá lý tính."),
            ("阿南 意识 到 应该 在 理性 评估 后 勇于 决策 ， 进而 在 实战 中 检验 能力 。", True, "A Nam khẳng định: 理性评估风险之后，应该勇于做出自己的决策，进而在实战中检验能力。"),
        ],
        f=[
            ("幸福 __ 别人 施舍 的 结果 ， 而 是 靠 自己 努力 创造 出来 的 。", "并非 致使 进而", "并非", "Hạnh phúc hoàn toàn không phải kết quả do người khác ban phát, mà được tạo ra nhờ nỗ lực của chính mình.", "Phủ định sắc bén kết hợp với 而是 dùng 并非."),
            ("由于 长期 忽视 市场 变化 ， __ 这 家 老牌 企业 陷入 了 严重 危机 。", "致使 进而 勇于", "致使", "Do xem nhẹ biến động thị trường trong thời gian dài, dẫn đến việc doanh nghiệp lâu đời này rơi vào khủng hoảng nghiêm trọng.", "Dẫn đến hậu quả tiêu cực nghiêm trọng dùng 致使."),
            ("我们 先 巩固 本地 服务 品质 ， __ 向 周边 城市 稳步 拓展 业务 。", "进而 致使 并非", "进而", "Chúng tôi củng cố vững chắc chất lượng dịch vụ nội địa trước, từ đó tiến tới mở rộng kinh doanh sang các thành phố lân cận.", "Bước phát triển nối tiếp lên tầng cao hơn dùng 进而."),
            ("年轻 人 要 __ 跳出 舒适 圈 ， 敢于 在 未知 领域 探索 新 可能 。", "勇于 顾虑 焦虑", "勇于", "Người trẻ phải dũng cảm bước ra khỏi vùng an toàn, dám khám phá khả năng mới ở lĩnh vực chưa biết.", "Dũng cảm làm việc thử thách dùng 勇于 + V."),
            ("把 所有 潜在 风险 提前 分析 透彻 后 ， 大家 心里 的 __ 终于 彻底 消除 了 。", "顾虑 机遇 挫折", "顾虑", "Sau khi phân tích thấu đáo mọi rủi ro tiềm ẩn từ trước, nỗi lo ngại trong lòng mọi người cuối cùng đã tan biến hoàn toàn.", "Nỗi e ngại, băn khoăn trong lòng là 顾虑."),
        ],
        o=[
            ("Thành công hoàn toàn không phải ngẫu nhiên, mà đến từ sự tích lũy kiên định.", "成功 并非 偶然 ， 而 是 来自 坚定 的 积累 。", []),
            ("Sự do dự thiếu quyết đoán có thể khiến bạn bỏ lỡ thời cơ quý giá.", "犹豫 不决 可能 会 致使 你 错失 宝贵 的 机遇 。", []),
            ("Hiểu rõ bản thân trước, từ đó mới làm chủ được lựa chọn cuộc đời.", "先 认清 自己 ， 进而 才能 主导 人生 的 选择 。", []),
            ("Người có bản lĩnh luôn dũng cảm đối diện với vấp ngã và gạt bỏ lo ngại.", "有 魄力 的 人 总是 勇于 直面 挫折 、 消除 顾虑 。", []),
        ],
        t=[
            ("Lựa chọn con đường này hoàn toàn không phải vì tiền bạc.", "选择 这 条 路 并非 为了 金钱 。", ["我 选择 这 条 道路 并非 为了 钱 。"]),
            ("Chính sự chủ quan đã dẫn đến thất bại của dự án lần này.", "正是 疏忽 大意 致使 这 次 项目 失败 了 。", ["由于 大意 致使 这 次 项目 遭遇 失败 。"]),
            ("Hãy nâng cao năng lực chuyên môn, từ đó tiến tới nắm bắt cơ hội lớn hơn.", "先 提升 专业 能力 ， 进而 把握 更 大 的 机遇 。", ["提高 专业 能力 ， 进而 抓住 更 大 的 机遇 。"]),
            ("Chúng ta nên gạt bỏ lo ngại và dũng cảm gánh vác trách nhiệm.", "我们 应该 放下 顾虑 ， 勇于 承担 责任 。", ["我们 要 消除 顾虑 ， 勇于 担当 责任 。"]),
        ],
        w=(
            "Viết 4 câu trình bày quan điểm về bản lĩnh tự chủ trước những ngã rẽ cuộc đời (dùng 并非, 致使, 进而, 勇于).",
            "走 自己 选择 的 道路 并非 易事 ， 但 它 赋予 了 人生 真正 的 价值 与 尊严 。 面对 重要 选择 时 ， 如果 一味 被 焦虑 和 顾虑 左右 ， 很 可能 会 致使 我们 错失 珍贵 的 发展 机遇 。 成熟 的 思考 者 会 理性 筛选 信息 、 树立 坚定 立场 ， 勇于 承受 成长 路上 难免 出现 的 挫折 。 只有 敢于 为 自己 的 决策 负责 ， 进而 不断 总结 提升 ， 才 能 真正 做到 我 的 人生 我 做主 。",
        ),
    ),
    dict(
        id=8,
        topic="Hợp tác chiến lược & điều phối",
        core="加以 协助 战略 卓越 切实 协调 统筹 默契 共识 凝聚 引领 带领 合并 效应 实质 配备 借助 辅助",
        vi="Hợp tác đỉnh cao và tầm nhìn chiến lược",
        zh="高效协作与格局",
        goal="Sử dụng chuẩn xác cấu trúc quản trị 加以, nhấn mạnh chân lý hiển nhiên bằng 不言而喻 và vận dụng nhuần nhuyễn ngôn ngữ lãnh đạo 协助 / 战略 / 卓越 / 切实.",
        g=[
            (
                "Cấu trúc điều hành & xử lý trang trọng: 加以",
                "对 / 把 + [Đối tượng] + 加以 + [Động từ hai âm tiết]",
                "Động từ hình thức cực kỳ phổ biến trong văn bản quản trị, chiến lược và phát biểu lãnh đạo ('tiến hành...', 'đem ra...'). Tân ngữ được đưa lên trước (thường dẫn bởi 对/把), sau 加以 nhất thiết là động từ hai âm tiết (加以 协调, 加以 完善, 加以 解决, 加以 推广).",
                [
                    ("对于 跨 部门 协作 中 暴露 的 效率 瓶颈 ， 管理 层 必须 及时 加以 协调 与 解决 。", "Đối với điểm nghẽn hiệu suất bộc lộ trong hợp tác liên phòng ban, ban quản lý nhất thiết phải kịp thời điều phối và giải quyết."),
                    ("这 套 创新 协作 机制 已 初见 成效 ， 值得 我们 在 全 公司 范围 内 加以 推广 。", "Cơ chế hợp tác sáng tạo này đã bước đầu thấy hiệu quả, xứng đáng được chúng ta nhân rộng trên phạm vi toàn công ty."),
                ],
            ),
            (
                "Hiển nhiên không cần nói cũng rõ: 不言而喻",
                "[Sự thật / Giá trị / Tầm quan trọng] + (是) + 不言而喻 + 的",
                "Thành ngữ bậc C2 kinh điển ('không nói cũng tự hiểu', 'hiển nhiên khỏi phải bàn'). Thường làm vị ngữ hoặc định ngữ nhằm khẳng định trọng lượng và tầm ảnh hưởng không thể phủ nhận của một yếu tố chiến lược.",
                [
                    ("在 高度 互联 的 商业 时代 ， 战略 共识 与 团队 默契 的 重要性 不言而喻 。", "Trong kỷ nguyên thương mại kết nối sâu rộng, tầm quan trọng của đồng thuận chiến lược và sự ăn ý đội nhóm là điều hiển nhiên không cần bàn cãi."),
                    ("两 大 核心 部门 合并 资源 后 所 释放 的 协同 效应 不言而喻 。", "Hiệu ứng cộng hưởng được giải phóng sau khi hai bộ phận cốt lõi hợp nhất nguồn lực là điều hiển nhiên thấy rõ."),
                ],
            ),
            (
                "Ngôn ngữ lãnh đạo & thực thi đỉnh cao: 协助 / 战略 / 卓越 / 切实",
                "协助 + [Ai / Bộ phận] | 战略 格局 / 眼光 | 卓越 成就 / 表现 | 切实 可行",
                "协助 là phối hợp hỗ trợ chuyên nghiệp (trang trọng hơn 帮助); 战略 là tầm nhìn và hoạch định chiến lược dài hạn; 卓越 khen trình độ xuất sắc vượt trội; 切实 nhấn mạnh tính thiết thực, sát thực tế, làm được thật chứ không nói suông.",
                [
                    ("领导 者 不仅 要 有 宏阔 的 战略 眼光 ， 更 要 凝聚 人心 ， 带领 团队 创造 卓越 业绩 。", "Người lãnh đạo không chỉ cần tầm nhìn chiến lược rộng lớn, mà còn phải quy tụ lòng người, dẫn dắt tập thể tạo nên thành tích xuất sắc."),
                    ("各 部门 主动 协助 配合 ， 并 制定 切实 可行 的 行动 清单 ， 才能 带来 实质 突破 。", "Các phòng ban chủ động phối hợp hỗ trợ và lập danh mục hành động thiết thực khả thi mới tạo nên bước đột phá thực chất."),
                ],
            ),
        ],
        d=(
            "Tổng giám đốc Trương và Giám đốc Châu họp bàn kế hoạch điều phối hợp nhất giữa khối kinh doanh và khối kỹ thuật cho chiến dịch mở rộng thị trường quý tới.",
            [
                ("张总", "周经理 ， 下 季度 市场 与 研发 两 大 部门 合并 运作 ， 这 次 调整 的 战略 意义 不言而喻 。", "Giám đốc Châu à, quý tới hai khối thị trường và nghiên cứu phát triển sẽ hợp nhất vận hành, ý nghĩa chiến lược của đợt điều chỉnh này là điều hiển nhiên."),
                ("周经理", "确实 如此 。 不过 两 边 工作 节奏 不同 ， 磨合 初期 难免 有 分歧 ， 需要 提前 加以 协调 。", "Quả thật như vậy. Tuy nhiên nhịp độ làm việc hai bên khác nhau, giai đoạn đầu hòa hợp khó tránh có bất đồng, cần chủ động điều phối trước."),
                ("张总", "你 看 得 很 准 。 关键 是 要 先 达成 目标 共识 ， 让 大家 明白 彼此 不 是 竞争 ， 而是 互相 协助 。", "Cậu nhìn rất chuẩn. Chìa khóa là phải đạt đồng thuận mục tiêu trước, để mọi người hiểu hai bên không phải đối thủ cạnh tranh mà là phối hợp hỗ trợ nhau."),
                ("周经理", "我 建议 由 资深 骨干 统筹 配备 跨 组 资源 ， 再 借助 共享 平台 辅助 同步 进度 。", "Tôi đề xuất cử nhân sự nòng cốt dày dặn điều phối phân bổ nguồn lực liên nhóm, đồng thời tận dụng nền tảng dùng chung để hỗ trợ đồng bộ tiến độ."),
                ("张总", "这 项 举措 非常 切实 可行 ！ 只要 信息 透明 、 责任 明确 ， 团队 的 默契 与 凝聚 力 很 快 就 能 形成 。", "Giải pháp này hết sức thiết thực khả thi! Chỉ cần thông tin minh bạch, trách nhiệm rõ ràng, sự ăn ý và sức gắn kết của đội nhóm sẽ nhanh chóng hình thành."),
                ("周经理", "请 您 放心 ， 我 会 全力 引领 团队 落实 细节 ， 确保 这 次 战略 升级 释放 卓越 的 实质 效应 。", "Anh cứ yên tâm, tôi sẽ dốc sức dẫn dắt đội ngũ triển khai sát từng chi tiết, bảo đảm đợt nâng cấp chiến lược này tạo ra hiệu ứng thực chất xuất sắc."),
            ],
        ),
        tf=[
            ("张总 和 周 经理 计划 下 季度 把 市场 与 研发 两 大 部门 合并 运作 。", True, "Tổng giám đốc Trương nêu rõ ngay đầu cuộc họp: 下季度市场与研发两大部门合并运作。"),
            ("周 经理 觉得 两 边 部门 节奏 一致 ， 合并 初期 完全 不 需要 协调 。", False, "Giám đốc Châu chỉ rõ nhịp làm việc hai bên khác nhau, giai đoạn đầu khó tránh bất đồng nên cần điều phối trước."),
        ],
        f=[
            ("对于 客户 提出 的 合理 建议 ， 我们 应当 认真 吸收 并 __ 改进 。", "加以 协助 引领", "加以", "Đối với những góp ý hợp lý từ khách hàng, chúng ta nên nghiêm túc tiếp thu và tiến hành cải tiến.", "Cấu trúc trang trọng 对…加以 + V hai âm tiết."),
            ("高素质 人才 对 科技 企业 长远 发展 的 核心 价值 __ 。", "不言而喻 切实 卓越", "不言而喻", "Giá trị cốt lõi của nhân tài chất lượng cao đối với sự phát triển dài hạn của doanh nghiệp công nghệ là điều hiển nhiên.", "Hiển nhiên không cần nói cũng rõ dùng 不言而喻."),
            ("多亏 了 兄弟 部门 的 倾力 __ ， 我们 才 能 在 截止 日期 前 顺利 交付 。", "协助 战略 合并", "协助", "May nhờ sự hỗ trợ hết mình của phòng ban bạn, chúng tôi mới bàn giao thuận lợi trước hạn chót.", "Phối hợp hỗ trợ chuyên nghiệp là 协助."),
            ("经过 长期 投入 研发 ， 这 支 团队 在 全球 市场 取得 了 __ 的 成就 。", "卓越 切实 统筹", "卓越", "Sau thời gian dài đầu tư nghiên cứu phát triển, đội ngũ này đã đạt được thành tựu xuất sắc trên thị trường toàn cầu.", "Xuất sắc vượt trội là 卓越."),
            ("任何 宏大 的 改革 方案 ， 都 必须 配 以 __ 可行 的 保障 措施 。", "切实 默契 辅助", "切实", "Bất kỳ phương án cải cách lớn lao nào cũng phải đi kèm các biện pháp bảo đảm thiết thực khả thi.", "Thiết thực, sát thực tế là 切实."),
        ],
        o=[
            ("Đối với các vấn đề phát sinh trong hợp tác, chúng ta phải kịp thời giải quyết.", "对于 合作 中 出现 的 问题 ， 我们 必须 及时 加以 解决 。", []),
            ("Tầm quan trọng của sự đồng thuận chiến lược là điều không cần nói cũng rõ.", "战略 共识 的 重要性 不言而喻 。", []),
            ("Các phòng ban chủ động hỗ trợ nhau để tạo nên thành tích xuất sắc.", "各 部门 主动 协助 配合 ， 共同 创造 卓越 成绩 。", []),
            ("Một phương án thiết thực khả thi sẽ mang lại hiệu quả thực chất.", "切实 可行 的 方案 会 带来 实质 效应 。", []),
        ],
        t=[
            ("Bản dự thảo này vẫn cần được chỉnh sửa và hoàn thiện thêm.", "这 份 草案 还 需要 进一步 加以 完善 。", ["这 份 方案 还 需 进一步 加以 修改 与 完善 。"]),
            ("Giá trị của niềm tin trong hợp tác lâu dài là điều hiển nhiên.", "在 长期 合作 中 ， 信任 的 价值 不言而喻 。", ["信任 对 长期 合作 的 价值 不言而喻 。"]),
            ("Cảm ơn anh đã điều phối nguồn lực và hỗ trợ chúng tôi hoàn thành dự án.", "感谢 您 统筹 资源 并 协助 我们 完成 项目 。", ["谢谢 您 协调 资源 ， 协助 我们 完成 了 这 个 项目 。"]),
            ("Lãnh đạo có tầm nhìn chiến lược luôn đặt ra mục tiêu thiết thực.", "具有 战略 眼光 的 领导 总是 制定 切实 的 目标 。", ["有 战略 格局 的 领导 者 总是 提出 切实 可行 的 目标 。"]),
        ],
        w=(
            "Viết 4 câu bàn về bí quyết tạo nên sự hợp tác hiệu quả cao và tầm nhìn chiến lược trong một tổ chức (dùng 加以, 不言而喻, 战略, 切实).",
            "在 瞬息万变 的 商业 竞争 中 ， 高效 协作 与 宏阔 格局 的 价值 不言而喻 。 优秀 的 团队 不仅 拥有 清晰 的 战略 共识 ， 更 懂得 主动 协助 彼此 、 凝聚 整体 合力 。 面对 跨 部门 运作 中 难免 出现 的 分歧 ， 管理 者 应 及时 加以 协调 与 统筹 ， 合理 配备 核心 资源 。 唯有 将 远大 目标 拆解 为 切实 可行 的 行动 步骤 ， 组织 才 能 持续 创造 卓越 的 实质 成效 。",
        ),
    ),
    dict(
        id=9,
        topic="Sản phẩm, trải nghiệm & dịch vụ",
        core="以免 未免 不免 性能 模式 需求 反馈 体验 创新 品质 畅销 优先 体系 模拟 特性 弹性 优化 性价比",
        vi="Thương mại tương lai và trải nghiệm khách hàng",
        zh="未来商业与体验",
        goal="Diễn đạt mục đích phòng ngừa rủi ro bằng 以免, phân biệt chuẩn xác cặp từ HSK 6 kinh điển 未免 vs. 不免 và phân tích mô hình kinh doanh hiện đại qua 性能 / 模式 / 需求 / 反馈.",
        g=[
            (
                "Phòng ngừa rủi ro chặt chẽ: 以免",
                "[Hành động phòng bị / Lưu ý], 以免 + [Hệ quả bất lợi cần tránh]",
                "Liên từ trang trọng nghĩa là 'để tránh...', 'kẻo...'. Vế trước đưa ra biện pháp chủ động hoặc khuyến nghị, vế sau nêu rõ hậu quả xấu cần ngăn chặn — cực kỳ đắt giá trong quy trình sản phẩm, chăm sóc khách hàng và điều hành.",
                [
                    ("新 产品 上市 前 必须 经过 多 轮 模拟 测试 ， 以免 性能 漏洞 影响 客户 体验 。", "Trước khi ra mắt sản phẩm mới nhất thiết phải qua nhiều vòng thử nghiệm mô phỏng, để tránh lỗ hổng hiệu năng ảnh hưởng trải nghiệm khách hàng."),
                    ("售后 团队 应 建立 快速 响应 体系 ， 以免 用户 负面 反馈 发酵 成 品牌 危机 。", "Đội ngũ hậu mãi nên xây dựng hệ thống phản hồi nhanh, kẻo phản hồi tiêu cực của người dùng lan rộng thành khủng hoảng thương hiệu."),
                ],
            ),
            (
                "Phân biệt cặp phó từ kinh điển HSK 6: 未免 vs. 不免",
                "未免 + (太/有点儿/过于) + [Đánh giá chê nhẹ] | 不免 + [Cảm xúc / Tình trạng khách quan khó tránh]",
                "Cặp từ dễ nhầm bậc nhất HSK 6! 未免 thể hiện thái độ chủ quan rằng điều gì đó 'có phần hơi quá đáng, chưa thỏa đáng' (thường đi với 太, 有点儿, 过于); còn 不免 mang nghĩa khách quan 'khó tránh khỏi' một tâm trạng hay kết quả tự nhiên (gần với 难免).",
                [
                    ("只 追求 短期 销量 而 忽视 长期 品质 与 服务 ， 这 种 商业 模式 未免 太 短视 了 。", "Chỉ chạy theo doanh số ngắn hạn mà xem nhẹ chất lượng và dịch vụ lâu dài, mô hình kinh doanh kiểu này có phần quá thiển cận rồi."),
                    ("初次 尝试 订阅 制 服务 时 ， 传统 消费 者 心里 不免 会 产生 一些 观望 与 疑虑 。", "Lần đầu trải nghiệm mô hình dịch vụ thuê bao, trong lòng người tiêu dùng truyền thống khó tránh khỏi nảy sinh chút dè chừng và nghi ngại."),
                ],
            ),
            (
                "Bốn trụ cột thương mại tương lai: 性能 / 模式 / 需求 / 反馈",
                "升级 产品 性能 | 创新 商业 模式 | 洞察 真实 需求 | 闭环 落实 反馈",
                "性能 là hiệu năng, tính năng vận hành; 模式 là mô hình kinh doanh/dịch vụ; 需求 là nhu cầu thực chất của thị trường; 反馈 là thông tin phản hồi từ khách hàng làm kim chỉ nam cho mọi vòng tối ưu sản phẩm.",
                [
                    ("卓越 的 产品 性能 与 高 性价比 是 畅销 基础 ， 而 贴近 真实 需求 才 是 创新 灵魂 。", "Hiệu năng sản phẩm vượt trội và tỉ lệ hiệu năng/giá tốt là nền tảng bán chạy, còn bám sát nhu cầu thực tế mới là linh hồn của đổi mới."),
                    ("企业 优先 倾听 客户 反馈 并 持续 优化 服务 模式 ， 才 能 在 竞争 中 保持 弹性 优势 。", "Doanh nghiệp ưu tiên lắng nghe phản hồi khách hàng và liên tục tối ưu mô hình dịch vụ mới giữ được lợi thế linh hoạt trong cạnh tranh."),
                ],
            ),
        ],
        d=(
            "Giám đốc Lý và Tiểu Nguyệt phân tích báo cáo phản hồi khách hàng quý vừa qua để nâng cấp trải nghiệm dịch vụ và mô hình bán lẻ thế hệ mới.",
            [
                ("李经理", "小月 ， 上 季度 新款 智能 家电 虽然 性能 优异 、 性价比 也 高 ， 可 复购 率 增长 还是 低于 预期 。", "Tiểu Nguyệt à, quý trước dòng gia dụng thông minh mới tuy hiệu năng vượt trội, hiệu năng/giá cũng tốt, nhưng tỷ lệ mua lại tăng vẫn thấp hơn kỳ vọng."),
                ("小月", "我 仔细 梳理 了 客户 反馈 。 很 多 用户 觉得 线下 体验 环节 太 复杂 ， 预约 等待 时间 未免 太 长 了 。", "Em đã rà soát kỹ phản hồi của khách hàng. Nhiều người dùng thấy khâu trải nghiệm trực tiếp phức tạp quá, thời gian hẹn chờ đợi có phần quá lâu."),
                ("李经理", "难怪 消费 者 不免 会 感到 失望 。 未来 商业 拼 的 不 只 是 硬件 特性 ， 更 是 全 流程 的 消费 体验 。", "Thảo nào người tiêu dùng khó tránh khỏi cảm thấy thất vọng. Thương mại tương lai cạnh tranh không chỉ ở tính năng phần cứng, mà ở trải nghiệm tiêu dùng toàn trình."),
                ("小月", "对 ！ 我 建议 优化 服务 模式 ， 优先 推出 线上 模拟 选配 加 上门 极速 试用 的 弹性 方案 。", "Đúng ạ! Em đề xuất tối ưu mô hình dịch vụ, ưu tiên ra mắt gói linh hoạt kết hợp chọn cấu hình mô phỏng trực tuyến và dùng thử siêu tốc tận nhà."),
                ("李经理", "这 个 创新 思路 非常 贴合 年轻 群体 的 真实 需求 ！ 不过 试点 阶段 要 严控 流程 品质 ， 以免 影响 口碑 。", "Hướng đổi mới này cực kỳ khớp với nhu cầu thực tế của nhóm khách trẻ! Tuy nhiên giai đoạn thí điểm phải kiểm soát chặt chất lượng quy trình, kẻo ảnh hưởng uy tín."),
                ("小月", "放心 吧 ， 我们 会 建立 实时 反馈 体系 ， 边 运行 边 完善 ， 争取 让 这 套 模式 成为 畅销 典范 。", "Anh yên tâm, bên em sẽ xây dựng hệ thống phản hồi theo thời gian thực, vừa vận hành vừa hoàn thiện liên tục, phấn đấu đưa mô hình này thành hình mẫu bán chạy."),
            ],
        ),
        tf=[
            ("新款 智能 家电 复购 率 低于 预期 的 主要 原因 是 产品 性能 太 差 。", False, "Sản phẩm có hiệu năng vượt trội và giá hợp lý; nguyên nhân chính là khâu trải nghiệm trực tiếp rườm rà và thời gian chờ quá lâu."),
            ("小月 提议 结合 线上 模拟 选配 与 上门 试用 来 优化 服务 模式 。", True, "Tiểu Nguyệt đề xuất rõ: 优先推出线上模拟选配加上门极速试用的弹性方案。"),
        ],
        f=[
            ("请 在 发货 前 再次 核对 产品 品质 与 包装 ， __ 运输 途中 出现 损坏 。", "以免 未免 不免", "以免", "Vui lòng kiểm tra lại chất lượng sản phẩm và đóng gói trước khi giao, để tránh hư hại trên đường vận chuyển.", "Phòng ngừa rủi ro bất lợi dùng 以免."),
            ("仅 凭 一 次 测试 就 否定 整个 创新 方案 ， 这 样 下 结论 __ 太 片面 了 。", "未免 不免 以免", "未免", "Chỉ dựa vào một lần thử nghiệm mà phủ định cả phương án đổi mới, kết luận như vậy có phần quá phiến diện rồi.", "Đánh giá chủ quan 'có phần quá đáng' đi kèm 太 dùng 未免."),
            ("面对 如此 激烈 的 行业 转型 ， 传统 厂商 心里 __ 会 感到 一定 压力 。", "不免 未免 以免", "不免", "Trước làn sóng chuyển đổi ngành quyết liệt như thế, trong lòng các hãng truyền thống khó tránh khỏi cảm thấy áp lực nhất định.", "Tâm lý/tình trạng tự nhiên khó tránh khỏi dùng 不免."),
            ("这 款 升级 版 芯片 不仅 功耗 更 低 ， 综合 __ 还 提升 了 百分之三十 。", "性能 模式 需求", "性能", "Con chip phiên bản nâng cấp này không chỉ tiêu thụ điện thấp hơn mà hiệu năng tổng thể còn tăng thêm 30%.", "Hiệu năng, tính năng kỹ thuật của sản phẩm là 性能."),
            ("认真 收集 并 快速 落实 用户 __ ， 是 持续 提升 服务 体验 的 关键 。", "反馈 特性 弹性", "反馈", "Thu thập nghiêm túc và nhanh chóng hiện thực hóa phản hồi người dùng là chìa khóa liên tục nâng tầm trải nghiệm dịch vụ.", "Thông tin phản hồi từ khách hàng là 反馈."),
        ],
        o=[
            ("Hãy kiểm tra kỹ hiệu năng sản phẩm để tránh ảnh hưởng trải nghiệm người dùng.", "请 仔细 检测 产品 性能 ， 以免 影响 用户 体验 。", []),
            ("Chỉ chú trọng giá rẻ mà bỏ qua chất lượng thì có phần quá thiển cận.", "只 看重 低价 而 忽视 品质 ， 未免 太 短视 了 。", []),
            ("Lần đầu đổi sang mô hình mới, nhân viên khó tránh khỏi hơi bỡ ngỡ.", "初次 转向 新 模式 ， 员工 心里 不免 有点儿 不 适应 。", []),
            ("Đổi mới thực sự bắt nguồn từ việc thấu hiểu nhu cầu và phản hồi khách hàng.", "真正 的 创新 源于 理解 客户 的 需求 与 反馈 。", ["真正 的 创新 来自 理解 客户 的 需求 和 反馈 。"]),
        ],
        t=[
            ("Chúng ta phải chuẩn bị phương án dự phòng để tránh xảy ra sự cố.", "我们 必须 准备 备用 方案 ， 以免 发生 意外 。", ["我们 要 提前 准备 预案 ， 以免 出现 事故 。"]),
            ("Mức giá này đối với khách hàng phổ thông có phần hơi cao quá.", "这 个 价格 对 普通 客户 来 说 未免 太 高 了 。", ["这 个 定价 对 普通 消费 者 而言 未免 有点儿 高 。"]),
            ("Nghe tin đối tác đột ngột hủy hẹn, ai cũng khó tránh khỏi hụt hẫng.", "听说 伙伴 突然 取消 预约 ， 大家 心里 都 不免 有些 失落 。", ["听到 客户 突然 取消 见面 ， 大家 不免 感到 遗憾 。"]),
            ("Chỉ có không ngừng tối ưu mô hình dịch vụ mới đáp ứng được nhu cầu thị trường.", "只有 不断 优化 服务 模式 ， 才能 满足 市场 需求 。", ["唯有 持续 优化 服务 模式 ， 才 能 满足 市场 的 需求 。"]),
        ],
        w=(
            "Viết 4 câu phân tích yếu tố cốt lõi giúp doanh nghiệp thành công trong nền thương mại trải nghiệm tương lai (dùng 以免, 未免, 性能, 反馈).",
            "在 未来 商业 竞争 中 ， 若 企业 仍 只 靠 低价 推销 而 忽视 体验 ， 这 种 模式 未免 太 容易 被 淘汰 了 。 优异 的 产品 性能 与 稳定 品质 固然 是 畅销 基石 ， 但 敏锐 捕捉 用户 真实 需求 才 是 创新 突破 口 。 品牌 应当 优先 建立 弹性 高效 的 客户 反馈 体系 ， 及时 优化 每 一 个 服务 细节 ， 以免 细微 疏漏 损害 长期 信任 。 当 产品 特性 与 贴心 体验 深度 融合 时 ， 商业 价值 自然 会 持久 增长 。",
        ),
    ),
    dict(
        id=10,
        topic="Dữ liệu lớn, dự báo & chủ động",
        core="大大 被动 主动 预测 隐患 挽救 依赖 大数据 智能 监测 检测 人工智能 概率 防范 隐私 精确 预料 推测",
        vi="Thời đại dữ liệu lớn và quyết định thông minh",
        zh="大数据与智能决策",
        goal="Nhấn mạnh bước nhảy vọt về hiệu quả bằng 大大, làm chủ tư duy chiến lược 变被动为主动 và vận dụng chuẩn xác 预测 / 隐患 / 挽救 / 依赖 trong kỷ nguyên dữ liệu lớn và AI.",
        g=[
            (
                "Nhấn mạnh bước nhảy vọt về mức độ: 大大",
                "Chủ ngữ + 大大 + [Động từ chỉ sự tăng/giảm, cải thiện mạnh]",
                "Phó từ biểu thị mức độ thay đổi vượt bậc ('gấp nhiều lần, tăng mạnh / giảm mạnh'). Rất hay kết hợp với các động từ đo lường hiệu quả và bước tiến công nghệ: 大大 提高, 大大 降低, 大大 缩短, 大大 增强, 大大 超出.",
                [
                    ("引入 大数据 与 人工智能 分析 系统 后 ， 企业 决策 的 精确 度 大大 提高 了 。", "Sau khi đưa hệ thống phân tích dữ liệu lớn và trí tuệ nhân tạo vào vận hành, độ chính xác của quyết định doanh nghiệp đã nâng cao vượt bậc."),
                    ("实时 智能 监测 平台 能够 提前 发出 警告 ， 从而 大大 降低 意外 故障 的 概率 。", "Nền tảng giám sát thông minh thời gian thực có thể phát cảnh báo sớm, từ đó giảm mạnh xác suất xảy ra sự cố bất ngờ."),
                ],
            ),
            (
                "Tư duy chuyển hóa thế cục: 变被动为主动",
                "变 + A + 为 + B  →  变 被动 为 主动 (biàn bèidòng wéi zhǔdòng)",
                "Khuôn cấu trúc văn ngôn kết hợp hiện đại cực kỳ sắc bén: `变 A 为 B` ('biến A thành B', chữ 为 đọc thanh 2 là wéi). Cụm `变 被动 为 主动` ('chuyển thế bị động sang chủ động') diễn tả năng lực dẫn dắt cuộc chơi nhờ dự báo sớm thay vì chạy theo xử lý hậu quả.",
                [
                    ("借助 科学 的 需求 预测 模型 ， 我们 终于 在 供应链 管理 中 变 被动 为 主动 。", "Nhờ mô hình dự báo nhu cầu khoa học, chúng tôi cuối cùng đã chuyển từ thế bị động sang chủ động trong quản trị chuỗi cung ứng."),
                    ("提前 排查 潜在 风险 并 制定 预案 ， 才能 让 企业 在 突发 危机 里 变 被动 为 主动 。", "Rà soát trước rủi ro tiềm ẩn và lập phương án dự phòng mới giúp doanh nghiệp chuyển bị động thành chủ động khi khủng hoảng bất ngờ ập tới."),
                ],
            ),
            (
                "Bốn từ khóa quản trị rủi ro thông minh: 预测 / 隐患 / 挽救 / 依赖",
                "精确 预测 + [Xu hướng / Rủi ro] | 排查 / 消除 隐患 | 挽救 + [Tổn thất / Cục diện] | 盲目 / 过度 依赖",
                "预测 là dự báo dựa trên số liệu và quy luật; 隐患 là mối nguy tiềm ẩn chưa bộc lộ ra ngoài; 挽救 là cứu vãn tình thế nguy cấp hoặc giảm thiểu tổn thất lớn; 依赖 là sự lệ thuộc (lãnh đạo tỉnh táo luôn dùng công nghệ hỗ trợ chứ không 依赖 mù quáng).",
                [
                    ("智能 检测 系统 能 准确 预测 设备 老化 、 提前 锁定 安全 隐患 ， 及时 挽救 巨大 损失 。", "Hệ thống kiểm tra thông minh có thể dự báo chuẩn xác tình trạng lão hóa thiết bị, khóa định trước mối nguy an toàn và kịp thời cứu vãn tổn thất khổng lồ."),
                    ("大数据 固然 威力 惊人 ， 但 决策 者 绝 不 能 过度 依赖 算法 ， 更 必须 严守 用户 隐私 底线 。", "Dữ liệu lớn đành rằng uy lực đáng kinh ngạc, nhưng người ra quyết định tuyệt đối không thể lệ thuộc quá mức vào thuật toán, lại càng phải giữ chặt lằn ranh quyền riêng tư người dùng."),
                ],
            ),
        ],
        d=(
            "Tại trung tâm điều hành số, Tổng giám đốc Trương và A Nam đánh giá hiệu quả giai đoạn đầu của hệ thống dữ liệu lớn và AI cảnh báo sớm rủi ro chuỗi cung ứng.",
            [
                ("张总", "阿南 ， 新 上线 的 大数据 监测 平台 运行 一 个 月 了 ， 整体 效果 比 我 预料 的 还 要 出色 。", "A Nam à, nền tảng giám sát dữ liệu lớn mới vận hành được một tháng rồi, hiệu quả tổng thể còn xuất sắc hơn cả tôi dự liệu."),
                ("阿南", "是 的 ， 张总 ！ 通过 人工智能 精确 预测 区域 销量 与 物流 波动 ， 我们 的 库存 周转 效率 大大 提高 了 。", "Vâng ạ, Tổng giám đốc Trương! Nhờ trí tuệ nhân tạo dự báo chính xác lượng bán theo vùng và biến động vận chuyển, hiệu suất xoay vòng tồn kho của ta đã tăng vọt."),
                ("张总", "最 让 我 欣慰 的 是 ， 上周 系统 提前 三 天 检测 出 合作 工厂 的 产能 隐患 ， 及时 挽救 了 一 笔 重要 订单 。", "Điều khiến tôi yên tâm nhất là tuần trước hệ thống phát hiện trước ba ngày mối nguy ẩn về năng lực sản xuất của nhà máy đối tác, kịp thời cứu vãn một đơn hàng quan trọng."),
                ("阿南", "这 正 是 数字化 转型 的 核心 价值 ： 从 事后 补救 转向 事前 防范 ， 彻底 变 被动 为 主动 。", "Đó chính là giá trị cốt lõi của chuyển đổi số: chuyển từ khắc phục hậu quả sau sự cố sang phòng ngừa từ trước, hoàn toàn chuyển thế bị động sang chủ động."),
                ("张总", "不过 我们 也 要 保持 清醒 ： 既 不 能 过度 依赖 数据 推测 而 忽略 现场 调研 ， 也 必须 严格 保护 客户 隐私 。", "Tuy nhiên chúng ta cũng phải giữ đầu óc tỉnh táo: vừa không được quá lệ thuộc vào suy đoán dữ liệu mà bỏ qua khảo sát thực địa, vừa phải bảo vệ nghiêm ngặt quyền riêng tư khách hàng."),
                ("阿南", "明白 ！ 技术 是 辅助 工具 ， 只有 把 科学 算法 与 人类 智慧 结合 起来 ， 才 能 做出 最 稳健 的 智能 决策 。", "Em rõ rồi ạ! Công nghệ là công cụ hỗ trợ, chỉ khi kết hợp thuật toán khoa học với trí tuệ con người mới đưa ra được những quyết định thông minh vững vàng nhất."),
            ],
        ),
        tf=[
            ("新 上线 的 大数据 监测 平台 提前 发现 了 产能 隐患 ， 及时 挽救 了 重要 订单 。", True, "Tổng giám đốc Trương khẳng định hệ thống phát hiện trước ba ngày mối nguy năng lực sản xuất và cứu vãn đơn hàng quan trọng."),
            ("张总 认为 有 了 人工智能 之后 ， 企业 完全 可以 依赖 算法 ， 不必 再 做 现场 调研 。", False, "Tổng giám đốc Trương nhắc nhở phải tỉnh táo, không được lệ thuộc quá mức vào suy đoán dữ liệu mà bỏ qua khảo sát thực địa."),
        ],
        f=[
            ("采用 全新 智能 物流 方案 之后 ， 跨 城市 配送 时间 __ 缩短 了 。", "大大 被动 依赖", "大大", "Sau khi áp dụng phương án logistics thông minh hoàn toàn mới, thời gian giao hàng liên thành phố đã rút ngắn vượt bậc.", "Nhấn mạnh mức độ thay đổi tăng/giảm mạnh dùng 大大."),
            ("掌握 了 核心 技术 与 市场 规律 ， 企业 才 能 在 竞争 中 变 __ 为 主动 。", "被动 隐患 概率", "被动", "Nắm vững công nghệ lõi và quy luật thị trường thì doanh nghiệp mới chuyển từ thế bị động sang chủ động trong cạnh tranh.", "Cấu trúc chiến lược 变 被动 为 主动."),
            ("气象 部门 利用 超级 计算机 精确 __ 了 台风 登陆 的 路线 与 时间 。", "预测 挽救 依赖", "预测", "Cơ quan khí tượng sử dụng siêu máy tính dự báo chính xác đường đi và thời điểm bão đổ bộ.", "Dự báo khoa học xu hướng, sự kiện dùng 预测."),
            ("定期 开展 消防 安全 检查 ， 目的 是 把 各种 潜在 __ 消灭 在 萌芽 状态 。", "隐患 隐私 概率", "隐患", "Định kỳ kiểm tra an toàn phòng cháy chữa cháy nhằm loại bỏ mọi mối nguy tiềm ẩn ngay từ khi mới manh nha.", "Mối nguy hiểm tiềm ẩn chưa bộc lộ là 隐患."),
            ("医生 团队 争分夺秒 实施 抢救 ， 终于 从 死神 手中 __ 了 患者 的 生命 。", "挽救 预测 监测", "挽救", "Đội ngũ bác sĩ chạy đua từng giây cấp cứu, cuối cùng đã giành lại mạng sống của bệnh nhân từ tay tử thần.", "Cứu vãn mạng sống, tình thế nguy cấp là 挽救."),
        ],
        o=[
            ("Công nghệ AI đã nâng cao vượt bậc hiệu suất phân tích dữ liệu.", "人工智能 技术 大大 提高 了 数据 分析 的 效率 。", []),
            ("Nhờ cảnh báo sớm rủi ro, chúng tôi đã chuyển thế bị động sang chủ động.", "借助 风险 预警 机制 ， 我们 成功 变 被动 为 主动 。", ["凭借 提前 防范 ， 我们 成功 变 被动 为 主动 。"]),
            ("Phát hiện sớm mối nguy tiềm ẩn có thể kịp thời cứu vãn tổn thất lớn.", "提前 发现 隐患 能够 及时 挽救 巨大 损失 。", []),
            ("Chúng ta phải tận dụng dữ liệu lớn nhưng không được lệ thuộc mù quáng vào nó.", "我们 要 善用 大数据 ， 但 不 能 盲目 依赖 它 。", []),
        ],
        t=[
            ("Hệ thống mới giúp giảm mạnh chi phí vận hành của công ty.", "新 系统 大大 降低 了 公司 的 运营 成本 。", ["这 套 新 系统 让 公司 的 运营 成本 大大 降低 了 。"]),
            ("Chủ động dự báo rủi ro sẽ giúp bạn chuyển từ bị động sang chủ động.", "主动 预测 风险 会 帮 你 变 被动 为 主动 。", ["提前 预测 风险 能 让 你 变 被动 为 主动 。"]),
            ("Đừng quá phụ thuộc vào trí tuệ nhân tạo mà đánh mất tư duy độc lập.", "不要 过度 依赖 人工智能 而 失去 独立 思考 。", ["千万 别 过度 依赖 人工智能 而 放弃 独立 判断 。"]),
            ("Trong kỷ nguyên dữ liệu lớn, bảo vệ quyền riêng tư cá nhân vô cùng quan trọng.", "在 大数据 时代 ， 保护 个人 隐私 至关重要 。", ["大数据 时代 ， 保护 个人 隐私 非常 重要 。"]),
        ],
        w=(
            "Viết 4 câu trình bày suy nghĩ của bạn về vai trò và giới hạn của dữ liệu lớn trong việc ra quyết định thông minh (dùng 大大, 变被动为主动, 隐患, 依赖).",
            "在 大数据 与 人工智能 蓬勃 发展 的 今天 ， 精确 的 监测 与 预测 技术 大大 提升 了 社会 运行 效率 。 借助 科学 算法 提前 识别 潜在 隐患 ， 不仅 能 及时 防范 风险 、 挽救 损失 ， 更 能 让 组织 彻底 变 被动 为 主动 。 然而 ， 数据 只是 辅助 决策 的 理性 依据 ， 我们 绝 不 能 因 过度 依赖 技术 而 丧失 独立 判断 力 。 只有 在 严守 隐私 安全 与 伦理 底线 的 前提 下 善用 智能 工具 ， 科技 才 能 真正 造福 人类 。",
        ),
    ),
]
