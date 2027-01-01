# Bài học HSK 6, do Gemini soạn. Dựng bằng build456.py

LESSONS_11_20 = [
    dict(
        id=11,
        topic="Giao thông, năng lượng & môi trường",
        core="保障 抵达 代价 规范 能源 排放 节能 燃料 电力 生态 轨道 消耗 运行 检测 清洁 循环 太阳能 动不动 担保 谋求",
        vi="Giao thông tương lai và năng lượng sạch",
        zh="未来出行与绿色能源",
        goal="Vận dụng khẩu ngữ sắc bén 动不动就…, phân biệt chuẩn 保障 vs. 担保, và làm chủ bộ từ HSK 6 (抵达, 代价, 规范, 谋求) khi bàn luận về giao thông xanh, năng lượng tái tạo và phát triển bền vững.",
        g=[
            (
                "Phàn nàn tần suất lặp lại dễ dàng: 动不动就…",
                "Chủ ngữ + 动不动 + 就 + [Hành vi / Hiện tượng tiêu cực lặp lại]",
                "Nghĩa là 'hơi một tí là..., động một tí là...', dùng trong cả khẩu ngữ lẫn bình luận sắc sảo để chỉ một sự việc xảy ra quá thường xuyên chỉ vì nguyên nhân nhỏ, thường mang sắc thái sốt ruột hoặc phê phán.",
                [
                    ("那 批 旧 货车 动不动 就 出现 故障 ， 严重 影响 了 货物 准时 抵达 。", "Lô xe tải cũ đó hơi một tí là hỏng hóc, ảnh hưởng nghiêm trọng đến việc hàng hóa đến nơi đúng giờ."),
                    ("高峰 期间 城市 道路 动不动 就 堵车 ， 消耗 了 大量 燃料 和 时间 。", "Vào giờ cao điểm đường phố đô thị động một tí là tắc nghẽn, tiêu hao lượng lớn nhiên liệu và thời gian."),
                ],
            ),
            (
                "Phân biệt chuẩn xác HSK 6: 保障 vs. 担保",
                "保障 (bảo đảm an toàn, quyền lợi, vận hành, nguồn cung) | 担保 (bảo lãnh tài chính/pháp lý, cam kết chịu trách nhiệm thay)",
                "保障 mang tầm hệ thống, chỉ việc giữ vững an toàn, cuộc sống, nguồn năng lượng hay quyền lợi khỏi rủi ro (保障电力供应, 安全保障); 担保 dùng trong tài chính, hợp đồng hoặc lời hứa cá nhân khi đứng ra chịu trách nhiệm thay cho ai/việc gì (提供担保, 我拿信誉担保).",
                [
                    ("完善 的 充电 网络 与 严格 的 检测 制度 ， 才 能 保障 新能源 汽车 安全 运行 。", "Mạng lưới sạc hoàn thiện và chế độ kiểm định nghiêm ngặt mới có thể bảo đảm xe năng lượng mới vận hành an toàn."),
                    ("银行 要求 企业 提供 有效 担保 ， 才 批准 这 笔 绿色 改造 贷款 。", "Ngân hàng yêu cầu doanh nghiệp cung cấp bảo lãnh hợp lệ mới phê duyệt khoản vay cải tạo xanh này."),
                ],
            ),
            (
                "Bộ tứ học thuật về chuyển đổi xanh: 抵达 / 代价 / 规范 / 谋求",
                "顺利抵达 | 付出代价 | 行业规范 | 谋求长远发展",
                "Bốn từ khóa trang trọng giúp bạn thảo luận sâu về giao thông và năng lượng: 抵达 (đến nơi, trang trọng hơn 到达), 代价 (cái giá phải trả về môi trường/kinh tế), 规范 (quy chuẩn, chuẩn hóa), 谋求 (tìm kiếm, mưu cầu lợi ích hay phát triển bền vững).",
                [
                    ("如果 以 破坏 生态 为 代价 换取 短期 增长 ， 我们 终究 会 面临 更 大 的 危机 。", "Nếu đánh đổi bằng cái giá phá hủy hệ sinh thái để lấy tăng trưởng ngắn hạn, rốt cuộc chúng ta sẽ đối mặt với khủng hoảng lớn hơn."),
                    ("各地 正 加快 规范 清洁 能源 标准 ， 积极 谋求 经济 与 环保 的 双赢 。", "Các địa phương đang đẩy nhanh chuẩn hóa tiêu chuẩn năng lượng sạch, tích cực tìm kiếm thế đôi bên cùng thắng giữa kinh tế và bảo vệ môi trường."),
                ],
            ),
        ],
        d=(
            "A Nam và Giám đốc Châu trao đổi về kế hoạch thay thế đội xe vận tải cũ bằng xe điện sạch và xây dựng quy chuẩn vận hành xanh cho công ty.",
            [
                ("阿南", "周经理 ， 原来 的 燃油 货车 动不动 就 坏 在 半路 ， 上 周 又 耽误 了 两 批 货物 按时 抵达 。", "Thưa Giám đốc Châu, dàn xe tải chạy xăng cũ hơi tí là hỏng giữa đường, tuần trước lại làm trễ hai lô hàng đến nơi đúng hẹn."),
                ("周经理", "而且 燃料 消耗 和 尾气 排放 太 高 了 ， 从 长远 看 ， 我们 付出 的 经济 与 生态 代价 都 太 沉重 。", "Hơn nữa mức tiêu hao nhiên liệu và khí thải quá cao, nhìn dài hạn thì cái giá kinh tế và sinh thái chúng ta phải trả đều quá nặng nề."),
                ("阿南", "所以 我 建议 逐步 换 成 电动 货车 ， 结合 太阳能 发电 与 节能 调度 ， 把 绿色 交通 真正 落实 下来 。", "Vì vậy tôi đề xuất từng bước chuyển sang xe tải điện, kết hợp phát điện mặt trời và điều phối tiết kiệm năng lượng để triển khai thực chất giao thông xanh."),
                ("周经理", "方向 很 好 ， 但 电池 检测 和 充电 流程 必须 建立 统一 规范 ， 才 能 保障 昼夜 高效 运行 。", "Hướng đi rất tốt, nhưng khâu kiểm định pin và quy trình sạc phải lập quy chuẩn thống nhất mới bảo đảm vận hành hiệu suất cao suốt ngày đêm được."),
                ("阿南", "前期 改造 资金 比较 大 ， 听说 绿色 能源 基金 可以 提供 政策 担保 ， 降低 我们 的 贷款 成本 。", "Vốn cải tạo ban đầu khá lớn, nghe nói quỹ năng lượng xanh có thể cung cấp bảo lãnh chính sách, giúp giảm chi phí vay vốn của chúng ta."),
                ("周经理", "太 好 了 ！ 你 尽快 整理 评估 报告 ， 转型 不 只 是 环保 ， 更 是 为 企业 谋求 可持续 发展 的 未来 。", "Tuyệt quá! Cậu sớm hoàn thiện báo cáo đánh giá nhé, chuyển đổi không chỉ là bảo vệ môi trường mà còn là tìm kiếm tương lai phát triển bền vững cho doanh nghiệp."),
            ],
        ),
        tf=[
            ("公司 原来 的 燃油 货车 经常 在 途中 出现 故障 ， 影响 货物 准时 抵达 。", True, "A Nam nói rõ: 原来的燃油货车动不动就坏在半路，上周又耽误了两批货物按时抵达。"),
            ("周经理 认为 只 要 换 成 电动 货车 ， 就 不 需要 建立 充电 和 检测 规范 。", False, "Giám đốc Châu nhấn mạnh ngược lại: 电池检测和充电流程必须建立统一规范，才能保障昼夜高效运行。"),
        ],
        f=[
            ("这 辆 旧 汽车 跑 长途 时 __ 就 熄火 ， 实在 令 人 担心 。", "动不动 担保 抵达", "动不动", "Chiếc ô tô cũ này chạy đường dài hơi một tí là tắt máy, thật sự khiến người ta lo lắng.", "Mẫu câu 动不动就… diễn tả tình trạng lặp lại khó chịu."),
            ("完善 的 电力 调度 系统 能 有效 __ 城市 轨道 交通 的 安全 运行 。", "保障 担保 代价", "保障", "Hệ thống điều độ điện lực hoàn thiện có thể bảo đảm hiệu quả việc vận hành an toàn của giao thông đường sắt đô thị.", "Bảo đảm an toàn, vận hành mang tính hệ thống dùng 保障."),
            ("申请 这 项 节能 改造 贷款 时 ， 需要 由 信用 良好 的 机构 出面 __ 。", "担保 保障 规范", "担保", "Khi xin khoản vay cải tạo tiết kiệm năng lượng này, cần có tổ chức tín nhiệm tốt đứng ra bảo lãnh.", "Bảo lãnh tài chính/pháp lý dùng 担保."),
            ("过度 开采 无法 再生 的 燃料 ， 人类 必将 为 此 付出 沉重 的 生态 __ 。", "代价 规范 能源", "代价", "Khai thác quá mức nhiên liệu không tái tạo, nhân loại ắt sẽ phải trả cái giá sinh thái nặng nề vì điều đó.", "Cụm cố định HSK 6: 付出……代价 (trả giá)."),
            ("许多 国家 正在 积极 推广 太阳能 与 清洁 电力 ， 以 __ 绿色 低碳 发展 。", "谋求 抵达 消耗", "谋求", "Nhiều quốc gia đang tích cực quảng bá năng lượng mặt trời và điện sạch nhằm tìm kiếm sự phát triển xanh ít các-bon.", "Tìm kiếm/mưu cầu phát triển dài hạn dùng 谋求."),
        ],
        o=[
            ("Chuyến tàu cao tốc này dự kiến đến nơi đúng giờ lúc tám giờ tối.", "这 趟 高速 列车 预计 晚上 八 点 准时 抵达 。", ["这 趟 高速 列车 预计 在 晚上 八 点 准时 抵达 。"]),
            ("Chúng ta tuyệt đối không thể phát triển kinh tế với cái giá phá hủy sinh thái.", "我们 绝 不 能 以 破坏 生态 为 代价 发展 经济 。", ["绝 不 能 以 破坏 生态 为 代价 来 发展 经济 。"]),
            ("Chiếc máy cũ này động một tí là hỏng, ảnh hưởng nghiêm trọng đến tiến độ.", "这 台 旧 机器 动不动 就 故障 ， 严重 影响 进度 。", ["这 台 旧 机器 动不动 就 失灵 ， 严重 影响 了 进度 。"]),
            ("Xây dựng quy chuẩn kiểm định nghiêm ngặt mới bảo đảm được an toàn vận hành.", "建立 严格 的 检测 规范 才 能 保障 运行 安全 。", ["只有 建立 严格 的 检测 规范 ， 才 能 保障 安全 运行 。"]),
        ],
        t=[
            ("Tàu điện ngầm không chỉ tiết kiệm năng lượng mà còn giảm mạnh khí thải đô thị.", "轨道 交通 不仅 节能 ， 还 能 大幅度 减少 城市 尾气 排放 。", ["地铁 不仅 节能 ， 而且 能 大幅度 降低 城市 排放 。"]),
            ("Anh ấy hơi một tí là phàn nàn tắc đường, nhưng lại không chịu đi giao thông công cộng.", "他 动不动 就 抱怨 堵车 ， 却 不 愿意 坐 公共 交通 。", ["他 动不动 就 抱怨 路上 堵车 ， 但 又 不 肯 乘坐 公共 交通 。"]),
            ("Doanh nghiệp cần có bảo lãnh hợp lệ mới có thể nhận khoản vay dự án năng lượng sạch.", "企业 需要 有效 担保 才 能 获得 清洁 能源 项目 贷款 。", ["企业 必须 提供 有效 担保 ， 才 能 拿到 清洁 能源 贷款 。"]),
            ("Chuẩn hóa quy trình tuần hoàn pin là mấu chốt để ngành xe điện tìm kiếm tương lai bền vững.", "规范 电池 循环 流程 是 电动 汽车 行业 谋求 可持续 未来 的 关键 。", ["规范 电池 循环 回收 是 电动 车 行业 谋求 长远 发展 的 关键 。"]),
        ],
        w=(
            "Viết 4 câu trình bày góc nhìn của bạn về giao thông tương lai và năng lượng sạch (vận dụng 动不动就…, 保障, 代价, 规范 hoặc 谋求).",
            "过去 燃油 车 过度 消耗 能源 且 动不动 就 引发 堵塞 ， 让 城市 付出 了 沉重 的 生态 代价 。 如今 清洁 电力 、 太阳能 与 轨道 交通 迅速 发展 ， 为 绿色 出行 提供 了 坚实 保障 。 要 让 新能源 体系 长久 运行 ， 不仅 要 严格 规范 安全 检测 与 循环 利用 标准 ， 还 需 推动 行业 协作 。 只有 坚持 环保 与 科技 并行 ， 人类 才 能 真正 谋求 更加 洁净 、 高效 的 未来 。",
        ),
    ),
    dict(
        id=12,
        topic="Tâm thế thi đấu & tập trung cao độ",
        core="特意 就算 专注 信念 潜力 挫折 焦虑 坚定 竞赛 战胜 细致 身心 灰心 减压 用心 注重 拼搏 心态 疏忽",
        vi="Sự tập trung, tâm thế và tinh thần bền bỉ",
        zh="专注、心态与拼搏",
        goal="Phân biệt sắc thái 特意 vs. 故意, lập luận bản lĩnh bằng 就算…也…, và sử dụng tinh tế bộ từ 注重 / 拼搏 / 心态 / 疏忽 để bàn về tâm lý thi đấu, quản trị áp lực và sự tập trung đỉnh cao.",
        g=[
            (
                "Phân biệt sắc thái tinh tế: 特意 vs. 故意",
                "特意 (cất công, đặc biệt làm vì thiện ý/mục đích rõ) | 故意 (cố tình, cố ý — thường mang sắc thái tiêu cực hoặc trêu chọc)",
                "Cả hai đều dịch là 'cố ý/chủ đích', nhưng 特意 thể hiện sự chu đáo, trân trọng hoặc chuẩn bị riêng cho ai/việc gì (特意为你准备); còn 故意 nhấn mạnh biết rõ không nên vẫn làm, gây khó dễ hoặc cố tình che giấu (故意制造干扰).",
                [
                    ("为了 帮 选手 稳定 情绪 ， 陈医生 赛 前 特意 安排 了 一 场 身心 减压 辅导 。", "Để giúp thí sinh ổn định cảm xúc, trước giải đấu Bác sĩ Trần đã đặc biệt sắp xếp một buổi hướng dẫn giảm áp lực thể chất lẫn tinh thần."),
                    ("面对 对手 故意 加快 节奏 的 策略 ， 你 越 要 冷静 ， 千万 别 影响 自己 的 步伐 。", "Đối mặt với chiến thuật cố tình đẩy nhanh nhịp độ của đối thủ, bạn càng phải bình tĩnh, tuyệt đối đừng làm rối nhịp bước của mình."),
                ],
            ),
            (
                "Nhượng bộ giả định kiên định: 就算…也…",
                "就算 + [Tình huống khó khăn / Giả định cực đoan] + ， + 也 + [Thái độ / Quyết tâm không đổi]",
                "Tương đương 即使…也… nhưng khẩu khí tự nhiên và giàu nội lực hơn trong cả nói lẫn viết: 'cho dù... đi nữa thì cũng...', cực kỳ lý tưởng để khẳng định ý chí bền bỉ và bản lĩnh trước thất bại.",
                [
                    ("就算 前期 遇到 再 大 的 挫折 ， 只要 信念 坚定 ， 我们 也 能 逐步 走 出 低谷 。", "Cho dù giai đoạn đầu gặp trắc trở lớn đến đâu, chỉ cần niềm tin kiên định, chúng ta cũng có thể từng bước vượt qua vùng trũng."),
                    ("就算 这 次 竞赛 暂时 落后 ， 我 也 要 全力以赴 拼搏 到 最后 一 秒 ， 绝 不 半途而废 。", "Cho dù cuộc thi lần này tạm thời bị dẫn trước, tôi cũng sẽ dốc toàn lực bền bỉ tới giây cuối cùng, tuyệt đối không bỏ dở giữa chừng."),
                ],
            ),
            (
                "Bộ tứ bản lĩnh đỉnh cao: 注重 / 拼搏 / 心态 / 疏忽",
                "注重细节 | 顽强拼搏 | 调整心态 | 一时疏忽",
                "Bốn từ trụ cột miêu tả trạng thái thi đấu và làm việc xuất sắc: 注重 (chú trọng, đặt nặng), 拼搏 (nỗ lực hết mình vượt giới hạn), 心态 (tâm thái, trạng thái tinh thần), 疏忽 (sơ suất, lơ là dù chỉ một khoảnh khắc).",
                [
                    ("真正 的 高手 既 敢于 拼搏 ， 又 极其 注重 训练 中 每 一 个 细致 环节 。", "Cao thủ thực thụ vừa dám dốc sức bền bỉ, vừa cực kỳ chú trọng từng khâu tỉ mỉ trong quá trình rèn luyện."),
                    ("赛场 上 保持 平稳 心态 非常 关键 ， 任何 一 次 轻微 疏忽 都 可能 导致 严重 失误 。", "Trên đấu trường việc giữ tâm thái bình ổn vô cùng quan trọng, bất kỳ một lần sơ suất nhỏ nào cũng có thể dẫn tới sai lầm nghiêm trọng."),
                ],
            ),
        ],
        d=(
            "Trước vòng chung kết cuộc thi chuyên môn toàn quốc, Tiểu Nguyệt gặp Bác sĩ Trần để trao đổi cách giải tỏa lo âu, giữ sự tập trung cao độ và rèn tâm thế thi đấu.",
            [
                ("小月", "陈医生 ， 谢谢 您 赛 前 特意 抽 时间 见 我 。 最近 越 临近 决赛 ， 我 心态 越 容易 焦虑 。", "Thưa Bác sĩ Trần, cảm ơn bác sĩ trước trận chung kết đã cất công dành thời gian gặp em. Dạo này càng sát ngày thi, tâm thái em càng dễ lo âu."),
                ("陈医生", "竞赛 前 有 紧张 感 很 正常 ， 别 把 它 当成 负担 ， 而 要 转化 成 高度 专注 的 动力 。", "Trước thi đấu có cảm giác căng thẳng là rất bình thường, đừng xem nó là gánh nặng, mà hãy chuyển hóa thành động lực tập trung cao độ."),
                ("小月", "我 最 怕 的 是 在 压力 下 出现 疏忽 ， 或者 对手 故意 改变 节奏 把 我 带 偏 。", "Điều em sợ nhất là dưới áp lực sẽ xảy ra sơ suất, hoặc đối thủ cố tình thay đổi nhịp độ làm em bị cuốn theo."),
                ("陈医生", "所以 平时 才 要 注重 身心 同步 减压 ， 把 精力 牢牢 放 在 眼前 的 每 一 个 动作 上 。", "Bởi vậy ngày thường mới cần chú trọng giảm áp lực đồng bộ cả thể chất lẫn tinh thần, đặt trọn tinh lực vào từng động tác ngay trước mắt."),
                ("小月", "您 说 得 对 。 就算 现场 遇到 突发 状况 ， 我 也 必须 稳 住 呼吸 ， 从容不迫 地 应对 。", "Bác sĩ nói đúng ạ. Cho dù tại trận gặp tình huống đột xuất, em cũng phải giữ vững nhịp thở, ung dung bình tĩnh ứng phó."),
                ("陈医生", "很 好 ！ 只要 全力以赴 拼搏 、 发挥 出 自己 的 潜力 ， 无论 结果 如何 ， 你 都 已经 战胜 了 自我 。", "Tốt lắm! Chỉ cần dốc toàn lực bền bỉ, phát huy hết tiềm năng của bản thân, bất kể kết quả thế nào, em cũng đã chiến thắng chính mình rồi."),
            ],
        ),
        tf=[
            ("陈医生 特意 在 决赛 前 为 小月 提供 了 减压 与 心态 调整 的 建议 。", True, "Tiểu Nguyệt cảm ơn Bác sĩ Trần đã cất công gặp trước chung kết và tư vấn cách chuyển hóa lo âu, ổn định tâm thái."),
            ("陈医生 认为 只要 比赛 前 感到 焦虑 ， 就 一定 会 在 赛场 上 出现 严重 疏忽 。", False, "Bác sĩ Trần giải thích căng thẳng trước thi là bình thường và có thể chuyển hóa thành động lực tập trung cao độ."),
        ],
        f=[
            ("听说 教练 身体 不 舒服 ， 队员 们 __ 提前 买 好 鲜花 去 看望 他 。", "特意 故意 就算", "特意", "Nghe tin huấn luyện viên không khỏe, các tuyển thủ đã đặc biệt cất công mua sẵn hoa tươi đến thăm thầy.", "Hành động cất công mang thiện ý dùng 特意."),
            ("这 次 数据 统计 失误 是 一 时 粗心 ， 他 绝对 不 是 __ 隐瞒 事实 的 。", "故意 特意 注重", "故意", "Lần thống kê dữ liệu sai sót này là nhất thời bất cẩn, anh ấy tuyệt đối không phải cố tình che giấu sự thật.", "Cố tình làm điều sai trái dùng 故意."),
            ("__ 过程 再 艰难 ， 我们 也 要 坚持 信念 ， 绝 不 半途而废 。", "就算 故意 特意", "就算", "Cho dù quá trình có gian nan đến mấy, chúng ta cũng phải giữ vững niềm tin, tuyệt đối không bỏ dở giữa chừng.", "Cấu trúc nhượng bộ kiên định: 就算…也…"),
            ("越 是 临近 关键 时刻 ， 越 要 保持 冷静 的 __ ， 不 被 外界 声音 左右 。", "心态 疏忽 挫折", "心态", "Càng sát thời khắc then chốt càng phải giữ tâm thái bình tĩnh, không bị tiếng nói bên ngoài chi phối.", "Tâm thái, trạng thái tinh thần là 心态."),
            ("整 个 实验 非常 严谨 ， 哪怕 是 一 个 细微 的 __ ， 都 会 影响 最终 结果 。", "疏忽 拼搏 专注", "疏忽", "Toàn bộ thí nghiệm vô cùng nghiêm ngặt, dù chỉ là một sơ suất nhỏ bé cũng sẽ ảnh hưởng tới kết quả cuối cùng.", "Sự lơ là, sơ suất là 疏忽."),
        ],
        o=[
            ("Thầy đặc biệt sắp xếp một buổi luyện tập để giúp chúng tôi giảm áp lực.", "老师 特意 安排 了 一 场 训练 来 帮 我们 减压 。", ["老师 为 帮 我们 减压 特意 安排 了 一 场 训练 。"]),
            ("Cho dù gặp thất bại tạm thời, cậu ấy cũng chưa từng nản lòng.", "就算 遇到 暂时 的 挫折 ， 他 也 从未 灰心 。", ["就算 遭遇 暂时 的 挫折 ， 他 也 从未 灰心 过 。"]),
            ("Mọi bước ngoặt lớn đều không thể tách rời sự bền bỉ và chú trọng chi tiết.", "每 次 重要 突破 都 离不开 拼搏 与 注重 细节 。", ["每 一 次 突破 都 离不开 拼搏 和 注重 细节 。"]),
            ("Anh ấy không hề cố tình làm trễ việc, chỉ là nhất thời sơ suất mà thôi.", "他 并 非 故意 耽误 工作 ， 只是 一 时 疏忽 。", ["他 不 是 故意 耽误 工作 ， 只是 一 时 疏忽 罢了 。"]),
        ],
        t=[
            ("Cho dù đối thủ rất mạnh, chúng ta cũng phải tập trung dốc hết sức mình.", "就算 对手 很 强 ， 我们 也 要 专注 全力以赴 地 拼搏 。", ["就算 对手 实力 很 强 ， 我们 也 必须 专注 地 拼搏 。"]),
            ("Cô ấy đặc biệt thức dậy sớm một tiếng để kiểm tra lại toàn bộ tài liệu chi tiết.", "她 特意 提前 一 小时 起床 ， 细致 检查 了 全部 资料 。", ["她 特意 早 起 了 一 个 小时 ， 仔细 检查 全部 资料 。"]),
            ("Giữ vững tâm thái ổn định giúp bạn phát huy tối đa tiềm năng lúc thi đấu.", "保持 稳定 的 心态 能 帮 你 在 竞赛 中 发挥 最 大 潜力 。", ["稳 住 心态 有助于 你 在 竞赛 时 发挥 出 全部 潜力 。"]),
            ("Trong công việc đòi hỏi độ chính xác cao, bất kỳ sơ suất nào cũng khó chấp nhận.", "在 高度 精细 的 工作 中 ， 任何 疏忽 都 难以 接受 。", ["在 要求 精确 的 工作 里 ， 任何 疏忽 都 不 能 出现 。"]),
        ],
        w=(
            "Viết 4 câu chia sẻ bài học của bạn về sự tập trung, tâm thế vững vàng và tinh thần bền bỉ khi đối mặt áp lực (dùng 就算…也…, 注重, 心态, 疏忽 hoặc 拼搏).",
            "越 是 面对 激烈 的 竞赛 与 挑战 ， 越 考验 一 个 人 的 专注 与 心态 。 真正 优秀 的 人 平时 极为 注重 细节 积累 ， 绝 不 允许 自己 因 粗心 而 出现 疏忽 。 就算 途中 遭遇 突发 挫折 或 暂时 落后 ， 他们 也 会 冷静 调整 呼吸 ， 用 坚定 的 信念 继续 拼搏 。 正 是 这 种 既 沉稳 又 执着 的 精神 ， 让 我们 不断 挖掘 潜力 、 战胜 自我 。",
        ),
    ),
    dict(
        id=13,
        topic="Mưu lược, quản trị thời hạn & nguồn lực",
        core="大致 委托 期限 拖延 策略 筹备 进度 协调 分工 时机 优先 延期 截止 决策 策划 调动 预期 即将 大体 当务之急",
        vi="Trí lược cổ kim và ứng biến linh hoạt",
        zh="草船借箭与谋略",
        goal="Dùng chuẩn phó từ văn viết 即将, phân biệt tinh tế 大致 vs. 大体, và vận dụng bộ từ 委托 / 期限 / 拖延 / 当务之急 để phân tích mưu lược, quản trị thời hạn và điều phối nguồn lực linh hoạt.",
        g=[
            (
                "Phó từ văn viết chỉ thời điểm sát nút: 即将",
                "Chủ ngữ + 即将 + Động từ (thường là động từ song âm tiết trang trọng)",
                "Nghĩa là 'sắp sửa, chuẩn bị tới ngay', trang trọng hơn 快要 và không dùng với 了 ở cuối câu. Cực hay dùng trong thông báo chiến lược, hạn chót dự án và bản tin thời sự.",
                [
                    ("合同 规定 的 交付 期限 即将 截止 ， 各 部门 必须 全面 提速 。", "Thời hạn bàn giao quy định trong hợp đồng sắp sửa đến hạn chót, các bộ phận phải tăng tốc toàn diện."),
                    ("一 场 决定 行业 格局 的 重大 合作 即将 启动 ， 筹备 工作 不 容 出现 失误 。", "Một thương vụ hợp tác trọng đại quyết định cục diện ngành sắp sửa khởi động, công tác chuẩn bị không được phép sai sót."),
                ],
            ),
            (
                "Phân biệt sắc thái HSK 6: 大致 vs. 大体",
                "大致 (đại khái, sơ bộ về phương hướng/chi tiết/số liệu) | 大体 (nhìn chung về tổng thể; còn làm danh từ = đại cục)",
                "Cả hai đều có thể làm phó từ nghĩa là 'nhìn chung, đại khái' (大致相同 / 大体一致), nhưng 大致 hay dùng khi ước lượng số lượng, tiến độ hoặc phác thảo phương án; còn 大体 nhấn mạnh cái nhìn bao quát toàn cục và hay kết hợp trong cụm 识大体 / 顾全大体 (biết giữ đại cục).",
                [
                    ("经过 初步 测算 ， 整 个 项目 的 成本 和 周期 已经 有 了 大致 范围 。", "Qua ước tính sơ bộ, chi phí và chu kỳ của toàn dự án đã có phạm vi đại khái."),
                    ("两 份 策略 方案 的 核心 目标 大体 一致 ， 在 关键 决策 上 我们 必须 顾全大局 、 识 大体 。", "Mục tiêu cốt lõi của hai phương án chiến lược nhìn chung thống nhất, trong quyết sách then chốt chúng ta phải biết giữ đại cục."),
                ],
            ),
            (
                "Bộ tứ mưu lược & quản trị tiến độ: 委托 / 期限 / 拖延 / 当务之急",
                "委托专业团队 | 规定期限 | 绝不拖延 | 当务之急是…",
                "Bốn từ khóa đậm chất quản trị chiến lược: 委托 (ủy thác nhiệm vụ cho đối tác/chuyên gia), 期限 (thời hạn quy định), 拖延 (trì hoãn, lần lữa), 当务之急 (việc cấp bách nhất phải làm ngay trước mắt).",
                [
                    ("面对 紧迫 的 交付 期限 ， 一味 拖延 只 会 让 团队 陷入 被动 。", "Đối mặt với thời hạn bàn giao gấp gáp, cứ lần lữa trì hoãn chỉ khiến đội ngũ rơi vào thế bị động."),
                    ("当前 的 当务之急 是 明确 优先 顺序 ， 把 非 核心 环节 委托 给 成熟 伙伴 协助 完成 。", "Việc cấp bách hàng đầu lúc này là làm rõ thứ tự ưu tiên, ủy thác các khâu không cốt lõi cho đối tác giàu kinh nghiệm hỗ trợ hoàn thành."),
                ],
            ),
        ],
        d=(
            "Lấy cảm hứng từ mưu lược 'Thuyền cỏ mượn tên' (草船借箭) — biết tận dụng thời cơ và điều phối nguồn lực thay vì đối đầu cứng nhắc — Giám đốc Lý và Tổng giám đốc Trương bàn cách gỡ nút thắt cho dự án sắp đến hạn.",
            [
                ("李经理", "张总 ， 重点 客户 的 交付 期限 即将 到来 ， 可 内部 生产 能力 还 差 很 多 ， 申请 延期 恐怕 会 影响 合作 。", "Thưa Tổng giám đốc Trương, thời hạn bàn giao cho khách hàng trọng điểm sắp tới rồi, nhưng năng lực sản xuất nội bộ còn thiếu nhiều, xin gia hạn e sẽ ảnh hưởng hợp tác."),
                ("张总", "千万 别 轻易 延期 ， 也 不 能 拖延 决策 。 你 读 过 古典 名著 里 草船借箭 的 故事 吗 ？", "Tuyệt đối đừng dễ dàng xin gia hạn, càng không được trì hoãn quyết sách. Anh từng đọc chuyện 'Thuyền cỏ mượn tên' trong danh tác cổ điển chưa?"),
                ("李经理", "当然 读 过 ！ 古人 面对 极 短 的 期限 ， 没有 盲目 拼 体力 ， 而是 巧妙 借用 天气 与 外部 力量 完成 了 任务 。", "Đương nhiên có ạ! Cổ nhân đối mặt thời hạn cực ngắn đã không dốc sức mù quáng, mà khéo léo mượn thời tiết và ngoại lực để hoàn thành nhiệm vụ."),
                ("张总", "没错 ！ 我们 现在 的 当务之急 是 梳理 全部 资源 ， 把 常规 制作 环节 委托 给 优质 供应 伙伴 。", "Chuẩn rồi! Việc cấp bách hàng đầu của chúng ta lúc này là rà soát toàn bộ nguồn lực, ủy thác khâu sản xuất thông thường cho đối tác cung ứng chất lượng cao."),
                ("李经理", "明白 ！ 这样 内部 团队 就 能 集中 力量 突破 核心 环节 。 大致 的 分工 方案 我 下午 就 能 交 上来 。", "Rõ ạ! Như vậy đội ngũ nội bộ sẽ dồn sức bứt phá khâu cốt lõi. Phương án phân công sơ bộ chiều nay tôi sẽ trình lên ngay."),
                ("张总", "很 好 ， 整体 策略 方向 大体 就 这么 定 。 抓住 时机 高效 协调 ， 这 次 一定 能 达到 甚至 超越 预期 ！", "Rất tốt, hướng chiến lược tổng thể đại thể cứ chốt như vậy. Nắm bắt thời cơ điều phối hiệu quả, lần này chắc chắn sẽ đạt thậm chí vượt kỳ vọng!"),
            ],
        ),
        tf=[
            ("张总 建议 立刻 向 客户 申请 延期 ， 等 内部 生产 能力 恢复 后 再 交付 。", False, "Tổng giám đốc Trương dặn rõ: 千万别轻易延期，也不能拖延决策, mà chủ trương điều phối ngoại lực để giao đúng hạn."),
            ("他们 打算 借鉴 草船借箭 的 智慧 ， 通过 委托 伙伴 协助 和 明确 分工 来 解决 进度 难题 。", True, "Hai người thống nhất ủy thác khâu thông thường cho đối tác uy tín để đội ngũ nội bộ tập trung xử lý khâu cốt lõi."),
        ],
        f=[
            ("年度 战略 峰会 __ 于 下 周 一 开幕 ， 全部 筹备 工作 已 进入 最后 冲刺 。", "即将 拖延 委托", "即将", "Hội nghị thượng đỉnh chiến lược thường niên sắp sửa khai mạc vào thứ Hai tuần sau, toàn bộ công tác chuẩn bị đã bước vào giai đoạn nước rút.", "Phó từ văn viết chỉ sự việc sắp xảy ra sát nút: 即将."),
            ("在 激烈 的 团队 讨论 中 ， 领导 者 既 要 听取 细节 意见 ， 更 要 顾全大局 、 识 __ 。", "大体 大致 期限", "大体", "Trong thảo luận nhóm gay gắt, người lãnh đạo vừa phải lắng nghe góp ý chi tiết, vừa phải biết giữ đại cục.", "Chỉ 'đại cục, tổng thể' làm danh từ dùng 大体 (识大体)."),
            ("为了 提高 效率 ， 公司 决定 将 市场 调研 项目 __ 给 专业 机构 负责 。", "委托 拖延 延期", "委托", "Để nâng cao hiệu suất, công ty quyết định ủy thác dự án khảo sát thị trường cho đơn vị chuyên nghiệp phụ trách.", "Ủy thác, giao phó nhiệm vụ cho bên khác dùng 委托."),
            ("一旦 制定 了 明确 的 时间 表 ， 就 必须 严格 执行 ， 千万 不 要 一再 __ 。", "拖延 筹备 协调", "拖延", "Một khi đã lập thời gian biểu rõ ràng thì phải thực thi nghiêm ngặt, tuyệt đối đừng trì hoãn hết lần này tới lần khác.", "Trì hoãn, lần lữa là 拖延."),
            ("系统 出现 严重 漏洞 后 ， 保障 用户 数据 安全 成 了 技术 团队 的 __ 。", "当务之急 大致 期限", "当务之急", "Sau khi hệ thống xuất hiện lỗ hổng nghiêm trọng, bảo đảm an toàn dữ liệu người dùng trở thành việc cấp bách hàng đầu của đội ngũ kỹ thuật.", "Thành ngữ HSK 6: 当务之急 (việc cấp bách nhất trước mắt)."),
        ],
        o=[
            ("Thời hạn nộp hồ sơ dự thầu sắp đến hạn chót rồi.", "招标 文件 的 提交 期限 即将 截止 。", ["提交 招标 文件 的 期限 即将 截止 。"]),
            ("Việc cấp bách hàng đầu lúc này là nhanh chóng điều phối xong tiến độ các khâu.", "目前 的 当务之急 是 尽快 协调 好 每 个 环节 的 进度 。", ["眼下 的 当务之急 是 尽快 协调 好 进度 。"]),
            ("Hai bên nhìn chung đạt được đồng thuận về chiến lược phân công sơ bộ.", "双方 对 大致 的 分工 策略 达成 了 共识 。", ["双方 在 大致 的 分工 策略 上 达成 了 共识 。"]),
            ("Chúng tôi quyết định ủy thác khâu vận chuyển cho đối tác chuyên nghiệp xử lý.", "我们 决定 把 运输 环节 委托 给 专业 伙伴 处理 。", ["我们 决定 将 运输 环节 委托 给 专业 伙伴 负责 。"]),
        ],
        t=[
            ("Kế hoạch cải cách mới sắp sửa bước vào giai đoạn triển khai toàn diện.", "新 的 改革 计划 即将 进入 全面 实施 阶段 。", ["新 改革 方案 即将 进入 全面 落实 阶段 。"]),
            ("Nhìn chung cả hai phương án đều khả thi, chỉ khác nhau ở cách điều động nguồn lực.", "两 份 方案 大体 上 都 可行 ， 只 是 调动 资源 的 方式 不 同 。", ["两 个 方案 大体 一致 且 都 可行 ， 区别 在于 资源 调动 方式 。"]),
            ("Trì hoãn quyết sách trước thời hạn gấp chỉ làm mất đi thời cơ tốt nhất.", "在 紧迫 期限 前 拖延 决策 只 会 错过 最 佳 时机 。", ["面对 紧迫 的 期限 拖延 决策 ， 只 会 错过 好 时机 。"]),
            ("Mưu lược thật sự không phải liều sức cứng nhắc, mà là khéo léo kết hợp thời cơ và nguồn lực.", "真正 的 计策 不 是 盲目 硬 拼 ， 而是 巧妙 结合 时机 与 资源 。", ["真正 的 策略 不 是 盲目 硬 拼 ， 而是 灵活 调动 时机 与 外部 资源 。"]),
        ],
        w=(
            "Viết 4 câu rút ra bài học quản trị thời hạn và nguồn lực từ trí lược cổ kim (dùng 即将, 期限, 拖延, 委托 hoặc 当务之急).",
            "在 现代 工作 与 项目 管理 中 ， 面对 即将 截止 的 紧迫 期限 ， 盲目 焦虑 或 拖延 决策 都 毫无 意义 。 正如 草船借箭 所 展现 的 智慧 一样 ， 真正 高明 的 战略 在于 冷静 判断 形势 、 灵活 调动 内外 资源 。 遇到 难题 时 ， 当务之急 是 梳理 优先 顺序 ， 把 合适 的 环节 委托 给 专业 伙伴 协助 推进 。 只要 方向 大体 准确 且 协调 高效 ， 我们 便 能 胸有成竹 地 在 有限 时间 内 取得 超出 预期 的 成效 。",
        ),
    ),
    dict(
        id=14,
        topic="Đãi khách, xã giao & từ chối khéo",
        core="再三 为难 拜访 招待 周到 尴尬 面子 场合 宴会 打交道 交际 当面 一再 好客 委婉 推辞 别说 意图",
        vi="Ứng xử khéo léo và từ chối tinh tế",
        zh="人情世故与委婉拒绝",
        goal="Vận dụng cấu trúc tăng tiến sắc sảo 别说…就是…也…, phó từ trang trọng 再三, và làm chủ bộ từ 寒暄 / 款待 / 意图 / 为难 để giao tiếp lịch thiệp, đọc vị bối cảnh và từ chối khéo mà vẫn vẹn toàn thể diện.",
        g=[
            (
                "Tăng tiến phủ định giữ thể diện: 别说…就是…也…",
                "别说 + [Trường hợp nhẹ/cơ bản] + ， + 就是 + [Trường hợp nặng/cấp cao hơn] + 也 + [Phủ định / Khó thực hiện]",
                "Nghĩa là 'đừng nói là..., ngay cả... cũng...', dùng cực kỳ đắt giá khi từ chối khéo một yêu cầu quá tầm: vừa giải thích rõ ràng giới hạn khách quan, vừa không khiến đối phương mất mặt.",
                [
                    ("这 项 审批 涉及 严格 规定 ， 别说 是 我 ， 就是 部门 主管 也 没有 权力 打破 规矩 。", "Thủ tục phê duyệt này liên quan quy định nghiêm ngặt, đừng nói là tôi, ngay cả trưởng bộ phận cũng không có quyền phá lệ."),
                    ("这 几 天 日程 排 得 非常 满 ， 别说 参加 宴会 了 ， 就是 抽 空 喝 杯 茶 也 实在 挤 不 出 时间 。", "Mấy hôm nay lịch trình kín mít, đừng nói dự tiệc, ngay cả tranh thủ uống ly trà cũng thật sự không xoay ra thời gian."),
                ],
            ),
            (
                "Nhấn mạnh sự thành khẩn lặp lại: 再三",
                "Chủ ngữ + 再三 + Động từ (考虑 / 感谢 / 推辞 / 叮嘱 / 邀请)",
                "Phó từ trang trọng nghĩa là 'nhiều lần, hết lần này đến lần khác', thường kết hợp với động từ hai âm tiết để diễn tả sự cân nhắc kỹ lưỡng, lời mời thiết tha hoặc lời từ chối lễ phép.",
                [
                    ("主人 热情 好客 并 再三 邀请 我们 多 留 一会儿 ， 可 考虑 到 明天 一 早 还 要 赶 飞机 ， 大家 只好 委婉 告辞 。", "Chủ nhà nhiệt tình hiếu khách và nhiều lần mời chúng tôi nán lại thêm chút, nhưng nghĩ sáng sớm mai còn phải kịp chuyến bay nên mọi người đành khéo léo cáo từ."),
                    ("经过 再三 权衡 ， 我 还是 决定 坦诚 说明 难处 ， 而 不 是 勉强 答应 下来 。", "Sau nhiều lần cân nhắc, tôi vẫn quyết định thẳng thắn nêu rõ khó khăn chứ không miễn cưỡng nhận lời."),
                ],
            ),
            (
                "Bộ tứ ứng xử & từ chối khéo: 寒暄 / 款待 / 意图 / 为难",
                "礼貌寒暄 | 热情款待 | 领会意图 | 令人为难",
                "Bốn từ khóa tinh hoa của văn hóa ứng xử Trung Hoa: 寒暄 (hàn huyên hỏi thăm xã giao mở đầu), 款待 (tiếp đãi, chiêu đãi nồng hậu), 意图 (ý định thực sự đằng sau lời nói), 为难 (khó xử hoặc làm khó người khác).",
                [
                    ("双方 见面 后 先 礼貌 寒暄 了 几 句 ， 宴会 气氛 十分 融洽 ， 主人 的 款待 更是 周到 细致 。", "Hai bên gặp nhau xong trước tiên hàn huyên lịch sự vài câu, bầu không khí buổi tiệc vô cùng hòa hợp, sự tiếp đãi của chủ nhà lại càng chu đáo tinh tế."),
                    ("察觉 到 对方 的 真实 意图 后 ， 既 要 坚守 原则 ， 又 要 避免 当面 让 人 感到 为难 。", "Sau khi nhận ra ý định thực sự của đối phương, vừa phải giữ vững nguyên tắc, vừa phải tránh khiến người ta cảm thấy khó xử ngay trước mặt."),
                ],
            ),
        ],
        d=(
            "A Nam vừa đi dự buổi gặp gỡ đối tác về và cảm thấy hơi khó xử trước một lời nhờ vả tế nhị, nên tìm Cô Lâm trao đổi cách ứng xử khéo léo.",
            [
                ("阿南", "林老师 ， 昨天 晚上 我 去 拜访 一 位 合作 伙伴 ， 对方 热情 款待 了 我 ， 招待 得 特别 周到 。", "Thưa Cô Lâm, tối qua em đi thăm một đối tác hợp tác, bên đó tiếp đãi em rất nồng hậu, chiêu đãi vô cùng chu đáo."),
                ("林老师", "听 起来 气氛 很 融洽 啊 ， 怎么 看 你 反而 有点儿 为难 的 样子 ？", "Nghe có vẻ bầu không khí rất hòa hợp mà, sao trông em ngược lại hơi có vẻ khó xử thế?"),
                ("阿南", "寒暄 之后 ， 他 试探 着 提出 想 提前 了解 我们 未 公开 的 报价单 ， 我 一 听 就 明白 了 他 的 意图 。", "Sau vài câu hàn huyên, anh ấy dò hỏi muốn biết trước bảng báo giá chưa công khai của bên em, em nghe là hiểu ngay ý định của anh ấy."),
                ("林老师", "这 种 场合 最 考验 分寸 了 。 当面 生硬 拒绝 容易 尴尬 ， 可 原则 底线 绝 不 能 放弃 。", "Những hoàn cảnh thế này thử thách chừng mực nhất đấy. Từ chối cứng nhắc trước mặt dễ gây ngại ngùng, nhưng lằn ranh nguyên tắc tuyệt đối không thể từ bỏ."),
                ("阿南", "我 当时 先 感谢 他 的 款待 ， 再 委婉 地 说 这 事 别说 是 我 ， 就是 公司 高层 也 必须 严格 保密 。", "Lúc đó em cảm ơn sự tiếp đãi của anh ấy trước, rồi khéo léo nói chuyện này đừng nói là em, ngay cả lãnh đạo cấp cao công ty cũng phải bảo mật nghiêm ngặt."),
                ("林老师", "处理 得 真 得体 ！ 既 守 住 了 诚信 ， 又 给 足 了 对方 面子 ， 即使 他 再三 试探 也 会 理解 你 的 立场 。", "Xử lý thật sự rất đúng mực! Vừa giữ trọn chữ tín, vừa giữ đủ thể diện cho đối phương, dù anh ấy có dò hỏi nhiều lần cũng sẽ hiểu lập trường của em."),
            ],
        ),
        tf=[
            ("合作 伙伴 在 寒暄 之后 ， 委婉 表达 了 想 提前 了解 未 公开 报价单 的 意图 。", True, "A Nam kể rõ: 寒暄之后，他试探着提出想提前了解我们未公开的报价单，我一听就明白了他的意图。"),
            ("阿南 为了 给 对方 面子 ， 最终 勉强 答应 了 对方 的 请求 。", False, "A Nam đã khéo léo từ chối bằng nguyên tắc bảo mật nghiêm ngặt, không phá vỡ chữ tín."),
        ],
        f=[
            ("这 份 机密 合同 涉及 核心 商业 利益 ， __ 是 助理 ， 就是 项目 经理 也 不 能 随意 复印 。", "别说 再三 为难", "别说", "Bản hợp đồng mật này liên quan lợi ích thương mại cốt lõi, đừng nói là trợ lý, ngay cả quản lý dự án cũng không được tùy tiện sao chụp.", "Cấu trúc tăng tiến: 别说…就是…也…"),
            ("告别 前 ， 合作 伙伴 __ 叮嘱 我们 路上 小心 ， 并 期待 下 次 聚会 。", "再三 委婉 尴尬", "再三", "Trước khi tạm biệt, đối tác nhiều lần dặn dò chúng tôi đi đường cẩn thận và mong đợi lần gặp tới.", "Phó từ chỉ sự lặp lại thành khẩn nhiều lần: 再三."),
            ("老 朋友 多年 后 再次 见面 ， 彼此 __ 了 几 句 之后 ， 很 快 就 聊 起 了 合作 规划 。", "寒暄 款待 推辞", "寒暄", "Bạn cũ gặp lại sau nhiều năm, sau khi hàn huyên vài câu liền nhanh chóng trò chuyện về kế hoạch hợp tác.", "Chào hỏi, hỏi thăm xã giao lúc mở lời là 寒暄."),
            ("非常 感谢 贵 公司 这 几 天 热情 周到 的 __ ， 让 我们 感到 格外 温暖 。", "款待 意图 寒暄", "款待", "Vô cùng cảm ơn sự tiếp đãi nhiệt tình chu đáo mấy ngày qua của quý công ty, khiến chúng tôi cảm thấy vô cùng ấm áp.", "Chiêu đãi, tiếp đón nồng hậu là 款待."),
            ("提 请求 前 要 考虑 别人 的 实际 处境 ， 尽量 不要 让 朋友 感到 __ 。", "为难 好客 周到", "为难", "Trước khi đưa ra yêu cầu cần nghĩ đến hoàn cảnh thực tế của người khác, cố gắng đừng khiến bạn bè cảm thấy khó xử.", "Khó xử, bị đặt vào tình huống khó dùng 为难."),
        ],
        o=[
            ("Đừng nói là người mới, ngay cả nhân viên lâu năm cũng cần nhiều lần xác nhận.", "别说 是 新人 ， 就是 老 员工 也 需要 再三 确认 。", ["别说 新人 ， 就是 老 员工 也 要 再三 确认 。"]),
            ("Hai bên hàn huyên vài câu liền bước vào chủ đề chính.", "双方 寒暄 了 几 句 ， 便 进入 了 主题 。", ["双方 简单 寒暄 几 句 后 ， 便 进入 了 主题 。"]),
            ("Tôi đã cân nhắc nhiều lần, đành khéo léo từ chối lời mời đó.", "我 经过 再三 考虑 ， 只好 委婉 推辞 了 那 次 邀请 。", ["经过 再三 考虑 ， 我 只好 委婉 推辞 那 次 邀请 。"]),
            ("Hiểu rõ ý định của đối phương giúp tránh những tình huống khó xử không cần thiết.", "领会 对方 的 意图 能 避免 不 必要 的 尴尬 与 为难 。", ["看 懂 对方 的 意图 可以 避免 不 必要 的 尴尬 。"]),
        ],
        t=[
            ("Cảm ơn sự tiếp đãi chu đáo của quý vị, lần tới nhất định đến lượt chúng tôi mời khách.", "感谢 各位 周到 的 款待 ， 下 次 一定 由 我们 请客 。", ["非常 感谢 您 热情 的 款待 ， 下 次 一定 让 我 招待 您 。"]),
            ("Chuyện này đừng nói là một tuần, ngay cả một tháng cũng khó hoàn thành một mình.", "这 件 事 别说 一 周 ， 就是 一 个 月 也 很 难 独自 完成 。", ["这 事 别说 一 周 了 ， 就是 一 个 月 也 难以 一 个 人 完成 。"]),
            ("Tôi đã nhiều lần giải thích lý do, mong anh đừng khiến tôi khó xử nữa.", "我 已经 再三 说明 原因 了 ， 希望 你 别 再 让 我 为难 。", ["我 再三 解释 过 理由 了 ， 请 别 再 让 我 为难 了 。"]),
            ("Trong giao tiếp thương mại, từ chối khéo léo giúp giữ vững nguyên tắc mà không làm mất thể diện.", "在 商务 交际 中 ， 委婉 拒绝 既 守 住 原则 又 不 伤 面子 。", ["商务 交际 里 ， 委婉 推辞 能 兼顾 原则 与 对方 面子 。"]),
        ],
        w=(
            "Viết 4 câu chia sẻ nguyên tắc ứng xử khéo léo và từ chối tinh tế trong xã giao công việc (dùng 别说…就是…也…, 再三, 款待 hoặc 寒暄, 为难).",
            "在 商务 拜访 与 社交 场合 中 ， 得体 的 寒暄 与 周到 的 款待 往往 能 迅速 增进 彼此 交情 。 然而 ， 当 察觉 到 对方 提出 超出 原则 范围 的 意图 时 ， 盲目 顺从 只 会 给 日后 埋 下 隐患 。 这 时 应该 先 表达 感谢 与 理解 ， 再 委婉 说明 客观 限制 ， 哪怕 别说 是 个人 ， 就是 团队 也 不 能 违反 规定 。 经过 再三 沟通 仍 保持 温和 而 坚定 的 态度 ， 既 不 让 彼此 尴尬 为难 ， 也 赢得 了 长久 的 尊重 与 诚信 。",
        ),
    ),
    dict(
        id=15,
        topic="Hội nhập quốc tế & giao tiếp liên văn hóa",
        core="公认 融合 差异 误解 习俗 多元 桥梁 碰撞 借鉴 交谈 外交 传承 融入 团结 共识 跨国 见解 总而言之 归根到底",
        vi="Giao lưu đa văn hóa và diễn đạt chuẩn xác",
        zh="跨文化交流与表达",
        goal="Tổng kết lập luận gọn sắc bằng 总而言之, quy về bản chất sâu xa bằng 归根到底, và làm chủ bộ từ 公认 / 跨国 / 见解 / 共事 khi trao đổi, hợp tác trong môi trường đa văn hóa quốc tế.",
        g=[
            (
                "Liên từ tổng kết lập luận sắc bén: 总而言之",
                "[Phân tích nhiều khía cạnh] 。 总而言之 ， + [Kết luận cô đọng cốt lõi]",
                "Nghĩa là 'nói tóm lại, tựu trung lại', chuyên dùng trong văn nghị luận, diễn thuyết và báo cáo C2 để thu gọn nhiều ý phân tán thành một nhận định rõ ràng, dứt khoát.",
                [
                    ("不同 国家 在 礼仪 、 习俗 与 表达 方式 上 各 有 特色 。 总而言之 ， 保持 开放 与 尊重 是 顺畅 交流 的 基础 。", "Các quốc gia khác nhau có nét đặc sắc riêng về lễ nghi, tập quán và cách diễn đạt. Nói tóm lại, giữ tâm thế cởi mở và tôn trọng là nền tảng của giao tiếp trôi chảy."),
                    ("总而言之 ， 准确 把握 文化 背景 差异 ， 才 能 真正 成为 连接 多元 社会 的 桥梁 。", "Nói tóm lại, nắm bắt chuẩn xác sự khác biệt bối cảnh văn hóa mới có thể thật sự trở thành cầu nối giữa các xã hội đa dạng."),
                ],
            ),
            (
                "Liên từ đào sâu căn nguyên bản chất: 归根到底",
                "[Hiện tượng bề mặt] ， 归根到底 + (是 / 还 是 / 在于) + [Nguyên nhân gốc rễ]",
                "Nghĩa là 'suy cho cùng, xét đến tận gốc rễ', cực kỳ lợi hại ở trình độ HSK 6 để đi xuyên qua các mâu thuẫn bề mặt và chỉ ra bản chất thực sự của vấn đề.",
                [
                    ("跨国 合作 中 许多 看似 棘手 的 误解 ， 归根到底 源于 双方 对 表达 习惯 的 不 熟悉 。", "Nhiều hiểu lầm tưởng chừng hóc búa trong hợp tác đa quốc gia, suy cho cùng bắt nguồn từ việc hai bên chưa quen tập quán diễn đạt của nhau."),
                    ("文化 交流 归根到底 是 人 与 人 之 间 思想 的 碰撞 与 心灵 的 融合 。", "Giao lưu văn hóa xét đến tận gốc rễ là sự va chạm tư tưởng và hòa quyện tâm hồn giữa con người với con người."),
                ],
            ),
            (
                "Bộ tứ hội nhập quốc tế: 公认 / 跨国 / 见解 / 共事",
                "业界公认 | 跨国团队 | 深刻见解 | 愉快共事",
                "Bốn từ khóa cao cấp của công dân toàn cầu: 公认 (được rộng rãi thừa nhận), 跨国 (xuyên quốc gia, đa quốc gia), 见解 (quan điểm, góc nhìn sâu sắc), 共事 (cùng làm việc, cộng sự lâu dài).",
                [
                    ("她 是 团队 里 公认 的 沟通 高手 ， 总 能 在 跨国 会议 中 提出 客观 而 深刻 的 见解 。", "Cô ấy là cao thủ giao tiếp được công nhận rộng rãi trong đội ngũ, luôn có thể đưa ra những quan điểm khách quan và sâu sắc tại các cuộc họp đa quốc gia."),
                    ("与 来自 不同 文化 背景 的 同事 共事 ， 让 我 学会 了 从 多元 视角 看待 问题 。", "Cùng làm việc với đồng nghiệp đến từ nhiều nền văn hóa khác nhau giúp tôi học được cách nhìn nhận vấn đề từ góc nhìn đa chiều."),
                ],
            ),
        ],
        d=(
            "Tiểu Nguyệt và Giám đốc Châu trao đổi rút kinh nghiệm sau một buổi họp trực tuyến đầy tranh luận giữa các thành viên đến từ nhiều quốc gia khác nhau.",
            [
                ("小月", "周经理 ， 刚才 跨国 项目 会议 上 ， 西方 同事 发言 特别 直接 ， 东方 同事 却 比较 含蓄 ， 差点儿 产生 误解 。", "Thưa Giám đốc Châu, trong cuộc họp dự án đa quốc gia vừa rồi, đồng nghiệp phương Tây phát biểu rất thẳng thắn, còn đồng nghiệp phương Đông lại khá hàm súc, suýt nữa nảy sinh hiểu lầm."),
                ("周经理", "这 正 是 跨 文化 共事 时 最 常见 的 碰撞 。 不同 习俗 下 ， 大家 表达 反对 或 建议 的 方式 完全 不 同 。", "Đây chính là sự va chạm thường gặp nhất khi cộng tác liên văn hóa. Dưới những tập quán khác nhau, cách mọi người bày tỏ phản đối hay đề xuất hoàn toàn khác nhau."),
                ("小月", "确实 ， 后来 我们 慢 下来 逐 一 确认 后 ， 反而 发现 彼此 的 见解 有 很 多 可以 互相 借鉴 的 地方 。", "Đúng vậy ạ, sau khi chúng em chậm nhịp xác nhận từng mục lại phát hiện quan điểm của hai bên có rất nhiều điểm có thể học hỏi lẫn nhau."),
                ("周经理", "说 得 太 好 了 。 语言 与 表达 差异 只是 表面 现象 ， 归根到底 ， 大家 都 是 为了 推动 项目 成功 达成 共识 。", "Nói hay lắm. Khác biệt ngôn ngữ và diễn đạt chỉ là hiện tượng bề mặt, suy cho cùng mọi người đều nhằm thúc đẩy dự án thành công và đạt đồng thuận."),
                ("小月", "而且 我 发现 ， 学会 清晰 准确 地 阐述 观点 ， 同时 耐心 倾听 差异 ， 是 国际 合作 公认 的 核心 素养 。", "Hơn nữa em nhận ra học cách trình bày quan điểm rõ ràng chuẩn xác đồng thời kiên nhẫn lắng nghe khác biệt là tố chất cốt lõi được hợp tác quốc tế công nhận."),
                ("周经理", "总而言之 ， 尊重 差异 、 促进 融合 ， 你 不仅 能 迅速 融入 多元 团队 ， 还 能 成为 团结 大家 的 重要 桥梁 。", "Nói tóm lại, tôn trọng khác biệt và thúc đẩy hòa nhập, em không chỉ nhanh chóng hòa vào đội ngũ đa dạng mà còn trở thành cầu nối quan trọng gắn kết mọi người."),
            ],
        ),
        tf=[
            ("刚才 跨国 会议 中 差点儿 出现 误解 ， 主要 是 因为 不同 文化 背景 下 表达 方式 存在 差异 。", True, "Tiểu Nguyệt và Giám đốc Châu nêu rõ sự khác biệt giữa lối nói thẳng thắn và lối nói hàm súc giữa các nền văn hóa."),
            ("周经理 认为 跨 文化 团队 共事 时 应该 消除 所有 文化 差异 ， 统一 采用 同一 种 习俗 。", False, "Ngược lại, Giám đốc Châu khuyên tôn trọng khác biệt và thúc đẩy hòa nhập: 尊重差异、促进融合。"),
        ],
        f=[
            ("我们 既 要 熟悉 外语 语法 ， 又 要 了解 对方 国家 的 文化 习俗 ； __ ， 沟通 离不开 理解 与 尊重 。", "总而言之 跨国 见解", "总而言之", "Chúng ta vừa phải nắm vững ngữ pháp ngoại ngữ vừa phải hiểu phong tục văn hóa nước bạn; nói tóm lại, giao tiếp không thể tách rời sự thấu hiểu và tôn trọng.", "Liên từ tổng kết lập luận ở câu chốt: 总而言之."),
            ("这 次 谈判 陷入 僵局 ， __ 还是 因为 双方 缺乏 基本 的 互信 。", "归根到底 公认 共事", "归根到底", "Cuộc đàm phán lần này rơi vào bế tắc, suy cho cùng vẫn là vì hai bên thiếu lòng tin cơ bản.", "Chỉ ra nguyên nhân gốc rễ, bản chất: 归根到底."),
            ("真诚 倾听 与 客观 表达 是 国际 交流 领域 __ 的 黄金 准则 。", "公认 差异 碰撞", "公认", "Lắng nghe chân thành và diễn đạt khách quan là nguyên tắc vàng được công nhận rộng rãi trong lĩnh vực giao lưu quốc tế.", "Được mọi người/giới chuyên môn công nhận rộng rãi dùng 公认."),
            ("在 这 场 国际 文化 论坛 上 ， 几 位 学者 分享 了 关于 传统 传承 与 现代 融合 的 深刻 __ 。", "见解 习俗 桥梁", "见解", "Tại diễn đàn văn hóa quốc tế này, vài học giả đã chia sẻ những quan điểm sâu sắc về kế thừa truyền thống và hòa nhập hiện đại.", "Quan điểm, kiến giải sâu sắc là 见解."),
            ("能够 与 来自 五 个 国家 的 优秀 工程师 长期 __ ， 是 一 段 极为 宝贵 的 经历 。", "共事 公认 借鉴", "共事", "Có thể cộng tác lâu dài cùng những kỹ sư xuất sắc đến từ năm quốc gia là một trải nghiệm vô cùng quý báu.", "Cùng làm việc, cộng sự là 共事."),
        ],
        o=[
            ("Nói tóm lại, tôn trọng khác biệt văn hóa là tiền đề của hợp tác đa quốc gia.", "总而言之 ， 尊重 文化 差异 是 跨国 合作 的 前提 。", ["总而言之 ， 跨国 合作 的 前提 是 尊重 文化 差异 。"]),
            ("Những hiểu lầm này suy cho cùng bắt nguồn từ sự thiếu thấu hiểu lẫn nhau.", "这些 误解 归根到底 源于 彼此 缺乏 了解 。", ["这些 误解 归根到底 是 源于 彼此 缺乏 了解 。"]),
            ("Cô ấy luôn đưa ra những quan điểm sâu sắc trong các buổi giao lưu quốc tế.", "她 在 国际 交流 中 总 能 提出 深刻 的 见解 。", ["她 总 能 在 国际 交流 中 提出 深刻 见解 。"]),
            ("Anh ấy là cầu nối văn hóa được công nhận rộng rãi trong đội ngũ đa quốc gia.", "他 是 跨国 团队 中 公认 的 文化 桥梁 。", ["在 跨国 团队 中 ， 他 是 公认 的 文化 桥梁 。"]),
        ],
        t=[
            ("Nói tóm lại, diễn đạt chuẩn xác giúp giảm đáng kể hiểu lầm khi cộng tác đa văn hóa.", "总而言之 ， 准确 表达 能 大幅度 减少 跨 文化 共事 中 的 误解 。", ["总而言之 ， 表达 准确 可以 明显 减少 跨 文化 共事 的 误解 。"]),
            ("Sự hòa hợp văn hóa xét đến tận gốc rễ nằm ở việc học hỏi lẫn nhau trong sự tôn trọng.", "文化 融合 归根到底 在于 彼此 尊重 与 相互 借鉴 。", ["文化 融合 归根到底 是 在 尊重 中 互相 借鉴 。"]),
            ("Cùng làm việc với đồng nghiệp quốc tế giúp tôi mở rộng góc nhìn đa chiều.", "与 国际 同事 共事 帮 我 拓展 了 多元 视角 。", ["跟 跨国 同事 一起 共事 让 我 拥有 了 更 多元 的 视角 。"]),
            ("Ông ấy là chuyên gia giao lưu đối ngoại được công nhận rộng rãi, kiến giải vô cùng sắc bén.", "他 是 公认 的 外交 交流 专家 ， 见解 非常 深刻 。", ["他 是 行业 公认 的 国际 交流 专家 ， 见解 十分 深刻 。"]),
        ],
        w=(
            "Viết 4 câu trình bày suy nghĩ của bạn về giao lưu đa văn hóa và nghệ thuật diễn đạt chuẩn xác khi làm việc quốc tế (dùng 跨国, 共事, 归根到底, 总而言之).",
            "随着 全球 联系 日益 紧密 ， 与 不同 背景 的 伙伴 跨国 共事 已 成 常态 。 在 多元 文化 碰撞 中 ， 习俗 与 语气 的 差异 难免 会 引发 误解 ， 需要 我们 耐心 交谈 并 互相 借鉴 。 许多 看似 复杂 的 分歧 ， 归根到底 只是 因为 双方 没 能 站 在 对方 的 角度 去 理解 真实 见解 。 总而言之 ， 只有 保持 包容 尊重 并 追求 准确 表达 ， 我们 才 能 真正 搭 起 促进 融合 与 共识 的 桥梁 。",
        ),
    ),
    dict(
        id=16,
        topic="Truyền thông khủng hoảng & đạo đức nghề nghiệp",
        core="弥补 监督 危机 公开 公众 透明 机制 道德 赔偿 承诺 职责 追究 指责 公正 公告 诚信 信赖 无可厚非 谴责 妥善",
        vi="Xử lý khủng hoảng và bản lĩnh chịu trách nhiệm",
        zh="危机公关与责任担当",
        goal="Lập luận khách quan bằng thành ngữ 无可厚非, cảnh báo rủi ro bằng 不堪设想, và vận dụng chuẩn bộ từ 谴责 / 弥补 / 妥善 / 监督 để xử lý truyền thông khủng hoảng minh bạch và giữ vững đạo đức nghề nghiệp.",
        g=[
            (
                "Ghi nhận hợp tình hợp lý: 无可厚非",
                "[Hành vi / Phản ứng có lý do chính đáng] + （是）无可厚非（的）",
                "Nghĩa là 'không có gì đáng trách, hoàn toàn có thể thông cảm được'. Trong truyền thông khủng hoảng và tranh luận C2, dùng 无可厚非 để thừa nhận phản ứng chính đáng của khách hàng hay dư luận giúp lập luận khách quan, trưởng thành và thuyết phục hơn hẳn.",
                [
                    ("产品 出现 缺陷 后 ， 消费者 提出 质疑 甚至 要求 赔偿 ， 这 在 道理 上 完全 无可厚非 。", "Sau khi sản phẩm xuất hiện lỗi, người tiêu dùng đặt câu hỏi thậm chí yêu cầu bồi thường, điều này xét về lý lẽ hoàn toàn không có gì đáng trách."),
                    ("企业 追求 合理 商业 收益 本来 无可厚非 ， 但 绝 不 能 触犯 职业 道德 与 安全 底线 。", "Doanh nghiệp theo đuổi lợi nhuận thương mại hợp lý vốn không có gì đáng trách, nhưng tuyệt đối không thể xâm phạm ranh giới đạo đức nghề nghiệp và an toàn."),
                ],
            ),
            (
                "Cảnh báo hệ lụy nghiêm trọng: 不堪设想",
                "如果 / 一旦 + [Sai lầm / Che giấu] + ， + 后果 + 不堪设想",
                "Nghĩa là 'không dám tưởng tượng nổi, hậu quả khôn lường'. Thành ngữ cao cấp thường kết hợp chặt với 后果 để nhấn mạnh mức độ nghiêm trọng nếu xử lý chậm trễ hoặc né tránh trách nhiệm.",
                [
                    ("面对 安全 隐患 如果 企图 隐瞒 而 不 及时 公开 处理 ， 一旦 引发 事故 ， 后果 不堪设想 。", "Đối mặt với nguy cơ an toàn tiềm ẩn mà định che giấu chứ không kịp thời công khai xử lý, một khi xảy ra sự cố thì hậu quả khôn lường."),
                    ("倘若 在 信任 危机 中 互相 推卸 职责 ， 品牌 多年 积累 的 声誉 损失 将 不堪设想 。", "Giả sử trong khủng hoảng niềm tin mà đùn đẩy trách nhiệm cho nhau, tổn thất uy tín thương hiệu gây dựng nhiều năm sẽ không thể lường nổi."),
                ],
            ),
            (
                "Bộ tứ truyền thông khủng hoảng: 谴责 / 弥补 / 妥善 / 监督",
                "舆论谴责 | 弥补损失 | 妥善处理 | 公众监督",
                "Bốn từ khóa xương sống của quản trị khủng hoảng: 谴责 (lên án nghiêm khắc về mặt đạo đức/dư luận), 弥补 (bù đắp tổn thất/sai sót), 妥善 (ổn thỏa, chu toàn), 监督 (giám sát minh bạch để phòng tái diễn).",
                [
                    ("企图 掩盖 事实 只 会 引起 更 严厉 的 公众 谴责 ， 只有 坦诚 认错 并 切实 弥补 损失 才 是 正确 做法 。", "Âm mưu che đậy sự thật chỉ gây ra sự lên án gay gắt hơn của công chúng, chỉ có thẳng thắn nhận lỗi và bù đắp tổn thất thực chất mới là cách làm đúng đắn."),
                    ("我们 不仅 要 妥善 解决 本 次 纠纷 ， 更 要 建立 透明 的 质量 监督 机制 ， 重新 赢得 市场 信赖 。", "Chúng ta không chỉ phải giải quyết ổn thỏa tranh chấp lần này, mà còn phải xây dựng cơ chế giám sát chất lượng minh bạch để giành lại niềm tin thị trường."),
                ],
            ),
        ],
        d=(
            "Một lô sản phẩm mới của công ty bị phát hiện lỗi bao bì gây tranh cãi trên mạng xã hội; Giám đốc Lý và Tổng giám đốc Trương họp khẩn quyết định phương án truyền thông khủng hoảng.",
            [
                ("李经理", "张总 ， 刚才 网上 出现 了 大量 质疑 与 谴责 的 声音 ， 很 多 媒体 也 在 联系 我们 核实 情况 。", "Thưa Tổng giám đốc Trương, vừa nãy trên mạng xuất hiện rất nhiều tiếng nói chất vấn và lên án, nhiều cơ quan báo chí cũng đang liên hệ chúng ta xác minh tình hình."),
                ("张总", "先 保持 冷静 。 既然 是 我们 质量 检查 的 过失 ， 公众 表达 不满 完全 无可厚非 ， 绝 不 允许 任何 人 隐瞒 推卸 。", "Trước tiên giữ bình tĩnh. Đã là sai sót kiểm tra chất lượng của chúng ta thì việc công chúng bày tỏ bất mãn hoàn toàn không có gì đáng trách, tuyệt đối không cho phép bất kỳ ai che giấu hay đùn đẩy."),
                ("李经理", "明白 ！ 如果 这 时候 反应 缓慢 或者 回避 问题 ， 信任 一旦 丧失 ， 后果 真 的 不堪设想 。", "Rõ ạ! Nếu lúc này phản ứng chậm chạp hoặc né tránh vấn đề, niềm tin một khi đánh mất thì hậu quả thật sự khôn lường."),
                ("张总", "立刻 起草 公开 公告 ， 透明 公布 调查 进展 ， 并 提出 明确 的 补偿 与 赔偿 方案 ， 全力 弥补 客户 损失 。", "Lập tức soạn thông cáo công khai, minh bạch tiến độ điều tra, đồng thời đưa ra phương án đền bù và bồi thường rõ ràng, dốc toàn lực bù đắp tổn thất cho khách hàng."),
                ("李经理", "内部 方面 ， 我们 也 要 追究 相关 岗位 的 职责 ， 确保 每 一 起 投诉 都 得到 妥善 处理 。", "Về nội bộ, chúng ta cũng cần truy cứu trách nhiệm vị trí liên quan, bảo đảm từng khiếu nại đều được xử lý ổn thỏa."),
                ("张总", "更 重要 的 是 借 这 次 危机 升级 内部 监督 机制 ， 欢迎 社会 与 客户 共同 监督 ， 用 行动 兑现 诚信 承诺 。", "Quan trọng hơn là nhân cuộc khủng hoảng này nâng cấp cơ chế giám sát nội bộ, hoan nghênh xã hội và khách hàng cùng giám sát, dùng hành động thực hiện cam kết chữ tín."),
            ],
        ),
        tf=[
            ("张总 认为 既然 是 公司 质量 检查 出现 过失 ， 消费者 的 质疑 与 不满 完全 无可厚非 。", True, "Tổng giám đốc Trương khẳng định: 既然是我们质量检查的过失，公众表达不满完全无可厚非。"),
            ("为了 防止 事态 扩大 ， 他们 决定 暂时 不 发布 公告 ， 等 舆论 关注 下降 后 再 处理 。", False, "Họ quyết định lập tức công bố thông cáo minh bạch, bồi thường thiệt hại và mời công chúng cùng giám sát."),
        ],
        f=[
            ("用户 花 钱 购买 了 服务 ， 要求 获得 透明 公正 的 维护 保障 是 完全 __ 的 。", "无可厚非 不堪设想 谴责", "无可厚非", "Người dùng bỏ tiền mua dịch vụ, yêu cầu nhận được bảo đảm bảo trì minh bạch công bằng là hoàn toàn không có gì đáng trách.", "Thành ngữ bày tỏ sự hợp tình hợp lý: 无可厚非."),
            ("高空 作业 如果 不 严格 遵守 安全 规范 ， 一旦 发生 意外 ， 后果 __ 。", "不堪设想 无可厚非 妥善", "不堪设想", "Làm việc trên cao nếu không tuân thủ nghiêm ngặt quy chuẩn an toàn, một khi xảy ra sự cố thì hậu quả khôn lường.", "Thành ngữ cảnh báo hệ lụy cực nghiêm trọng: 后果不堪设想."),
            ("那 家 企业 故意 污染 水源 的 行为 违背 了 社会 道德 ， 遭到 了 公众 的 强烈 __ 。", "谴责 弥补 承诺", "谴责", "Hành vi cố tình gây ô nhiễm nguồn nước của doanh nghiệp kia đi ngược đạo đức xã hội, vấp phải sự lên án mạnh mẽ của công chúng.", "Lên án mạnh mẽ về đạo đức/dư luận dùng 谴责."),
            ("既然 失误 已经 造成 ， 我们 唯一 能 做 的 就是 立刻 行动 ， 尽 最 大 努力 __ 损失 。", "弥补 追究 指责", "弥补", "Đã lỡ gây ra sai sót rồi, điều duy nhất chúng ta có thể làm là hành động ngay lập tức, nỗ lực hết sức bù đắp tổn thất.", "Bù đắp thiếu sót hoặc thiệt hại dùng 弥补."),
            ("建立 独立 透明 的 社会 __ 机制 ， 有助于 督促 企业 始终 坚守 诚信 底线 。", "监督 危机 赔偿", "监督", "Xây dựng cơ chế giám sát xã hội độc lập minh bạch giúp đôn đốc doanh nghiệp luôn giữ vững giới hạn chữ tín.", "Giám sát, theo dõi kiểm tra là 监督."),
        ],
        o=[
            ("Người tiêu dùng đặt nghi vấn về chất lượng sản phẩm là hoàn toàn không có gì đáng trách.", "消费者 对 产品 质量 提出 质疑 完全 无可厚非 。", ["消费者 质疑 产品 质量 是 完全 无可厚非 的 。"]),
            ("Nếu tiếp tục che giấu sự thật, hậu quả của cuộc khủng hoảng này sẽ khôn lường.", "如果 继续 隐瞒 事实 ， 这 场 危机 的 后果 将 不堪设想 。", ["如果 继续 隐瞒 事实 ， 后果 将 不堪设想 。"]),
            ("Công ty đã xử lý ổn thỏa toàn bộ yêu cầu bồi thường của khách hàng.", "公司 已经 妥善 处理 了 所有 客户 的 赔偿 要求 。", ["公司 妥善 处理 了 全部 客户 的 赔偿 要求 。"]),
            ("Chúng tôi hoan nghênh công chúng và báo chí cùng giám sát tiến độ khắc phục.", "我们 欢迎 公众 与 媒体 共同 监督 改进 进度 。", ["欢迎 公众 和 媒体 一起 监督 整顿 进度 。"]),
        ],
        t=[
            ("Việc truyền thông và công chúng đòi hỏi sự minh bạch trong khủng hoảng là hoàn toàn chính đáng.", "媒体 与 公众 在 危机 中 要求 信息 透明 是 无可厚非 的 。", ["危机 中 媒体 和 公众 要求 公开 透明 完全 无可厚非 。"]),
            ("Thiếu cơ chế giám sát hiệu quả thì khi rủi ro bùng phát, hậu quả khó mà tưởng tượng nổi.", "缺乏 有效 监督 机制 ， 风险 一旦 爆发 ， 后果 不堪设想 。", ["如果 缺乏 有效 的 监督 机制 ， 风险 爆发 后 ， 后果 不堪设想 。"]),
            ("Thẳng thắn công bố sự thật và nhanh chóng bù đắp tổn thất mới giữ lại được lòng tin.", "坦诚 公开 事实 并 迅速 弥补 损失 ， 才 能 挽回 信赖 。", ["公开 事实 并 及时 弥补 损失 才 能 重新 赢得 信赖 。"]),
            ("Đừng né tránh sự lên án của dư luận, hãy xử lý ổn thỏa và thực hiện đúng cam kết.", "不要 回避 舆论 谴责 ， 而 要 妥善 处理 并 兑现 承诺 。", ["别 回避 公众 谴责 ， 应该 妥善 解决 并 落实 承诺 。"]),
        ],
        w=(
            "Viết 4 câu bàn về thái độ đúng đắn khi doanh nghiệp hoặc cá nhân đối mặt khủng hoảng truyền thông (dùng 无可厚非, 不堪设想, 弥补, 妥善 hoặc 监督).",
            "在 信息 高度 透明 的 时代 ， 一旦 出现 过失 ， 公众 提出 批评 与 质疑 完全 无可厚非 。 倘若 企图 隐瞒 事实 或 推卸 责任 ， 不仅 会 引发 更 猛烈 的 舆论 谴责 ， 信用 丧失 的 后果 更 是 不堪设想 。 真正 实事求是 的 担当 是 第一 时间 公开 真相 ， 采取 切实 措施 妥善 解决 问题 并 弥补 相关 损失 。 与此同时 ， 主动 接受 社会 监督 、 健全 内部 机制 ， 才 能 把 危机 转化 为 重新 赢得 诚信 与 信赖 的 契机 。",
        ),
    ),
    dict(
        id=17,
        topic="Cải tiến, sáng tạo & chuyển đổi",
        core="局面 改造 优化 探索 专利 活力 思路 创意 开创 突破 精致 设想 切实 反思 转型 精益求精 想方设法 改良 储备 扭转",
        vi="Tư duy đột phá và đổi mới sáng tạo",
        zh="创新思维与破局",
        goal="Vận dụng hai thành ngữ đỉnh cao 精益求精 và 想方设法, cùng bộ tứ 改良 / 储备 / 扭转 / 局面 để trình bày chiến lược cải tiến sản phẩm, chuyển đổi công nghệ và phá vỡ bế tắc tăng trưởng.",
        g=[
            (
                "Chuẩn mực hoàn thiện không ngừng: 精益求精",
                "对 + [Sản phẩm/Kỹ nghệ/Chất lượng] + 精益求精 | 精益求精 + 的 + 精神/态度",
                "Nghĩa là 'đã tinh xảo lại càng cầu tinh xảo hơn', diễn tả tinh thần không thỏa mãn với mức tạm ổn mà liên tục tối ưu từng chi tiết tới đỉnh cao chất lượng.",
                [
                    ("研发 团队 对 每 一 代 产品 的 工艺 都 精益求精 ， 终于 取得 了 多 项 核心 专利 。", "Đội ngũ R&D không ngừng hoàn thiện kỹ nghệ qua từng thế hệ sản phẩm, cuối cùng đã giành được nhiều bằng sáng chế cốt lõi."),
                    ("正 是 凭着 这 种 精益求精 的 严谨 精神 ， 这个 品牌 才 在 激烈 竞争 中 保持 领先 。", "Chính nhờ tinh thần nghiêm cẩn không ngừng hoàn thiện đó mà thương hiệu này giữ vững vị thế dẫn đầu giữa cạnh tranh khốc liệt."),
                ],
            ),
            (
                "Hành động quyết liệt tháo gỡ nút thắt: 想方设法",
                "Chủ ngữ + 想方设法 + (地) + [Giải pháp / Hành động phá cục]",
                "Nghĩa là 'tìm đủ mọi cách, vắt óc nghĩ mọi phương án' để vượt qua trở ngại thực tế. Dùng cực kỳ sống động khi kể về hành trình chuyển đổi và phá vỡ thế bế tắc.",
                [
                    ("面对 原料 涨价 的 压力 ， 工程师 们 想方设法 优化 流程 ， 成功 降低 了 百分之二十 成本 。", "Đối mặt áp lực nguyên liệu tăng giá, các kỹ sư tìm đủ mọi cách tối ưu quy trình, giảm thành công 20% chi phí."),
                    ("老字号 企业 必须 想方设法 激发 创新 活力 ， 才 能 与时俱进 地 满足 新 时代 需求 。", "Doanh nghiệp lâu đời phải tìm mọi cách khơi dậy sức sống sáng tạo mới có thể tiến kịp thời đại và đáp ứng nhu cầu mới."),
                ],
            ),
            (
                "Bộ tứ đổi mới & xoay chuyển cục diện: 改良 / 储备 / 扭转 / 局面",
                "技术改良 | 人才与技术储备 | 扭转不利局面 | 开创新局面",
                "Bốn từ trụ cột của chiến lược chuyển đổi: 改良 (cải tiến nâng cấp từ nền tảng sẵn có), 储备 (dự trữ công nghệ/nhân tài/năng lực cho tương lai), 扭转 (đảo ngược xu thế bất lợi), 局面 (cục diện, tình thế toàn cục).",
                [
                    ("仅仅 做 表面 改良 远远 不够 ， 我们 必须 提前 做 好 核心 技术 与 人才 储备 。", "Chỉ cải tiến bề mặt thôi còn xa mới đủ, chúng ta phải chuẩn bị trước nguồn dự trữ công nghệ cốt lõi và nhân tài."),
                    ("经过 半 年 切实 转型 ， 公司 终于 扭转 了 销量 下降 的 被动 局面 。", "Sau nửa năm chuyển đổi thực chất, công ty cuối cùng đã xoay chuyển được cục diện bị động về doanh số sụt giảm."),
                ],
            ),
        ],
        d=(
            "Dòng sản phẩm truyền thống của công ty gặp chững tăng trưởng; A Nam và Giám đốc Lý cùng thảo luận kế hoạch cải tiến, dự trữ năng lực lõi và mở ra cục diện đột phá.",
            [
                ("阿南", "李经理 ， 最近 两 个 季度 传统 产品 销量 持续 下降 ， 如果 不 尽快 转型 ， 我们 会 陷入 非常 被动 的 局面 。", "Thưa Giám đốc Lý, hai quý gần đây doanh số sản phẩm truyền thống liên tục giảm, nếu không sớm chuyển đổi, chúng ta sẽ rơi vào cục diện rất bị động."),
                ("李经理", "我 也 一直 在 反思 。 靠 老 思路 降价 促销 已经 无法 解决 问题 ， 必须 想方设法 在 技术 与 体验 上 实现 突破 。", "Tôi cũng luôn suy ngẫm. Dựa vào lối suy nghĩ cũ là giảm giá khuyến mãi đã không thể giải quyết vấn đề, phải tìm mọi cách đạt đột phá ở công nghệ và trải nghiệm."),
                ("阿南", "我 建议 先 从 客户 反馈 入手 ， 对 现有 功能 进行 深度 改良 ， 同时 在 外观 和 使用 细节 上 做 到 精益求精 。", "Tôi đề xuất bắt đầu từ phản hồi khách hàng, cải tiến sâu tính năng hiện có, đồng thời trau chuốt ngoại hình và chi tiết sử dụng đến mức tinh xảo nhất."),
                ("李经理", "好 创意 ！ 但 短期 改良 只是 第一 步 ， 我们 更 要 提前 布局 尖端 专利 技术 和 人才 储备 。", "Ý tưởng hay! Nhưng cải tiến ngắn hạn mới chỉ là bước đầu, chúng ta càng phải bố trí trước công nghệ bằng sáng chế tiên tiến và dự trữ nhân tài."),
                ("阿南", "完全 赞同 。 我 可以 牵头 组建 探索 小组 ， 把 设想 转化 成 切实 可行 的 改造 与 优化 方案 。", "Hoàn toàn tán thành. Tôi có thể đứng ra lập nhóm khám phá, biến ý tưởng thành phương án cải tạo và tối ưu khả thi thực chất."),
                ("李经理", "大胆 去 干 吧 ！ 只要 团队 保持 创新 活力 、 敢于 革新 ， 我们 一定 能 扭转 局势 ， 开创 崭新 的 市场 局面 。", "Cứ mạnh dạn triển khai đi! Chỉ cần đội ngũ giữ sức sống sáng tạo, dám đổi mới, chúng ta chắc chắn sẽ đảo ngược tình thế, mở ra cục diện thị trường hoàn toàn mới."),
            ],
        ),
        tf=[
            ("李经理 认为 继续 采用 降价 促销 的 老 思路 就 足以 扭转 销量 下降 的 局面 。", False, "Giám đốc Lý nói rõ: 靠老思路降价促销已经无法解决问题，必须想方设法在技术与体验上实现突破。"),
            ("除了 对 现有 产品 进行 改良 和 精益求精 外 ， 他们 还 计划 提前 做 好 专利 技术 与 人才 储备 。", True, "Giám đốc Lý nhấn mạnh tầm quan trọng của việc dự trữ công nghệ bằng sáng chế tiên tiến và nhân tài."),
        ],
        f=[
            ("这 位 设计师 无论 接手 多 小 的 项目 ， 都 始终 保持 __ 的 态度 ， 反复 打磨 每 处 细节 。", "精益求精 想方设法 扭转", "精益求精", "Nhà thiết kế này dù nhận dự án nhỏ đến mấy cũng luôn giữ thái độ không ngừng hoàn thiện, trau chuốt đi trau chuốt lại từng chi tiết.", "Không ngừng nâng cao hoàn thiện chất lượng dùng 精益求精."),
            ("面对 突发 的 供应 瓶颈 ， 团队 __ 寻找 替代 材料 ， 终于 按时 交付 了 产品 。", "想方设法 精益求精 局面", "想方设法", "Đối mặt nút thắt cung ứng đột xuất, đội ngũ tìm đủ mọi cách kiếm vật liệu thay thế, cuối cùng đã bàn giao sản phẩm đúng hạn.", "Tìm đủ mọi phương cách tháo gỡ khó khăn dùng 想方设法."),
            ("农业 专家 通过 不断 __ 品种 ， 使 这 片 土地 的 粮食 产量 提高 了 近 一 倍 。", "改良 储备 扭转", "改良", "Chuyên gia nông nghiệp thông qua việc không ngừng cải tiến giống đã khiến sản lượng lương thực vùng đất này tăng gần gấp đôi.", "Cải tiến, nâng cấp giống/kỹ thuật/phương pháp dùng 改良."),
            ("企业 只有 在 平时 注重 资金 与 技术 __ ， 遇到 行业 危机 才 能 从容 应对 。", "储备 局面 转型", "储备", "Doanh nghiệp chỉ khi ngày thường biết chú trọng dự trữ vốn và công nghệ thì gặp khủng hoảng ngành mới ứng phó ung dung được.", "Dự trữ nguồn lực/nhân tài/kỹ thuật dùng 储备."),
            ("新 推出 的 智能 升级 方案 广 受 欢迎 ， 迅速 __ 了 公司 连续 亏损 的 不利 局面 。", "扭转 反思 设想", "扭转", "Phương án nâng cấp thông minh mới ra mắt được đón nhận rộng rãi, nhanh chóng xoay chuyển cục diện bất lợi thua lỗ liên tiếp của công ty.", "Xoay chuyển, đảo ngược cục diện dùng 扭转."),
        ],
        o=[
            ("Đội ngũ không ngừng hoàn thiện công nghệ lõi để tạo ra sản phẩm tinh xảo.", "团队 对 核心 技术 精益求精 ， 打造 出 精致 产品 。", ["团队 对 核心 技术 精益求精 以 打造 精致 产品 。"]),
            ("Chúng ta phải tìm mọi cách phá vỡ lối suy nghĩ cũ và khơi dậy sức sáng tạo.", "我们 必须 想方设法 打破 旧 思路 并 激发 创意 。", ["我们 要 想方设法 打破 旧 思路 ， 激发 创新 活力 。"]),
            ("Nhờ dự trữ nhân tài từ sớm, công ty đã nhanh chóng xoay chuyển cục diện.", "凭借 提前 做 好 的 人才 储备 ， 公司 迅速 扭转 了 局面 。", ["靠 着 提前 的 人才 储备 ， 公司 迅速 扭转 了 不利 局面 。"]),
            ("Cải tiến liên tục và tối ưu quy trình giúp chuyển đổi trở nên thực chất hơn.", "持续 改良 与 优化 流程 让 转型 更 切实 可行 。", ["不断 改良 和 优化 流程 让 转型 更加 切实 。"]),
        ],
        t=[
            ("Chỉ khi không ngừng hoàn thiện từng chi tiết nhỏ mới có thể giành được sự tin yêu của thị trường.", "只有 对 每 个 细节 都 精益求精 ， 才 能 赢得 市场 信赖 。", ["只有 对 细节 精益求精 ， 才 能 赢得 市场 认可 。"]),
            ("Gặp bế tắc đừng chỉ phàn nàn, hãy tìm mọi cách thử nghiệm hướng đi mới.", "遇到 困境 别 只顾 抱怨 ， 要 想方设法 探索 新 思路 。", ["陷入 困境 时 别 光 抱怨 ， 应该 想方设法 探索 新 方向 。"]),
            ("Nếu không sớm cải tiến sản phẩm và dự trữ công nghệ mới, ta sẽ khó đảo ngược tình thế.", "如果 不 尽早 改良 产品 并 储备 新 技术 ， 就 很 难 扭转 局面 。", ["不 提前 改良 产品 和 储备 新 技术 ， 便 难以 扭转 不利 局面 。"]),
            ("Tư duy đổi mới không chỉ là ý tưởng trên giấy, mà là hành động mở ra cục diện mới.", "创新 思维 不 只是 纸上谈兵 的 设想 ， 而是 开创 新 局面 的 切实 行动 。", ["创新 思维 不 是 纸上谈兵 ， 而是 开创 新 局面 的 实际 行动 。"]),
        ],
        w=(
            "Viết 4 câu nêu quan điểm của bạn về tư duy đổi mới và cách phá vỡ bế tắc trong công việc hoặc kinh doanh (dùng 精益求精, 想方设法, 储备, 扭转 hoặc 局面).",
            "在 千变万化 的 市场 环境 中 ， 一成不变 很 容易 让 个人 与 企业 陷入 被动 局面 。 面对 瓶颈 时 ， 真正 的 创新 者 不 会 被动 等待 机会 ， 而是 想方设法 探索 新 思路 ， 对 现有 流程 进行 深度 改良 与 优化 。 同时 ， 他们 在 工艺 与 体验 上 始终 精益求精 ， 并 提前 做 好 核心 专利 与 人才 储备 。 正 是 这 种 具备 远见 与 执行力 的 转型 实践 ， 最终 帮助 团队 扭转 局势 、 开创 充满 活力 的 崭新 未来 。",
        ),
    ),
    dict(
        id=18,
        topic="Tài chính cá nhân & giá trị bền vững",
        core="衡量 收益 理性 投资 理财 资产 回报 冲动 支出 储蓄 账单 财务 规划 亏损 定价 实惠 财富 预算 爱不释手",
        vi="Tiêu dùng lý trí và đầu tư giá trị",
        zh="理性消费与价值投资",
        goal="Sử dụng sắc sảo thành ngữ 质优价廉 và 爱不释手, cùng bộ tứ 结算 / 预算 / 衡量 / 收益 để bàn luận sâu sắc về quản trị tài chính cá nhân, chống tiêu dùng bốc đồng và tư duy đầu tư giá trị dài hạn.",
        g=[
            (
                "Tiêu chuẩn vàng của tiêu dùng thông minh: 质优价廉",
                "质优价廉 + 的 + 商品/产品/选择 | 这款产品质优价廉",
                "Nghĩa là 'chất lượng tốt mà giá cả phải chăng' (đắt giá và trang trọng hơn 又便宜又好). Dùng để đánh giá hàng hóa có giá trị thực sự bền lâu thay vì chạy theo mác xa xỉ hay hàng rẻ kém chất lượng.",
                [
                    ("理性 的 消费者 不 会 盲目 追求 昂贵 商标 ， 而是 善于 挑选 质优价廉 的 实用 商品 。", "Người tiêu dùng lý trí sẽ không mù quáng chạy theo nhãn mác đắt đỏ, mà khéo chọn hàng hóa hữu dụng chất lượng tốt giá phải chăng."),
                    ("这 套 家用 工具 不仅 设计 周到 ， 而且 质优价廉 ， 买 回来 用 了 三 年 依然 很 顺手 。", "Bộ dụng cụ gia đình này không chỉ thiết kế chu đáo mà còn chất lượng tốt giá phải chăng, mua về dùng ba năm vẫn rất vừa tay."),
                ],
            ),
            (
                "Sự say mê tột độ với một món đồ: 爱不释手",
                "让 / 令 + [Ai] + 爱不释手 | 对 + [Vật gì] + 爱不释手",
                "Nghĩa là 'thích quá không nỡ rời tay'. Rất hay dùng trong hai sắc thái: khen một cuốn sách/tác phẩm tinh xảo thật sự đáng giá, hoặc mô tả cảm giác bị cuốn hút tức thời dễ dẫn tới chi tiêu bốc đồng.",
                [
                    ("这 本 理财 经典 写 得 引人入胜 ， 例子 生动 ， 令 许多 读者 爱不释手 。", "Cuốn kinh điển về quản lý tài chính này viết rất lôi cuốn, ví dụ sinh động, khiến nhiều độc giả thích mê không nỡ rời tay."),
                    ("逛 商场 时 哪怕 对 某 件 新款 爱不释手 ， 也 最好 冷静 一 天 再 决定 是否 购买 。", "Lúc dạo trung tâm thương mại dù có thích mê một mẫu mới nào đến không nỡ rời tay, cũng tốt nhất bình tĩnh một ngày rồi hãy quyết định có mua hay không."),
                ],
            ),
            (
                "Bộ tứ tài chính cá nhân: 结算 / 预算 / 衡量 / 收益",
                "账单结算 | 制定预算 | 衡量性价比 | 长期收益",
                "Bốn động/danh từ cốt lõi quản trị tiền bạc: 结算 (thanh toán, quyết toán cuối kỳ), 预算 (ngân sách dự trù), 衡量 (cân đo đong đếm giá trị-chi phí), 收益 (lợi ích/lợi nhuận thu về cả về vật chất lẫn tri thức).",
                [
                    ("每 到 月底 结算 账单 时 才 发现 ， 缺乏 明确 预算 很 容易 让 日常 支出 悄悄 超标 。", "Cứ tới cuối tháng quyết toán hóa đơn mới phát hiện, thiếu ngân sách rõ ràng rất dễ khiến chi tiêu hằng ngày âm thầm vượt mức."),
                    ("做 任何 投资 与 消费 决策 前 ， 都 应该 综合 衡量 潜在 风险 与 长期 收益 。", "Trước khi đưa ra bất kỳ quyết định đầu tư hay tiêu dùng nào, đều nên cân nhắc tổng thể giữa rủi ro tiềm ẩn và lợi ích dài hạn."),
                ],
            ),
        ],
        d=(
            "Cuối tháng ngồi cà phê trò chuyện, A Nam và Tiểu Nguyệt chia sẻ kinh nghiệm kiểm soát chi tiêu bốc đồng, lập ngân sách và chuyển sang tư duy đầu tư giá trị bền vững.",
            [
                ("阿南", "小月 ， 昨天 月底 结算 账单 吓 了 我 一 跳 ！ 促销 季 一 冲动 ， 竟然 买 了 不少 几乎 用 不 上 的 物品 。", "Tiểu Nguyệt ơi, hôm qua cuối tháng quyết toán hóa đơn làm mình giật cả mình! Mùa khuyến mãi bốc đồng một chút mà mua bao nhiêu thứ hầu như chẳng dùng tới."),
                ("小月", "我 以前 也 这样 ， 看见 精美 的 新款 就 爱不释手 ， 结果 支出 远远 超出 了 每 月 预算 。", "Trước đây mình cũng thế, thấy mẫu mới tinh xảo là thích mê không nỡ rời tay, kết quả chi tiêu vượt xa ngân sách hằng tháng."),
                ("阿南", "那 你 现在 是 怎么 做 到 既 享受 生活 ， 又 能 逐步 增加 储蓄 和 资产 的 ？", "Vậy giờ bạn làm thế nào mà vừa tận hưởng cuộc sống, vừa tăng đều tiền tiết kiệm và tài sản được?"),
                ("小月", "关键 是 学会 精打细算 并 理性 衡量 真实 需求 。 买 生活 用品 尽量 选 质优价廉 的 ， 买 贵重 物品 前 先 看 性价比 。", "Mấu chốt là học cách tính toán chặt chẽ và cân nhắc lý trí nhu cầu thực sự. Mua đồ sinh hoạt cố chọn loại chất lượng tốt giá phải chăng, mua món đắt tiền trước hết xem tỉ lệ hiệu năng trên giá."),
                ("阿南", "有 道理 ！ 除了 控制 消费 ， 你 在 财务 规划 和 理财 投资 上 有 什么 心得 吗 ？", "Có lý lắm! Ngoài kiểm soát tiêu dùng, bạn có kinh nghiệm gì trong hoạch định tài chính và đầu tư quản lý tiền bạc không?"),
                ("小月", "绝 不 盲目 追随 热点 以免 亏损 。 稳健 配置 资产 并 持续 投资 自己 的 能力 ， 才 是 回报 最 稳定 的 长期 收益 。", "Tuyệt đối không mù quáng chạy theo điểm nóng kẻo thua lỗ. Phân bổ tài sản vững vàng và không ngừng đầu tư cho năng lực bản thân mới là lợi ích dài hạn có tỷ suất hoàn vốn ổn định nhất."),
            ],
        ),
        tf=[
            ("阿南 在 月底 结算 账单 时 发现 自己 促销 季 因 冲动 消费 买 了 许多 用 不 上 的 物品 。", True, "A Nam chia sẻ rõ: 昨天月底结算账单吓了我一跳！促销季一冲动，竟然买了不少几乎用不上的物品。"),
            ("小月 认为 理财 投资 应该 积极 追随 市场 热点 ， 这样 才 能 获得 最 高 回报 。", False, "Tiểu Nguyệt khuyên ngược lại: 绝不盲目追随热点以免亏损, hãy phân bổ tài sản vững vàng và đầu tư vào năng lực bản thân."),
        ],
        f=[
            ("比起 表面 华丽 的 昂贵 包装 ， 现代 消费者 更 喜欢 __ 、 实用 实惠 的 商品 。", "质优价廉 爱不释手 亏损", "质优价廉", "So với bao bì đắt đỏ bóng bẩy bề ngoài, người tiêu dùng hiện đại thích hàng hóa thiết thực, chất lượng tốt giá phải chăng hơn.", "Chất lượng tốt giá cả phải chăng dùng 质优价廉."),
            ("这 套 工艺 精致 的 纪念 邮票 一 摆 出来 ， 就 让 爱好 收藏 的 父亲 __ 。", "爱不释手 质优价廉 结算", "爱不释手", "Bộ tem kỷ niệm tinh xảo này vừa bày ra liền khiến người cha mê sưu tầm thích mê không nỡ rời tay.", "Thích quá không nỡ rời tay dùng 爱不释手."),
            ("每 笔 订单 在线 __ 完成 后 ， 系统 都 会 自动 生成 清晰 的 数字 账单 。", "结算 衡量 储蓄", "结算", "Sau khi thanh toán trực tuyến xong mỗi đơn hàng, hệ thống đều tự động xuất hóa đơn số rõ ràng.", "Thanh toán, quyết toán sổ sách/đơn hàng dùng 结算."),
            ("出发 旅游 前 提前 做好 交通 与 住宿 __ ， 就 不 会 出现 开支 失控 的 情况 。", "预算 收益 资产", "预算", "Trước khi đi du lịch lập sẵn ngân sách đi lại và lưu trú thì sẽ không xảy ra cảnh chi tiêu mất kiểm soát.", "Ngân sách dự kiến là 预算."),
            ("评价 一 项 长期 投资 是否 值得 ， 不 能 只 看 短期 __ ， 更 要 评估 整体 风险 。", "收益 账单 预算", "收益", "Đánh giá một khoản đầu tư dài hạn có đáng không, không thể chỉ nhìn lợi nhuận ngắn hạn mà còn phải đánh giá rủi ro tổng thể.", "Lợi nhuận, thu nhập, lợi ích thu về là 收益."),
        ],
        o=[
            ("Sản phẩm này chất lượng tốt giá phải chăng, rất phù hợp tiêu dùng lý trí.", "这 款 产品 质优价廉 ， 非常 符合 理性 消费 理念 。", ["这 款 产品 质优价廉 ， 很 符合 理性 消费 理念 。"]),
            ("Món quà tinh xảo đó khiến cô ấy thích mê không nỡ rời tay.", "那 份 精致 的 礼物 让 她 爱不释手 。", ["那 件 精致 的 礼物 令 她 爱不释手 。"]),
            ("Lập ngân sách rõ ràng giúp kiểm soát chi tiêu và tăng tiền tiết kiệm.", "制定 清晰 的 预算 有助于 控制 支出 并 增加 储蓄 。", ["做好 明确 的 预算 能 帮助 控制 支出 、 增加 储蓄 。"]),
            ("Trước khi đầu tư cần cân nhắc kỹ lưỡng rủi ro và lợi ích dài hạn.", "投资 前 需要 仔细 衡量 风险 与 长期 收益 。", ["在 投资 之前 要 认真 衡量 风险 和 长期 收益 。"]),
        ],
        t=[
            ("Cuối tháng quyết toán hóa đơn là thói quen quan trọng của hoạch định tài chính cá nhân.", "月底 结算 账单 是 个人 财务 规划 的 重要 习惯 。", ["每 月底 结算 账单 是 个人 财务 规划 中 很 重要 的 习惯 。"]),
            ("Đừng vì nhất thời thích mê không nỡ rời tay mà mua món đồ vượt quá ngân sách.", "不要 因为 一 时 爱不释手 就 买 超出 预算 的 物品 。", ["别 因为 一 时 爱不释手 而 购买 超出 预算 的 东西 。"]),
            ("Chọn hàng hóa chất lượng tốt giá phải chăng không phải keo kiệt, mà là tiêu dùng thông minh.", "选择 质优价廉 的 商品 不 是 小气 ， 而是 理性 消费 。", ["挑选 质优价廉 的 东西 并 非 小气 ， 而是 聪明 的 消费 。"]),
            ("Đầu tư vào tri thức và sức khỏe mang lại lợi ích lâu dài ổn định nhất.", "投资 知识 与 健康 会 带来 最 稳定 的 长期 收益 。", ["把 钱 投资 在 知识 和 健康 上 ， 回报 与 收益 最 稳健 。"]),
        ],
        w=(
            "Viết 4 câu chia sẻ nguyên tắc tiêu dùng lý trí và đầu tư giá trị của bản thân (dùng 质优价廉, 预算, 衡量, 收益 hoặc 爱不释手).",
            "建立 健康 的 财务 规划 ， 首先 要 从 制定 每 月 预算 和 按时 结算 账单 做 起 。 面对 五花八门 的 促销 商品 ， 哪怕 对 某 样 物品 爱不释手 ， 我 也 会 冷静 衡量 其 实用 价值 ， 优先 选择 质优价廉 的 必需 物品 。 省 下 的 储蓄 不 应 盲目 冒险 以免 亏损 ， 而 要 用于 稳健 理财 与 自我 成长 。 实践 证明 ， 把 时间 与 财富 投入 真正 创造 价值 的 领域 ， 才 能 收获 持续 而 丰厚 的 长期 收益 。",
        ),
    ),
    dict(
        id=19,
        topic="Thuyết trình, hùng biện & dẫn dắt",
        core="鼓舞 层次 清晰 核心 结尾 感染 节奏 启发 引导 号召 激发 倾听 主张 论坛 气氛 激情 开头 聚精会神 着重 逻辑",
        vi="Nghệ thuật diễn thuyết và sức ảnh hưởng",
        zh="演讲口才与影响力",
        goal="Vận dụng thành ngữ 聚精会神 và động/phó từ trang trọng 着重, cùng bộ tứ 阐明 / 逻辑 / 说服力 / 鼓舞 để xây dựng bài thuyết trình sắc bén, giàu sức thuyết phục và truyền cảm hứng dẫn dắt người nghe.",
        g=[
            (
                "Tập trung toàn tâm toàn ý: 聚精会神",
                "聚精会神 + 地 + 倾听/观看/思考 | 全场听众聚精会神",
                "Nghĩa là 'tập trung hết tinh thần, chăm chú cao độ'. Dùng để mô tả sức cuốn hút của một bài diễn thuyết xuất sắc khiến cả hội trường chăm chú lắng nghe không rời mắt.",
                [
                    ("她 的 开场 故事 既 真诚 又 富有 画面 感 ， 瞬间 吸引 全场 听众 聚精会神 地 倾听 起来 。", "Câu chuyện mở đầu của cô ấy vừa chân thành vừa giàu tính hình ảnh, lập tức cuốn hút cả hội trường chăm chú lắng nghe."),
                    ("只有 在 准备 阶段 聚精会神 地 打磨 每 一 段 逻辑 ， 站 上 舞台 时 才 能 从容不迫 。", "Chỉ khi tập trung toàn tâm trau chuốt từng đoạn logic ở giai đoạn chuẩn bị, lúc bước lên sân khấu mới có thể ung dung tự tại."),
                ],
            ),
            (
                "Nhấn mạnh trọng tâm học thuật & hùng biện: 着重",
                "着重 + Động từ (阐明 / 强调 / 分析 / 介绍 / 指出)",
                "Nghĩa là 'nhấn mạnh vào..., đặt trọng điểm vào...'. Cực kỳ hay dùng trong bố cục thuyết trình HSK 6 để điều hướng sự chú ý của khán giả vào luận điểm quan trọng nhất.",
                [
                    ("在 今天 的 主题 论坛 上 ， 我 将 着重 阐明 团队 协作 对 长期 创新 的 推动 作用 。", "Tại diễn đàn chuyên đề hôm nay, tôi sẽ nhấn mạnh làm sáng rõ vai trò thúc đẩy của hợp tác đội ngũ đối với đổi mới dài hạn."),
                    ("优秀 的 演说 家 懂得 精简 复杂 细节 ， 着重 突出 最 具 启发 意义 的 核心 主张 。", "Nhà diễn thuyết xuất sắc biết tinh giản chi tiết phức tạp, tập trung làm nổi bật luận điểm cốt lõi giàu ý nghĩa gợi mở nhất."),
                ],
            ),
            (
                "Bộ tứ nghệ thuật dẫn dắt: 阐明 / 逻辑 / 说服力 / 鼓舞",
                "阐明立场 | 逻辑严密 | 富有说服力 | 鼓舞人心",
                "Bốn trụ cột của một bài nói có sức ảnh hưởng: 阐明 (trình bày sáng rõ quan điểm/nguyên lý), 逻辑 (mạch logic chặt chẽ), 说服力 (sức thuyết phục dựa trên dữ kiện & lý lẽ), 鼓舞 (cổ vũ, thắp lửa hành động).",
                [
                    ("先 用 清晰 严密 的 逻辑 阐明 观点 ， 再 用 真实 数据 证明 ， 论证 自然 充满 说服力 。", "Trước tiên dùng mạch logic rõ ràng chặt chẽ trình bày sáng rõ quan điểm, rồi dùng dữ liệu thực tế chứng minh, lập luận tự nhiên tràn đầy sức thuyết phục."),
                    ("结尾 响亮 有力 的 号召 大大 鼓舞 了 在场 青年 ， 现场 气氛 顿时 沸腾 起来 。", "Lời hiệu triệu vang dội giàu nội lực ở phần kết đã cổ vũ mạnh mẽ các bạn trẻ có mặt, bầu không khí hội trường lập tức sôi động hẳn lên."),
                ],
            ),
        ],
        d=(
            "Tiểu Nguyệt tập duyệt bài diễn thuyết chính cho diễn đàn thanh niên quốc tế cùng Thầy Vương để nâng cao cấu trúc logic, sức thuyết phục và khả năng truyền cảm hứng.",
            [
                ("小月", "王老师 ， 我 刚 练 完 论坛 演讲 稿子 ， 总 觉得 内容 很 满 ， 但 好像 还 缺 一 点儿 感染力 。", "Thưa Thầy Vương, em vừa tập xong bản thảo diễn thuyết cho diễn đàn, luôn thấy nội dung rất đầy nhưng dường như vẫn thiếu chút sức truyền cảm."),
                ("王老师", "你 的 素材 很 扎实 ， 问题 在于 重点 太 分散 。 开头 三 十 秒 就 要 抓 住 听众 ， 让 大家 聚精会神 地 跟 着 你 走 。", "Tư liệu của em rất chắc, vấn đề nằm ở chỗ trọng tâm bị dàn trải quá. Ba mươi giây mở đầu phải nắm lấy khán giả ngay, khiến mọi người chăm chú đi theo em."),
                ("小月", "明白 ！ 那 主体 部分 我 应该 精简 几 个 例子 ， 着重 阐明 一 个 最 核心 的 主张 ， 对 吗 ？", "Em hiểu rồi! Vậy phần thân bài em nên tinh giản bớt vài ví dụ, nhấn mạnh trình bày rõ một luận điểm cốt lõi nhất, đúng không ạ?"),
                ("王老师", "没错 ！ 层次 清晰 、 逻辑 严密 ， 再 用 真实 例子 证明 ， 讲 得 头头是道 ， 观点 才 会 真正 具有 说服力 。", "Chuẩn rồi! Tầng lớp rõ ràng, logic chặt chẽ, rồi dùng ví dụ thực tế chứng minh, nói đâu ra đấy, quan điểm mới thật sự có sức thuyết phục."),
                ("小月", "另外 我 说话 节奏 偏 快 ， 停顿 不 够 ， 听众 可能 来不及 消化 关键 启发 。", "Ngoài ra nhịp nói của em hơi nhanh, ngắt nghỉ chưa đủ, khán giả có thể không kịp thẩm thấu những gợi mở quan trọng."),
                ("王老师", "学会 用 停顿 与 眼神 引导 气氛 ， 结尾 再 用 充满 激情 的 号召 去 鼓舞 大家 ， 这 场 演讲 一定 会 非常 精彩 ！", "Hãy học cách dùng khoảng lặng và ánh mắt dẫn dắt bầu không khí, phần kết dùng lời hiệu triệu tràn đầy nhiệt huyết để cổ vũ mọi người, bài diễn thuyết này chắc chắn sẽ vô cùng xuất sắc!"),
            ],
        ),
        tf=[
            ("王老师 指出 小月 演讲 稿子 的 主要 问题 是 素材 不够 丰富 ， 需要 再 多 加 几 个 例子 。", False, "Thầy Vương khen tư liệu rất chắc, vấn đề là trọng tâm bị dàn trải nên cần tinh giản để nhấn mạnh luận điểm cốt lõi."),
            ("王老师 建议 小月 运用 停顿 、 严密 逻辑 和 充满 激情 的 结尾 来 提升 演讲 的 感染力 与 说服力 。", True, "Thầy Vương hướng dẫn tập trung vào mở đầu hút người nghe, mạch logic chặt chẽ, nhịp ngắt nghỉ và đoạn kết truyền cảm hứng."),
        ],
        f=[
            ("教授 讲 历史 故事 时 绘声绘色 ， 礼堂 里 上 百 名 学生 都 __ 地 听 着 。", "聚精会神 着重 鼓舞", "聚精会神", "Giáo sư kể chuyện lịch sử vô cùng sinh động cuốn hút, hàng trăm sinh viên trong giảng đường đều chăm chú lắng nghe.", "Tập trung toàn bộ tinh thần lắng nghe/theo dõi dùng 聚精会神."),
            ("本 次 报告 将 __ 分析 新 兴 市场 的 消费 趋势 ， 其他 背景 信息 则 简要 带 过 。", "着重 倾听 激发", "着重", "Báo cáo lần này sẽ nhấn mạnh phân tích xu hướng tiêu dùng ở thị trường mới nổi, các thông tin nền khác chỉ lướt qua ngắn gọn.", "Nhấn mạnh, đặt trọng tâm vào dùng 着重."),
            ("在 正式 辩论 开始 前 ， 双方 代表 需要 先 用 两 分钟 清晰 __ 各自 的 核心 立场 。", "阐明 鼓舞 感染", "阐明", "Trước khi tranh biện chính thức bắt đầu, đại diện hai bên cần dùng hai phút trình bày sáng rõ lập trường cốt lõi của mình trước.", "Trình bày rõ ràng, làm sáng tỏ quan điểm dùng 阐明."),
            ("这 篇 评论 文章 结构 严谨 、 证据 充分 ， 读 起来 层次 分明 ， 富有 __ 。", "说服力 气氛 开头", "说服力", "Bài bình luận này kết cấu chặt chẽ, chứng cứ đầy đủ, đọc lên phân tầng rõ rệt, giàu sức thuyết phục.", "Khả năng thuyết phục người đọc/nghe là 说服力."),
            ("队长 在 赛 前 那 番 真诚 而 坚定 的 讲话 ， 大大 __ 了 全 队 的 士气 。", "鼓舞 引导 倾听", "鼓舞", "Bài phát biểu chân thành và kiên định của đội trưởng trước trận đấu đã cổ vũ mạnh mẽ sĩ khí toàn đội.", "Cổ vũ, khích lệ tinh thần dùng 鼓舞."),
        ],
        o=[
            ("Khán giả cả hội trường đều đang chăm chú lắng nghe bài diễn thuyết của cô ấy.", "全场 听众 都 在 聚精会神 地 倾听 她 的 演讲 。", ["全场 观众 都 聚精会神 地 听 她 演讲 。"]),
            ("Trong báo cáo hôm nay, tôi sẽ nhấn mạnh trình bày rõ ba luận điểm cốt lõi.", "今天 的 报告 中 ， 我 将 着重 阐明 三 个 核心 主张 。", ["在 今天 的 报告 中 ， 我 会 着重 阐明 三 个 核心 观点 。"]),
            ("Lập luận logic chặt chẽ kết hợp ví dụ chân thực tạo nên sức thuyết phục mạnh mẽ.", "严密 的 逻辑 结合 真实 例子 具有 强大 的 说服力 。", ["逻辑 严密 且 结合 真实 例子 ， 具有 很 强 的 说服力 。"]),
            ("Phần kết tràn đầy nhiệt huyết đã truyền cảm hứng và cổ vũ rất nhiều người trẻ.", "充满 激情 的 结尾 启发 并 鼓舞 了 许多 年轻 人 。", ["富有 激情 的 结尾 大大 鼓舞 了 许多 年轻 人 。"]),
        ],
        t=[
            ("Một mở đầu giàu sức truyền cảm có thể lập tức khiến người nghe chăm chú lắng nghe.", "富有 感染力 的 开头 能 瞬间 让 听众 聚精会神 地 倾听 。", ["有 感染力 的 开头 可以 马上 吸引 听众 聚精会神 。"]),
            ("Khi thuyết trình cần kiểm soát tốt nhịp độ và nhấn mạnh làm rõ vấn đề cốt lõi.", "演讲 时 要 驾驭 好 节奏 ， 着重 阐明 核心 问题 。", ["演讲 时 应该 控制 好 节奏 并 着重 阐明 核心 观点 。"]),
            ("Không có mạch logic rõ ràng thì lời nói hay đến mấy cũng thiếu sức thuyết phục.", "没有 清晰 的 逻辑 ， 语言 再 华丽 也 缺乏 说服力 。", ["如果 缺乏 清晰 逻辑 ， 说 得 再 好听 也 没有 说服力 。"]),
            ("Người lãnh đạo giỏi luôn biết dùng tầm nhìn chân thành để dẫn dắt và cổ vũ đội ngũ.", "优秀 的 领导 者 善于 用 真诚 的 蓝图 去 引导 和 鼓舞 团队 。", ["出色 的 领导 者 总 能 用 真诚 理想 引导 并 鼓舞 团队 。"]),
        ],
        w=(
            "Viết 4 câu đúc kết bí quyết tạo nên một bài thuyết trình giàu sức ảnh hưởng (dùng 聚精会神, 着重, 阐明, 逻辑, 说服力 hoặc 鼓舞).",
            "一 场 真正 富有 感染力 的 演讲 ， 既 考验 口才 与 节奏 ， 更 考验 思想 的 深度 。 精彩 的 开头 能 迅速 点燃 现场 气氛 ， 让 听众 聚精会神 地 跟随 演讲 进入 主题 。 随后 应当 围绕 一 条 清晰 的 逻辑 纲要 ， 着重 阐明 核心 主张 ， 并 用 真实 例子 增强 论证 的 说服力 。 最后 以 真诚 而 有力 的 号召 结尾 ， 不仅 给 人 深刻 启发 ， 更 能 持久 地 鼓舞 大家 、 激发 行动 。",
        ),
    ),
    dict(
        id=20,
        topic="Trưởng thành trọn đời & tầm nhìn tương lai",
        core="日益 充实 淘汰 终身 机遇 自我 超越 伴随 学问 成效 自豪 扩展 探讨 好学 视野 格局 境界 展望 从容",
        vi="Thong dong đi xa: Học hỏi trọn đời",
        zh="从容致远：终身成长",
        goal="Mở đầu nghị luận sắc nét bằng 随着…日益…, dùng tinh tế thành ngữ 称心如意, và làm chủ bộ tứ 充实 / 淘汰 / 展望 / 胸怀 để tổng kết hành trình chinh phục HSK 6 với tầm nhìn học hỏi trọn đời và khí độ thong dong.",
        g=[
            (
                "Xu thế biến đổi song hành trang trọng: 随着…日益…",
                "随着 + [Danh từ / Cụm xu thế] + 日益 + [Tính từ / Động từ biến đổi] + ， + [Hệ quả / Yêu cầu]",
                "Cấu trúc văn viết C2 cực kỳ chuẩn mực để mở đầu bài luận, bài phát biểu hay báo cáo tầm nhìn: 'Cùng với... ngày càng...', tạo cảm giác bao quát và sắc thái học thuật sang trọng hơn 越来越.",
                [
                    ("随着 人工智能 与 全球 协作 日益 深入 ， 终身 学习 已 成为 每 个 人 的 必修 课 。", "Cùng với trí tuệ nhân tạo và hợp tác toàn cầu ngày càng đi vào chiều sâu, học hỏi trọn đời đã trở thành môn học bắt buộc của mỗi người."),
                    ("随着 行业 技术 更新 日益 加快 ， 只有 不断 突破 自我 边界 才 能 把握 新 机遇 。", "Cùng với tốc độ đổi mới công nghệ trong ngành ngày càng tăng nhanh, chỉ có không ngừng vượt qua giới hạn bản thân mới nắm bắt được cơ hội mới."),
                ],
            ),
            (
                "Sự viên mãn đến từ nội lực: 称心如意",
                "过上称心如意的生活 | 找到称心如意的工作 | 很难事事称心如意",
                "Nghĩa là 'vừa lòng đẹp ý, toại nguyện như ý'. Trong HSK 6, thành ngữ này không chỉ dùng để chúc mừng mà còn dùng sâu sắc để nhắc rằng cuộc sống khó thể mọi việc đều như ý sẵn, sự viên mãn bền lâu đến từ bản lĩnh tự bồi đắp.",
                [
                    ("人生 不 可能 每 件 事 都 称心如意 ， 面对 起伏 时 的 格局 与 心胸 才 决定 你 能 走 多 远 。", "Cuộc đời không thể chuyện gì cũng vừa lòng đẹp ý, tầm vóc và tấm lòng khi đối diện thăng trầm mới quyết định bạn đi được bao xa."),
                    ("经过 数 年 踏实 积累 与 不懈 探索 ， 她 终于 收获 了 称心如意 的 事业 与 成长 境界 。", "Qua nhiều năm tích lũy vững chắc và không ngừng khám phá, cô ấy cuối cùng đã gặt hái sự nghiệp vừa lòng đẹp ý cùng tầm vóc trưởng thành mới."),
                ],
            ),
            (
                "Bộ tứ trưởng thành trọn đời: 充实 / 淘汰 / 展望 / 胸怀",
                "充实自我 | 避免被淘汰 | 展望未来 | 宽广胸怀",
                "Bốn từ khóa khép lại toàn bộ lộ trình HSK 6: 充实 (làm giàu tri thức và đời sống tinh thần), 淘汰 (đào thải bởi quy luật thời đại), 展望 (phóng tầm mắt nhìn về tương lai), 胸怀 (tấm lòng rộng mở, khí độ bao dung).",
                [
                    ("在 竞争 激烈 的 时代 ， 只有 保持 好学 精神 、 持续 充实 自己 ， 才 不 会 被 快速 变迁 所 淘汰 。", "Trong thời đại cạnh tranh khốc liệt, chỉ có giữ tinh thần hiếu học, liên tục trau dồi bản thân mới không bị biến động nhanh chóng đào thải."),
                    ("带 着 宽广 的 胸怀 展望 未来 ， 我们 既 能 欣赏 沿途 风景 ， 也 能 从容 迎接 每 一 场 挑战 。", "Mang theo tấm lòng rộng mở phóng tầm mắt về tương lai, chúng ta vừa thưởng thức được cảnh đẹp dọc đường, vừa thong dong đón nhận mỗi thử thách."),
                ],
            ),
        ],
        d=(
            "Trong buổi gặp mặt tổng kết hành trình hoàn thành khóa học HSK 6, A Nam và Cô Lâm trò chuyện sâu sắc về ý nghĩa của việc học hỏi trọn đời, giữ tâm thế thong dong và tầm nhìn hướng tới tương lai.",
            [
                ("阿南", "林老师 ， 顺利 走 完 HSK 6 这 段 旅程 ， 回头 看 过去 一 年 的 坚持 ， 我 心里 既 充实 又 自豪 。", "Thưa Cô Lâm, đi trọn hành trình HSK 6 này rồi, ngoái nhìn sự kiên trì suốt một năm qua, trong lòng em vừa thấy giàu ý nghĩa vừa tự hào."),
                ("林老师", "祝贺 你 ！ 不过 掌握 一 门 语言 从来 不 是 终点 ， 而是 扩展 视野 、 迈 向 更 高 境界 的 新 起点 。", "Chúc mừng em! Nhưng làm chủ một ngôn ngữ chưa bao giờ là đích đến, mà là điểm khởi đầu mới để mở rộng tầm nhìn và bước tới tầm vóc cao hơn."),
                ("阿南", "确实 如此 。 随着 时代 变化 日益 加快 ， 如果 停 下 脚步 不 再 更新 学问 ， 很 快 就 会 被 新 趋势 淘汰 。", "Quả thật như vậy. Cùng với biến đổi thời đại ngày càng nhanh, nếu dừng bước không còn cập nhật tri thức, rất nhanh sẽ bị xu thế mới đào thải."),
                ("林老师", "说 得 真 透彻 。 世界 上 很 少 有 不 努力 就 称心如意 的 事 ， 真正 的 实力 伴随 终身 积累 而 来 。", "Nói sâu sắc lắm. Trên đời hiếm có chuyện nào chẳng cần nỗ lực mà vừa lòng đẹp ý, thực lực thật sự đi kèm quá trình tích lũy trọn đời."),
                ("阿南", "今后 无论 遇到 挑战 还是 机遇 ， 我 都 会 保持 好学 之 心 和 宽广 胸怀 ， 在 实践 中 不断 超越 自我 。", "Từ nay về sau dù gặp thử thách hay cơ hội, em đều sẽ giữ tấm lòng hiếu học và khí độ rộng mở, không ngừng vượt lên chính mình trong thực tiễn."),
                ("林老师", "很 棒 ！ 愿 你 始终 从容 坚定 地 展望 未来 ， 把 汉语 当作 窗口 ， 去 拥抱 更加 广阔 灿烂 的 世界 ！", "Tuyệt vời! Chúc em luôn thong dong kiên định hướng về tương lai, xem tiếng Hán như một khung cửa sổ để ôm trọn thế giới rộng lớn rực rỡ hơn nữa!"),
            ],
        ),
        tf=[
            ("林老师 认为 完成 HSK 6 学习 之后 就 已经 到达 语言 成长 的 终点 了 。", False, "Cô Lâm nhấn mạnh ngược lại: 掌握一门语言从来不是终点，而是扩展视野、迈向更高境界的新起点。"),
            ("阿南 认为 随着 时代 变化 日益 加快 ， 只有 持续 充实 自己 并 终身 学习 才 不 会 被 淘汰 。", True, "A Nam chia sẻ rõ cần liên tục cập nhật tri thức, giữ tâm hiếu học và khí độ rộng mở để không bị đào thải."),
        ],
        f=[
            ("随着 国际 经贸 往来 __ 频繁 ， 具备 专业 能力 与 跨 文化 视野 的 人才 非常 受 欢迎 。", "日益 淘汰 展望", "日益", "Cùng với giao lưu kinh tế thương mại quốc tế ngày càng dày đặc, nhân tài có năng lực chuyên môn cùng tầm nhìn đa văn hóa rất được chào đón.", "Cấu trúc văn viết nâng cao: 随着…日益…"),
            ("通过 多年 踏实 奋斗 ， 这 支 年轻 创业 团队 终于 取得 了 令 人 __ 的 理想 成效 。", "称心如意 充实 淘汰", "称心如意", "Qua nhiều năm bền bỉ phấn đấu, đội ngũ khởi nghiệp trẻ này cuối cùng đã đạt được thành quả lý tưởng vừa lòng đẹp ý.", "Thành ngữ HSK 6: 称心如意 (vừa ý, toại nguyện)."),
            ("每 天 抽 出 一 小时 阅读 与 总结 ， 让 我 的 精神 世界 变 得 格外 __ 。", "充实 淘汰 伴随", "充实", "Mỗi ngày dành ra một tiếng đọc sách và tổng kết giúp thế giới tinh thần của tôi trở nên vô cùng phong phú đầy đặn.", "Phong phú, giàu nội dung và ý nghĩa là 充实."),
            ("任何 拒绝 创新 、 一成不变 的 旧 模式 ， 最终 都 难免 会 被 市场 规律 __ 。", "淘汰 充实 超越", "淘汰", "Bất kỳ mô hình cũ nào khước từ đổi mới, bất di bất dịch thì cuối cùng khó tránh khỏi bị quy luật thị trường đào thải.", "Bị loại bỏ, đào thải là 淘汰."),
            ("拥有 开放 包容 的 __ 与 长远 格局 ， 才 能 在 复杂 变化 中 从容 展望 未来 。", "胸怀 学问 成效", "胸怀", "Sở hữu tấm lòng cởi mở bao dung và tầm vóc dài hạn mới có thể thong dong hướng về tương lai giữa những biến động phức tạp.", "Tấm lòng, khí độ, hoài bão rộng mở là 胸怀."),
        ],
        o=[
            ("Cùng với cạnh tranh ngày càng gay gắt, học hỏi trọn đời càng trở nên thiết yếu.", "随着 竞争 日益 激烈 ， 终身 学习 显得 更加 重要 。", ["随着 竞争 日益 激烈 ， 终身 学习 越发 重要 。"]),
            ("Cuộc đời hiếm khi mọi sự vừa lòng đẹp ý, quan trọng là giữ được tâm thế thong dong.", "人生 很 难 每 件 事 都 称心如意 ， 关键 是 保持 从容 心态 。", ["人生 难以 每 件 事 都 称心如意 ， 关键 在于 保持 从容 。"]),
            ("Chỉ khi liên tục làm giàu tri thức mới không bị thời đại đào thải.", "只有 不断 充实 学问 ， 才 不 会 被 时代 淘汰 。", ["只有 持续 充实 自己 ， 才 不 会 被 时代 淘汰 。"]),
            ("Mang tấm lòng rộng mở hướng về tương lai sẽ thấy nhiều cơ hội hơn.", "以 宽广 的 胸怀 展望 未来 ， 会 看到 更 多 机遇 。", ["带 着 宽广 胸怀 展望 未来 ， 就 能 发现 更 多 机遇 。"]),
        ],
        t=[
            ("Cùng với tầm nhìn ngày càng mở rộng, cách chúng ta nhìn nhận thử thách cũng thong dong hơn.", "随着 视野 日益 扩展 ， 我们 看待 挑战 也 更加 从容 。", ["随着 视野 日益 开阔 ， 我们 面对 挑战 也 更 从容 了 。"]),
            ("Không có thành công nào tự nhiên vừa lòng đẹp ý mà không trải qua rèn luyện dài lâu.", "没有 哪 种 称心如意 的 成功 不 需要 长期 积累 。", ["任何 称心如意 的 成效 都 离不开 长期 沉淀 。"]),
            ("Không ngừng trau dồi bản thân và vượt lên chính mình giúp ta tránh bị đào thải.", "不断 充实 自我 与 超越 自我 ， 能 帮 我们 避免 被 淘汰 。", ["持续 充实 并 超越 自我 ， 才 不 会 被 社会 淘汰 。"]),
            ("Hãy giữ tinh thần hiếu học và tấm lòng rộng mở để vững bước hướng tới tương lai.", "保持 好学 之 心 与 宽广 胸怀 ， 坚定 地 展望 未来 吧 。", ["带 着 好学 精神 和 宽广 胸怀 ， 从容 展望 未来 。"]),
        ],
        w=(
            "Bài tốt nghiệp HSK 6: Viết 4 câu tổng kết hành trình học tiếng Trung và tuyên ngôn học hỏi trọn đời của bạn (dùng 随着…日益…, 充实, 淘汰, 展望 hoặc 胸怀).",
            "随着 世界 变化 日益 加快 ， 持之以恒 地 把 学习 视为 伴随 一生 的 习惯 ， 才 不 会 在 日新月异 的 时代 中 被 悄悄 淘汰 。 回顾 坚持 突破 HSK 6 的 这 段 岁月 ， 过程 虽 不 可能 每 步 都 称心如意 ， 却 让 我 的 学问 与 格局 变 得 格外 充实 。 语言 为 我 扩展 了 观察 世界 的 视野 ， 也 让 我 以 更加 宽广 豁达 的 胸怀 接纳 多元 与 变化 。 展望 未来 ， 我 将 带 着 这 份 自豪 与 沉稳 ， 从容 前进 ， 在 终身 成长 中 不断 超越 自我 。",
        ),
    ),
]
