# Bài học HSK 5, do Gemini soạn. Dựng bằng build456.py

LESSONS_1_10 = [
    dict(
        id=1,
        topic="Tình cảm & giao tiếp tinh tế",
        core="细节 如何 居然 抱怨 靠 珍惜 情感 体会 表达 矛盾 真诚 陪伴 忽视 敏感 情绪 温柔",
        vi="Quan tâm từ điều nhỏ",
        zh="小事里的关心",
        goal="Phân biệt tinh tế 如何 vs. 怎么, diễn đạt sự bất ngờ bằng 居然 và sử dụng chuẩn 抱怨 / (不)耐烦 / 靠 khi trò chuyện sâu về tình cảm, sự thấu hiểu trong đời sống.",
        g=[
            (
                "Phân biệt sắc thái: 如何 vs. 怎么",
                "如何 + Động từ (trang trọng, hỏi cách thức) | 怎么 + Động từ (khẩu ngữ, hỏi cách thức & nguyên nhân)",
                "Cả hai đều hỏi 'làm thế nào', nhưng 如何 trang trọng hơn, hay dùng trong văn viết, chia sẻ quan điểm hay lời khuyên; còn 怎么 dùng rộng rãi trong khẩu ngữ và có thể hỏi nguyên nhân ('sao lại...'), điều mà 如何 không làm được.",
                [
                    ("我们 应该 学会 如何 表达 自己 的 情感 。", "Chúng ta nên học cách bày tỏ tình cảm của chính mình."),
                    ("这 件 事 怎么 会 变成 这样 ， 我 也 没 想到 。", "Chuyện này sao lại thành ra thế này, tôi cũng không ngờ tới."),
                ],
            ),
            (
                "Bất ngờ vượt ngoài dự đoán: 居然",
                "Chủ ngữ + 居然 + Động từ / Tính từ",
                "Phó từ biểu thị sự kinh ngạc mạnh mẽ ('vậy mà lại...', 'không ngờ lại...'), nhấn mạnh kết quả trái ngược hoàn toàn với điều người nói kỳ vọng. Dùng trong cả lời khen bất ngờ lẫn lời trách nhẹ nhàng.",
                [
                    ("平时 那么 细心 的 人 ， 今天 居然 忘 了 结婚 纪念日 。", "Người bình thường chu đáo như thế, hôm nay vậy mà lại quên ngày kỷ niệm cưới."),
                    ("吵架 以后 ， 他 居然 主动 写 了 一 封 真诚 的 道歉 信 。", "Sau khi cãi nhau, anh ấy không ngờ lại chủ động viết một bức thư xin lỗi chân thành."),
                ],
            ),
            (
                "Từ khóa giao tiếp tình cảm: 抱怨 / 耐烦 / 靠",
                "抱怨 + [Điều bất mãn] | 对…(不)耐烦 | 靠 + [Chỗ dựa / Yếu tố quyết định]",
                "抱怨 là oán trách, phàn nàn; 耐烦 (kiên nhẫn, chịu khó) rất hay xuất hiện ở dạng phủ định 不耐烦 (mất kiên nhẫn, cáu gắt); 靠 diễn tả sự dựa dẫm hoặc yếu tố cốt lõi giúp mối quan hệ bền lâu.",
                [
                    ("遇到 矛盾 时 ， 与其 互相 抱怨 ， 不如 冷静 下来 好好 沟通 。", "Khi gặp mâu thuẫn, thay vì oán trách lẫn nhau, chi bằng bình tĩnh lại để trò chuyện tử tế."),
                    ("长久 的 感情 靠 的 是 真诚 与 理解 ， 千万 别 对 亲人 不耐烦 。", "Tình cảm bền lâu dựa vào sự chân thành và thấu hiểu, tuyệt đối đừng mất kiên nhẫn với người thân."),
                ],
            ),
        ],
        d=(
            "Sau giờ làm, A Nam và Tiểu Nguyệt ngồi quán cà phê trò chuyện về việc giữ gìn sự tinh tế trong tình cảm gia đình.",
            [
                ("阿南", "小月 ， 你 结婚 五 年 了 ， 你们 夫妻 之间 是 如何 保持 感情 新鲜 的 ？", "Tiểu Nguyệt, bạn kết hôn năm năm rồi, hai vợ chồng bạn làm thế nào để giữ tình cảm luôn tươi mới thế?"),
                ("小月", "其实 感情 靠 的 不 是 贵重 的 礼物 ， 而 是 生活 里 的 小 细节 。", "Thật ra tình cảm không dựa vào những món quà đắt tiền, mà dựa vào những chi tiết nhỏ trong đời sống."),
                ("阿南", "说 得 太 对 了 ！ 上周 我 感冒 发烧 ， 妻子 居然 凌晨 三 点 起来 给 我 煮 粥 。", "Nói quá đúng luôn! Tuần trước mình bị cảm sốt, vợ mình vậy mà lại dậy lúc 3 giờ sáng nấu cháo cho mình."),
                ("小月", "真 让 人 感动 ！ 可 很 多 人 在 一起 久 了 ， 容易 忽视 对方 的 感受 ， 经常 互相 抱怨 。", "Cảm động thật đấy! Thế nhưng nhiều người ở bên nhau lâu rồi rất dễ xem nhẹ cảm xúc của đối phương, hay oán trách lẫn nhau."),
                ("阿南", "没错 ， 以前 我 工作 压力 大 的 时候 ， 也 会 对 家人 不耐烦 ， 后来 特别 后悔 。", "Đúng vậy, trước đây lúc áp lực công việc lớn, mình cũng từng mất kiên nhẫn với người nhà, sau đó thấy vô cùng hối hận."),
                ("小月", "只要 懂得 珍惜 和 体会 彼此 的 辛苦 ， 多 一点儿 温柔 与 陪伴 ， 矛盾 自然 就 少 了 。", "Chỉ cần biết trân trọng và thấu hiểu nỗi vất vả của nhau, thêm chút dịu dàng và đồng hành, mâu thuẫn tự nhiên sẽ ít đi thôi."),
            ],
        ),
        tf=[
            ("小月 认为 维持 感情 主要 靠 贵重 的 礼物 。", False, "Tiểu Nguyệt nói tình cảm không dựa vào quà đắt tiền mà dựa vào chi tiết nhỏ: 感情靠的不是贵重的礼物，而是生活里的小细节。"),
            ("阿南 感冒 的 时候 ， 他 的 妻子 凌晨 起来 给 他 煮 粥 。", True, "A Nam kể rõ: 上周我感冒发烧，妻子居然凌晨三点起来给我煮粥。"),
        ],
        f=[
            ("我们 应该 学会 __ 面对 生活 中 的 矛盾 。", "如何 居然 情绪", "如何", "Chúng ta nên học cách đối mặt với mâu thuẫn trong cuộc sống như thế nào.", "Hỏi cách thức một cách trang trọng sau 学会 dùng 如何."),
            ("这么 简单 的 问题 ， 他 __ 想 了 半天 也 没 明白 。", "居然 珍惜 细节", "居然", "Vấn đề đơn giản thế mà anh ấy lại nghĩ mãi không hiểu.", "Diễn tả sự bất ngờ trái dự đoán dùng 居然."),
            ("遇到 困难 时 光 __ 没有 用 ， 关键 是 找到 解决 办法 。", "抱怨 陪伴 温柔", "抱怨", "Gặp khó khăn chỉ phàn nàn không có ích, quan trọng là tìm cách giải quyết.", "Phàn nàn, oán trách là 抱怨."),
            ("妈妈 多 问 了 两 句 ， 他 就 显得 很 __ 。", "不耐烦 真诚 敏感", "不耐烦", "Mẹ mới hỏi thêm hai câu mà anh ấy đã tỏ vẻ rất mất kiên nhẫn.", "Mất kiên nhẫn là 不耐烦."),
            ("真正 的 幸福 __ 的 是 两 个 人 互相 理解 与 支持 。", "靠 忽视 表达", "靠", "Hạnh phúc đích thực dựa vào sự thấu hiểu và ủng hộ lẫn nhau của hai người.", "Dựa vào yếu tố cốt lõi dùng 靠."),
        ],
        o=[
            ("Anh ấy vậy mà lại quên ngày sinh nhật của tôi.", "他 居然 忘 了 我 的 生日 。", ["我 的 生日 他 居然 忘 了 。"]),
            ("Chúng ta phải học cách bày tỏ cảm xúc của mình.", "我们 要 学会 如何 表达 自己 的 情绪 。", []),
            ("Tình cảm bền lâu dựa vào sự trân trọng và thấu hiểu.", "长久 的 感情 靠 的 是 珍惜 与 理解 。", ["长久 的 感情 靠 的 是 理解 与 珍惜 。"]),
            ("Đừng lúc nào cũng phàn nàn với người thân.", "别 总是 对 亲人 抱怨 。", ["对 亲人 别 总是 抱怨 。"]),
        ],
        t=[
            ("Anh ấy không ngờ lại nhớ chi tiết nhỏ đó.", "他 居然 记得 那个 小 细节 。", ["他 居然 还 记得 那个 小 细节 。"]),
            ("Bạn biết cách chăm sóc cảm xúc của người khác không?", "你 知道 如何 照顾 别人 的 情绪 吗 ？", ["你 知道 怎么 照顾 别人 的 感受 吗 ？"]),
            ("Đừng mất kiên nhẫn với cha mẹ.", "不要 对 父母 不耐烦 。", ["别 对 父母 不耐烦 。"]),
            ("Thay vì oán trách, chúng ta nên chân thành trò chuyện.", "与其 抱怨 ， 我们 应该 真诚 沟通 。", ["与其 抱怨 ， 不如 真诚 地 沟通 。"]),
        ],
        w=(
            "Viết 4 câu chia sẻ quan điểm của bạn về vai trò của những chi tiết nhỏ trong tình cảm gia đình hoặc bạn bè (dùng 如何, 居然, 靠, 珍惜).",
            "在 日常 生活 中 ， 爱 往往 藏 在 许多 普通 的 细节 里 。 真正 深厚 的 感情 不 靠 表面 的 承诺 ， 而 靠 真诚 的 陪伴 与 理解 。 有 时候 一 句 温柔 的 关心 ， 居然 能 立刻 解决 积累 很 久 的 矛盾 。 因此 ， 我们 要 学会 如何 珍惜 身边 的 每 一 位 亲人 。",
        ),
    ),
    dict(
        id=2,
        topic="Gia đình & sự chu đáo",
        core="悄悄 偷偷 立刻 坚决 温暖 坦率 周到 亲情 亲人 亲切 在乎 家务 平安 万一 公寓 卧室",
        vi="Thăm bố mẹ",
        zh="常回去看看父母",
        goal="Phân biệt tinh tế 悄悄 vs. 偷偷, diễn tả hành động dứt khoát bằng 立刻 / 坚决 và miêu tả sự chu đáo trong gia đình bằng 温暖 / 坦率 / 周到.",
        g=[
            (
                "Phân biệt tinh tế: 悄悄 vs. 偷偷",
                "悄悄 (地) + V (khẽ khàng, không gây tiếng động) | 偷偷 (地) + V (lén lút, cố giấu không cho ai biết)",
                "Cả hai đều miêu tả hành động không để người khác chú ý. 悄悄 nhấn mạnh sự yên lặng, nhẹ nhàng (thường vì lịch sự hoặc sợ làm phiền); còn 偷偷 nhấn mạnh ý muốn giấu giếm, sợ bị phát hiện.",
                [
                    ("怕 吵 醒 休息 的 父母 ， 她 悄悄 地 关 上 了 卧室 的 门 。", "Sợ làm tỉnh giấc cha mẹ đang nghỉ ngơi, cô ấy khẽ khàng đóng cửa phòng ngủ lại."),
                    ("母亲 快 走 之前 ， 偷偷 在 我 的 行李 里 塞 了 几 包 家乡 特产 。", "Trước lúc rời đi, mẹ lén nhét vài gói đặc sản quê nhà vào hành lý của tôi."),
                ],
            ),
            (
                "Phản ứng nhanh và thái độ dứt khoát: 立刻 / 坚决",
                "立刻 + Động từ (ngay lập tức) | 坚决 + Động từ (kiên quyết)",
                "立刻 biểu thị hành động diễn ra tức thì ngay sau một tình huống (sắc thái trang trọng hơn 马上). 坚决 thể hiện lập trường vững vàng, không lay chuyển (hay đi với 反对, 拒绝, 支持, 同意).",
                [
                    ("听说 父亲 血压 有点儿 高 ， 他 立刻 请假 带 老人 去 医院 检查 。", "Nghe nói huyết áp của bố hơi cao, anh ấy lập tức xin nghỉ phép đưa ông tới bệnh viện kiểm tra."),
                    ("父母 怕 给 孩子 添 麻烦 ， 一 开始 坚决 不 肯 收 那 串 备用 钥匙 。", "Bố mẹ sợ làm phiền con cái nên ban đầu kiên quyết không chịu nhận chùm chìa khóa dự phòng đó."),
                ],
            ),
            (
                "Vẻ đẹp của tình thân: 温暖 / 坦率 / 周到",
                "让 人 感到 温暖 | 坦率 地 交流 | 考虑 / 照顾 得 很 周到",
                "温暖 vừa tả không khí ấm áp vừa tả cảm giác ấm lòng; 坦率 khen cách bày tỏ thẳng thắn, chân thật không khách sáo; 周到 khen sự lo liệu chu toàn, không bỏ sót chi tiết nào.",
                [
                    ("家人 之间 坦率 地 说 出 心里 话 ， 反而 更 能 让 彼此 感到 温暖 。", "Người trong nhà thẳng thắn nói ra lời trong lòng, trái lại càng khiến đôi bên cảm thấy ấm áp."),
                    ("她 替 父母 安排 好 了 体检 和 住宿 ， 每 件 事 都 考虑 得 十分 周到 。", "Cô ấy sắp xếp chu toàn việc khám sức khỏe và chỗ ở cho bố mẹ, việc nào cũng tính toán hết sức chu đáo."),
                ],
            ),
        ],
        d=(
            "Tiểu Nguyệt đến phòng khám lấy kết quả kiểm tra sức khỏe cho bố và trò chuyện với bác sĩ Trần về cách chăm sóc cha mẹ lớn tuổi.",
            [
                ("小月", "医生 ， 我 爸爸 的 体检 报告 出来 了 吗 ？ 他 最近 睡眠 不 太 好 。", "Thưa bác sĩ, kết quả khám sức khỏe của bố cháu có chưa ạ? Gần đây giấc ngủ của ông không tốt lắm."),
                ("陈医生", "放心 吧 ， 各 项 检查 结果 都 很 正常 。 你 替 老人 安排 得 真 周到 ！", "Cháu yên tâm, kết quả kiểm tra các hạng mục đều rất bình thường. Cháu lo liệu cho cụ thật chu đáo quá!"),
                ("小月", "其实 我 一直 觉得 自己 做 得 不 够 。 上个月 我 搬 进 新 公寓 ， 给 父母 留 了 一 串 钥匙 。", "Thật ra cháu luôn thấy mình làm chưa đủ. Tháng trước cháu chuyển vào căn hộ mới, có để lại cho bố mẹ một chùm chìa khóa."),
                ("陈医生", "这 是 好 事 啊 ， 老人 心里 一定 特别 温暖 。", "Chuyện tốt quá chứ, trong lòng các cụ chắc hẳn thấy ấm áp lắm."),
                ("小月", "一 开始 他们 坚决 不要 ， 怕 打扰 我 。 后来 我 坦率 地 说 ， 万一 有 紧急 情况 ， 家里 有 钥匙 我 才 放心 。", "Ban đầu bố mẹ kiên quyết không lấy vì sợ làm phiền cháu. Sau đó cháu nói thẳng là nhỡ có tình huống khẩn cấp, ở nhà có chìa khóa cháu mới yên tâm."),
                ("陈医生", "说 得 真 好 ！ 很 多 父母 总是 偷偷 替 孩子 担心 ， 却 悄悄 把 委屈 藏 在 心里 ， 你 这样 最 懂 亲情 了 。", "Nói hay lắm! Rất nhiều bậc cha mẹ cứ lén lo lắng cho con cái, nhưng lại lặng lẽ giấu nỗi niềm trong lòng, cháu làm thế là hiểu tình thân nhất đấy."),
            ],
        ),
        tf=[
            ("小月 父亲 的 体检 结果 出现 了 严重 问题 。", False, "Bác sĩ Trần nói rõ kết quả kiểm tra đều bình thường: 各项检查结果都很正常。"),
            ("小月 的 父母 一 开始 坚决 不 想 收 新 公寓 的 钥匙 。", True, "Tiểu Nguyệt kể: 一开始他们坚决不要，怕打扰我。"),
        ],
        f=[
            ("孩子 刚 睡着 ， 我们 __ 退出 房间 吧 。", "悄悄 坚决 坦率", "悄悄", "Con vừa mới ngủ rồi, mình khẽ khàng bước ra khỏi phòng thôi.", "Tránh gây tiếng động làm tỉnh giấc dùng 悄悄."),
            ("弟弟 __ 吃 了 桌子 上 的 巧克力 ， 以为 没 人 发现 。", "偷偷 温暖 周到", "偷偷", "Em trai lén ăn sô-cô-la trên bàn, tưởng chẳng ai phát hiện.", "Hành động lén lút cố giấu giếm dùng 偷偷."),
            ("接到 父母 的 电话 后 ， 她 __ 赶 回 了 家 。", "立刻 亲切 平安", "立刻", "Sau khi nhận điện thoại của bố mẹ, cô ấy lập tức chạy về nhà.", "Hành động diễn ra ngay tức thì dùng 立刻."),
            ("对于 这 个 不 合理 的 要求 ， 我们 __ 反对 。", "坚决 悄悄 温暖", "坚决", "Đối với yêu cầu vô lý này, chúng tôi kiên quyết phản đối.", "Thái độ dứt khoát không thỏa hiệp dùng 坚决."),
            ("餐厅 的 工作 人员 不仅 态度 亲切 ， 而且 照顾 得 非常 __ 。", "周到 偷偷 万一", "周到", "Nhân viên nhà hàng không chỉ thái độ thân thiện mà còn chăm sóc vô cùng chu đáo.", "Chu đáo, vẹn toàn là 周到."),
        ],
        o=[
            ("Cô ấy khẽ khàng đặt bát canh nóng lên bàn.", "她 悄悄 地 把 热 汤 放 在 桌子 上 。", ["她 把 热 汤 悄悄 地 放 在 桌子 上 。"]),
            ("Cha mẹ ban đầu kiên quyết không nhận chùm chìa khóa này.", "父母 一 开始 坚决 不 收 这 串 钥匙 。", ["一 开始 父母 坚决 不 收 这 串 钥匙 。"]),
            ("Nghe thấy tin đó, anh ấy lập tức gọi điện về nhà.", "听到 那个 消息 ， 他 立刻 给 家里 打 了 电话 。", []),
            ("Sự chăm sóc chu đáo của bạn khiến tôi thấy rất ấm áp.", "你 周到 的 照顾 让 我 感到 很 温暖 。", []),
        ],
        t=[
            ("Sợ làm bố mẹ tỉnh giấc, tôi khẽ mở cửa.", "怕 吵 醒 父母 ， 我 悄悄 打开 了 门 。", ["怕 吵 醒 父母 ， 我 悄悄 地 开 了 门 。"]),
            ("Nhận được tin nhắn, cô ấy lập tức xuất phát.", "收到 短信 后 ， 她 立刻 出发 了 。", ["收到 消息 后 ， 她 立刻 就 出发 了 。"]),
            ("Chúng ta nên nói chuyện thẳng thắn với nhau.", "我们 应该 坦率 地 交流 。", ["我们 应该 坦率 地 谈 一 谈 。"]),
            ("Cô ấy lo liệu mọi việc trong nhà đều rất chu đáo.", "她 把 家里 的 每 件 事 都 安排 得 很 周到 。", ["她 对 家里 的 事 考虑 得 很 周到 。"]),
        ],
        w=(
            "Viết 4 câu kể về một hành động nhỏ đầy chu đáo mà bạn từng làm cho cha mẹ hoặc cha mẹ làm cho bạn (dùng 悄悄, 立刻, 温暖, 周到).",
            "去 外地 工作 以后 ， 我 给 父母 留 了 一 串 公寓 钥匙 。 虽然 他们 一 开始 坚决 不 肯 收 ， 但 看到 我 坦率 的 态度 ， 心里 还是 感到 非常 温暖 。 每 次 父母 来 城里 看 我 ， 都 会 悄悄 帮 我 收拾 房间 、 做 好 晚饭 。 只要 家里 有 需要 ， 我 也 会 立刻 安排 合理 ， 尽量 照顾 得 更 周到 。",
        ),
    ),
    dict(
        id=3,
        topic="Sự nghiệp & quyết định đổi hướng",
        core="舒适 待遇 辞职 稳定 平静 前途 挑战 勇气 创业 风险 犹豫 追求 事业 行业 转变 把握 现状",
        vi="Chọn công việc nào?",
        zh="换不换工作",
        goal="Phân biệt chuẩn xác 舒适 vs. 舒服, dùng liên từ nguyên nhân trang trọng 由于… và làm chủ nhóm từ khóa sự nghiệp 待遇 / 辞职 / 稳定 / 平静.",
        g=[
            (
                "Phân biệt sắc thái: 舒适 vs. 舒服",
                "舒适 (môi trường, cuộc sống, điều kiện — trang trọng) | 舒服 (cảm giác cơ thể, tâm lý — khẩu ngữ)",
                "舒适 mang tính văn viết, hay dùng làm định ngữ tả môi trường, căn hộ, vùng an toàn (舒适 的 环境, 舒适 的 生活). 舒服 dùng tự nhiên trong đời sống, đặc biệt nói về tình trạng cơ thể (身体 不 舒服) hay tâm trạng thoải mái.",
                [
                    ("长期 停留 在 舒适 的 环境 里 ， 人 很 容易 失去 面对 挑战 的 勇气 。", "Ở lâu trong môi trường êm ấm thoải mái, người ta rất dễ mất đi dũng khí đối mặt thử thách."),
                    ("虽然 创业 初期 很 辛苦 ， 但 做 自己 热爱 的 事业 ， 心里 特别 舒服 。", "Tuy giai đoạn đầu khởi nghiệp rất vất vả, nhưng làm sự nghiệp mình đam mê thì trong lòng cực kỳ dễ chịu."),
                ],
            ),
            (
                "Nêu nguyên nhân khách quan trang trọng: 由于…",
                "由于 + [Nguyên nhân], [Kết quả] / 由于…，因此 / 因而…",
                "由于 trang trọng hơn 因为, thường đặt ở đầu câu để giải thích lý do khách quan trong báo cáo, phân tích nghề nghiệp hay quyết định lớn. Lưu ý: KHÔNG ghép 由于…所以… mà hãy dùng 由于…，因此… hoặc bỏ liên từ ở vế sau.",
                [
                    ("由于 行业 竞争 越来越 激烈 ， 他 决定 主动 寻求 职业 转变 。", "Do cạnh tranh trong ngành ngày càng khốc liệt, anh ấy quyết định chủ động tìm hướng chuyển đổi nghề nghiệp."),
                    ("由于 提前 做 了 充分 的 市场 调查 ， 她 创业 时 避免 了 许多 风险 。", "Nhờ chuẩn bị khảo sát thị trường kỹ lưỡng từ trước, cô ấy đã tránh được nhiều rủi ro khi khởi nghiệp."),
                ],
            ),
            (
                "Bộ tứ bước ngoặt sự nghiệp: 待遇 / 辞职 / 稳定 / 平静",
                "待遇 很 高 / 稳定 的 收入 | 提出 辞职 | 保持 内心 平静",
                "待遇 chỉ tổng lương thưởng và phúc lợi; 辞职 là xin nghỉ việc, từ chức; 稳定 chỉ sự ổn định vững vàng (công việc, thu nhập); 平静 chỉ tâm thái bình tĩnh, không xáo trộn trước những ngã rẽ lớn.",
                [
                    ("那 家 公司 的 待遇 很 高 ， 工作 也 很 稳定 ， 可 他 还是 决定 辞职 创业 。", "Đãi ngộ công ty đó rất cao, công việc cũng rất ổn định, nhưng anh ấy vẫn quyết định nghỉ việc khởi nghiệp."),
                    ("面对 人生 的 重大 选择 ， 我们 先 要 让 内心 平静 下来 ， 再 做 判断 。", "Trước lựa chọn trọng đại của đời người, trước tiên ta phải để nội tâm bình tĩnh lại rồi hãy đưa ra phán đoán."),
                ],
            ),
        ],
        d=(
            "A Nam tìm Giám đốc Châu tâm sự trước quyết định chuyển sang mảng kinh doanh mới đầy thử thách.",
            [
                ("阿南", "周 经理 ， 我 最近 一直 在 犹豫 ， 不 知道 该 不 该 换 一 个 行业 发展 。", "Giám đốc Châu, gần đây tôi cứ do dự mãi, không biết có nên đổi sang một ngành khác để phát triển không."),
                ("周经理", "你 现在 这 份 工作 待遇 不错 ， 又 很 稳定 ， 怎么 突然 想到 改变 ？", "Công việc hiện tại của cậu đãi ngộ khá tốt lại rất ổn định, sao đột nhiên nghĩ đến chuyện thay đổi thế?"),
                ("阿南", "由于 这 几 年 工作 内容 几乎 没有 变化 ， 我 觉得 自己 太 习惯 舒适 的 现状 了 。", "Do mấy năm nay nội dung công việc hầu như không đổi, tôi thấy bản thân quá quen với hiện trạng an nhàn rồi."),
                ("周经理", "能 意识 到 这 一 点 很 难得 。 不过 辞职 转变 方向 一定 有 风险 ， 你 想 好 怎么 应对 了 吗 ？", "Nhận ra được điều này rất đáng quý. Nhưng nghỉ việc chuyển hướng chắc chắn có rủi ro, cậu đã nghĩ kỹ cách ứng phó chưa?"),
                ("阿南", "我 利用 业余 时间 学习 了 一 年 新 技能 ， 现在 内心 很 平静 ， 也 有 把握 迎接 挑战 。", "Tôi đã tận dụng thời gian rảnh học kỹ năng mới suốt một năm rồi, hiện giờ trong lòng rất bình tĩnh và cũng có tự tin đón nhận thử thách."),
                ("周经理", "人生 有 选择 ， 一切 就 可以 改变 。 既然 你 有 勇气 追求 新 前途 ， 我 支持 你 的 决定 ！", "Cuộc đời có lựa chọn thì mọi thứ đều có thể đổi thay. Đã có dũng khí theo đuổi tương lai mới, tôi ủng hộ quyết định của cậu!"),
            ],
        ),
        tf=[
            ("阿南 想 换 行业 是 因为 现在 的 公司 待遇 太 差 。", False, "Giám đốc Châu nói công việc hiện tại đãi ngộ tốt và ổn định, còn A Nam muốn đổi vì quá quen với hiện trạng an nhàn."),
            ("为了 迎接 新 挑战 ， 阿南 提前 用 业余 时间 学习 了 一 年 。", True, "A Nam nói rõ: 我利用业余时间学习了一年新技能。"),
        ],
        f=[
            ("这 家 酒店 的 房间 又 大 又 __ ， 非常 适合 休假 。", "舒适 稳定 风险", "舒适", "Phòng khách sạn này vừa rộng vừa tiện nghi thoải mái, rất hợp để nghỉ dưỡng.", "Miêu tả môi trường/căn phòng trang trọng dùng 舒适."),
            ("__ 天气 原因 ， 今天 下午 的 航班 临时 取消 了 。", "由于 勇气 追求", "由于", "Do nguyên nhân thời tiết, chuyến bay chiều nay tạm thời bị hủy.", "Nêu nguyên nhân khách quan trang trọng dùng 由于."),
            ("那 家 科技 企业 给 毕业生 提供 的 福利 __ 非常 高 。", "待遇 辞职 现状", "待遇", "Chế độ đãi ngộ phúc lợi mà doanh nghiệp công nghệ đó dành cho sinh viên mới ra trường rất cao.", "Lương thưởng, phúc lợi là 待遇."),
            ("经过 认真 思考 ， 他 昨天 正式 向 公司 提出 了 __ 。", "辞职 把握 平静", "辞职", "Sau khi cân nhắc nghiêm túc, hôm qua anh ấy chính thức nộp đơn xin nghỉ việc lên công ty.", "Từ chức, nghỉ việc là 辞职."),
            ("越 是 遇到 突发 状况 ， 越 要 保持 头脑 __ 。", "平静 舒适 犹豫", "平静", "Càng gặp tình huống bất ngờ, càng phải giữ đầu óc bình tĩnh.", "Bình tĩnh, không hoảng loạn là 平静."),
        ],
        o=[
            ("Do mưa to, hoạt động ngoài trời phải hoãn lại.", "由于 下 大 雨 ， 户外 活动 只好 推迟 了 。", []),
            ("Công việc này đãi ngộ tốt lại rất ổn định.", "这 份 工作 待遇 很 好 ， 也 很 稳定 。", ["这 份 工作 很 稳定 ， 待遇 也 很 好 。"]),
            ("Cô ấy quyết định từ bỏ cuộc sống an nhàn để đi khởi nghiệp.", "她 决定 放弃 舒适 的 生活 去 创业 。", []),
            ("Chúng ta cần bình tĩnh đánh giá rủi ro.", "我们 需要 平静 地 评估 风险 。", []),
        ],
        t=[
            ("Do cạnh tranh quá lớn, anh ấy quyết định chuyển ngành.", "由于 竞争 太 大 ， 他 决定 转变 行业 。", ["由于 行业 竞争 太 激烈 ， 他 决定 换 一 个 行业 。"]),
            ("Anh ấy đã từ chức để theo đuổi ước mơ của mình.", "他 辞职 去 追求 自己 的 梦想 了 。", ["为了 追求 自己 的 梦想 ， 他 辞职 了 。"]),
            ("Cuộc sống ổn định khiến nhiều người ngại thay đổi.", "稳定 的 生活 让 很 多 人 不 敢 改变 。", ["稳定 的 生活 让 许多 人 害怕 改变 。"]),
            ("Hôm nay trong người tôi hơi không khỏe.", "今天 我 身体 有点儿 不 舒服 。", ["我 今天 感觉 有点儿 不 舒服 。"]),
        ],
        w=(
            "Viết 4 câu nêu quan điểm của bạn về việc chọn một công việc ổn định hay bước ra khỏi vùng an toàn để thử thách bản thân (dùng 舒适, 由于, 稳定, 勇气).",
            "很 多 人 毕业 后 都 希望 找到 一 份 待遇 好 又 稳定 的 工作 。 然而 ， 由于 时代 变化 太 快 ， 长期 停留 在 舒适 的 现状 里 反而 可能 带来 风险 。 面对 职业 发展 的 困难 ， 我们 需要 平静 地 分析 自己 的 优势 与 前途 。 只要 拿出 勇气 做 出 改变 ， 人生 就 充满 新 的 机会 。",
        ),
    ),
    dict(
        id=4,
        topic="Biết ơn, quyết tâm & bản lĩnh",
        core="满足 反而 委屈 决心 本领 打听 承担 克服 坚强 成长 收获 付出 虚心 勤奋 感恩 担当",
        vi="Lòng biết ơn và bản lĩnh gánh vác",
        zh="感恩与担当",
        goal="Phân biệt chuẩn xác 满足 vs. 满意, tạo bước ngoặt giàu sức nặng bằng 反而 và vận dụng thành thạo 委屈 / 决心 / 本领 / 打听 khi chia sẻ hành trình trưởng thành.",
        g=[
            (
                "Phân biệt từ loại và tân ngữ: 满足 vs. 满意",
                "满足 + Tân ngữ (đáp ứng) / 满足于… (thỏa mãn với) | 对 + Tân ngữ + 满意 (hài lòng với)",
                "满足 là động từ có thể mang tân ngữ trực tiếp (满足 需求, 满足 条件 = đáp ứng) hoặc dùng cấu trúc 满足于… (bằng lòng với). 满意 là tính từ biểu thị sự hài lòng, KHÔNG đứng trực tiếp trước tân ngữ (phải nói 对结果满意).",
                [
                    ("真正 优秀 的 人 从 不 满足 于 现状 ， 总 想 不断 提升 自己 的 本领 。", "Người thực sự xuất sắc không bao giờ thỏa mãn với hiện tại, mà luôn muốn không ngừng nâng cao bản lĩnh của mình."),
                    ("看到 团队 交 出 的 最终 方案 ， 客户 和 领导 都 非常 满意 。", "Thấy phương án cuối cùng cả nhóm bàn giao, cả khách hàng lẫn lãnh đạo đều vô cùng hài lòng."),
                ],
            ),
            (
                "Chuyển ngoặt trái với dự đoán: 反而",
                "不但 没/不 A，反而 B | [Nghịch cảnh / Điều kiện], 反而 + [Kết quả ngược lại]",
                "Phó từ nhấn mạnh kết quả đi ngược hẳn suy đoán thông thường ('ngược lại còn...', 'trái lại còn...'). Rất hay dùng trong lập luận HSK 5 để nêu bật sức bật trước khó khăn hoặc chỉ ra tác dụng ngược.",
                [
                    ("那 次 挫折 没有 打败 他 ， 反而 让 他 变 得 更加 坚强 。", "Lần vấp ngã đó không hề đánh bại anh ấy, ngược lại còn khiến anh ấy trở nên kiên cường hơn."),
                    ("事情 越 是 紧急 ， 紧张 反而 容易 出 错 ， 必须 保持 冷静 。", "Việc càng khẩn cấp, cuống cuồng ngược lại càng dễ sai sót, nhất định phải giữ bình tĩnh."),
                ],
            ),
            (
                "Bản lĩnh vượt khó: 委屈 / 决心 / 本领 / 打听",
                "受 委屈 | 下 决心 + V | 掌握 / 练 好 本领 | 到处 打听",
                "委屈 là nỗi oan ức, tủi thân (受 委屈); 决心 là quyết tâm (下 决心, 决心 做好); 本领 là năng lực thực chiến, tay nghề cứng; 打听 là chủ động dò hỏi, hỏi thăm tin tức hay kinh nghiệm.",
                [
                    ("刚 进 公司 时 她 受 了 不少 委屈 ， 但 仍然 下 决心 把 专业 本领 学 熟练 。", "Lúc mới vào công ty cô ấy chịu không ít tủi thân, nhưng vẫn hạ quyết tâm rèn thật thành thạo bản lĩnh chuyên môn."),
                    ("为了 解决 那个 技术 难题 ， 他 到处 打听 行业 专家 的 联系 方式 。", "Để giải quyết bài toán kỹ thuật khó đó, anh ấy đi khắp nơi dò hỏi cách liên hệ của chuyên gia trong ngành."),
                ],
            ),
        ],
        d=(
            "Sau khi hoàn thành một dự án khó, Tiểu Nguyệt trò chuyện cùng Giám đốc Lý về chặng đường vượt khó và lòng biết ơn.",
            [
                ("李经理", "小月 ， 这 次 项目 圆满 完成 ， 客户 对 你们 团队 的 表现 非常 满意 ！", "Tiểu Nguyệt, dự án lần này hoàn thành trọn vẹn rồi, khách hàng vô cùng hài lòng với màn thể hiện của nhóm bạn!"),
                ("小月", "谢谢 李 经理 ！ 说 实话 ， 刚 负责 这 个 项目 时 我 压力 很 大 ， 还 受 了 不少 委屈 。", "Cảm ơn Giám đốc Lý! Nói thật là lúc mới phụ trách dự án này tôi áp lực rất lớn, còn chịu không ít tủi thân nữa."),
                ("李经理", "我 记得 那 段 时间 客户 要求 特别 严格 ， 你 居然 坚持 下来 了 。", "Tôi nhớ quãng thời gian đó khách hàng yêu cầu cực kỳ khắt khe, vậy mà bạn vẫn trụ vững được."),
                ("小月", "那 次 困难 没有 让 我 放弃 ， 反而 让 我 下 决心 好好 锻炼 自己 的 本领 。", "Khó khăn lần đó không khiến tôi bỏ cuộc, ngược lại còn giúp tôi hạ quyết tâm rèn giũa bản lĩnh của mình thật tốt."),
                ("李经理", "你 还 主动 四处 打听 资料 、 虚心 请教 老 同事 ， 这 份 担当 非常 难得 。", "Bạn còn chủ động đi khắp nơi dò hỏi tài liệu, khiêm tốn học hỏi đồng nghiệp đi trước, tinh thần dám gánh vác này rất đáng quý."),
                ("小月", "我 特别 感恩 公司 给 我 承担 责任 的 机会 ， 今后 我 不 会 满足 于 眼前 的 成绩 。", "Tôi đặc biệt biết ơn công ty đã cho tôi cơ hội gánh vác trách nhiệm, sau này tôi sẽ không thỏa mãn với thành tích trước mắt đâu."),
            ],
        ),
        tf=[
            ("客户 对 小月 团队 完成 的 项目 感到 不太 满意 。", False, "Giám đốc Lý khen ngay đầu hội thoại: 客户对你们团队的表现非常满意！"),
            ("困难 反而 激发 了 小月 锻炼 本领 的 决心 。", True, "Tiểu Nguyệt nói: 那次困难没有让我放弃，反而让我下决心好好锻炼自己的本领。"),
        ],
        f=[
            ("我们 的 新 产品 能够 充分 __ 不同 客户 的 需求 。", "满足 满意 委屈", "满足", "Sản phẩm mới của chúng tôi có thể đáp ứng đầy đủ nhu cầu của các khách hàng khác nhau.", "Động từ mang tân ngữ trực tiếp 'đáp ứng nhu cầu' dùng 满足."),
            ("这 次 失败 没 让 他 放弃 ， __ 让 他 找 到 了 真正 的 问题 。", "反而 满意 虚心", "反而", "Thất bại lần này không khiến anh ấy bỏ cuộc, ngược lại còn giúp anh ấy tìm ra vấn đề cốt lõi.", "Biểu thị kết quả ngược kỳ vọng dùng 反而."),
            ("虽然 心里 觉得 有点儿 __ ， 可 她 还是 微笑 着 完成 了 任务 。", "委屈 本领 决心", "委屈", "Tuy trong lòng thấy hơi tủi thân, nhưng cô ấy vẫn mỉm cười hoàn thành nhiệm vụ.", "Tủi thân, oan ức là 委屈."),
            ("要 想 在 工作 中 发展 得 更 好 ， 必须 靠 自己 真正 的 __ 。", "本领 委屈 满意", "本领", "Muốn phát triển tốt hơn trong công việc thì nhất định phải dựa vào bản lĩnh thực sự của bản thân.", "Bản lĩnh, năng lực thật sự là 本领."),
            ("她 提前 __ 清楚 了 当地 的 市场 情况 ， 做 足 了 准备 。", "打听 承担 满足", "打听", "Cô ấy hỏi thăm dò xét rõ tình hình thị trường địa phương từ trước, chuẩn bị đầy đủ.", "Dò hỏi, tìm hiểu thông tin là 打听."),
        ],
        o=[
            ("Anh ấy không những không tức giận, ngược lại còn mỉm cười cảm ơn tôi.", "他 不但 没 生气 ， 反而 笑 着 感谢 我 。", []),
            ("Chúng tôi đều rất hài lòng với cách sắp xếp này.", "我们 对 这 个 安排 都 非常 满意 。", ["对 这 个 安排 我们 都 非常 满意 。"]),
            ("Cô ấy hạ quyết tâm khắc phục mọi khó khăn.", "她 下 决心 克服 所有 困难 。", []),
            ("Chịu chút tủi thân không đáng sợ, quan trọng là phải rèn được bản lĩnh.", "受 一点儿 委屈 不 可怕 ， 关键 是 要 练 好 本领 。", []),
        ],
        t=[
            ("Sản phẩm này có thể đáp ứng nhu cầu của người trẻ.", "这 种 产品 能 满足 年轻 人 的 需求 。", ["这 个 产品 可以 满足 年轻 人 的 需求 。"]),
            ("Càng vội ngược lại càng dễ mắc lỗi.", "越 着急 反而 越 容易 出 错 。", ["越 是 着急 ， 反而 越 容易 出 错 。"]),
            ("Tôi muốn hỏi thăm tin tức về khóa học đó.", "我 想 打听 一 下 那个 课程 的 消息 。", ["我 想 打听 那个 课程 的 情况 。"]),
            ("Chúng ta phải biết ơn những người từng giúp đỡ mình.", "我们 要 感恩 曾经 帮助 过 自己 的 人 。", ["我们 应该 感激 曾经 帮助 过 我们 的 人 。"]),
        ],
        w=(
            "Viết 4 câu kể về một lần bạn gặp khó khăn nhưng không bỏ cuộc mà trưởng thành hơn (dùng 委屈, 反而, 决心, 本领).",
            "刚 开始 独立 负责 项目 时 ， 我 经验 不足 ， 遇到 过 不少 挫折 和 委屈 。 但是 这些 困难 没有 让 我 灰心 ， 反而 让 我 看 清 了 自己 的 不足 。 我 下 决心 虚心 向 同事 请教 ， 勤奋 练习 专业 本领 。 经过 半 年 的 努力 ， 我 不仅 克服 了 难题 ， 还 学会 了 感恩 与 担当 。",
        ),
    ),
    dict(
        id=5,
        topic="Văn hóa, phong cách & mô tả",
        core="优美 从而 充满 独特 魅力 生动 欣赏 风格 特色 建筑 深刻 创造 体现 称赞 流传 风景",
        vi="Cảnh sắc và sức hút văn hóa",
        zh="山水与文化魅力",
        goal="Phân biệt tinh tế 优美 vs. 美丽, nối kết quả tầng sâu bằng 从而 và nâng tầm diễn đạt miêu tả văn hóa, nghệ thuật với 充满 / 独特 / 魅力 / 生动.",
        g=[
            (
                "Phân biệt tính từ miêu tả: 优美 vs. 美丽",
                "优美 (phong cảnh, âm nhạc, ngôn từ, động tác — thanh nhã) | 美丽 (nhan sắc, cảnh vật, truyền thuyết — xinh đẹp)",
                "优美 nhấn mạnh vẻ đẹp hài hòa, tao nhã, êm ái (thường dùng cho 风景, 音乐, 语言, 姿态, không dùng tả dung mạo con người). 美丽 phạm vi rộng hơn, tả cả ngoại hình con người, thiên nhiên lẫn câu chuyện đẹp.",
                [
                    ("这 座 历史 城市 不仅 风景 优美 ， 而且 保留 着 传统 的 建筑 风格 。", "Thành phố lịch sử này không chỉ có phong cảnh tươi đẹp thanh nhã mà còn lưu giữ phong cách kiến trúc truyền thống."),
                    ("这里 流传 着 一 个 美丽 而 感人 的 民间 故事 。", "Nơi đây lưu truyền một câu chuyện dân gian xinh đẹp và đầy xúc động."),
                ],
            ),
            (
                "Kết quả bước tiến logic: 从而",
                "[Nguyên nhân / Cách làm], 从而 + [Kết quả tiếp nối ở tầng sâu hơn]",
                "Liên từ văn viết đặc trưng của HSK 5 ('từ đó mà...', 'nhờ vậy mà...'), liên kết biện pháp/nguyên nhân phía trước với hệ quả tích cực hoặc tất yếu phía sau, giúp câu văn mạch lạc và sắc sảo.",
                [
                    ("博物馆 把 历史 故事 讲 得 非常 生动 ， 从而 吸引 了 越来越 多 的 年轻 人 。", "Bảo tàng kể chuyện lịch sử hết sức sinh động, từ đó thu hút ngày càng nhiều bạn trẻ."),
                    ("通过 亲自 体验 当地 文化 ， 游客 能 深入 理解 历史 ， 从而 产生 更 深刻 的 印象 。", "Thông qua trực tiếp trải nghiệm văn hóa địa phương, du khách có thể hiểu sâu lịch sử, từ đó có ấn tượng sâu sắc hơn."),
                ],
            ),
            (
                "Bộ tứ miêu tả có hồn: 充满 / 独特 / 魅力 / 生动",
                "充满 + [Danh từ trừu tượng] | 独特 的 魅力 | 生动 形象",
                "充满 diễn tả sự tràn đầy (sức sống, trí tuệ, niềm vui); 独特 nhấn mạnh nét riêng biệt không trộn lẫn; 魅力 chỉ sức hút cuốn hút lòng người; 生动 tả lời kể, hình ảnh sống động có hồn.",
                [
                    ("这 条 老 街 充满 了 生活 气氛 ， 展现 出 独特 的 文化 魅力 。", "Con phố cổ này tràn đầy không khí đời sống, phô diễn sức hút văn hóa độc đáo."),
                    ("王 老师 用 生动 的 例子 介绍 了 中国 茶 文化 ， 赢得 了 大家 的 称赞 。", "Thầy Vương dùng những ví dụ sinh động giới thiệu văn hóa trà Trung Hoa, nhận được lời khen ngợi của mọi người."),
                ],
            ),
        ],
        d=(
            "A Nam vừa đi công tác kết hợp tham quan một danh thắng cổ ở phương Nam về, hào hứng chia sẻ với thầy Vương.",
            [
                ("阿南", "王 老师 ， 我 上周 去 参观 了 南方 一 处 著名 的 名胜 古迹 ， 回来 后 一直 印象 深刻 。", "Thưa thầy Vương, tuần trước em đi tham quan một danh lam thắng cảnh nổi tiếng ở phương Nam, về đến nhà rồi mà vẫn ấn tượng sâu sắc mãi."),
                ("王老师", "那儿 的 风景 确实 优美 ， 你 最 喜欢 哪 一 部分 ？", "Phong cảnh ở đó quả thực rất đẹp và thanh nhã, em thích nhất phần nào?"),
                ("阿南", "那儿 的 小 桥 与 湖 虽然 美丽 ， 但 最 打动 我 的 是 那里 独特 的 建筑 风格 和 传统 工艺 。", "Cầu nhỏ và mặt hồ ở đó tuy rất đẹp, nhưng điều chạm tới em nhất là phong cách kiến trúc độc đáo và nghề thủ công truyền thống."),
                ("王老师", "没错 ， 历史 文化 体现 在 每 一 处 细节 里 ， 这 正 是 古 城 最 大 的 魅力 。", "Đúng vậy, văn hóa lịch sử thể hiện ở từng chi tiết nhỏ, đó chính là sức hút lớn nhất của thành cổ."),
                ("阿南", "当地 导游 讲解 得 特别 生动 ， 从而 让 游客 真正 读 懂 了 建筑 背后 的 故事 。", "Hướng dẫn viên địa phương thuyết minh cực kỳ sinh động, từ đó giúp du khách thật sự hiểu thấu câu chuyện đằng sau các công trình."),
                ("王老师", "既 保留 传统 特色 ， 又 充满 时代 活力 ， 这样 的 文化 才 能 长久 流传 下去 。", "Vừa giữ gìn bản sắc truyền thống vừa tràn đầy sức sống thời đại, nền văn hóa như vậy mới có thể lưu truyền bền lâu được."),
            ],
        ),
        tf=[
            ("最 打动 阿南 的 只是 当地 的 美食 ， 而 不 是 建筑 和 工艺 。", False, "A Nam nói điều chạm tới anh nhất là phong cách kiến trúc độc đáo và nghề thủ công truyền thống."),
            ("当地 导游 生动 的 讲解 帮助 游客 理解 了 建筑 背后 的 故事 。", True, "A Nam kể: 当地导游讲解得特别生动，从而让游客真正读懂了建筑背后的故事。"),
        ],
        f=[
            ("这 首 钢琴 乐曲 的 节奏 非常 __ ， 听 了 让 人 心情 放松 。", "优美 深刻 特色", "优美", "Nhịp điệu bản nhạc piano này vô cùng êm ái thanh nhã, nghe xong thấy thư thái hẳn.", "Miêu tả giai điệu/âm nhạc thanh nhã dùng 优美."),
            ("设计师 结合 了 传统 与 现代 元素 ， __ 创造 出 全新 的 艺术 风格 。", "从而 欣赏 流传", "从而", "Nhà thiết kế kết hợp yếu tố truyền thống và hiện đại, từ đó sáng tạo ra phong cách nghệ thuật hoàn toàn mới.", "Nối kết quả tiếp nối từ hành động trước dùng 从而."),
            ("这 座 历史 博物馆 __ 了 艺术 气氛 ， 每 年 都 吸引 大量 游客 。", "充满 称赞 体现", "充满", "Bảo tàng lịch sử này tràn đầy không khí nghệ thuật, mỗi năm đều thu hút đông đảo du khách.", "Tràn đầy là 充满."),
            ("每 一 种 地方 戏剧 都 有 自己 __ 的 艺术 魅力 。", "独特 生动 风景", "独特", "Mỗi loại hình sân khấu địa phương đều có sức hút nghệ thuật độc đáo riêng.", "Độc đáo, khác biệt là 独特."),
            ("他 把 那 段 历史 讲 得 十分 __ ， 观众 听 得 非常 投入 。", "生动 优美 建筑", "生动", "Anh ấy kể đoạn lịch sử đó hết sức sinh động, khán giả nghe hết sức say sưa.", "Sinh động, hấp dẫn là 生动."),
        ],
        o=[
            ("Phong cảnh nơi đây không chỉ thanh nhã mà còn tràn đầy sức sống.", "这里 的 风景 不仅 优美 ， 而且 充满 活力 。", []),
            ("Cô ấy dùng ngôn từ sinh động giới thiệu nét đặc sắc quê hương.", "她 用 生动 的 语言 介绍 了 家乡 的 特色 。", []),
            ("Văn hóa truyền thống mang sức hút vô cùng độc đáo.", "传统 文化 具有 非常 独特 的 魅力 。", []),
            ("Hiểu lịch sử giúp ta trân trọng văn hóa hơn, từ đó bảo vệ nó tốt hơn.", "了解 历史 能 让 我们 更 珍惜 文化 ， 从而 更 好 地 保护 它 。", []),
        ],
        t=[
            ("Nơi này phong cảnh thanh nhã, rất đáng để thưởng ngoạn.", "这里 风景 优美 ， 非常 值得 欣赏 。", ["这 个 地方 风景 优美 ， 很 值得 欣赏 。"]),
            ("Ngôi nhà cổ này mang phong cách kiến trúc rất độc đáo.", "这 座 老 建筑 有 非常 独特 的 风格 。", ["这 座 古 建筑 的 风格 非常 独特 。"]),
            ("Bài diễn thuyết của anh ấy sinh động và tràn đầy sức hút.", "他 的 演讲 很 生动 ， 充满 魅力 。", ["他 的 演讲 既 生动 又 充满 魅力 。"]),
            ("Họ đổi mới cách thể hiện, từ đó thu hút nhiều khán giả trẻ hơn.", "他们 创新 了 表现 方式 ， 从而 吸引 了 更 多 年轻 观众 。", ["他们 改变 了 表现 方式 ， 从而 吸引 了 更 多 年轻 人 。"]),
        ],
        w=(
            "Viết 4 câu miêu tả một danh thắng hoặc nét văn hóa truyền thống mà bạn ấn tượng sâu sắc (dùng 优美, 独特, 魅力, 从而).",
            "去年 秋天 ， 我 去 欣赏 了 越南 著名 的 古 城 风景 。 那里 不仅 自然 环境 优美 ， 而且 传统 建筑 充满 了 独特 的 文化 魅力 。 当地 人 用 生动 的 方式 向 游客 展示 民间 艺术 ， 从而 让 更 多 人 了解 历史 故事 。 这 次 旅行 给 我 留 下 了 非常 深刻 的 印象 。",
        ),
    ),
    dict(
        id=6,
        topic="Lễ Tết, phong tục & đặt dịch vụ",
        core="果然 此外 无奈 赶紧 预订 结账 传统 风俗 悠久 美味 预约 优惠 折扣 押金 纪念 习俗",
        vi="Lễ hội truyền thống và phong tục",
        zh="传统节日与习俗",
        goal="Nắm chắc phó từ xác nhận dự đoán 果然, mở rộng luận điểm mạch lạc với 此外 và xử lý mượt mà tình huống lễ hội, đặt chỗ bằng 无奈 / 赶紧 / 预订 / 结账.",
        g=[
            (
                "Xác nhận đúng như dự đoán: 果然",
                "[Điều nghe nói / dự đoán trước], 果然 + [Thực tế trùng khớp]",
                "Phó từ biểu thị sự việc xảy ra đúng y như lời đồn, suy đoán hoặc dự báo trước đó ('quả nhiên', 'đúng là'). Hay đi kèm các động từ nhận thức hoặc quan sát như 一看, 一尝, 一试.",
                [
                    ("听说 这 家 传统 餐厅 的 点心 特别 美味 ， 今天 一 尝 果然 名气 不 假 。", "Nghe nói điểm tâm của nhà hàng truyền thống này ngon tuyệt, hôm nay nếm thử quả nhiên danh tiếng chẳng sai."),
                    ("我 猜 节日 期间 酒店 会 特别 紧张 ， 上网 一 查 ， 果然 早就 订 满 了 。", "Tôi đoán dịp lễ khách sạn sẽ rất khan phòng, lên mạng tra thử quả nhiên kín chỗ từ sớm rồi."),
                ],
            ),
            (
                "Mở rộng thông tin mạch lạc: 此外",
                "[Thông tin 1]。 此外 ， [Thông tin bổ sung 2]。",
                "Liên từ văn viết lịch sự nghĩa là 'ngoài ra', đứng đầu câu mới để bổ sung thêm phong tục, quyền lợi ưu đãi hoặc lưu ý dịch vụ, giúp cách nói chuyên nghiệp và rõ ý hơn.",
                [
                    ("春节 期间 ， 人们 会 聚 在 一起 吃 年夜饭 。 此外 ， 各 地 还 保留 着 许多 有趣 的 传统 风俗 。", "Dịp Tết Nguyên Đán, mọi người quây quần ăn bữa cơm tất niên. Ngoài ra, các địa phương còn lưu giữ nhiều phong tục truyền thống thú vị."),
                    ("提前 在 网上 预订 座位 可以 享受 八 折 优惠 。 此外 ， 餐厅 还 免费 赠送 节日 点心 。", "Đặt bàn trước trên mạng được hưởng ưu đãi giảm 20%. Ngoài ra, nhà hàng còn tặng miễn phí điểm tâm ngày lễ."),
                ],
            ),
            (
                "Xử lý tình huống lễ hội & dịch vụ: 无奈 / 赶紧 / 预订 / 结账",
                "十分 无奈 / 无奈 地 说 | 赶紧 + V | 提前 预订 | 检查 账单 并 结账",
                "无奈 tả cảm giác đành chịu, hết cách; 赶紧 giục hành động gấp kẻo lỡ; 预订 là đặt trước (bàn ăn, phòng, vé); 结账 là thanh toán hóa đơn tại nhà hàng, khách sạn.",
                [
                    ("热门 餐厅 早就 没有 空 座位 了 ， 我们 十分 无奈 ， 只好 赶紧 预订 另 一 家 。", "Nhà hàng nổi tiếng hết bàn trống từ sớm, chúng tôi đành bất lực, phải vội đặt ngay một quán khác."),
                    ("预订 房间 时 记得 问 清 是否 需要 押金 ， 结账 时 也 要 检查 一 下 优惠 折扣 。", "Lúc đặt phòng nhớ hỏi rõ có cần đặt cọc không, khi thanh toán cũng phải kiểm tra lại ưu đãi chiết khấu."),
                ],
            ),
        ],
        d=(
            "Sắp đến dịp lễ truyền thống, A Nam và Tiểu Nguyệt bàn chuyện đặt bàn tụ họp cho nhóm và tìm hiểu phong tục ẩm thực địa phương.",
            [
                ("阿南", "小月 ， 明天 就是 中秋节 了 ， 你 之前 推荐 的 那 家 传统 饭馆 我 刚才 去 问 了 。", "Tiểu Nguyệt, ngày mai là Tết Trung thu rồi, quán ăn truyền thống bạn giới thiệu trước đó tôi vừa hỏi qua rồi."),
                ("小月", "怎么样 ？ 我 猜 节日 前 肯定 特别 紧张 ， 订 到 座位 了 吗 ？", "Sao rồi? Mình đoán trước ngày lễ chắc chắn cực kỳ khan chỗ, bạn có đặt được bàn không?"),
                ("阿南", "果然 被 你 猜 中 了 ！ 大厅 早就 满 了 ， 我 一 开始 真 有点儿 无奈 。", "Quả nhiên bạn đoán trúng phóc! Sảnh lớn kín từ sớm rồi, lúc đầu tôi thấy hơi bất lực thật."),
                ("小月", "那 怎么办 ？ 要不 我们 赶紧 换 另 一 家 提前 预订 吧 ？", "Thế làm sao bây giờ? Hay mình vội đổi sang quán khác đặt trước ngay đi?"),
                ("阿南", "放心 吧 ， 经理 说 正好 有 一 个 小 房间 临时 取消 ， 我 立刻 交 押金 预订 下来 了 。", "Yên tâm đi, quản lý bảo vừa khéo có một phòng nhỏ hủy đột xuất, tôi lập tức đặt cọc giữ chỗ luôn rồi."),
                ("小月", "太 棒 了 ！ 听说 那 家 的 月饼 是 悠久 习俗 传 下来 的 味道 。 此外 ， 会员 结账 还 能 打折 呢 ！", "Tuyệt quá! Nghe nói bánh trung thu quán đó mang hương vị lưu truyền từ phong tục lâu đời. Ngoài ra, thành viên lúc thanh toán còn được giảm giá nữa đấy!"),
            ],
        ),
        tf=[
            ("那 家 传统 饭馆 的 大厅 还 有 很 多 空 座位 。", False, "A Nam nói sảnh lớn đã kín chỗ từ sớm: 大厅早就满了。"),
            ("阿南 交 了 押金 ， 成功 预订 了 一 个 小 房间 。", True, "A Nam kể rõ: 我立刻交押金预订下来了。"),
        ],
        f=[
            ("天气 预报 说 下午 有 暴雨 ， 刚 到 三 点 __ 下 起 雨 来 了 。", "果然 此外 无奈", "果然", "Dự báo thời tiết nói chiều có mưa bão, vừa đúng 3 giờ quả nhiên trời đổ mưa.", "Thực tế xảy ra khớp với dự báo dùng 果然."),
            ("这 座 城市 交通 便利 。 __ ， 当地 的 传统 美食 也 非常 出名 。", "此外 果然 赶紧", "此外", "Thành phố này giao thông thuận tiện. Ngoài ra, ẩm thực truyền thống địa phương cũng rất nổi tiếng.", "Bổ sung thông tin ở câu mới dùng 此外."),
            ("由于 火车 票 全部 卖 完 了 ， 他 __ 地 决定 改 坐 汽车 。", "无奈 美味 悠久", "无奈", "Do vé tàu hỏa bán hết sạch, anh ấy đành bất lực quyết định đổi sang đi ô tô.", "Bất lực, đành chịu là 无奈."),
            ("离 活动 开始 只 剩 十 分钟 了 ， 我们 __ 出发 吧 ！", "赶紧 预订 结账", "赶紧", "Chỉ còn 10 phút nữa là sự kiện bắt đầu, chúng ta vội xuất phát thôi!", "Vội vàng, tranh thủ ngay kẻo muộn dùng 赶紧."),
            ("吃 完 饭 后 ， 他 去 服务 台 用 手机 __ 并 要 了 发票 。", "结账 预订 预约", "结账", "Sau khi ăn xong, anh ấy ra quầy dịch vụ dùng điện thoại thanh toán và lấy hóa đơn.", "Thanh toán hóa đơn là 结账."),
        ],
        o=[
            ("Món ăn của quán này quả nhiên ngon đúng như lời đồn.", "这 家 店 的 菜 果然 像 听说 的 那么 美味 。", []),
            ("Dịp lễ đi du lịch nhất định phải đặt khách sạn trước.", "节日 去 旅游 一定 要 提前 预订 酒店 。", []),
            ("Ngoài ra, phong tục đón lễ ở mỗi miền đều có nét riêng.", "此外 ， 每 个 地方 过节 的 习俗 都 各 有 特色 。", []),
            ("Sắp muộn rồi, bạn mau lên xe đi!", "快 迟到 了 ， 你 赶紧 上 车 吧 ！", []),
        ],
        t=[
            ("Quả nhiên anh ấy đến đúng giờ.", "他 果然 按时 到 了 。", ["果然 他 按时 到 了 。"]),
            ("Ngoài ra, đặt trước còn được hưởng giảm giá.", "此外 ， 提前 预订 还 可以 享受 折扣 。", ["此外 ， 提前 预订 还 能 享受 优惠 。"]),
            ("Xin hỏi tôi muốn thanh toán, tổng cộng bao nhiêu tiền?", "请问 我 要 结账 ， 一共 多少 钱 ？", ["麻烦 结账 ， 一共 多少 钱 ？"]),
            ("Hết cách rồi, chúng ta đành đợi ngày mai thôi.", "实在 太 无奈 了 ， 我们 只好 等 明天 吧 。", ["没 办法 ， 我们 无奈 之 下 只好 等 明天 了 。"]),
        ],
        w=(
            "Viết 4 câu kể về một trải nghiệm đón lễ truyền thống hoặc đặt bàn ăn cùng bạn bè/gia đình (dùng 传统, 预订, 果然, 此外).",
            "每 年 春节 ， 我们 全家 都 会 按照 传统 习俗 聚 在 一起 吃 年夜饭 。 怕 节日 前 餐厅 没 座位 ， 我 提前 两 周 就 赶紧 在 网上 预订 了 房间 。 到 了 那 天 一 看 ， 饭店 门口 果然 排 起 了 长 队 。 此外 ， 提前 预约 的 客人 结账 时 还 享受 了 九 折 优惠 ， 大家 吃 得 特别 开心 。",
        ),
    ),
    dict(
        id=7,
        topic="Thành ngữ & tư duy phản biện",
        core="片面 善于 尽力 语气 否定 成语 智慧 道理 思考 分析 角度 全面 客观 主观 结论 本质 现象",
        vi="Trí tuệ thành ngữ và tư duy đa chiều",
        zh="成语智慧与思辨",
        goal="Phân biệt rạch ròi từ loại 突然 vs. 忽然, rèn tư duy phản biện với 片面 / 善于 và giao tiếp chín chắn bằng 尽力 / 语气 / 否定.",
        g=[
            (
                "Phân biệt từ loại quan trọng: 突然 vs. 忽然",
                "突然 (tính từ + phó từ: 很突然 / 突然的变化 / 突然下雨) | 忽然 (CHỈ là phó từ: 忽然想起)",
                "Khi đứng trước động từ làm trạng ngữ, cả hai đều nghĩa 'đột nhiên/bỗng nhiên'. Điểm khác biệt mấu chốt ở HSK 5: 突然 là tính từ nên đứng sau 很, làm vị ngữ (这事太突然了), định ngữ (突然的决定); còn 忽然 tuyệt đối không dùng được như vậy.",
                [
                    ("这 个 变动 来 得 太 突然 了 ， 大家 一 时 都 没 做 好 准备 。", "Sự thay đổi này đến quá đột ngột, mọi người nhất thời đều chưa chuẩn bị kịp."),
                    ("讨论 到 一半 时 ， 她 忽然 想 起 一 个 成语 ， 立刻 打开 了 大家 的 思路 。", "Đang thảo luận giữa chừng, cô ấy bỗng nhớ ra một câu thành ngữ, lập tức mở ra mạch tư duy cho cả nhóm."),
                ],
            ),
            (
                "Tư duy sắc bén & đa chiều: 片面 / 善于",
                "看 问题 不 能 片面 | 善于 + Động từ (giỏi về, khéo biết cách)",
                "片面 chỉ cách nhìn phiến diện, một chiều (trái với 全面). 善于 là động từ trang trọng cực hay dùng để khen năng lực tư duy và học hỏi (善于 思考, 善于 倾听, 善于 总结).",
                [
                    ("只 凭 表面 现象 下 结论 太 片面 了 ， 必须 从 多 个 角度 全面 分析 。", "Chỉ dựa vào hiện tượng bề ngoài mà kết luận thì quá phiến diện, phải phân tích toàn diện từ nhiều góc độ."),
                    ("有 智慧 的 人 往往 善于 从 别人 的 经验 中 总结 道理 。", "Người có trí tuệ thường khéo đúc kết đạo lý từ kinh nghiệm của người khác."),
                ],
            ),
            (
                "Bản lĩnh trao đổi chín chắn: 尽力 / 语气 / 否定",
                "已经 尽力 了 | 语气 温和 / 冷静 | 不 轻易 否定",
                "尽力 là cố gắng dốc hết sức; 语气 là ngữ khí, giọng điệu (cùng một lời góp ý nhưng đổi 语气 sẽ tạo hiệu quả hoàn toàn khác); 否定 là phủ định, bác bỏ quan điểm hoặc công sức của ai đó.",
                [
                    ("只要 我们 已经 尽力 了 ， 就 不 应该 因为 一 次 失误 而 全面 否定 自己 。", "Chỉ cần chúng ta đã cố gắng hết sức thì không nên vì một lần sai sót mà phủ định sạch trơn bản thân."),
                    ("提 反对 意见 时 注意 语气 客气 一些 ， 对方 才 更 容易 听 进去 。", "Khi đưa ý kiến trái chiều hãy chú ý giữ giọng điệu lịch sự hơn chút, đối phương mới dễ tiếp thu."),
                ],
            ),
        ],
        d=(
            "Tiểu Nguyệt trao đổi với cô Lâm về cách học thành ngữ Trung Hoa và rèn tư duy nhìn nhận vấn đề đa chiều.",
            [
                ("小月", "老师 ， 我 最近 学 了 不少 中国 成语 ， 发现 背后 都 藏 着 深刻 的 智慧 。", "Thưa cô, gần đây em học được khá nhiều thành ngữ Trung Quốc, phát hiện đằng sau đều ẩn chứa trí tuệ sâu sắc."),
                ("林老师", "是 的 ， 成语 往往 用 四 个 字 概括 复杂 的 道理 ， 能 帮助 我们 透过 现象 看 本质 。", "Đúng vậy, thành ngữ thường dùng bốn chữ gói gọn đạo lý phức tạp, giúp ta nhìn xuyên qua hiện tượng để thấy bản chất."),
                ("小月", "刚才 听 您 这么 一 说 ， 我 忽然 明白 为什么 看 问题 绝对 不 能 片面 了 。", "Vừa nghe cô nói thế, em bỗng hiểu ra tại sao nhìn nhận vấn đề tuyệt đối không thể phiến diện."),
                ("林老师", "没错 ， 很 多 人 习惯 凭 主观 印象 做 判断 ， 甚至 轻易 否定 别人 的 观点 。", "Đúng rồi, nhiều người quen phán đoán theo ấn tượng chủ quan, thậm chí dễ dàng phủ định quan điểm của người khác."),
                ("小月", "在 工作 讨论 中 也 一样 ， 即使 意见 不同 ， 说话 的 语气 也 要 保持 客观 温和 。", "Trong thảo luận công việc cũng vậy, kể cả bất đồng ý kiến thì giọng điệu nói chuyện cũng phải giữ khách quan ôn hòa."),
                ("林老师", "说 得 太 好 了 ！ 真正 聪明 的 人 既 尽力 表达 立场 ， 又 善于 倾听 各种 角度 的 声音 。", "Nói hay lắm! Người thật sự thông minh vừa cố hết sức bày tỏ lập trường, vừa khéo lắng nghe tiếng nói từ nhiều góc độ."),
            ],
        ),
        tf=[
            ("老师 认为 学习 成语 有助于 我们 透过 现象 看 清 本质 。", True, "Cô Lâm nói: 能帮助我们透过现象看本质。"),
            ("小月 觉得 工作 讨论 意见 不同 时 ， 语气 强烈 一点儿 更 有效 。", False, "Tiểu Nguyệt khuyên ngược lại: 说话的语气也要保持客观温和。"),
        ],
        f=[
            ("这 个 通知 来 得 太 __ 了 ， 大家 一点儿 准备 都 没有 。", "突然 忽然 善于", "突然", "Thông báo này đến quá đột ngột, mọi người chẳng kịp chuẩn bị gì cả.", "Đứng sau phó từ mức độ 太 làm vị ngữ chỉ dùng tính từ 突然 (không dùng 忽然)."),
            ("只 听 一 个 人 的 说法 就 下 结论 ， 显得 太 __ 了 。", "片面 全面 客观", "片面", "Chỉ nghe lời nói từ một phía đã vội kết luận thì trông quá phiến diện.", "Một chiều, phiến diện là 片面."),
            ("优秀 的 领导 总是 __ 发现 每 位 员工 的 优点 。", "善于 否定 突然", "善于", "Người lãnh đạo giỏi luôn khéo phát hiện ưu điểm của từng nhân viên.", "Giỏi về, khéo làm gì dùng 善于."),
            ("他 说话 的 __ 很 温和 ， 从来 不 让 人 感到 尴尬 。", "语气 智慧 道理", "语气", "Giọng điệu nói chuyện của anh ấy rất ôn hòa, chưa bao giờ khiến người khác thấy ngượng ngùng.", "Giọng điệu, ngữ khí là 语气."),
            ("在 没有 调查 清楚 之前 ， 不要 急 着 __ 这 个 新 想法 。", "否定 尽力 思考", "否定", "Trước khi điều tra rõ ràng, đừng vội phủ định ý tưởng mới này.", "Phủ định, bác bỏ là 否定."),
        ],
        o=[
            ("Quyết định này thực sự quá đột ngột.", "这 个 决定 实在 太 突然 了 。", []),
            ("Cô ấy rất khéo phân tích vấn đề từ góc độ khách quan.", "她 很 善于 从 客观 的 角度 分析 问题 。", []),
            ("Chỉ cần đã dốc hết sức thì không có gì phải hối hận.", "只要 已经 尽力 了 ， 就 没有 什么 可 后悔 的 。", []),
            ("Đừng chỉ nhìn hiện tượng bề ngoài mà đưa ra kết luận phiến diện.", "别 只 看 表面 现象 就 得出 片面 的 结论 。", []),
        ],
        t=[
            ("Đang đi đường, tôi bỗng nhớ ra quên mang chìa khóa.", "走 在 路上 ， 我 忽然 想 起 忘 带 钥匙 了 。", ["走 在 路上 ， 我 突然 想 起 忘 带 钥匙 了 。"]),
            ("Nhìn nhận vấn đề không thể quá phiến diện.", "看 问题 不 能 太 片面 。", ["看 问题 不 可以 太 片面 。"]),
            ("Anh ấy rất khéo giao tiếp với khách hàng.", "他 很 善于 跟 客户 沟通 。", ["他 非常 善于 和 客户 沟通 。"]),
            ("Hãy chú ý giọng điệu khi góp ý cho đồng nghiệp.", "给 同事 提 建议 时 要 注意 语气 。", ["向 同事 提 意见 时 请 注意 语气 。"]),
        ],
        w=(
            "Viết 4 câu trình bày cách bạn rèn tư duy đa chiều khi tranh luận hoặc giải quyết vấn đề (dùng 片面, 善于, 语气, 否定).",
            "在 信息 复杂 的 时代 ， 我们 看 问题 一定 不 能 片面 。 面对 突发 状况 时 ， 应该 先 冷静 思考 ， 从 多 个 角度 客观 分析 本质 原因 。 在 团队 讨论 中 ， 要 善于 倾听 不同 声音 ， 不要 因为 观点 相反 就 急 着 否定 对方 。 只要 我们 尽力 沟通 并 保持 温和 的 语气 ， 往往 能 找到 更 全面 的 解决 办法 。",
        ),
    ),
    dict(
        id=8,
        topic="Quan hệ đồng nghiệp & thấu cảm",
        core="彼此 倒是 相处 似乎 整体 安慰 沟通 合作 配合 团队 效率 员工 领导 咨询 推荐 信任 总体",
        vi="Ứng xử và giao tiếp nơi công sở",
        zh="职场相处与沟通",
        goal="Phân biệt chuẩn xác 彼此 vs. 互相, dùng phó từ nhượng bộ đầy khéo léo 倒是 và vận dụng tự nhiên 相处 / 似乎 / 整体 / 安慰 trong giao tiếp công sở.",
        g=[
            (
                "Phân biệt đại từ và phó từ: 彼此 vs. 互相",
                "彼此 (đại từ: làm chủ/tân/định/trạng ngữ: 尊重彼此, 彼此之间) | 互相 (CHỈ làm phó từ trước V: 互相帮助)",
                "Cả hai đều diễn tả quan hệ hai chiều 'lẫn nhau'. 互相 chỉ đứng ngay trước động từ; còn 彼此 linh hoạt hơn nhiều vì là đại từ — có thể làm tân ngữ (理解 彼此), định ngữ (彼此 的 立场) hoặc ghép 彼此 之间.",
                [
                    ("同事 之间 只有 尊重 彼此 的 工作 节奏 ， 合作 效率 才 会 越来越 高 。", "Giữa đồng nghiệp chỉ khi tôn trọng nhịp làm việc của đôi bên thì hiệu suất hợp tác mới ngày càng cao."),
                    ("项目 遇到 困难 时 ， 各 部门 应该 互相 配合 ， 共同 承担 责任 。", "Khi dự án gặp khó khăn, các phòng ban nên phối hợp lẫn nhau, cùng nhau gánh vác trách nhiệm."),
                ],
            ),
            (
                "Nhượng bộ khéo léo & đảo nhẹ ý: 倒是",
                "[Điểm hạn chế / Dự đoán], … 倒是 + [Điểm sáng / Trái ngược] | A 倒是 [Được], 就是 B",
                "Phó từ cực kỳ bản xứ dùng để thừa nhận một khía cạnh trước khi chuyển ý ('thì cũng...', 'lại khá...', 'trái lại...'). Giúp lời nhận xét đồng nghiệp hoặc đánh giá phương án trở nên khách quan, mềm mại và giàu EQ.",
                [
                    ("新 来 的 员工 经验 虽 少 ， 学习 能力 倒是 很 强 ， 适应 非常 快 。", "Nhân viên mới tuy kinh nghiệm còn ít, nhưng khả năng học hỏi lại rất tốt, thích nghi cực nhanh."),
                    ("这 个 方案 听 起来 倒是 很 有 创意 ， 就是 整体 成本 稍微 高 了 一点儿 。", "Phương án này nghe thì cũng rất sáng tạo đấy, chỉ có điều chi phí tổng thể hơi cao một chút."),
                ],
            ),
            (
                "Thấu cảm & nhìn đại cục: 相处 / 似乎 / 整体 / 安慰",
                "相处 愉快 | 似乎 + V/Adj (dường như) | 从 整体 来 看 | 安慰 + [Ai đó]",
                "相处 chỉ cách cư xử, chung sống lâu dài; 似乎 diễn tả phán đoán nhẹ nhàng tránh quy chụp; 整体 giúp đánh giá theo đại cục thay vì tiểu tiết; 安慰 là lời động viên, xoa dịu khi đồng nghiệp áp lực.",
                [
                    ("小月 平时 很 容易 相处 ， 最近 似乎 因为 项目 压力 太 大 ， 情绪 有点儿 低 。", "Tiểu Nguyệt bình thường rất dễ gần, gần đây dường như vì áp lực dự án quá lớn nên tâm trạng hơi xuống."),
                    ("领导 安慰 他 说 ， 别 只 看 眼前 的 小 失误 ， 从 整体 来 看 这 次 表现 已经 很 出色 了 。", "Lãnh đạo an ủi anh ấy rằng đừng chỉ nhìn sai sót nhỏ trước mắt, xét trên tổng thể lần này thể hiện đã rất xuất sắc rồi."),
                ],
            ),
        ],
        d=(
            "A Nam chia sẻ với Giám đốc Châu về chút bất đồng giữa hai phòng ban và học cách ứng xử khéo léo nơi công sở.",
            [
                ("阿南", "周 经理 ， 最近 市场 部门 和 技术 部门 在 合作 上 似乎 有点儿 小 误会 。", "Giám đốc Châu, gần đây phòng Marketing và phòng Kỹ thuật dường như có chút hiểu lầm nhỏ trong lúc hợp tác."),
                ("周经理", "哦 ？ 具体 是 什么 情况 ？ 你们 平时 相处 得 一直 很 愉快 啊 。", "Ồ? Cụ thể là tình hình thế nào? Bình thường mọi người cư xử với nhau luôn rất hòa thuận vui vẻ mà."),
                ("阿南", "主要 是 进度 安排 不 一致 。 技术 部门 的 方案 倒是 非常 专业 ， 就是 沟通 时间 太 紧 了 。", "Chủ yếu là lịch tiến độ chưa khớp nhau. Phương án của phòng Kỹ thuật thì rất chuyên nghiệp đấy, chỉ có điều thời gian trao đổi gấp quá."),
                ("周经理", "原来 如此 。 不同 部门 合作 最 需要 理解 彼此 的 困难 ， 互相 多 照顾 一些 。", "Hóa ra là thế. Hợp tác giữa các phòng ban cần nhất là thấu hiểu khó khăn của đôi bên, hỗ trợ nhau nhiều hơn một chút."),
                ("阿南", "刚才 有 位 新 同事 因为 进度 延期 很 难过 ， 我 还 特意 安慰 了 他 几 句 。", "Vừa nãy có một đồng nghiệp mới vì tiến độ bị trễ mà rất buồn, tôi còn cố ý an ủi cậu ấy mấy câu."),
                ("周经理", "你 做 得 很 对 ！ 从 整体 效率 来 看 ， 保持 信任 与 良好 气氛 ， 团队 才 能 走 得 更 远 。", "Cậu làm rất đúng! Xét về hiệu suất tổng thể, giữ được niềm tin và bầu không khí tốt thì cả tập thể mới đi xa hơn được."),
            ],
        ),
        tf=[
            ("市场 部门 和 技术 部门 产生 误会 是 因为 技术 部门 的 方案 不 专业 。", False, "A Nam khen phương án của phòng Kỹ thuật rất chuyên nghiệp (方案倒是非常专业), vấn đề chủ yếu do lịch tiến độ và thời gian trao đổi gấp."),
            ("周 经理 认为 不同 部门 合作 应该 理解 彼此 的 困难 。", True, "Giám đốc Châu nói: 不同部门合作最需要理解彼此的困难。"),
        ],
        f=[
            ("长期 合作 的 伙伴 必须 尊重 __ 的 原则 与 立场 。", "彼此 互相 似乎", "彼此", "Đối tác hợp tác lâu dài bắt buộc phải tôn trọng nguyên tắc và lập trường của đôi bên.", "Làm định ngữ trước 的 chỉ dùng đại từ 彼此 (không dùng 互相)."),
            ("这 件 事 听 起来 __ 不 难 ， 做 起来 却 需要 很 多 耐心 。", "倒是 彼此 整体", "倒是", "Việc này nghe thì có vẻ không khó, nhưng làm rồi mới cần rất nhiều kiên nhẫn.", "Nhượng bộ trước khi chuyển ý bằng 却 dùng 倒是."),
            ("在 新 团队 里 学会 与 不同 性格 的 同事 __ 非常 重要 。", "相处 安慰 推荐", "相处", "Trong nhóm mới, học cách hòa hợp với đồng nghiệp nhiều tính cách khác nhau rất quan trọng.", "Cư xử, chung sống với nhau là 相处."),
            ("他 今天 一直 没 说话 ， __ 有 什么 烦恼 。", "似乎 整体 效率", "似乎", "Hôm nay anh ấy cứ im lặng mãi, dường như có chuyện phiền muộn gì đó.", "Dường như, có vẻ như là 似乎."),
            ("从 __ 来 看 ， 今年 团队 的 成绩 比 去年 提高 了 许多 。", "整体 咨询 彼此", "整体", "Xét trên tổng thể, thành tích của nhóm năm nay tăng hơn năm ngoái rất nhiều.", "Tổng thể, toàn cục là 整体."),
        ],
        o=[
            ("Giữa đồng nghiệp nên tôn trọng và thấu hiểu lẫn nhau.", "同事 之间 应该 互相 尊重 、 理解 彼此 。", ["同事 之间 应该 理解 彼此 、 互相 尊重 。"]),
            ("Cô ấy kinh nghiệm tuy ít nhưng tinh thần trách nhiệm lại rất cao.", "她 经验 虽 少 ， 责任 感 倒是 很 强 。", []),
            ("Hôm nay tinh thần giám đốc dường như tốt hơn nhiều.", "今天 经理 的 精神 似乎 好 多 了 。", ["经理 今天 的 精神 似乎 好 多 了 。"]),
            ("Lúc bạn bè gặp thất bại, chúng ta nên kịp thời an ủi họ.", "朋友 遇到 失败 时 ， 我们 应该 及时 安慰 他们 。", []),
        ],
        t=[
            ("Hai phòng ban nên phối hợp lẫn nhau để nâng cao hiệu suất.", "两 个 部门 应该 互相 配合 ， 提高 效率 。", ["两 个 部门 应当 互相 配合 来 提高 效率 。"]),
            ("Ý tưởng này nghe thì cũng hay, chỉ sợ thời gian không đủ.", "这 个 想法 听 起来 倒是 不错 ， 就是 怕 时间 不 够 。", ["这 个 主意 听 起来 倒是 很 好 ， 只 怕 时间 不 够 。"]),
            ("Anh ấy rất dễ gần, ai cũng thích làm việc cùng anh ấy.", "他 很 容易 相处 ， 大家 都 喜欢 跟 他 合作 。", ["他 非常 好 相处 ， 每 个 人 都 喜欢 和 他 一起 工作 。"]),
            ("Xét trên tổng thể, phương án này khá hợp lý.", "从 整体 来 看 ， 这 个 方案 比较 合理 。", ["总体 来 看 ， 这 个 方案 很 合理 。"]),
        ],
        w=(
            "Viết 4 câu chia sẻ bí quyết xây dựng mối quan hệ tốt đẹp với đồng nghiệp nơi công sở (dùng 彼此, 倒是, 相处, 整体).",
            "在 公司 工作 中 ， 同事 之间 能否 愉快 相处 ， 直接 影响 团队 的 整体 效率 。 合作 时 难免 会 出现 矛盾 ， 但 只要 大家 互相 尊重 、 理解 彼此 的 困难 ， 误会 就 很 容易 解决 。 当 有人 遇到 压力 似乎 失去 信心 时 ， 一 句 真诚 的 安慰 往往 能 带来 很 大 的 力量 。 能力 强 虽然 重要 ， 善于 沟通 与 配合 倒是 更 容易 赢得 长久 的 信任 。",
        ),
    ),
    dict(
        id=9,
        topic="Tổ chức, nguyên tắc & bản sắc",
        core="亲自 明明 讲究 地道 制度 秩序 独立 原则 遵守 执行 公平 个性 权利 义务 组织 明确 注重",
        vi="Cá tính độc lập và nguyên tắc",
        zh="独立人格与制度",
        goal="Phân biệt rành mạch 亲自 vs. 自己, nhấn mạnh sự thật hiển nhiên bằng 明明 và vận dụng sâu sắc 讲究 / 地道 / 制度 / 秩序 trong quản trị và rèn luyện bản lĩnh cá nhân.",
        g=[
            (
                "Phân biệt chuẩn xác: 亲自 vs. 自己",
                "亲自 + Động từ (đích thân — nhấn mạnh sự coi trọng/vị thế) | 自己 (đại từ đa năng: tự mình, bản thân)",
                "亲自 là phó từ, chỉ dùng cho người trực tiếp tự tay làm việc vốn có thể nhờ người khác (张总 亲自 检查, 亲自 接待), không làm chủ ngữ hay tân ngữ. 自己 là đại từ chỉ bản thân, nhấn mạnh tính tự chủ độc lập (坚持 自己 的 原则).",
                [
                    ("为了 确保 服务 质量 ， 张总 经常 亲自 去 现场 了解 客户 的 真实 反馈 。", "Để đảm bảo chất lượng dịch vụ, Tổng giám đốc Trương thường đích thân tới hiện trường tìm hiểu phản hồi thật của khách hàng."),
                    ("拥有 独立 人格 的 人 ， 既 能 坚持 自己 的 原则 ， 也 懂得 遵守 团队 制度 。", "Người có nhân cách độc lập vừa giữ vững được nguyên tắc của bản thân, vừa biết tuân thủ chế độ của tập thể."),
                ],
            ),
            (
                "Nhấn mạnh sự thật rõ mười mươi: 明明",
                "明明 + [Sự thật hiển nhiên]，却 / 怎么 + [Điều trái ngược vô lý]",
                "Phó từ khẳng định một thực tế rành rành không thể chối cãi, thường kết hợp với 却 hoặc câu hỏi phản vấn 怎么…呢 để bộc lộ sự ngạc nhiên hoặc bất bình trước hành động trái lẽ thường.",
                [
                    ("制度 里 明明 写 得 很 明确 ， 他 怎么 还 说 自己 不 知道 呢 ？", "Trong quy chế rõ ràng đã ghi rất rành mạch, sao anh ấy vẫn nói mình không biết thế nhỉ?"),
                    ("明明 是 大家 共同 努力 的 成果 ， 却 有 人 想 把 成绩 全 算 在 自己 头 上 。", "Rõ ràng là thành quả nỗ lực chung của cả tập thể, thế mà lại có người muốn tính hết thành tích cho riêng mình."),
                ],
            ),
            (
                "Kỷ cương & sự chỉn chu: 讲究 / 地道 / 制度 / 秩序",
                "讲究 + [Nguyên tắc/Chất lượng] | 地道 (dìdao: chuẩn gốc, thuần thục) | 公平 的 制度 | 维护 秩序",
                "讲究 nghĩa là chú trọng, cầu kỳ có tiêu chuẩn cao (讲究 效率, 讲究 公平); 地道 (đọc thanh nhẹ dìdao) khen ngôn ngữ, ẩm thực hay tác phong 'chuẩn bản xứ, chính gốc'; 制度 là chế độ/quy định; 秩序 là trật tự, nề nếp.",
                [
                    ("成熟 的 组织 必须 建立 公平 透明 的 制度 ， 这样 才 能 维护 良好 的 秩序 。", "Tổ chức trưởng thành phải thiết lập chế độ công bằng minh bạch, như vậy mới duy trì được trật tự tốt đẹp."),
                    ("他 做 事 一向 讲究 原则 与 细节 ， 连 中文 也 说 得 非常 地道 。", "Anh ấy làm việc xưa nay rất chú trọng nguyên tắc và chi tiết, ngay cả tiếng Trung cũng nói cực kỳ chuẩn bản xứ."),
                ],
            ),
        ],
        d=(
            "Giám đốc Lý và Tổng giám đốc Trương trao đổi về cách vừa xây dựng chế độ công bằng vừa tôn trọng cá tính độc lập của nhân sự.",
            [
                ("李经理", "张总 ， 您 今天 怎么 亲自 来 仓库 检查 流程 了 ？ 这 事 交 给 我们 就 行 。", "Tổng giám đốc Trương, sao hôm nay anh lại đích thân tới kho kiểm tra quy trình thế? Việc này giao cho bọn em là được rồi."),
                ("张总", "质量 关 必须 抓 严 ， 我 亲自 看 一 遍 心里 才 踏实 。 刚才 发现 现场 秩序 保持 得 很 不错 ！", "Khâu chất lượng phải siết chặt, tôi đích thân xem một lượt trong lòng mới yên tâm. Vừa nãy thấy trật tự hiện trường giữ rất tốt!"),
                ("李经理", "主要 是 上 个 季度 明确 了 考核 与 奖励 制度 ， 大家 清楚 自己 的 权利 和 义务 ， 执行 起来 自然 规范 。", "Chủ yếu do quý trước đã làm rõ chế độ đánh giá và khen thưởng, mọi người hiểu rõ quyền lợi và nghĩa vụ của mình nên thực thi tự nhiên vào khuôn khổ."),
                ("张总", "不过 有 个别 部门 明明 已经 制定 了 标准 ， 却 没有 严格 遵守 ， 这 点 要 及时 纠正 。", "Tuy nhiên có vài bộ phận rõ ràng đã đề ra tiêu chuẩn rồi nhưng lại không tuân thủ nghiêm ngặt, điểm này phải chấn chỉnh kịp thời."),
                ("李经理", "明白 ！ 管理 既 要 讲究 公平 与 原则 ， 也 要 尊重 员工 独立 思考 的 个性 。", "Em hiểu rồi! Quản lý vừa phải chú trọng công bằng và nguyên tắc, vừa phải tôn trọng cá tính tư duy độc lập của nhân viên."),
                ("张总", "说 得 很 对 。 只有 制度 完善 、 服务 地道 ， 企业 才 能 真正 赢得 市场 尊重 。", "Nói rất đúng. Chỉ khi chế độ hoàn thiện, dịch vụ chuẩn mực thì doanh nghiệp mới thật sự giành được sự tôn trọng của thị trường."),
            ],
        ),
        tf=[
            ("张总 认为 现场 检查 没 必要 亲自 去 ， 只要 听 汇报 就 够 了 。", False, "Tổng giám đốc Trương đích thân xuống kho và nói: 我亲自看一遍心里才踏实。"),
            ("李 经理 觉得 管理 应该 同时 注重 公平 原则 和 员工 的 独立 个性 。", True, "Giám đốc Lý khẳng định: 管理既要讲究公平与原则，也要尊重员工独立思考的个性。"),
        ],
        f=[
            ("为了 表示 真诚 ， 老板 __ 去 机场 迎接 了 这 位 重要 客户 。", "亲自 自己 明明", "亲自", "Để bày tỏ sự chân thành, ông chủ đích thân ra sân bay đón vị khách hàng quan trọng này.", "Nhấn mạnh người có vị trí tự mình làm việc quan trọng dùng 亲自."),
            ("今天 __ 是 周末 ， 他 却 还 在 办公室 里 加班 写 报告 。", "明明 亲自 独立", "明明", "Hôm nay rõ ràng là cuối tuần, thế mà anh ấy vẫn đang tăng ca viết báo cáo ở văn phòng.", "Nhấn mạnh sự thật rõ ràng đi kèm 却 dùng 明明."),
            ("这 家 餐厅 非常 __ 原料 的 新鲜 ， 评价 一直 很 好 。", "讲究 遵守 执行", "讲究", "Nhà hàng này rất chú trọng sự tươi ngon của nguyên liệu, đánh giá luôn rất tốt.", "Chú trọng, cầu kỳ về tiêu chuẩn là 讲究."),
            ("他 在 北京 生活 了 十 年 ， 普通话 说 得 特别 __ 。", "地道 公平 明确", "地道", "Anh ấy sống ở Bắc Kinh mười năm rồi, tiếng phổ thông nói cực kỳ chuẩn bản xứ.", "Chuẩn gốc, thuần thục như bản xứ là 地道."),
            ("每 个 人 都 应该 自觉 排队 ， 共同 维护 公共 __ 。", "秩序 个性 义务", "秩序", "Mỗi người đều nên tự giác xếp hàng, cùng nhau duy trì trật tự công cộng.", "Trật tự chung là 秩序."),
        ],
        o=[
            ("Tổng giám đốc đích thân chủ trì cuộc họp quan trọng này.", "张总 亲自 主持 了 这 次 重要 会议 。", []),
            ("Rõ ràng là anh ấy sai trước, sao lại còn trách người khác?", "明明 是 他 先 错 了 ， 怎么 还 怪 别人 ？", []),
            ("Mọi người đều phải nghiêm túc tuân thủ chế độ công ty.", "每 个 人 都 必须 严格 遵守 公司 制度 。", []),
            ("Làm việc phải chú trọng phương pháp và hiệu suất.", "做 事情 要 讲究 方法 和 效率 。", ["做 事情 要 讲究 效率 和 方法 。"]),
        ],
        t=[
            ("Mẹ tôi đích thân nấu một bữa món ăn chuẩn vị quê nhà.", "妈妈 亲自 做 了 一 顿 地道 的 家乡 菜 。", ["我 妈妈 亲自 做 了 一 顿 很 地道 的 家乡 菜 。"]),
            ("Rõ ràng trời đang nắng, sao đột nhiên lại đổ mưa rồi?", "明明 刚才 还 晴天 ， 怎么 突然 下雨 了 ？", ["刚才 明明 是 晴天 ， 怎么 突然 下雨 了 ？"]),
            ("Người trưởng thành phải có năng lực suy nghĩ độc lập.", "成年 人 应该 有 独立 思考 的 能力 。", ["成熟 的 人 必须 具备 独立 思考 的 能力 。"]),
            ("Chế độ công bằng giúp tổ chức duy trì trật tự tốt.", "公平 的 制度 能 帮助 组织 维护 良好 的 秩序 。", ["公平 的 制度 有助于 组织 保持 良好 秩序 。"]),
        ],
        w=(
            "Viết 4 câu bàn về mối quan hệ giữa cá tính độc lập và việc tuân thủ nguyên tắc, chế độ trong tập thể (dùng 独立, 制度, 秩序, 讲究).",
            "在 现代 社会 中 ， 我们 既 要 培养 独立 的 思考 能力 ， 也 要 尊重 集体 的 管理 制度 。 如果 每 个 人 都 只 顾 自己 而 忽视 原则 ， 组织 就 很 难 维护 良好 的 秩序 。 真正 成熟 的 团队 既 讲究 公平 透明 的 执行 标准 ， 又 给予 员工 展现 个性 的 空间 。 明确 权利 与 义务 之后 ， 大家 才 能 在 自由 与 纪律 之间 找到 平衡 。",
        ),
    ),
    dict(
        id=10,
        topic="Tranh luận & thuyết phục",
        core="显示 显得 毕竟 始终 说服 差距 成熟 辩论 观点 证据 逻辑 客观 有力 优势 不足 对比 强调",
        vi="Nghệ thuật tranh luận và thuyết phục",
        zh="辩论与说服艺术",
        goal="Phân biệt chuẩn xác 显示 vs. 显得, chốt lập luận sắc bén bằng 毕竟 và làm chủ nghệ thuật thuyết phục với 始终 / 说服 / 差距 / 成熟.",
        g=[
            (
                "Phân biệt động từ dễ nhầm: 显示 vs. 显得",
                "显示 + [Dữ liệu / Kết quả / Năng lực] (hiển thị, cho thấy) | 显得 + [Tính từ] (trông có vẻ)",
                "显示 mang tân ngữ khách quan để đưa ra bằng chứng, số liệu hay thể hiện năng lực (数据 显示, 显示 出 优势). 显得 đi kèm tính từ để miêu tả ấn tượng, dáng vẻ bên ngoài (显得 成熟, 显得 客观 有力).",
                [
                    ("最 新 的 市场 调查 数据 显示 ， 我们 的 产品 在 质量 方面 优势 明显 。", "Số liệu khảo sát thị trường mới nhất cho thấy sản phẩm của chúng ta có ưu thế rõ rệt về chất lượng."),
                    ("在 激烈 的 辩论 中 ， 保持 冷静 会 让 你 的 观点 显得 更加 客观 有力 。", "Trong cuộc tranh luận gay gắt, giữ sự bình tĩnh sẽ khiến quan điểm của bạn trông khách quan và thuyết phục hơn hẳn."),
                ],
            ),
            (
                "Chốt lý lẽ mang tính quyết định: 毕竟",
                "[Thực tế / Nhượng bộ], 毕竟 + [Lý do gốc rễ khó bác bỏ]",
                "Phó từ cực kỳ sắc bén trong tranh luận và thuyết phục ('suy cho cùng thì...', 'dù sao đi nữa thì...'), dùng để đưa ra lý do cốt lõi khiến người nghe dễ đồng thuận hoặc nhìn nhận bao dung hơn.",
                [
                    ("虽然 新 方案 还 有 一点儿 不足 ， 但 毕竟 为 公司 节省 了 大量 成本 ， 值得 尝试 。", "Tuy phương án mới vẫn còn chút thiếu sót, nhưng suy cho cùng đã tiết kiệm cho công ty rất nhiều chi phí nên rất đáng thử."),
                    ("别 对 新 同事 要求 太 严格 了 ， 他 毕竟 刚 毕业 ， 成长 需要 时间 。", "Đừng yêu cầu quá khắt khe với đồng nghiệp mới, dù sao cậu ấy cũng mới ra trường, trưởng thành cần có thời gian."),
                ],
            ),
            (
                "Bản lĩnh tranh luận chín chắn: 始终 / 说服 / 差距 / 成熟",
                "始终 + V (trước sau như một) | 说服 + [Đối phương] | 缩小 差距 | 走 向 成熟",
                "始终 nhấn mạnh sự kiên định xuyên suốt; 说服 là thuyết phục người khác tin theo bằng lý lẽ; 差距 chỉ khoảng cách chênh lệch; 成熟 mô tả sự trưởng thành của con người lẫn độ hoàn thiện của ý tưởng/sản phẩm.",
                [
                    ("要 想 说服 对方 接受 你 的 观点 ， 始终 要 用 事实 、 证据 和 逻辑 说话 。", "Muốn thuyết phục đối phương chấp nhận quan điểm của bạn, trước sau đều phải nói chuyện bằng sự thật, bằng chứng và logic."),
                    ("面对 彼此 的 差距 并 不断 改进 不足 ， 正 是 团队 走 向 成熟 的 标志 。", "Đối diện với khoảng cách chênh lệch của nhau và không ngừng khắc phục thiếu sót, đó chính là dấu hiệu tập thể đang đi tới sự trưởng thành."),
                ],
            ),
        ],
        d=(
            "Trước buổi bảo vệ phương án hợp tác với đối tác lớn, A Nam luyện tập kỹ năng tranh luận và thuyết phục cùng Tổng giám đốc Trương.",
            [
                ("阿南", "张总 ， 明天 的 合作 谈判 客户 肯定 会 提出 很 多 质疑 ， 我 担心 自己 难以 说服 他们 。", "Tổng giám đốc Trương, buổi đàm phán hợp tác ngày mai khách hàng chắc chắn sẽ đặt nhiều câu hỏi chất vấn, tôi lo mình khó thuyết phục được họ."),
                ("张总", "别 紧张 。 你 的 方案 逻辑 清晰 ， 数据 也 显示 我们 在 服务 效率 上 有 明显 优势 。", "Đừng căng thẳng. Phương án của cậu logic rõ ràng, dữ liệu cũng cho thấy chúng ta có ưu thế rõ rệt về hiệu suất dịch vụ."),
                ("阿南", "可 对比 行业 领先 企业 ， 我们 在 品牌 名气 上 确实 还 存在 一定 差距 。", "Nhưng so với doanh nghiệp dẫn đầu ngành, chúng ta quả thật vẫn tồn tại khoảng cách nhất định về danh tiếng thương hiệu."),
                ("张总", "大方 承认 不足 反而 会 让 我们 显得 更 真诚 、 更 成熟 。 毕竟 客户 最 看重 的 是 实际 价值 。", "Thẳng thắn cởi mở thừa nhận thiếu sót ngược lại sẽ khiến chúng ta trông chân thành và chín chắn hơn. Suy cho cùng điều khách hàng coi trọng nhất là giá trị thực tế."),
                ("阿南", "我 明白 了 ！ 辩论 不 是 为了 战胜 对方 ， 而 是 要 用 客观 证据 帮 客户 看 清 合作 好处 。", "Tôi hiểu rồi! Tranh luận không phải để thắng áp đảo đối phương, mà là dùng bằng chứng khách quan giúp khách hàng thấy rõ lợi ích hợp tác."),
                ("张总", "没错 ！ 明天 始终 保持 微笑 与 冷静 ， 重点 强调 我们 的 长期 支持 ， 一定 能 赢得 认可 。", "Chuẩn luôn! Ngày mai trước sau cứ giữ nụ cười và sự bình tĩnh, nhấn mạnh trọng tâm vào cam kết hỗ trợ dài hạn của chúng ta, nhất định sẽ giành được sự công nhận."),
            ],
        ),
        tf=[
            ("张总 建议 阿南 在 谈判 时 隐藏 品牌 名气 上 的 差距 。", False, "Tổng giám đốc Trương khuyên thẳng thắn thừa nhận thiếu sót để trông chân thành và chín chắn hơn."),
            ("阿南 认为 辩论 的 目的 是 用 客观 证据 帮 客户 看 清 合作 价值 。", True, "A Nam nói rõ: 辩论不是为了战胜对方，而是要用客观证据帮客户看清合作好处。"),
        ],
        f=[
            ("电脑 屏幕 上 __ 会议 将 在 十 分钟 后 正式 开始 。", "显示 显得 始终", "显示", "Trên màn hình máy tính hiển thị cuộc họp sẽ chính thức bắt đầu sau mười phút nữa.", "Hiển thị thông tin, dữ liệu dùng 显示."),
            ("穿 上 这 套 白色 西装 以后 ， 他 整 个 人 __ 特别 精神 。", "显得 显示 说服", "显得", "Mặc bộ vest màu trắng này vào, trông cả người anh ấy tràn đầy sức sống hẳn lên.", "Nối với tính từ tả vẻ ngoài trông ra sao dùng 显得."),
            ("虽然 过程 很 辛苦 ， 但 __ 积累 了 宝贵 的 实践 经验 。", "毕竟 始终 差距", "毕竟", "Tuy quá trình rất vất vả, nhưng suy cho cùng cũng tích lũy được kinh nghiệm thực tiễn quý giá.", "Chốt lý do cốt lõi không thể phủ nhận dùng 毕竟."),
            ("不管 遇到 多 大 困难 ， 她 __ 坚持 自己 的 原则 与 理想 。", "始终 毕竟 成熟", "始终", "Dù gặp khó khăn lớn đến đâu, cô ấy trước sau như một vẫn giữ vững nguyên tắc và lý tưởng.", "Kiên định từ đầu đến cuối dùng 始终."),
            ("她 凭借 充分 的 证据 和 清晰 的 逻辑 ， 终于 成功 __ 了 专家 。", "说服 显示 对比", "说服", "Nhờ bằng chứng đầy đủ và logic rõ ràng, cô ấy cuối cùng đã thuyết phục thành công các chuyên gia.", "Thuyết phục ai đó dùng 说服."),
        ],
        o=[
            ("Kết quả khảo sát cho thấy người trẻ ngày càng chú trọng sức khỏe.", "调查 结果 显示 ， 年轻 人 越来越 注重 健康 。", []),
            ("Dù sao anh ấy cũng là lần đầu tham gia tranh luận, thể hiện vậy đã tốt lắm rồi.", "他 毕竟 是 第 一 次 参加 辩论 ， 表现 得 已经 很 好 了 。", ["毕竟 他 是 第 一 次 参加 辩论 ， 表现 得 已经 很 好 了 。"]),
            ("Giữ thái độ bình tĩnh khiến lập luận của bạn trông chín chắn hơn.", "保持 冷静 会 让 你 的 观点 显得 更 成熟 。", []),
            ("Chúng ta phải đối diện với khoảng cách và không ngừng tiến bộ.", "我们 要 面对 差距 ， 不断 进步 。", []),
        ],
        t=[
            ("Dữ liệu cho thấy phương án của chúng ta có ưu thế rõ rệt.", "数据 显示 我们 的 方案 有 明显 优势 。", ["数据 显示 ， 我们 的 方案 具有 明显 优势 。"]),
            ("Nói chuyện có logic sẽ khiến bạn trông rất chuyên nghiệp.", "说话 有 逻辑 会 让 你 显得 很 专业 。", ["表达 有 逻辑 会 让 你 显得 非常 专业 。"]),
            ("Suy cho cùng sức khỏe vẫn là quan trọng nhất.", "毕竟 健康 才 是 最 重要 的 。", ["健康 毕竟 是 最 重要 的 。"]),
            ("Anh ấy trước sau vẫn kiên trì thuyết phục khách hàng bằng sự thật.", "他 始终 坚持 用 事实 说服 客户 。", ["他 始终 用 事实 来 说服 客户 。"]),
        ],
        w=(
            "Viết 4 câu chia sẻ kinh nghiệm tranh luận văn minh và thuyết phục người khác trong học tập hoặc công việc (dùng 显得, 毕竟, 始终, 说服).",
            "真正 优秀 的 辩论 不 是 争 谁 对 谁 错 ， 而 是 用 理性 与 逻辑 说服 对方 。 当 我们 用 客观 数据 显示 观点 的 优势 时 ， 表达 自然 会 显得 更加 有力 。 即使 双方 的 想法 存在 差距 ， 也 要 始终 保持 尊重 与 冷静 ， 倾听 对方 的 理由 。 毕竟 沟通 的 最终 目标 是 达成 一致 ， 这 也 是 一 个 人 走 向 成熟 的 体现 。",
        ),
    ),
]
