#!/usr/bin/env python3
"""The top pages of the app (speak Japanese in a share house in Tokyo): / (English), /zh/, /zh-tw/, /ja/.

kaiwa decisions 12/02: a light, clean page built on the app's real screens (the store's raw shots,
app/mobile/docs/store/v4/raw -> img/life/shots/<lang>/). The message, in order (NT 12/02):
  1. the benefit: the more you talk, the more you can say (talk -> say it in your language -> look back and say it again)
  2. not only housemates: strangers at the izakaya, with real jobs (now: Aya, who works at a maid cafe)
  3. real Japanese: made in Tokyo by native speakers; people's jobs and lives are researched; a test a Japanese listener judges
Only what the app really has (the store listing v4 is the reference). One heading and one line per block.
The speaking test's pages are /test/, /zh/test/, /zh-tw/test/ (and /ja/test/), made by build_lang_pages.py.
/ko/ /vi/ /id/ keep the test as their top until those languages get this page.

Run: python3 _tools/build_life_pages.py   (after build_lang_pages.py, which writes the sitemap; this one adds its pages to it)
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://aunjapanese.com"
IOS = "https://apps.apple.com/app/id6831656467"
PLAY = "https://play.google.com/store/apps/details?id=com.aunjapanese.app"
V = "20261229a"

# 12/03 (LP17) the help while you talk (store listing v4, app/mobile/docs/store/src/listing_v4.py)
HELP = {
    "ja": ("話している間の手助け", ["漢字にふりがな", "どのセリフも聞ける（ゆっくりも）", "タップで母国語の訳", "始める時にレベルを選べる"]),
    "en": ("Help while you talk", ["Furigana over kanji", "Listen to every line, slowly if you like", "Tap a line to read it in your own language", "Choose your level when you start"]),
    "zh": ("说话时的帮助", ["汉字上标注假名（振假名）", "每一句都能听，也可以放慢听", "点一下句子，用你的母语查看意思", "开始时选择适合你的程度"]),
    "zh-TW": ("說話時的幫助", ["漢字上標註假名（振假名）", "每一句都能聽，也可以放慢聽", "點一下句子，用你的母語查看意思", "開始時選擇適合你的程度"]),
    "ko": ("말하는 동안의 도움", ["한자 위에 후리가나 표시", "모든 문장을 들을 수 있고, 천천히 듣기도 가능", "문장을 탭하면 내 언어로 뜻 확인", "시작할 때 내 수준 선택"]),
    "vi": ("Hỗ trợ khi bạn nói", ["Furigana trên chữ kanji", "Nghe từng câu, nghe chậm cũng được", "Chạm vào câu để đọc nghĩa bằng tiếng của bạn", "Chọn trình độ của bạn khi bắt đầu"]),
    "id": ("Bantuan saat bicara", ["Furigana di atas kanji", "Dengarkan setiap kalimat, bisa dengan pelan", "Ketuk kalimat untuk membacanya dalam bahasamu", "Pilih levelmu saat mulai"]),
    "th": ("ตัวช่วยระหว่างพูด", ["ฟุริงานะกำกับเหนือตัวคันจิ", "ฟังได้ทุกประโยค จะฟังแบบช้าๆ ก็ได้", "แตะที่ประโยคเพื่ออ่านความหมายเป็นภาษาของคุณ", "เลือกระดับของคุณตอนเริ่มต้น"]),
}

# 12/07 NT「動画の…言えなかったフレーズをうまく調理してすごいってなってるやつ…ちゃんと学習の部分もいれて」: the four beats of
# the concept video (marketing/video/src/kata.html「止まった所が、型と単語になる」), with the sentence the app really makes
# (kaiwa decisions (313), measured in the lab: one stuck line → ___つもりだった + 結局___ + ジムに行く・まっすぐ帰る).
# 12/07 NT「止まる とか、なんのこっちゃてなりそう」「日本語特化のアプリってわかってるのかな？」: the headings say what you do,
# and the first one names Japanese (the video's words were for the video).
# No "2 seconds": the practice dropped its timer (decisions (306), NT「2秒じゃなくていいです」).
# 書いてある日本語：ミオ「今日は何してたの？」→「今日は……」→ 自分の言葉 →「ジムに行くつもりだったけど、結局まっすぐ帰った。」
# → 型（___つもりだった・結局___）と単語（ジムに行く・まっすぐ帰る）→ 同じ型で「結局、家で食べた。」「結局、電話しなかった。」
# → 次の会話でケンタ「昨日って、出かける予定じゃなかった？」→「結局、家で寝てた。」使えた ✓
LEARN = {
    "ja": dict(h=["日本語で詰まったら、|母語で言えばいい。", "その一文が、|型と単語のカードに。", "同じ型で、|別の文を言ってみる。", "練習していない文も、|次の会話で言える。"],
               kata="型", words="単語", used="使えた", mio="ミオ", kenta="ケンタ", tl="en",
               mine="I was going to go to the gym, but I ended up going straight home.",
               g=["was going to ___", "ended up ___ing", "go to the gym", "go straight home"],
               more=["I ended up eating at home.", "I ended up not calling.", "I ended up walking home."]),
    "en": dict(h=["Stuck speaking Japanese?|Use your own language.", "That sentence becomes|pattern and word cards.", "Try the same pattern|in new sentences.", "Next time you talk,|say things you never practiced."],
               kata="Patterns", words="Words", used="Used it", mio="Mio", kenta="Kenta", tl="en",
               mine="I was going to go to the gym, but I ended up going straight home.",
               g=["was going to ___", "ended up ___ing", "go to the gym", "go straight home"],
               more=["I ended up eating at home.", "I ended up not calling.", "I ended up walking home."]),
    "zh": dict(h=["日语说不出来，|就用母语说。", "那句话变成|句型卡和单词卡。", "用同一个句型，|说说别的句子。", "没练过的句子，|下次对话也能说。"],
               kata="句型", words="单词", used="用上了", mio="Mio", kenta="Kenta", tl="zh-Hans",
               mine="我本来想去健身房，结果直接回家了。",
               g=["本来打算___", "结果___", "去健身房", "直接回家"],
               more=["结果我在家吃了饭。", "结果我没打电话。", "结果我走回家了。"]),
    "zh-TW": dict(h=["日文說不出來，|就用母語說。", "那句話變成|句型卡和單字卡。", "用同一個句型，|說說別的句子。", "沒練過的句子，|下次對話也能說。"],
               kata="句型", words="單字", used="用上了", mio="Mio", kenta="Kenta", tl="zh-Hant",
               mine="我本來要去健身房，結果直接回家了。",
               g=["本來打算___", "結果___", "去健身房", "直接回家"],
               more=["結果我在家吃了飯。", "結果我沒打電話。", "結果我走路回家了。"]),
    "ko": dict(h=["일본어로 말하다 막히면|모국어로 말해요.", "그 문장이|패턴 카드와 단어 카드로.", "같은 패턴으로|다른 문장도 말해 봐요.", "연습하지 않은 문장도|다음 대화에서 말할 수 있어요."],
               kata="패턴", words="단어", used="썼어요", mio="미오", kenta="켄타", tl="ko",
               mine="헬스장 가려고 했는데, 결국 바로 집에 갔어.",
               g=["___(으)려고 했다", "결국 ___", "헬스장에 가다", "바로 집에 가다"],
               more=["결국 집에서 먹었어.", "결국 전화 안 했어.", "결국 걸어서 집에 갔어."]),
    "vi": dict(h=["Bí khi nói tiếng Nhật?|Cứ nói bằng tiếng mẹ đẻ.", "Câu đó thành|thẻ mẫu câu và thẻ từ vựng.", "Dùng cùng mẫu câu|để nói câu khác.", "Lần sau trò chuyện,|nói được cả câu chưa từng luyện."],
               kata="Mẫu câu", words="Từ vựng", used="Đã dùng", mio="Mio", kenta="Kenta", tl="vi",
               mine="Mình định đi tập gym, mà cuối cùng lại về thẳng nhà.",
               g=["định ___", "cuối cùng ___", "đi tập gym", "về thẳng nhà"],
               more=["Cuối cùng mình ăn ở nhà.", "Cuối cùng mình không gọi.", "Cuối cùng mình đi bộ về nhà."]),
    "id": dict(h=["Sulit bicara bahasa Jepang?|Pakai bahasamu sendiri.", "Kalimat itu jadi|kartu pola dan kartu kata.", "Coba pola yang sama|di kalimat lain.", "Kalimat yang belum dilatih|bisa dipakai saat ngobrol lagi."],
               kata="Pola", words="Kata", used="Sudah dipakai", mio="Mio", kenta="Kenta", tl="id",
               mine="Tadinya mau ke gym, tapi akhirnya langsung pulang.",
               g=["tadinya mau ___", "akhirnya ___", "pergi ke gym", "langsung pulang"],
               more=["Akhirnya aku makan di rumah.", "Akhirnya aku nggak jadi nelpon.", "Akhirnya aku jalan kaki pulang."]),
    "th": dict(h=["พูดญี่ปุ่นไม่ออก|ใช้ภาษาตัวเองได้", "ประโยคนั้นกลายเป็น|การ์ดรูปประโยคและคำศัพท์", "ใช้รูปประโยคเดิม|พูดประโยคอื่น", "ประโยคที่ไม่เคยฝึก|ก็พูดได้ในบทสนทนาครั้งต่อไป"],
               kata="รูปประโยค", words="คำศัพท์", used="ใช้ได้แล้ว", mio="มิโอะ", kenta="เคนตะ", tl="th",
               mine="ตอนแรกตั้งใจจะไปยิม แต่สุดท้ายก็ตรงกลับบ้านเลย",
               g=["ตอนแรกตั้งใจจะ ___", "สุดท้ายก็ ___", "ไปยิม", "ตรงกลับบ้าน"],
               more=["สุดท้ายก็กินข้าวที่บ้าน", "สุดท้ายก็ไม่ได้โทร", "สุดท้ายก็เดินกลับบ้าน"]),
}
LJ = {"ask": "今日[きょう]は何[なに]してたの？", "stall": "今日[きょう]は……",
      "made": "<w>ジムに行[い]く</w><k>つもりだった</k>けど、<k>結局[けっきょく]</k><w>まっすぐ帰[かえ]った</w>。",
      "k": ["___つもりだった", "結局[けっきょく]___"], "w": ["ジムに行[い]く", "まっすぐ帰[かえ]る"],
      "more": ["<k>結局[けっきょく]</k>、家[いえ]で食[た]べた。", "<k>結局[けっきょく]</k>、電話[でんわ]しなかった。", "<k>結局[けっきょく]</k>、歩[ある]いて帰[かえ]った。"],
      "ask2": "昨日[きのう]って、出[で]かける予定[よてい]じゃなかった？", "said2": "<k>結局[けっきょく]</k>、家[いえ]で寝[ね]てた。"}

# the two places, one line each (no heading, no ✓ list: 12/07 NT「AIっぽさはやめて」)
# 12/07 NT「C＋Bの組み合わせ」: the learning as days in a planner (Mon stuck → Mon cards → Tue practice you can tap → Thu used it)
WEEK = {
    "ja": dict(head="月曜に詰まって、|木曜に言えた。", days=[("月", "家で"), ("月", "話したあと"), ("火", "電車で"), ("木", "居酒屋で")]),
    "en": dict(head="Monday, you got stuck.|Thursday, you said it.", days=[("Mon", "At home"), ("Mon", "After the talk"), ("Tue", "On the train"), ("Thu", "At the izakaya")]),
    "zh": dict(head="周一卡住了，|周四说出来了。", days=[("周一", "在家"), ("周一", "聊完以后"), ("周二", "在电车上"), ("周四", "在居酒屋")]),
    "zh-TW": dict(head="週一卡住了，|週四說出來了。", days=[("週一", "在家"), ("週一", "聊完之後"), ("週二", "在電車上"), ("週四", "在居酒屋")]),
    "ko": dict(head="월요일엔 막혔는데,|목요일엔 말했어요.", days=[("월", "집에서"), ("월", "대화 후"), ("화", "전철에서"), ("목", "이자카야에서")]),
    "vi": dict(head="Thứ Hai còn bí,|thứ Năm đã nói được.", days=[("T2", "Ở nhà"), ("T2", "Sau khi trò chuyện"), ("T3", "Trên tàu"), ("T5", "Ở quán izakaya")]),
    "id": dict(head="Senin masih buntu,|Kamis sudah bisa.", days=[("Sen", "Di rumah"), ("Sen", "Setelah ngobrol"), ("Sel", "Di kereta"), ("Kam", "Di izakaya")]),
    "th": dict(head="วันจันทร์ยังพูดไม่ออก|วันพฤหัสฯ พูดได้แล้ว", days=[("จ.", "ที่บ้าน"), ("จ.", "หลังคุยเสร็จ"), ("อ.", "บนรถไฟ"), ("พฤ.", "ที่ร้านอิซากายะ")]),
}
# 12/07 NT「なんのサービスかってのはちょっと分かりやすくはしつつ、興味引く感じで」: the scene opens on one title card
HOOK = {
    "ja": ("詰まった一言が、|次のレッスンになる。", "東京のシェアハウスで、住人と日本語で話すアプリ"),
    "en": ("Stuck in Japanese?|That’s your next lesson.", "A Japanese conversation app set in a Tokyo share house."),
    "zh": ("日语卡住的那句话，|就是你的下一课。", "在东京的合租房里，用日语和室友聊天的 App"),
    "zh-TW": ("日文卡住的那句話，|就是你的下一課。", "在東京的分租公寓裡，用日文和室友聊天的 App"),
    "ko": ("일본어로 막힌 그 한마디가|다음 레슨이 돼요.", "도쿄 셰어하우스에서 하우스메이트와 일본어로 대화하는 앱"),
    "vi": ("Câu tiếng Nhật bạn bí|sẽ thành bài học tiếp theo.", "Ứng dụng trò chuyện tiếng Nhật với bạn cùng nhà ở Tokyo"),
    "id": ("Kalimat Jepang yang bikin buntu|jadi pelajaran berikutnya.", "Aplikasi ngobrol bahasa Jepang dengan teman serumah di Tokyo"),
    "th": ("ประโยคญี่ปุ่นที่พูดไม่ออก|จะกลายเป็นบทเรียนถัดไป", "แอปคุยภาษาญี่ปุ่นกับเพื่อนร่วมบ้านในโตเกียว"),
}
SAID2 = {'ja': 'I ended up sleeping at home.', 'en': 'I ended up sleeping at home.', 'zh': '结果就在家睡觉了。', 'zh-TW': '結果就在家睡覺了。', 'ko': '결국 집에서 잤어.', 'vi': 'Cuối cùng mình ngủ ở nhà.', 'id': 'Akhirnya aku tidur di rumah.', 'th': 'สุดท้ายก็นอนอยู่บ้าน'}
WEEK_T = ["21:40", "21:52", "08:15", "20:30"]
CHIP = ["家[いえ]で食[た]べた", "電話[でんわ]しなかった", "歩[ある]いて帰[かえ]った"]
# 12/07 NT「結局何をしてるか…初見で分かるか」: the four stages named on the scene, a few words each
# 12/07 NT「上のやつがちょっと説明的すぎる」「カードになるは分かりづらい」: the stages as pictures only (stuck … / card / mic / talk)
RAIL_ICON = ['<path d="M5 5h14a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-7l-4 3v-3H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/><path d="M8.5 11h.01M12 11h.01M15.5 11h.01"/>',
             '<rect x="3" y="8" width="14" height="12" rx="2"/><path d="M7 4h12a2 2 0 0 1 2 2v10"/><path d="M6.5 12.5h7M6.5 15.5h4.5"/>',
             '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/>',
             '<path d="M4 5h11a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2H9l-3 2.5V14H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/><path d="m8 9.5 1.8 1.8L13 8"/><path d="M19 9h1a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-1v2.5L16 18h-4"/>']
RAIL = {"ja": ["詰まる", "カードになる", "練習", "次の会話で"], "en": ["Stuck", "Cards", "Practice", "Next talk"],
        "zh": ["卡住", "变成卡片", "练习", "下次对话"], "zh-TW": ["卡住", "變成卡片", "練習", "下次對話"],
        "ko": ["막힘", "카드로", "연습", "다음 대화"], "vi": ["Bí", "Thành thẻ", "Luyện", "Lần sau"],
        "id": ["Buntu", "Jadi kartu", "Latihan", "Ngobrol lagi"], "th": ["ติด", "เป็นการ์ด", "ฝึก", "คุยครั้งต่อไป"]}

# 12/07 NT「スクロールが終わった後、強みとか…実際に覚えてるよとか、細かい部分も」: four details, each its own picture, few words
FEAT = {
 "ja": dict(mem="話したことを、覚えている。", day=("昨日", "今日"), me_t="", mio_t="",
            own="詰まったら、母国語のままでいい。", own_s="声でも、文字でも。", mix=[("えっと… ", 1), ("I went to the ", 0), ("コンビニ", 1), (".", 0)], re_t="",
            hl=["ふりがな", "ゆっくり再生", "訳", "レベルを選べる"], q_t="How was yesterday?", bar="居酒屋では、初対面の人と", bar_t=""),
 "en": dict(mem="They remember what you told them.", day=("Yesterday", "Today"), me_t="I’m going to the gym tomorrow!", mio_t="So, did you make it to the gym?",
            own="Stuck? Say it in your own language.", own_s="By voice or by typing.", mix=[("えっと… ", 1), ("I went to the ", 0), ("コンビニ", 1), (".", 0)], re_t="Oh, you went to the konbini. What did you get?",
            hl=["Furigana", "Play it slowly", "Translation", "Pick your level"], q_t="How was yesterday?", bar="Meet new people at the izakaya", bar_t="Welcome. Haven’t seen you here before."),
 "zh": dict(mem="你说过的话，他们都记得。", day=("昨天", "今天"), me_t="我明天要去健身房！", mio_t="健身房，最后去成了吗？",
            own="卡住了，就用母语说。", own_s="说话或打字都可以。", mix=[("えっと… ", 1), ("我去了", 0), ("コンビニ", 1), ("。", 0)], re_t="你去便利店了啊。买了什么？",
            hl=["假名注音", "放慢播放", "翻译", "选择程度"], q_t="昨天怎么样？", bar="在居酒屋和初次见面的人聊", bar_t="欢迎光临。没见过你呢。"),
 "zh-TW": dict(mem="你說過的話，他們都記得。", day=("昨天", "今天"), me_t="我明天要去健身房！", mio_t="健身房，最後去成了嗎？",
            own="卡住了，就用母語說。", own_s="說話或打字都可以。", mix=[("えっと… ", 1), ("我去了", 0), ("コンビニ", 1), ("。", 0)], re_t="你去便利商店了喔。買了什麼？",
            hl=["假名注音", "放慢播放", "翻譯", "選擇程度"], q_t="昨天怎麼樣？", bar="在居酒屋和初次見面的人聊", bar_t="歡迎光臨。沒見過你耶。"),
 "ko": dict(mem="한 이야기를 기억해요.", day=("어제", "오늘"), me_t="내일 헬스장 갈 거야!", mio_t="헬스장, 결국 갔어?",
            own="막히면 모국어로 말해도 돼요.", own_s="말로도, 글로도.", mix=[("えっと… ", 1), ("コンビニ", 1), ("에 갔어.", 0)], re_t="편의점 갔구나. 뭐 샀어?",
            hl=["후리가나", "천천히 듣기", "번역", "수준 선택"], q_t="어제는 어땠어?", bar="이자카야에서 처음 만난 사람과", bar_t="어서 와요. 처음 보는 얼굴이네."),
 "vi": dict(mem="Họ nhớ những gì bạn đã kể.", day=("Hôm qua", "Hôm nay"), me_t="Mai mình đi tập gym!", mio_t="Rốt cuộc có đi gym được không?",
            own="Bí thì cứ nói bằng tiếng mẹ đẻ.", own_s="Nói hay gõ đều được.", mix=[("えっと… ", 1), ("mình đi ", 0), ("コンビニ", 1), (".", 0)], re_t="Cậu đi konbini à. Mua gì thế?",
            hl=["Furigana", "Nghe chậm", "Bản dịch", "Chọn trình độ"], q_t="Hôm qua thế nào?", bar="Nói chuyện với người mới gặp ở izakaya", bar_t="Chào mừng. Lần đầu thấy cậu đấy."),
 "id": dict(mem="Mereka ingat ceritamu.", day=("Kemarin", "Hari ini"), me_t="Besok aku mau ke gym!", mio_t="Jadi, akhirnya sempat ke gym?",
            own="Buntu? Pakai bahasamu saja.", own_s="Bisa bicara, bisa mengetik.", mix=[("えっと… ", 1), ("aku ke ", 0), ("コンビニ", 1), (".", 0)], re_t="Oh, ke konbini. Beli apa?",
            hl=["Furigana", "Putar pelan", "Terjemahan", "Pilih level"], q_t="Kemarin gimana?", bar="Ngobrol dengan orang baru di izakaya", bar_t="Selamat datang. Wajah baru, nih."),
 "th": dict(mem="เขาจำสิ่งที่คุณเล่าได้", day=("เมื่อวาน", "วันนี้"), me_t="พรุ่งนี้จะไปยิมนะ!", mio_t="สรุปได้ไปยิมไหม?",
            own="พูดไม่ออก ก็พูดภาษาตัวเองได้เลย", own_s="จะพูดหรือพิมพ์ก็ได้", mix=[("えっと… ", 1), ("ไป", 0), ("コンビニ", 1), ("มา", 0)], re_t="ไปคอนบินิมาเหรอ ซื้ออะไรมา?",
            hl=["ฟุริงานะ", "ฟังช้าๆ", "คำแปล", "เลือกระดับ"], q_t="เมื่อวานเป็นยังไงบ้าง?", bar="คุยกับคนที่เพิ่งเจอที่อิซากายะ", bar_t="ยินดีต้อนรับ หน้าใหม่นี่นา"),
}
FJ = {"me": "明日[あした]、<m>ジム</m>に行[い]く！", "mio": "<m>ジム</m>、結局[けっきょく]行[い]けた？",
      "re": "コンビニ行[い]ったんだ。何[なに]買[か]ったの？", "q": "昨日[きのう]は、どうだった？", "bar": "いらっしゃい。初[はじ]めて見[み]る顔[かお]だね。"}

SCENE = {
    "ja": ("同居人のミオは、きのう話したことを覚えている。", "夜は、近所の居酒屋へ。"),
    "en": ("Mio, your housemate, remembers what you told her yesterday.", "In the evening, stop by the izakaya down the street."),
    "zh": ("室友 Mio 记得你昨天跟她说过的话。", "晚上，去附近的居酒屋。"),
    "zh-TW": ("室友 Mio 記得你昨天跟她說過的話。", "晚上，去附近的居酒屋。"),
    "ko": ("하우스메이트 미오는 어제 한 이야기를 기억해요.", "저녁에는 동네 이자카야로."),
    "vi": ("Mio, cô bạn cùng nhà, vẫn nhớ chuyện bạn kể hôm qua.", "Buổi tối, ra quán izakaya gần nhà."),
    "id": ("Mio, teman serumahmu, ingat cerita kamu kemarin.", "Malamnya, ke izakaya dekat rumah."),
    "th": ("มิโอะ เพื่อนร่วมบ้าน จำเรื่องที่คุณเล่าเมื่อวานได้", "ตกเย็น ไปอิซากายะแถวบ้าน"),
}

HUMQ = {"ja": ("話す相手は、人？", "。"), "en": ("Am I talking to real people?", ". "), "zh": ("对话对象是真人吗？", "。"),
        "zh-TW": ("對話對象是真人嗎？", "。"), "ko": ("대화 상대는 실제 사람인가요?", ". "),
        "vi": ("Người nói chuyện với tôi có phải người thật không?", ". "), "id": ("Apakah lawan bicaranya orang sungguhan?", ". "),
        "th": ("คู่สนทนาเป็นคนจริงไหม?", " ")}

PAGES = {   # language -> path, hreflang, locale, badge/shot suffix, html lang, test page
    "en": ("/", "en", "en_US", "en", "en", "/test/"),
    "zh": ("/zh/", "zh-Hans", "zh_CN", "zh", "zh-Hans", "/zh/test/"),
    "zh-TW": ("/zh-tw/", "zh-Hant", "zh_TW", "zh-tw", "zh-Hant", "/zh-tw/test/"),
    "ja": ("/ja/", "ja", "ja_JP", "ja", "ja", "/ja/test/"),
    "ko": ("/ko/", "ko", "ko_KR", "ko", "ko", "/ko/test/"),
    "vi": ("/vi/", "vi", "vi_VN", "vi", "vi", "/vi/test/"),
    "id": ("/id/", "id", "id_ID", "id", "id", "/id/test/"),
    "th": ("/th/", "th", "th_TH", "th", "th", "/test/"),
}
# Same labels as NAMES and T[lang].arts in site.js.
NAMES = {"en": "English", "zh": "简体中文", "zh-TW": "繁體中文", "ja": "日本語",
         "ko": "한국어", "vi": "Tiếng Việt", "id": "Bahasa Indonesia", "th": "ไทย"}
ARTS = {"en": "Articles", "ja": "記事"}
BADGE = {"th": "en"}
ABOUT_L = {"ja": "阿吽（AUN）とは", "en": "What is AUN?", "zh": "什么是阿吽（AUN）", "zh-TW": "什麼是阿吽（AUN）", "ko": "아운(AUN)이란?",
           "vi": "AUN là gì?", "id": "Apa itu AUN?", "th": "AUN คืออะไร"}   # the article (Japanese and English only; others go to English)   # no Thai store badges in /badges yet
OTHER_TOPS = {}   # still the test: only for the language redirect on /, no hreflang

T = {
"ja": dict(
    title="阿吽（あうん・AUN）｜AIと毎日話す日本語会話アプリ",
    desc="東京のシェアハウスや居酒屋で、AIの住人や常連と毎日日本語で話そう。言葉に詰まったら母語で伝えて、自然な日本語で言い直せます。iPhone・Android対応。無料で、1日の会話量に上限があります。",
    h1a="覚えた日本語を、", h1b="話せるように。", sub="AI と話すほど、話せるようになる。",
    loopK="なぜ、話すほど話せる？", loopH="言えなかった所を、|その場で言い直すから。",
    loop=[("talk", "声でも、文字でも話せる", "声でも、文字でも。"),
          ("own", "詰まっても、母語で大丈夫", "自然な日本語にして返します。"),
          ("review", "ふりかえって、言い直す", "伝わった言い方と、もっと自然な言い方が分かる。")],
    barH="居酒屋では、知らない人とも。", barP="隣の席のアヤは、秋葉原のメイドカフェで働いている。仕事の話も聞ける。", barLine="どこから来たの？",
    homeH="住人は、あなたを覚えている。", homeP="会った人から、メッセージも届く。",
    realK="東京の日本人がつくっています", realH="リアルな東京で、リアルな会話。",
    real=["教科書じゃない、東京の言い方", "言ったことに、本気で返す", "本当にありそうな、東京の暮らし"],
    hint="アヤに返してみよう", afterA="アプリでは、", afterB="自分の言葉で話す。", redo="もう一度",
    shotAlt={"talk": "アヤとの会話の画面", "own": "母語で言った文が日本語になる画面", "review": "会話のふりかえりの画面", "home": "家で同居人のケンタが話しかける画面", "izakaya": "居酒屋で隣のアヤが話しかける画面"},
    aya="アヤ", endH="続きは、アプリでアヤと。",
    faqH="よくある質問",
    faq=[("無料で使える？", "無料です。1日に話せる量には上限があります。"),
         ("どのレベルから使える？", "初めてでも使えます。漢字にはふりがな、言えない時は母語で。始める時にレベルを選べます。"),
         ("話した内容は、どうなる？", "返事を作るために、AI の会社（OpenAI、米国）に送ります。くわしくは<a href=\"/privacy.html\">プライバシーポリシー</a>へ。")],
    appleAlt="App Store からダウンロード", playAlt="Google Play で手に入れよう",
),
"en": dict(
    title="AUN | You know some Japanese. Let’s get you talking.",
    desc="An app where you speak Japanese every day with AI housemates in a Tokyo share house and the izakaya next door. Say it in your own language when you're stuck, look back, and say it again. Made in Tokyo by native Japanese speakers.",
    h1a="You know some Japanese.", h1b="Let’s get you talking.", sub="The more you talk with AI, the better you speak.",
    loopK="Why talking works", loopH="You fix what you couldn't say, right away.",
    loop=[("talk", "Talk by voice or by typing", "By voice or by typing."),
          ("own", "Stuck? Use your own language", "AUN turns it into natural Japanese."),
          ("review", "Look back, say it again", "See what got across, and a more natural way to say it.")],
    barH="Meet someone new at the izakaya.", barP="Aya, on the next stool, works at a maid cafe in Akihabara. Ask her about her job.", barLine="Where are you from?",
    homeH="Your housemates remember you.", homeP="People you meet send you messages, too.",
    realK="Made by native speakers in Tokyo", realH="Real Tokyo. Real conversations.",
    real=["How Tokyo really talks", "Real replies to what you say", "Everyday Tokyo life and work"],
    hint="Answer Aya", afterA="In the app, ", afterB="you answer in your own words.", redo="Again",
    shotAlt={"talk": "A conversation with Aya", "own": "A line said in English turned into Japanese", "review": "Looking back at a conversation", "home": "Housemate Kenta talking to you at home", "izakaya": "Aya talking to you at the izakaya"},
    aya="Aya", endH="Keep talking with Aya in the app.",
    faqH="FAQ",
    faq=[("Is it free?", "Yes. There's a daily limit on how much you can talk."),
         ("What level do I need?", "Beginners welcome. Furigana over kanji, your own language when you're stuck, and you choose your level when you start."),
         ("What happens to what I say?", "To make the replies, it's sent to an AI company (OpenAI, United States). See the <a href=\"/privacy.html\">Privacy Policy</a>.")],
    appleAlt="Download on the App Store", playAlt="Get it on Google Play",
),
"zh": dict(
    title="阿吽 AUN｜把学过的日语，练到能说出口",
    desc="在东京的合租房和附近的居酒屋，每天和 AI 室友用日语聊天的应用。说不出来时可以用母语，回顾后当场再说一遍。由在东京的日本人制作。",
    h1a="把学过的日语，", h1b="练到能说出口。", sub="和 AI 越说，越会说。",
    loopK="为什么越说越会说？", loopH="说不出的地方，当场改、马上再说。",
    loop=[("talk", "可以说，也可以打字", "可以说，也可以打字。"),
          ("own", "卡住了？用母语也没关系", "把你想说的话转成自然的日语。"),
          ("review", "回顾，再说一遍", "了解哪些意思表达清楚了，以及怎样说更自然。")],
    barH="在居酒屋，也能和陌生人聊。", barP="坐在旁边的 Aya 在秋叶原的女仆咖啡店工作。可以听她聊聊工作。", barLine="你从哪里来？",
    homeH="室友会记得你。", homeP="认识的人还会给你发消息。",
    realK="由东京的日本人制作", realH="真实的东京，真实的对话。",
    real=["东京日常的自然说法", "对你说的话认真回应", "以东京的日常生活和工作为背景"],
    hint="回答 Aya", afterA="在应用里，", afterB="用你自己的话说。", redo="再来一次",
    shotAlt={"talk": "和 Aya 聊天的画面", "own": "用母语说的话变成日语的画面", "review": "回顾对话的画面", "home": "室友 Kenta 在家和你说话的画面", "izakaya": "在居酒屋 Aya 和你搭话的画面"},
    aya="Aya", endH="在 App 里，接着和 Aya 聊。",
    faqH="常见问题",
    faq=[("免费吗？", "免费。每天能聊的量有上限。"),
         ("需要什么水平？", "零基础也可以。汉字带假名注音，说不出来时可以用母语，开始时可以选择难度。"),
         ("我说的内容会怎样？", "为了生成回答，会发送给 AI 公司（OpenAI，美国）。详见<a href=\"/privacy.html\">隐私政策</a>。")],
    appleAlt="在 App Store 下载", playAlt="在 Google Play 获取",
),
"zh-TW": dict(
    title="阿吽 AUN｜把學過的日文，練到能說出口",
    desc="在東京的分租公寓和附近的居酒屋，每天和 AI 室友用日文聊天的 App。說不出來時可以用母語，回顧後當場再說一次。由在東京的日本人製作。",
    h1a="把學過的日文，", h1b="練到能說出口。", sub="和 AI 越說，越會說。",
    loopK="為什麼越說越會說？", loopH="說不出的地方，當場改、馬上再說。",
    loop=[("talk", "可以用說的，也可以打字", "可以用說的，也可以打字。"),
          ("own", "卡住了？用母語也沒關係", "把你想說的話轉成自然的日文。"),
          ("review", "回顧，再說一次", "了解哪些意思表達清楚了，以及怎麼說更自然。")],
    barH="在居酒屋，也能和陌生人聊。", barP="坐在旁邊的 Aya 在秋葉原的女僕咖啡廳工作。可以聽她聊聊工作。", barLine="你從哪裡來？",
    homeH="室友會記得你。", homeP="認識的人還會傳訊息給你。",
    realK="由東京的日本人製作", realH="真實的東京，真實的對話。",
    real=["東京日常的自然說法", "對你說的話認真回應", "以東京的日常生活和工作為背景"],
    hint="回答 Aya", afterA="在 App 裡，", afterB="用你自己的話說。", redo="再一次",
    shotAlt={"talk": "和 Aya 聊天的畫面", "own": "用母語說的話變成日文的畫面", "review": "回顧對話的畫面", "home": "室友 Kenta 在家和你說話的畫面", "izakaya": "在居酒屋 Aya 和你搭話的畫面"},
    aya="Aya", endH="到 App 裡，繼續跟 Aya 聊。",
    faqH="常見問題",
    faq=[("免費嗎？", "免費。每天能聊的量有上限。"),
         ("需要什麼程度？", "零基礎也可以。漢字附假名注音，說不出來時可以用母語，開始時可以選擇難度。"),
         ("我說的內容會怎樣？", "為了產生回答，會傳送給 AI 公司（OpenAI，美國）。詳見<a href=\"/privacy.html\">隱私權政策</a>。")],
    appleAlt="在 App Store 下載", playAlt="在 Google Play 取得",
),

"ko": dict(
    title="AUN 아운｜AI와 매일 연습하는 일본어 회화 앱",
    desc="도쿄의 셰어하우스와 이자카야에서 AI 캐릭터와 매일 일본어로 이야기하는 앱. 막히면 모국어로 말해도 괜찮고, 대화가 끝나면 돌아보며 바로 다시 말해 볼 수 있어요. 도쿄의 일본인이 만들었어요.",
    h1a="배운 일본어,", h1b="이제 말로 꺼내 보세요.", sub="AI와 말할수록, 더 잘 말하게 돼요.",
    loopK="왜 말할수록 늘까요?", loopH="못 한 말을 그 자리에서 다시 말하니까요.",
    loop=[("talk", "목소리로도, 글자로도 말하기", "목소리로도, 글자로도."),
          ("own", "말이 막히면 모국어로 말해도 괜찮아요", "자연스러운 일본어로 바꿔 줘요."),
          ("review", "돌아보고, 다시 말하기", "어떤 부분이 전달됐는지, 어떻게 말하면 더 자연스러운지 알 수 있어요.")],
    barH="이자카야에서는 처음 보는 사람과도.", barP="옆자리 아야는 아키하바라의 메이드 카페에서 일해요. 일 이야기도 들을 수 있어요.", barLine="어디서 왔어?",
    homeH="셰어하우스 사람들은 당신을 기억해요.", homeP="만난 사람에게서 메시지도 와요.",
    realK="도쿄의 일본인이 만들었어요", realH="진짜 도쿄에서, 진짜 대화.",
    real=["교과서가 아닌 도쿄의 말투", "한 말에 진심으로 대답해요", "있을 법한 도쿄의 일상"],
    hint="아야에게 대답해 보세요", afterA="앱에서는 ", afterB="내 말로 이야기해요.", redo="다시",
    shotAlt={"talk": "아야와의 대화 화면", "own": "모국어로 한 말이 일본어가 되는 화면", "review": "대화를 돌아보는 화면", "home": "집에서 하우스메이트 켄타가 말을 거는 화면", "izakaya": "이자카야에서 옆자리 아야가 말을 거는 화면"},
    aya="아야", endH="아야와의 대화, 앱에서 이어가세요.",
    faqH="자주 묻는 질문",
    faq=[("무료인가요?", "무료예요. 하루에 이야기할 수 있는 양에는 제한이 있어요."),
         ("어느 수준부터 쓸 수 있나요?", "처음이어도 괜찮아요. 한자에는 후리가나가 있고, 막히면 모국어로 말할 수 있어요. 시작할 때 수준을 고를 수 있어요."),
         ("내가 한 말은 어떻게 되나요?", "대답을 만들기 위해 AI 회사(OpenAI, 미국)로 보내요. 자세한 내용은 <a href=\"/privacy.html\">개인정보 처리방침</a>을 보세요.")],
    appleAlt="App Store에서 다운로드", playAlt="Google Play에서 다운로드",
),
"vi": dict(
    title="AUN｜Biết chút tiếng Nhật rồi? Giờ thì nói thôi.",
    desc="Ứng dụng để nói tiếng Nhật mỗi ngày với các nhân vật AI trong nhà chung và quán izakaya ở Tokyo. Bí thì cứ nói bằng tiếng mẹ đẻ, xong rồi xem lại và nói lại ngay. Do người Nhật ở Tokyo làm ra.",
    h1a="Biết chút tiếng Nhật rồi?", h1b="Giờ thì nói thôi.", sub="Càng nói với AI, bạn càng nói giỏi.",
    loopK="Vì sao càng nói càng giỏi?", loopH="Vì bạn được thử nói lại ngay những điều vừa rồi chưa nói được.",
    loop=[("talk", "Nói bằng giọng hoặc gõ chữ", "Bằng giọng nói hoặc gõ chữ."),
          ("own", "Bí thì nói tiếng mẹ đẻ cũng được", "AUN đổi thành tiếng Nhật tự nhiên."),
          ("review", "Xem lại và nói lại", "Biết mình đã truyền đạt được những gì và cách diễn đạt tự nhiên hơn.")],
    barH="Ở izakaya, nói chuyện cả với người lạ.", barP="Aya ngồi bên cạnh làm ở một maid cafe tại Akihabara. Bạn có thể nghe cô ấy kể về công việc.", barLine="Bạn từ đâu đến?",
    homeH="Những người bạn cùng nhà không quên bạn.", homeP="Người bạn đã gặp cũng gửi tin nhắn.",
    realK="Do người Nhật ở Tokyo làm ra", realH="Tokyo thật, hội thoại thật.",
    real=["Cách nói của Tokyo, không phải sách giáo khoa", "Đáp lại thật lòng điều bạn nói", "Cuộc sống Tokyo như thật"],
    hint="Trả lời Aya", afterA="Trong ứng dụng, ", afterB="bạn nói bằng lời của chính mình.", redo="Lại",
    shotAlt={"talk": "Màn hình nói chuyện với Aya", "own": "Câu nói bằng tiếng mẹ đẻ được đổi sang tiếng Nhật", "review": "Màn hình xem lại cuộc trò chuyện", "home": "Bạn cùng nhà Kenta nói chuyện với bạn ở nhà", "izakaya": "Aya bắt chuyện với bạn ở izakaya"},
    aya="Aya", endH="Trò chuyện tiếp với Aya trong ứng dụng.",
    faqH="Câu hỏi thường gặp",
    faq=[("Có miễn phí không?", "Miễn phí. Mỗi ngày có giới hạn lượng nói chuyện."),
         ("Cần trình độ nào?", "Người mới bắt đầu cũng dùng được. Chữ Hán có furigana, bí thì nói bằng tiếng mẹ đẻ. Bạn chọn trình độ khi bắt đầu."),
         ("Những gì tôi nói sẽ ra sao?", "Để tạo câu trả lời, nội dung được gửi đến công ty AI (OpenAI, Mỹ). Xem <a href=\"/privacy.html\">Chính sách quyền riêng tư</a>.")],
    appleAlt="Tải về trên App Store", playAlt="Tải về trên Google Play",
),
"id": dict(
    title="AUN｜Sudah belajar bahasa Jepang? Sekarang saatnya ngobrol.",
    desc="Aplikasi untuk ngobrol bahasa Jepang setiap hari dengan karakter AI di rumah bersama dan izakaya di Tokyo. Kalau buntu, pakai bahasamu sendiri, lalu lihat kembali dan ucapkan lagi saat itu juga. Dibuat oleh orang Jepang di Tokyo.",
    h1a="Sudah belajar bahasa Jepang?", h1b="Sekarang saatnya ngobrol.", sub="Makin sering ngobrol dengan AI, makin lancar bicara.",
    loopK="Kenapa makin sering bicara makin lancar?", loopH="Karena kamu bisa langsung mencoba lagi mengucapkan hal yang tadi sulit kamu sampaikan.",
    loop=[("talk", "Bicara dengan suara atau ketik", "Dengan suara atau ketik."),
          ("own", "Buntu? Pakai bahasamu sendiri", "AUN mengubahnya jadi bahasa Jepang yang alami."),
          ("review", "Lihat kembali, ucapkan lagi", "Tahu mana yang sudah tersampaikan dan cara yang lebih alami.")],
    barH="Di izakaya, ngobrol juga dengan orang baru.", barP="Aya yang duduk di sebelahmu bekerja di maid cafe di Akihabara. Kamu bisa dengar cerita pekerjaannya.", barLine="Kamu dari mana?",
    homeH="Teman serumah mengingatmu.", homeP="Orang yang kamu temui juga mengirim pesan.",
    realK="Dibuat oleh orang Jepang di Tokyo", realH="Tokyo yang nyata, percakapan yang nyata.",
    real=["Cara bicara Tokyo, bukan buku pelajaran", "Menjawab sungguh-sungguh apa yang kamu katakan", "Kehidupan Tokyo yang terasa nyata"],
    hint="Jawab Aya", afterA="Di aplikasi, ", afterB="kamu bicara dengan kata-katamu sendiri.", redo="Ulangi",
    shotAlt={"talk": "Layar percakapan dengan Aya", "own": "Kalimat dalam bahasamu diubah jadi bahasa Jepang", "review": "Layar melihat kembali percakapan", "home": "Teman serumah Kenta mengajakmu bicara di rumah", "izakaya": "Aya mengajakmu bicara di izakaya"},
    aya="Aya", endH="Lanjut ngobrol dengan Aya di aplikasi.",
    faqH="Pertanyaan umum",
    faq=[("Apakah gratis?", "Gratis. Ada batas berapa banyak kamu bisa ngobrol per hari."),
         ("Perlu level berapa?", "Pemula pun bisa. Kanji ada furigana, dan kalau buntu kamu bisa pakai bahasamu sendiri. Kamu memilih level saat mulai."),
         ("Apa yang terjadi dengan yang saya katakan?", "Untuk membuat jawaban, isinya dikirim ke perusahaan AI (OpenAI, Amerika Serikat). Lihat <a href=\"/privacy.html\">Kebijakan privasi</a>.")],
    appleAlt="Unduh di App Store", playAlt="Dapatkan di Google Play",
),
"th": dict(
    title="AUN｜เรียนภาษาญี่ปุ่นมาแล้ว มาลองคุยกันเลย",
    desc="แอปสำหรับพูดภาษาญี่ปุ่นทุกวันกับตัวละคร AI ในแชร์เฮาส์และอิซากายะในโตเกียว ถ้าติดก็พูดเป็นภาษาของตัวเองได้ แล้วย้อนดูและพูดใหม่ได้ทันที สร้างโดยคนญี่ปุ่นในโตเกียว",
    h1a="เรียนภาษาญี่ปุ่นมาแล้ว", h1b="มาลองคุยกันเลย", sub="ยิ่งคุยกับ AI มาก ยิ่งพูดเก่งขึ้น",
    loopK="ทำไมยิ่งพูดยิ่งเก่ง?", loopH="เพราะเมื่อพูดไม่ออก คุณก็ได้ลองพูดใหม่ทันที",
    loop=[("talk", "พูดด้วยเสียงหรือพิมพ์ก็ได้", "ใช้เสียงหรือพิมพ์ก็ได้"),
          ("own", "ติดเมื่อไหร่ ใช้ภาษาตัวเองได้", "AUN เปลี่ยนเป็นภาษาญี่ปุ่นที่เป็นธรรมชาติให้"),
          ("review", "ย้อนดู แล้วพูดใหม่", "รู้ว่าส่วนไหนสื่อได้ และพูดอย่างไรให้เป็นธรรมชาติขึ้น")],
    barH="ที่อิซากายะ คุยกับคนแปลกหน้าก็ได้", barP="อายะที่นั่งข้าง ๆ ทำงานที่เมดคาเฟ่ในอากิฮาบาระ คุณฟังเรื่องงานของเธอได้", barLine="มาจากไหน?",
    homeH="คนในบ้านจำคุณได้", homeP="คนที่คุณเจอก็ส่งข้อความมาด้วย",
    realK="สร้างโดยคนญี่ปุ่นในโตเกียว", realH="โตเกียวของจริง บทสนทนาของจริง",
    real=["สำนวนแบบคนโตเกียว ไม่ใช่ตำรา", "ตอบสิ่งที่คุณพูดอย่างจริงจัง", "ชีวิตในโตเกียวที่เหมือนจริง"],
    hint="ตอบอายะ", afterA="ในแอป ", afterB="คุณพูดด้วยคำของตัวเอง", redo="อีกครั้ง",
    shotAlt={"talk": "หน้าจอคุยกับอายะ", "own": "ประโยคภาษาของคุณถูกเปลี่ยนเป็นภาษาญี่ปุ่น", "review": "หน้าจอย้อนดูบทสนทนา", "home": "เคนตะเพื่อนร่วมบ้านทักคุณที่บ้าน", "izakaya": "อายะทักคุณที่อิซากายะ"},
    aya="อายะ", endH="คุยกับอายะต่อในแอปได้เลย",
    faqH="คำถามที่พบบ่อย",
    faq=[("ใช้ฟรีไหม?", "ฟรี มีขีดจำกัดปริมาณการคุยต่อวัน"),
         ("ต้องมีระดับไหน?", "มือใหม่ก็ใช้ได้ คันจิมีฟุริงานะ ถ้าติดก็พูดเป็นภาษาของตัวเองได้ และเลือกระดับได้ตอนเริ่ม"),
         ("สิ่งที่ฉันพูดจะเป็นอย่างไร?", "เพื่อสร้างคำตอบ เนื้อหาจะถูกส่งไปยังบริษัท AI (OpenAI สหรัฐอเมริกา) ดู<a href=\"/privacy.html\">นโยบายความเป็นส่วนตัว</a>")],
    appleAlt="ดาวน์โหลดบน App Store", playAlt="ดาวน์โหลดบน Google Play",
),
}


# The hero: Aya at the izakaya asks where you are from; three answers, each gets its own reply (decisions 12/02).
# Japanese lines are written 漢字[かな]: on the learners' pages the kana become furigana; on /ja/ they are dropped.
PLACE = {
    "en": {"from": "アメリカから[]来[き]ました。", "um": "えっと…アメリカです。", "re0": "へえ、アメリカ！ ニューヨーク、行[い]ってみたいな。", "re1": "アメリカなんだ！ ゆっくりでいいよ。", "re2": "えー、どこだろう…オーストラリア？"},
    "zh": {"from": "上海[シャンハイ]から来[き]ました。", "um": "えっと…上海[シャンハイ]です。", "re0": "へえ、上海[シャンハイ]！ 去年[きょねん]、旅行[りょこう]で行[い]ったよ。", "re1": "上海[シャンハイ]なんだ！ ゆっくりでいいよ。", "re2": "えー、どこだろう…韓国[かんこく]？"},
    "zh-TW": {"from": "台湾[たいわん]から来[き]ました。", "um": "えっと…台湾[たいわん]です。", "re0": "へえ、台湾[たいわん]！ 去年[きょねん]、台北[タイペイ]に行[い]ったよ。", "re1": "台湾[たいわん]なんだ！ ゆっくりでいいよ。", "re2": "えー、どこだろう…韓国[かんこく]？"},
    "ko": {"from": "韓国[かんこく]から来[き]ました。", "um": "えっと…韓国[かんこく]です。", "re0": "へえ、韓国[かんこく]！ 去年[きょねん]、ソウルに行[い]ったよ。", "re1": "韓国[かんこく]なんだ！ ゆっくりでいいよ。", "re2": "えー、どこだろう…台湾[たいわん]？"},
    "vi": {"from": "ベトナムから[]来[き]ました。", "um": "えっと…ベトナムです。", "re0": "へえ、ベトナム！ フォー、大好[だいす]き。", "re1": "ベトナムなんだ！ ゆっくりでいいよ。", "re2": "えー、どこだろう…タイ？"},
    "id": {"from": "インドネシアから[]来[き]ました。", "um": "えっと…インドネシアです。", "re0": "へえ、インドネシア！ バリに行[い]ってみたいな。", "re1": "インドネシアなんだ！ ゆっくりでいいよ。", "re2": "えー、どこだろう…マレーシア？"},
    "th": {"from": "タイから[]来[き]ました。", "um": "えっと…タイです。", "re0": "へえ、タイ！ 去年[きょねん]、バンコクに行[い]ったよ。", "re1": "タイなんだ！ ゆっくりでいいよ。", "re2": "えー、どこだろう…ベトナム？"},
}
PLACE["ja"] = PLACE["zh-TW"]
# 12/07 NT「タップしたらもうちょい会話できれば」: two more turns after where-from (what you do, why Japanese); the guess gets a quick "no, ..."
HJ2 = {"no": "ううん、{c}！", "oh": "あ、そっちか！", "q2": "普段[ふだん]は、何[なに]してるの？",
       "c2": ["学生[がくせい]です。", "会社[かいしゃ]で働[はたら]いてます。", "えっと…いろいろ。"],
       "r2": ["学生[がくせい]なんだ！ いいなあ。", "お仕事[しごと]、おつかれさま！", "いろいろかあ。気[き]になる！"],
       "q3": "日本語[にほんご]は、なんで勉強[べんきょう]してるの？",
       "c3": ["アニメが好[す]きで。", "日本[にほん]に住[す]みたくて。", "旅行[りょこう]で使[つか]いたくて。"],
       "r3": ["わかる！ 私[わたし]もアニメ好[す]き。", "いいね！ 東京[とうきょう]、楽[たの]しいよ。", "じゃあ、またここで飲[の]もう！"]}
HTR2 = {
 "en": {"no": "No, the US!", "oh": "Oh, got it!", "q2": "What do you do?", "c2": ["I’m a student.", "I work at a company.", "Um… all sorts of things."],
        "r2": ["A student! I’m jealous.", "Work, huh? Good job today!", "All sorts? Now I’m curious!"], "q3": "Why are you learning Japanese?",
        "c3": ["I love anime.", "I want to live in Japan.", "I want to use it when I travel."], "r3": ["Same! I love anime too.", "Nice! Tokyo’s fun.", "Then let’s drink here again!"]},
 "zh": {"no": "不是，是上海！", "oh": "啊，原来是那里！", "q2": "你平时做什么？", "c2": ["我是学生。", "我在公司上班。", "嗯……各种各样。"],
        "r2": ["是学生啊！真好。", "上班辛苦啦！", "各种各样啊。好好奇！"], "q3": "你为什么学日语？",
        "c3": ["因为喜欢动漫。", "因为想住在日本。", "想在旅行时用。"], "r3": ["懂！我也喜欢动漫。", "不错！东京很好玩哦。", "那下次再来这里喝吧！"]},
 "zh-TW": {"no": "不是，是台灣！", "oh": "啊，原來是那裡！", "q2": "你平常做什麼？", "c2": ["我是學生。", "我在公司上班。", "嗯……各式各樣。"],
        "r2": ["是學生喔！真好。", "上班辛苦了！", "各式各樣喔。好好奇！"], "q3": "你為什麼學日文？",
        "c3": ["因為喜歡動畫。", "因為想住在日本。", "想在旅行時用。"], "r3": ["懂！我也喜歡動畫。", "不錯！東京很好玩喔。", "那下次再來這裡喝吧！"]},
 "ko": {"no": "아니, 한국!", "oh": "아, 그렇구나!", "q2": "평소에 뭐 해?", "c2": ["학생이에요.", "회사에서 일해요.", "음… 이것저것요."],
        "r2": ["학생이구나! 좋겠다.", "일하느라 수고했어!", "이것저것이라니, 궁금하다!"], "q3": "일본어는 왜 공부해?",
        "c3": ["애니를 좋아해서요.", "일본에 살고 싶어서요.", "여행 가서 쓰고 싶어서요."], "r3": ["알지! 나도 애니 좋아해.", "좋네! 도쿄 재밌어.", "그럼 또 여기서 한잔하자!"]},
 "vi": {"no": "Không, Việt Nam!", "oh": "À, ra vậy!", "q2": "Bình thường cậu làm gì?", "c2": ["Mình là sinh viên.", "Mình làm ở công ty.", "Ừm… đủ thứ."],
        "r2": ["Sinh viên à! Thích thế.", "Đi làm vất vả rồi!", "Đủ thứ à? Tò mò ghê!"], "q3": "Sao cậu học tiếng Nhật?",
        "c3": ["Vì mình thích anime.", "Vì muốn sống ở Nhật.", "Muốn dùng khi đi du lịch."], "r3": ["Hiểu mà! Mình cũng thích anime.", "Hay đó! Tokyo vui lắm.", "Vậy lần sau lại uống ở đây nhé!"]},
 "id": {"no": "Bukan, Indonesia!", "oh": "Oh, ternyata!", "q2": "Sehari-hari kamu ngapain?", "c2": ["Aku mahasiswa.", "Aku kerja kantoran.", "Hmm… macam-macam."],
        "r2": ["Mahasiswa! Enaknya.", "Kerja, ya? Semangat!", "Macam-macam? Jadi penasaran!"], "q3": "Kenapa belajar bahasa Jepang?",
        "c3": ["Karena suka anime.", "Karena ingin tinggal di Jepang.", "Ingin pakai saat liburan."], "r3": ["Sama! Aku juga suka anime.", "Asyik! Tokyo seru, lho.", "Kalau begitu, kita minum di sini lagi, ya!"]},
 "th": {"no": "ไม่ใช่ ไทย!", "oh": "อ๋อ อย่างนี้นี่เอง!", "q2": "ปกติทำอะไรอยู่?", "c2": ["เป็นนักศึกษา", "ทำงานบริษัท", "เอ่อ… หลายอย่าง"],
        "r2": ["นักศึกษาเหรอ! ดีจัง", "ทำงานเหนื่อยแย่เลย!", "หลายอย่างเหรอ อยากรู้จัง!"], "q3": "ทำไมถึงเรียนภาษาญี่ปุ่น?",
        "c3": ["เพราะชอบอนิเมะ", "เพราะอยากอยู่ญี่ปุ่น", "อยากใช้ตอนไปเที่ยว"], "r3": ["เข้าใจเลย! ฉันก็ชอบอนิเมะ", "ดีจัง! โตเกียวสนุกนะ", "งั้นไว้มาดื่มที่นี่อีกนะ!"]},
}

ASK, GUESS = "どこから来[き]たの？", "当[あ]ててみて！"
HTR = {
    "en": {"ask": "Where are you from?", "from": "I'm from the US.", "um": "Um... the US.", "guess": "Guess!", "re0": "Oh, the US! I’d love to go to New York.", "re1": "The US! Take your time.", "re2": "Hmm, where... Australia?"},
    "zh": {"ask": "你从哪里来？", "from": "我从上海来。", "um": "嗯……上海。", "guess": "你猜！", "re0": "哇，上海！我去年去那里旅游过。", "re1": "上海啊！慢慢说就好。", "re2": "嗯，哪里呢……韩国？"},
    "zh-TW": {"ask": "你從哪裡來？", "from": "我從台灣來。", "um": "嗯……台灣。", "guess": "你猜！", "re0": "哇，台灣！我去年去過台北。", "re1": "台灣啊！慢慢說就好。", "re2": "嗯，哪裡呢……韓國？"},
    "ko": {"ask": "어디서 왔어?", "from": "한국에서 왔어요.", "um": "음… 한국이요.", "guess": "맞혀 봐!", "re0": "와, 한국! 작년에 서울 갔었어.", "re1": "한국이구나! 천천히 해도 돼.", "re2": "음, 어디지… 대만?"},
    "vi": {"ask": "Bạn từ đâu đến?", "from": "Tôi đến từ Việt Nam.", "um": "Ừm… Việt Nam.", "guess": "Đoán xem!", "re0": "Ồ, Việt Nam! Mình thích phở lắm.", "re1": "Việt Nam à! Cứ từ từ nhé.", "re2": "Hừm, đâu nhỉ… Thái Lan?"},
    "id": {"ask": "Kamu dari mana?", "from": "Saya dari Indonesia.", "um": "Hmm… Indonesia.", "guess": "Tebak!", "re0": "Wah, Indonesia! Aku pengin ke Bali.", "re1": "Indonesia ya! Pelan-pelan saja.", "re2": "Hmm, dari mana ya… Malaysia?"},
    "th": {"ask": "มาจากไหน?", "from": "มาจากประเทศไทย", "um": "เอ่อ… ประเทศไทย", "guess": "ทายดูสิ!", "re0": "ว้าว ไทย! ปีที่แล้วไปกรุงเทพฯ มา", "re1": "ไทยเหรอ! ค่อย ๆ พูดก็ได้นะ", "re2": "อืม ที่ไหนนะ… เวียดนาม?"},
    "ja": {},
}


def jp(s: str, furigana: bool) -> str:
    s = html.escape(s, quote=False).replace("[]", "")
    if furigana:
        return re.sub(r"([一-龯々ァ-ヶー]+)\[([^\]]+)\]", r"<ruby>\1<rt>\2</rt></ruby>", s)
    return re.sub(r"\[[^\]]*\]", "", s)


# 12/02 安心感の作り込み（NT「目的整理して安心感を与えたい」）：冒頭の一行、冒頭の札、リアルな東京の段の3点、はじめる前に（4つ）、
# アカウントの質問、データの答え、テストへの一行。事実はストアの掲載 v4 とプライバシーポリシーに合わせる。
EXTRA = {
"ja": dict(sub="東京の AI キャラクターと話す、日本語の会話アプリ。", chips=["無料", "登録なしで始められる", "iPhone・Android"],
    pts=["教科書じゃない、東京の言い方", "居酒屋では、初対面の人と", "同居人は、あなたを覚えている"],
    trustH="はじめる前に", trust=[("東京の会社がつくっています", "株式会社1900（東京・銀座）", "/about.html"), ("話す相手は AI です", "人につながることはありません", None),
        ("話した内容の扱い", "返事を作るために OpenAI へ送ります。OpenAI のモデルの学習には使われません", "/privacy.html"), ("記録は消せます", "ログイン中は 設定 → アカウントから。ログインしていなければ30日で消えます", None)],
    testRow="いまの日本語がどれくらい伝わるか、10分のスピーキングテストで確かめる",
    acc=("アカウントは要る？", "要りません。ログインしなければ、記録は30日で消えます。続けて残したい時は Apple か Google でログインします。"),
    priv="声と文字は、返事を作るためと声を文字にするために OpenAI（米国）へ送ります。始める前にアプリでお知らせします。OpenAI のモデルの学習には使われません。くわしくは<a href=\"/privacy.html\">プライバシーポリシー</a>へ。"),
"en": dict(sub="An app for speaking Japanese with AI characters in Tokyo.", chips=["Free", "No sign-up to start", "iPhone & Android"],
    pts=["How Tokyo really talks", "Strangers at the izakaya", "Housemates who remember you"],
    trustH="Before you start", trust=[("Made by a Tokyo company", "1900 Co., Ltd. (Ginza, Tokyo)", "/about.html"), ("The people are AI", "You are never connected to real people", None),
        ("What you say", "Sent to OpenAI to write replies. Not used to train their models", "/privacy.html"), ("You can delete your data", "Signed in: Settings → Account. Not signed in: deleted after 30 days", None)],
    testRow="How well does your Japanese get across? Find out in a 10-minute speaking test",
    acc=("Do I need an account?", "No. Without signing in, your records are deleted after 30 days. Sign in with Apple or Google to keep them."),
    priv="Your voice and text go to OpenAI (United States) to write replies and turn your voice into text. The app tells you before you begin. It isn't used to train their models. See the <a href=\"/privacy.html\">Privacy Policy</a>."),
"zh": dict(sub="和东京的 AI 角色说日语的会话应用。", chips=["免费", "无需注册即可开始", "iPhone・Android"],
    pts=["不是课本，是东京的说法", "在居酒屋和初次见面的人聊", "室友会记得你"],
    trustH="开始之前", trust=[("由东京的公司制作", "株式会社1900（东京・银座）", "/about.html"), ("对话对象是 AI", "不会连接到真人", None),
        ("你说的内容", "为生成回答发送给 OpenAI，不会用于训练其模型", "/privacy.html"), ("可以删除记录", "登录后在 设置 → 账户 删除。未登录时30天后自动删除", None)],
    testRow="想知道你现在的日语能传达多少？用10分钟的口语测试确认",
    acc=("需要账号吗？", "不需要。不登录的话，记录会在30天后删除。想一直保存时，用 Apple 或 Google 登录。"),
    priv="你的声音和文字会发送给 OpenAI（美国），用于生成回答和把声音转成文字。开始前应用会告诉你。不会用于训练其模型。详见<a href=\"/privacy.html\">隐私政策</a>。"),
"zh-TW": dict(sub="和東京的 AI 角色說日文的會話 App。", chips=["免費", "不用註冊就能開始", "iPhone・Android"],
    pts=["不是課本，是東京的說法", "在居酒屋和初次見面的人聊", "室友會記得你"],
    trustH="開始之前", trust=[("由東京的公司製作", "株式会社1900（東京・銀座）", "/about.html"), ("對話對象是 AI", "不會連到真人", None),
        ("你說的內容", "為產生回答傳送給 OpenAI，不會用於訓練其模型", "/privacy.html"), ("可以刪除紀錄", "登入後在 設定 → 帳號 刪除。未登入時30天後自動刪除", None)],
    testRow="想知道你現在的日文能傳達多少？用10分鐘的口說測驗確認",
    acc=("需要帳號嗎？", "不需要。不登入的話，紀錄會在30天後刪除。想一直保存時，用 Apple 或 Google 登入。"),
    priv="你的聲音和文字會傳送給 OpenAI（美國），用於產生回答和把聲音轉成文字。開始前 App 會告訴你。不會用於訓練其模型。詳見<a href=\"/privacy.html\">隱私權政策</a>。"),
"ko": dict(sub="도쿄의 AI 캐릭터와 일본어로 이야기하는 회화 앱.", chips=["무료", "가입 없이 시작", "iPhone・Android"],
    pts=["교과서가 아닌 도쿄의 말투", "이자카야에서 처음 만난 사람과", "하우스메이트는 당신을 기억해요"],
    trustH="시작하기 전에", trust=[("도쿄의 회사가 만들었어요", "주식회사 1900(도쿄 긴자)", "/about.html"), ("대화 상대는 AI예요", "실제 사람과 연결되지 않아요", None),
        ("내가 한 말", "대답을 만들기 위해 OpenAI로 보내요. 모델 학습에는 쓰이지 않아요", "/privacy.html"), ("기록은 삭제할 수 있어요", "로그인 중에는 설정 → 계정에서. 로그인하지 않으면 30일 후 삭제돼요", None)],
    testRow="지금 내 일본어가 얼마나 전해지는지, 10분 말하기 테스트로 확인하기",
    acc=("계정이 필요한가요?", "아니요. 로그인하지 않으면 기록은 30일 후 삭제돼요. 계속 남기고 싶을 때 Apple 또는 Google로 로그인해요."),
    priv="목소리와 글은 대답을 만들고 음성을 글자로 바꾸기 위해 OpenAI(미국)로 보내요. 시작하기 전에 앱에서 알려 드려요. 모델 학습에는 쓰이지 않아요. 자세한 내용은 <a href=\"/privacy.html\">개인정보 처리방침</a>을 보세요."),
"vi": dict(sub="Ứng dụng luyện nói tiếng Nhật với các nhân vật AI ở Tokyo.", chips=["Miễn phí", "Không cần đăng ký", "iPhone & Android"],
    pts=["Cách nói của Tokyo, không phải sách giáo khoa", "Nói chuyện với người mới gặp ở izakaya", "Bạn cùng nhà không quên bạn"],
    trustH="Trước khi bắt đầu", trust=[("Do một công ty ở Tokyo làm ra", "Công ty 1900 (Ginza, Tokyo)", "/about.html"), ("Người nói chuyện là AI", "Không kết nối với người thật", None),
        ("Những gì bạn nói", "Được gửi đến OpenAI để tạo câu trả lời, không dùng để huấn luyện mô hình", "/privacy.html"), ("Có thể xóa dữ liệu", "Đã đăng nhập: Cài đặt → Tài khoản. Chưa đăng nhập: tự xóa sau 30 ngày", None)],
    testRow="Muốn biết tiếng Nhật của bạn được hiểu đến đâu? Kiểm tra bằng bài nói 10 phút",
    acc=("Có cần tài khoản không?", "Không. Nếu không đăng nhập, dữ liệu sẽ bị xóa sau 30 ngày. Muốn giữ lại thì đăng nhập bằng Apple hoặc Google."),
    priv="Giọng nói và chữ của bạn được gửi đến OpenAI (Mỹ) để tạo câu trả lời và chuyển giọng nói thành chữ. Ứng dụng sẽ báo trước khi bạn bắt đầu. Không dùng để huấn luyện mô hình của họ. Xem <a href=\"/privacy.html\">Chính sách quyền riêng tư</a>."),
"id": dict(sub="Aplikasi untuk ngobrol bahasa Jepang dengan karakter AI di Tokyo.", chips=["Gratis", "Mulai tanpa daftar", "iPhone & Android"],
    pts=["Cara bicara Tokyo, bukan buku pelajaran", "Ngobrol dengan orang baru di izakaya", "Teman serumah mengingatmu"],
    trustH="Sebelum mulai", trust=[("Dibuat perusahaan di Tokyo", "1900 Co., Ltd. (Ginza, Tokyo)", "/about.html"), ("Lawan bicaramu AI", "Tidak terhubung ke orang sungguhan", None),
        ("Yang kamu katakan", "Dikirim ke OpenAI untuk membuat jawaban, tidak dipakai untuk melatih modelnya", "/privacy.html"), ("Bisa dihapus", "Jika masuk: Pengaturan → Akun. Jika tidak masuk: terhapus setelah 30 hari", None)],
    testRow="Ingin tahu seberapa jelas bahasa Jepangmu sekarang? Cek dengan tes bicara 10 menit",
    acc=("Perlu akun?", "Tidak. Tanpa masuk, catatanmu terhapus setelah 30 hari. Masuk dengan Apple atau Google untuk menyimpannya."),
    priv="Suara dan tulisanmu dikirim ke OpenAI (Amerika Serikat) untuk membuat jawaban dan mengubah suara jadi teks. Aplikasi memberi tahu sebelum kamu mulai. Tidak dipakai untuk melatih model mereka. Lihat <a href=\"/privacy.html\">Kebijakan privasi</a>."),
"th": dict(sub="แอปฝึกพูดภาษาญี่ปุ่นกับตัวละคร AI ในโตเกียว", chips=["ฟรี", "เริ่มได้โดยไม่ต้องสมัคร", "iPhone และ Android"],
    pts=["สำนวนแบบคนโตเกียว ไม่ใช่ตำรา", "คุยกับคนที่เพิ่งเจอที่อิซากายะ", "คนในบ้านจำคุณได้"],
    trustH="ก่อนเริ่มใช้", trust=[("สร้างโดยบริษัทในโตเกียว", "บริษัท 1900 (กินซ่า โตเกียว)", "/about.html"), ("คู่สนทนาเป็น AI", "ไม่ได้เชื่อมต่อกับคนจริง", None),
        ("สิ่งที่คุณพูด", "ส่งไปยัง OpenAI เพื่อสร้างคำตอบ ไม่ใช้ฝึกโมเดล", "/privacy.html"), ("ลบข้อมูลได้", "ถ้าเข้าสู่ระบบ: การตั้งค่า → บัญชี ถ้าไม่ได้เข้าสู่ระบบ: ลบเองภายใน 30 วัน", None)],
    testRow="อยากรู้ว่าภาษาญี่ปุ่นของคุณสื่อสารได้แค่ไหน? ลองแบบทดสอบการพูด 10 นาที",
    acc=("ต้องมีบัญชีไหม?", "ไม่ต้อง ถ้าไม่เข้าสู่ระบบ ข้อมูลจะถูกลบภายใน 30 วัน ถ้าอยากเก็บไว้ ให้เข้าสู่ระบบด้วย Apple หรือ Google"),
    priv="เสียงและข้อความของคุณจะถูกส่งไปยัง OpenAI (สหรัฐอเมริกา) เพื่อสร้างคำตอบและแปลงเสียงเป็นข้อความ แอปจะแจ้งก่อนเริ่ม และไม่ใช้ฝึกโมเดลของพวกเขา ดู<a href=\"/privacy.html\">นโยบายความเป็นส่วนตัว</a>"),
}
for _l, _x in EXTRA.items():
    T[_l]["sub"] = _x["sub"]
    _f = T[_l]["faq"]
    T[_l]["faq"] = [_f[0], _f[1], _x["acc"], (_f[2][0], _x["priv"])]


NAV = {"en": ("Previous", "Next"), "ja": ("前へ", "次へ"), "zh": ("上一个", "下一个"), "zh-TW": ("上一個", "下一個"),
       "ko": ("이전", "다음"), "vi": ("Trước", "Tiếp"), "id": ("Sebelumnya", "Berikutnya"), "th": ("ก่อนหน้า", "ถัดไป")}


def page(lang: str) -> str:
    t = T[lang]
    path, hreflang, locale, suf, hl, test = PAGES[lang]
    e = lambda s: html.escape(s, quote=True)
    shot = lambda k: f"/img/life/shots/{suf}/{k}.webp"
    alts = "\n".join(f'<link rel="alternate" hreflang="{v[1]}" href="{SITE}{v[0]}" data-lang="{k}">' for k, v in PAGES.items())
    alts += "\n" + "\n".join(f'<link rel="alternate" href="{SITE}{p}" data-lang="{k}">' for k, p in OTHER_TOPS.items())
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}/">'

    links = []
    for key, (home, tag, *_) in PAGES.items():
        current = ' aria-current="page"' if key == lang else ""
        # / sends a visitor on to the saved or browser language (site.js). ?lang=en is the explicit choice, so a new tab or blocked storage still lands on English; its canonical stays /.
        href = home if key == lang or key != "en" else "/?lang=en"
        links.append(f'    <a href="{href}" lang="{tag}" hreflang="{tag}" data-lang="{key}"{current}>{NAMES[key]}</a>')
    language_links = "\n".join(links)
    articles_link = f'\n  <a href="{path}articles.html" class="site-articles">{ARTS[lang]}</a>' if lang in ARTS else ""

    def badges(pos: str) -> str:
        ref = f"utm_source%3Daun_site%26utm_medium%3Dlp%26utm_campaign%3D{pos}_{suf}"
        return (f'<div class="badges" data-pos="{pos}"><a class="st-ios" href="{IOS}" target="_blank" rel="noopener"><img class="apple" src="/badges/appstore-{BADGE.get(lang, suf)}.svg" alt="{e(t["appleAlt"])}"></a>'
                f'<a class="st-android" href="{PLAY}&amp;referrer={ref}" target="_blank" rel="noopener"><img class="play" src="/badges/play-{BADGE.get(lang, suf)}.png" alt="{e(t["playAlt"])}"></a></div>')

    def phone(k: str, cls: str = "", eager: bool = False) -> str:
        return (f'<figure class="ph{cls}"><img src="{shot(k)}" alt="{e(t["shotAlt"][k])}" width="600" height="1298" '
                f'loading="{"eager" if eager else "lazy"}"></figure>')

    import json
    fur, P, tr = lang != "ja", PLACE[lang], HTR[lang]
    # 12/07: the video's four beats (LEARN), each a heading and one picture of it; the Japanese keeps its furigana
    L = LEARN[lang]
    def J(x: str) -> str:   # <k>型</k> red, <w>単語</w> underlined; ___ is the blank
        x = jp(x, fur).replace("&lt;k&gt;", '<b class="k">').replace("&lt;/k&gt;", "</b>").replace("&lt;w&gt;", '<b class="w">').replace("&lt;/w&gt;", "</b>")
        return x.replace("___", '<u><span class="sr">___</span></u>')
    tl = L["tl"]
    H = lambda x: "<br>".join(f'<span class="nw">{e(y)}</span>' for y in x.split("|"))
    # 12/07 NT「全然ダメ…全部同じパターン…背景にガーン…読ませる感を消して」: no rows, no captions — one full-screen scene
    # that changes as you scroll (home → the sentence → 結局 fills the screen → the izakaya, Kenta, 使えた). Only the lines themselves.
    W = WEEK[lang]
    R = lambda a, b: f'data-r="{a + 1},{b + 1}"'   # step 0 is the title card
    def EN(x):   # 結局、 stays, the rest comes in
        h, t = x.split("、", 1)
        return J(h + "、") + f'<i class="v">{J(t)}</i>'
    lines = [(L["mio"], LJ["ask"], "ja"), ("", LJ["stall"], "ja"), ("", L["mine"], tl), ("", LJ["made"], "ja"),
             ("", LJ["k"][0] + " / " + LJ["k"][1], "ja")] + [("", j, "ja") for j in LJ["more"]] + [(L["kenta"], LJ["ask2"], "ja"), ("", LJ["said2"], "ja"), ("", L["used"], tl)]
    lst = "".join(f'<li lang="{lg}">{(e(n) + ": ") if n else ""}{e(x) if lg != "ja" else J(x)}</li>' for n, x, lg in lines)
    st = (f'<h2 class="sr">{e(HOOK[lang][0].replace("|", " "))} {e(HOOK[lang][1])}</h2><ol class="xlist">{lst}</ol>'
          f'<div class="xscene" id="scene" data-step="0" aria-hidden="true">'
          f'<img class="bg xhome" src="/img/life/home_mio_evening.webp" alt="" data-r="0,4">'
          f'<div class="xhook" data-r="0,0"><p class="xh1">{H(HOOK[lang][0])}</p><p class="xh2">{e(HOOK[lang][1])}</p></div>'
          # 12/09 NT「消して」: the four stage icons on top went (both strict reviews: "can't tell what they mean"); RAIL/RAIL_ICON kept unused
          f'<span class="bg xbar" {R(7, 8)}></span>'
          f'<p class="xgiant" lang="ja" {R(4, 8)}>結局</p>'
          f'<img class="xken" src="/img/life/home_kenta.webp" alt="" loading="lazy" decoding="async" {R(7, 8)}>'
          f'<div class="xtalk">'
          f'<p class="xb xthem" {R(0, 1)}><i class="xav"></i><span lang="ja">{J(LJ["ask"])}</span></p>'
          f'<p class="xb xme xstall" lang="ja" {R(0, 1)}>{J(LJ["stall"])}</p>'
          f'<p class="xb xme xmine" lang="{tl}" {R(1, 1)}>{e(L["mine"])}</p></div>'
          # 12/07 NT「初見で何をしているか分かるか…視覚的に流れを」: each step keeps the last one small above it (your words ↓ the Japanese ↓ the cards)
          f'<div class="xsent" {R(2, 2)}><p class="xfrom" lang="{tl}">{e(L["mine"])}</p><i class="xarr"></i>'
          f'<p class="xja" lang="ja">{J(LJ["made"]).replace("けど、", "けど、<br>", 1)}</p></div>'
          f'<div class="xkata" {R(3, 3)}><p class="xfrom xfj" lang="ja">{J(LJ["made"])}</p><i class="xarr"></i><div class="xcards">'
          + "".join(f'<p class="xc" lang="ja">{J(k)}</p>' for k in LJ["k"]) + '</div></div>'
          # practice: the card stays pinned on top, the prompt in your language, then the Japanese you say (mic)
          + f'<p class="xpin" lang="ja" {R(4, 6)}>{J(LJ["k"][1])}</p>'
          + "".join(f'<p class="xend" {R(4 + i, 4 + i)}><span lang="{tl}">{e(m)}</span><b lang="ja"><i class="xmic"></i>{EN(j).replace('<i class="v">', '<i class="xbl"></i><i class="v">')}</b>'
                    '</p>'
                    for i, (j, m) in enumerate(zip(LJ["more"], L["more"])))
          + f'<div class="xtalk xt2"><p class="xb xthem" {R(7, 8)}><span lang="ja"><small>{e(L["kenta"])}</small>{J(LJ["ask2"])}</span></p>'
          f'<p class="xb xme xsaid" {R(8, 8)}><span lang="ja">{J(LJ["said2"])}</span><small lang="{tl}">{e(SAID2[lang])}</small>'
          f'<span class="xhanko"><b lang="ja">{J(LJ["k"][1])}</b>{e(L["used"])}</span></p></div>'
          '</div>')
    loop = st
    F = FEAT[lang]
    def JM(x): return J(x).replace("&lt;m&gt;", '<mark>').replace("&lt;/m&gt;", "</mark>")
    def TT(x): return f'<small lang="{tl}">{e(x)}</small>' if x else ""
    MIC = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/></svg>'
    KEY = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="6" width="19" height="12" rx="2.5"/><path d="M6 10h.01M10 10h.01M14 10h.01M18 10h.01M8 14h8"/></svg>'
    mix = "".join(f'<b lang="ja">{e(x)}</b>' if j else f'<span lang="{tl}">{e(x)}</span>' for x, j in F["mix"])
    feats = f"""<section class="feat f-mem" data-sec="mem"><div class="f-in">
<h2 class="f-h">{e(F["mem"])}</h2>
<div class="mem" aria-hidden="false">
<p class="mday">{e(F["day"][0])}</p>
<p class="fb fme" lang="ja">{JM(FJ["me"])}{TT(F["me_t"])}</p>
<svg class="mthread" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="M70 0 C 70 50, 30 50, 30 100"/></svg>
<p class="mday">{e(F["day"][1])}</p>
<p class="fb fthem"><i class="fav"></i><span lang="ja">{JM(FJ["mio"])}{TT(F["mio_t"])}</span></p>
</div></div></section>
<section class="feat f-own" data-sec="own"><div class="f-in">
<h2 class="f-h">{e(F["own"])}</h2>
<p class="own-s">{MIC}{KEY}<span>{e(F["own_s"])}</span></p>
<p class="mix">{mix}</p>
<p class="fb fthem"><i class="fav"></i><span lang="ja">{J(FJ["re"])}{TT(F["re_t"])}</span></p>
</div></section>
<section class="feat f-help" data-sec="help"><div class="f-in">
<h2 class="f-h">{e(HELP[lang][0])}</h2>
<div class="hdia">
<div class="hcard"><span class="hlab hl4">{e(F["hl"][3])}</span>
<span class="hlab hl1">{e(F["hl"][0])}</span>
<p class="hq" lang="ja">{jp(FJ["q"], True)}</p>
<p class="hrow"><span class="hplay"><span>▶</span>0.7×</span><span class="hlab">{e(F["hl"][1])}</span></p>
<span class="hlab hl3">{e(F["hl"][2])}</span>
<p class="htr" lang="{tl if lang != "ja" else "en"}">{e(F["q_t"])}</p></div>
</div></div></section>
<section class="feat f-bar" data-sec="bar"><div class="f-in">
<h2 class="f-h">{e(F["bar"])}</h2>
<figure class="barcard"><img src="/img/life/bg_izakaya.jpg" alt="" class="bg" width="562" height="1000" loading="lazy"><img src="/img/life/bar_taisho.webp" alt="" class="who" loading="lazy">
<figcaption class="fb fthem"><span lang="ja">{J(FJ["bar"])}{TT(F["bar_t"])}</span></figcaption></figure>
<a class="more" href="{"/ja/" if lang == "ja" else "/"}what-is-aun.html">{e(ABOUT_L[lang])}</a>
</div></section>"""
    TL = {"en": "en", "zh": "zh-Hans", "zh-TW": "zh-Hant", "ko": "ko", "vi": "vi", "id": "id", "th": "th"}.get(lang, "ja")
    TR = lambda k: (f'<span class="tr" lang="{TL}">{html.escape(tr[k])}</span>' if k in tr else "")
    hero = {"tl": TL, "who": t["aya"], "ch": [
        {"say": jp(P["from"], fur), "re": jp(P["re0"], fur), "ts": tr.get("from", ""), "tr": tr.get("re0", "")},
        {"say": jp(P["um"], fur), "re": jp(P["re1"], fur), "ts": tr.get("um", ""), "tr": tr.get("re1", "")},
        {"say": jp(GUESS, fur), "re": jp(P["re2"], fur), "ts": tr.get("guess", ""), "tr": tr.get("re2", "")}]}
    t2 = HTR2.get(lang, {})
    cname = P["um"].replace("えっと…", "").replace("です。", "")
    hero["no"] = {"say": jp(HJ2["no"].format(c=cname), fur), "ts": t2.get("no", ""), "re": jp(HJ2["oh"], fur), "tr": t2.get("oh", "")}
    hero["turns"] = [{"q": jp(HJ2["q" + n], fur), "qt": t2.get("q" + n, ""),
                      "ch": [{"say": jp(c, fur), "ts": (t2.get("c" + n) or ["", "", ""])[i], "re": jp(r, fur), "tr": (t2.get("r" + n) or ["", "", ""])[i]}
                             for i, (c, r) in enumerate(zip(HJ2["c" + n], HJ2["r" + n]))]} for n in ("2", "3")]
    ICONS = ['<path d="M5 6h14a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2h-6l-4 3v-3H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2z"/>',
             '<path d="M9 14 4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 6 6v3"/>',
             '<path d="M4 11 12 4l8 7"/><path d="M6 10v9h12v-9"/><path d="M10 19v-5h4v5"/>']
    real = "\n".join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[i]}</svg><span>{x.format(test=test)}</span></li>' for i, x in enumerate(t["real"]))
    # 12/03 (LP17) "the people are AI" moved from the old cards into the questions (3rd)
    hq, sep = HUMQ[lang]
    ai = EXTRA[lang]["trust"][1]
    qs = list(t["faq"]); qs.insert(2, (hq, e(ai[0] + sep + ai[1] + sep.strip())))
    faq = "\n".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in qs)
    X = EXTRA[lang]
    TICONS = ['<path d="M4 20V9l8-5 8 5v11"/><path d="M9 20v-6h6v6"/>',
              '<rect x="5" y="7" width="14" height="11" rx="3"/><path d="M12 7V4"/><circle cx="9.5" cy="12.5" r="1"/><circle cx="14.5" cy="12.5" r="1"/>',
              '<path d="M12 3 5 6v5c0 4.5 3 8 7 10 4-2 7-5.5 7-10V6z"/>',
              '<path d="M5 7h14"/><path d="M9 7V4h6v3"/><path d="M7 7l1 13h8l1-13"/>']
    # 12/03 (LP17) NT「もっと言うことあるだろ」: the "before you start" cards (company, AI, data, deletion — all in the FAQ and the footer)
    # became the help you get while talking (the store listing v4's list, same words in each language)
    HICONS = ['<path d="M8 4.5h8"/><path d="M5 10h14"/><path d="M5 15h14"/><path d="M12 10v10"/>',
              '<path d="M4 10v4h4l5 4V6L8 10z"/><path d="M16 9a4 4 0 0 1 0 6"/><path d="M18.5 6.5a8 8 0 0 1 0 11"/>',
              '<path d="M5 6h14a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2h-6l-4 3v-3H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2z"/><path d="M8 11.5h8"/>',
              '<path d="M6 19v-4"/><path d="M12 19v-8"/><path d="M18 19V7"/>']
    helpH, helps = HELP[lang]
    trust = "\n".join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true">{HICONS[i]}</svg><b>{e(x)}</b></li>' for i, x in enumerate(helps))
    home_attr = ' data-lang-home' if path == "/" else ""
    ld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": "AUN (阿吽)",
          "operatingSystem": "iOS, Android", "applicationCategory": "EducationalApplication", "url": SITE + path,
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
          "publisher": {"@type": "Organization", "name": "1900 Co., Ltd.", "url": SITE + "/"}}
    # Keep the existing social previews for languages outside this revision.
    og_title = t["h1a"] + (" " if lang in ("en", "vi", "id", "th") else "") + t["h1b"]
    og_desc = t["sub"]
    twitter = ""
    if lang in ("ja", "ko"):
        og_title, og_desc = t["title"], t["desc"]
        ld.update(headline=og_title, description=og_desc)
        twitter = (f'\n<meta name="twitter:title" content="{e(og_title)}">'
                   f'\n<meta name="twitter:description" content="{e(og_desc)}">')
    return f"""<!doctype html>
<!-- 生成ファイル（_tools/build_life_pages.py）。直すのはそちら。アプリのトップ（kaiwa decisions 12/02） -->
<html lang="{hl}" data-fixed-lang="{lang}" data-kind="life"{home_attr}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('consent','default',{{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',region:['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IS','IE','IT','LV','LI','LT','LU','MT','NL','NO','PL','PT','RO','SK','SI','ES','SE','GB','CH']}});
gtag('consent','default',{{analytics_storage:'granted',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'}});
if(/^(localhost|127\\.0\\.0\\.1)$|\\.ts\\.net$/.test(location.hostname)&&!/[?&]track=1/.test(location.search))window['ga-disable-G-T49S0CQFE1']=true;
gtag('js',new Date());gtag('config','G-T49S0CQFE1');
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-T49S0CQFE1"></script>
<script src="/consent.js" defer></script>
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{SITE}{path}">
<meta name="msvalidate.01" content="941136069CAF0E947E641466F88095E9">
{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="阿吽 AUN">
<meta property="og:title" content="{e(og_title)}">
<meta property="og:description" content="{e(og_desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:locale" content="{locale}">
<meta property="og:image" content="{SITE}/og/life-{suf}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">{twitter}
<meta name="theme-color" content="#F6FAFD">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;700;800&display=swap">
<link rel="stylesheet" href="/site.css?v=20261121a">
<link rel="stylesheet" href="/life.css?v={V}">
</head>
<body class="life">
<header id="site-top" class="s-top"></header><script src="/site.js?v=20261229b"></script>

<main>
<section class="hero">
<div class="hero-in">
<div class="hero-txt">
<h1><span class="nw">{e(t["h1a"])}</span><br><span class="nw">{e(t["h1b"])}</span></h1>
{badges("hero")}
</div>
<div class="tryit" id="tryit">
<figure class="scene"><img src="/img/life/bg_izakaya.jpg" alt="" class="bg" width="1000" height="1778"><img src="/img/life/bar_aya.webp" alt="{e(t["shotAlt"]["izakaya"])}" class="who" width="491" height="900"><figcaption><small>{e(t["aya"])}</small><span lang="ja">{jp(ASK, fur)}</span>{TR("ask")}</figcaption></figure>
<p class="hint" id="hint">{e(t["hint"])}</p>
<div class="area" id="area" tabindex="-1"></div><p class="sr" id="sr" lang="ja" aria-live="polite"></p>
<div class="after" id="after" hidden><p class="ah">{e(t["afterA"])}<em>{e(t["afterB"])}</em></p>{badges("tried")}</div>
</div>
</div>
</section>

<section class="learn" id="learn" data-sec="learn">
<div class="learn-in">
{loop}
</div>
{"".join(f'<i class="xsnap" style="--o:{o}"></i>' for o in [0] + [i + .5 for i in range(10)] + [10])}
</section>

{feats}

<section class="faq" id="faq" data-sec="faq">
<div class="faq-in">
<h2>{e(t["faqH"])}</h2>
{faq}
<a class="test-row" href="{test}">{e(X["testRow"])}</a>
</div>
</section>

<section class="end" data-sec="end">
<div class="end-in">
<img class="end-icon" src="/badges/app-icon-512.png" alt="" width="96" height="96">
<h2>{e(t["endH"])}</h2>
{badges("end")}
</div>
</section>
</main>
<div class="site-languages">
  <nav aria-label="Languages">
{language_links}
  </nav>{articles_link}
</div>
<footer id="site-foot" class="s-foot">
  <div class="s-foot-fallback" lang="en">
    <a href="/about.html">About</a>
    <a href="/contact.html">Contact</a>
    <a href="/privacy.html">Privacy</a>
    <a href="/terms.html">Terms</a>
    <a href="/tokushoho.html">Legal</a>
  </div>
</footer>

<script>
// 計測（GA4）：どこまで見たか・何を押したか。区画・段は1回だけ送る。localhost では送らない（head の ga-disable）
(function(){{
var sent={{}};
window.aunEv=function(n,p,once){{if(once){{if(sent[once])return;sent[once]=1}}if(!window.gtag)return;var o={{page:"life",lang:"{lang}"}};for(var k in p)o[k]=p[k];gtag("event",n,o)}};
// 区画の頭が画面の真ん中まで来たら（高さに関係なく効く）。速く飛ばした区画も、下の区画が来たら上から順に送る（どこまで来たか）
var secs=[].slice.call(document.querySelectorAll("[data-sec]"));
if("IntersectionObserver" in window){{var io=new IntersectionObserver(function(es){{es.forEach(function(x){{if(!x.isIntersecting)return;var n=secs.indexOf(x.target);for(var j=0;j<=n;j++){{var s=secs[j].getAttribute("data-sec");aunEv("section_view",{{section:s,seen:j===n?1:0}},"s"+s);io.unobserve(secs[j])}}}})}},{{rootMargin:"0px 0px -50% 0px"}});
secs.forEach(function(x){{io.observe(x)}})}}
document.addEventListener("click",function(e){{var a=e.target.closest("a,summary,button");if(!a)return;
 if(a.tagName==="BUTTON"){{if(a.hasAttribute("data-lang"))aunEv("lang_change",{{to:a.getAttribute("data-lang")}});return}}
 var b=a.closest(".badges");if(b&&a.tagName==="A"){{aunEv("store_click",{{dest:a.classList.contains("st-ios")?"ios":"android",pos:b.getAttribute("data-pos")}});return}}
 if(a.tagName==="SUMMARY"){{var d=a.parentNode;if(!d.open)aunEv("faq_open",{{q:[].indexOf.call(d.parentNode.querySelectorAll("details"),d)+1}});return}}
 if(a.classList.contains("test-row")){{aunEv("test_click",{{}});return}}
 if(a.classList.contains("more")){{aunEv("about_click",{{}});return}}
 if(a.tagName==="A"&&a.closest(".site-languages")){{var L=a.getAttribute("data-lang");if(!L){{aunEv("nav_click",{{to:(a.getAttribute("href")||"").slice(0,80)}});return}}
  if(e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
  if(a.hasAttribute("aria-current")){{e.preventDefault();return}}
  aunEv("lang_change",{{to:L}});
  if(window.AUN_SITE&&AUN_SITE.set){{e.preventDefault();AUN_SITE.set(L,true)}}else{{try{{localStorage.setItem("aun-lang",L)}}catch(_){{}}}}return}}
 if(a.tagName==="A"&&a.closest("#site-top,#site-foot"))aunEv("nav_click",{{to:(a.getAttribute("href")||"").slice(0,80)}})}});
}})();
</script>
<script>
// できること：区画が見えたら順に出す
(function(){{if(!("IntersectionObserver" in window))return;document.documentElement.classList.add("fx");
var io=new IntersectionObserver(function(es){{es.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add("in");io.unobserve(x.target)}}}})}},{{threshold:.25}});
document.querySelectorAll(".feat").forEach(function(x){{io.observe(x)}})}})();
// 学び方：スクロールで1つの画面が10段で変わる（0段目は何のアプリかの一枚）。data-r="a,b" の物は a〜b 段の間だけ見える
(function(){{
var sec=document.getElementById("learn"),sc=document.getElementById("scene");if(!sec||!sc)return;
sec.classList.add("js");var els=sc.querySelectorAll("[data-r]"),N=10,cur=-1,fr=sec.querySelector(".learn-in");
function set(i){{if(i===cur)return;cur=i;sc.setAttribute("data-step",i);
 els.forEach(function(x){{var r=x.getAttribute("data-r").split(","),on=i>=+r[0]&&i<=+r[1];x.classList.toggle("on",on)}});
 if(window.aunEv)for(var j=1;j<=i;j++)aunEv("learn_step",{{step:j,seen:j===i?1:0}},"l"+j);if(i===9&&window.aunEv)aunEv("learn_end",{{}},"le")}}
function hh(){{var t=document.getElementById("site-top");sc.style.setProperty("--hh",(t?t.getBoundingClientRect().bottom:0)+"px")}}
function tick(){{hh();var r=sec.getBoundingClientRect(),h=sec.offsetHeight-fr.offsetHeight,p=Math.min(1,Math.max(0,-r.top/h));document.documentElement.classList.toggle("xsnapon",tch&&-r.top>2&&-r.top<h-2);set(Math.min(N-1,Math.floor(p*N)))}}
// 段ごとに止まるのは指で動かしている時だけ（Codex：マウスをつないだタブレットでホイールが始まりに戻される）
var tch=matchMedia("(hover:none) and (pointer:coarse)").matches;function nt(){{if(tch){{tch=false;tick()}}}}
addEventListener("touchstart",function(){{tch=true}},{{passive:true}});addEventListener("wheel",nt,{{passive:true}});addEventListener("keydown",function(e){{if(/^(Arrow(Up|Down)|Page(Up|Down)|Home|End| )$/.test(e.key))nt()}});
addEventListener("scroll",tick,{{passive:true}});addEventListener("resize",tick);tick();
}})();
</script>
<script>
// 冒頭：アヤの「どこから来たの？」に3つの答えから返す。答えごとに返事が違う。返事のあとに「アプリでは、自分の言葉で話す。」とバッジ
(function(){{
var H={json.dumps(hero, ensure_ascii=False)};
var area=document.getElementById("area");if(!area)return;
var hint=document.getElementById("hint"),after=document.getElementById("after"),sr=document.getElementById("sr");
var still=matchMedia("(prefers-reduced-motion: reduce)").matches,run=0,tm=[];
function wait(ms){{return new Promise(function(ok){{tm.push(setTimeout(ok,still?0:ms))}})}}
function esc(x){{return x.replace(/[&<>"]/g,function(c){{return{{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c]}})}}
function tr(x){{return x?'<span class="tr" lang="'+H.tl+'">'+esc(x)+'</span>':""}}
function el(c,h){{var d=document.createElement("div");d.className=c;d.innerHTML=h;area.appendChild(d);return d}}
function choices(list,fn){{var w=document.createElement("div");w.className="chs";list.forEach(function(c,i){{var b=document.createElement("button");b.type="button";b.className="ch";b.lang="ja";b.innerHTML=c.say+tr(c.ts);b.addEventListener("click",function(e){{w.remove();fn(i,e.detail===0)}});w.appendChild(b)}});area.appendChild(w);return w}}
function say(c,id){{el("m me",'<p lang="ja">'+c.say+tr(c.ts)+'</p>');var d=el("m",'<b aria-hidden="true"></b><p>・・・</p>');
 return wait(700).then(function(){{if(id!==run)return;var p=d.querySelector("p");p.lang="ja";p.innerHTML=c.re+tr(c.tr);var x=p.cloneNode(true);x.querySelectorAll("rt,.tr").forEach(function(n){{n.remove()}});sr.textContent=H.who+": "+x.textContent;return wait(650)}})}}
function ask(q,qt){{var d=el("m",'<b aria-hidden="true"></b><p>・・・</p>');return wait(600).then(function(){{var p=d.querySelector("p");p.lang="ja";p.innerHTML=q+tr(qt);var x=p.cloneNode(true);x.querySelectorAll("rt,.tr").forEach(function(n){{n.remove()}});sr.textContent=H.who+": "+x.textContent}})}}
function turn(k,id,kb){{if(id!==run)return;if(k>=H.turns.length){{after.hidden=false;if(window.aunEv)aunEv("hero_done",{{}},"hd");return}}var T=H.turns[k];
 ask(T.q,T.qt).then(function(){{if(id!==run)return;var w=choices(T.ch,function(i,kb2){{kb=kb2;if(kb)area.focus({{preventScroll:true}});if(window.aunEv)aunEv("hero_play",{{turn:k+2,choice:i}});say(T.ch[i],id).then(function(){{turn(k+1,id,kb)}})}});if(kb){{var b=w.querySelector("button");if(b)b.focus({{preventScroll:true}})}}}})}}
function start(){{run++;tm.forEach(clearTimeout);tm=[];area.innerHTML="";sr.textContent="";hint.hidden=false;after.hidden=true;
 choices(H.ch,function(i,kb){{pick(i,kb)}})}}
function pick(i,kb){{var id=run,c=H.ch[i];if(window.aunEv)aunEv("hero_play",{{turn:1,choice:i}});
 hint.hidden=true;if(kb)area.focus({{preventScroll:true}});
 say(c,id).then(function(){{if(id!==run)return;if(i===2){{var w=choices([H.no],function(j,kb2){{if(window.aunEv)aunEv("hero_play",{{turn:"1b",choice:0}});kb=kb2;if(kb)area.focus({{preventScroll:true}});say(H.no,id).then(function(){{turn(0,id,kb)}})}});if(kb)w.querySelector("button").focus({{preventScroll:true}})}}else turn(0,id,kb)}})}}
start();
}})();
</script>
</body>
</html>
"""


for lang, (path, *_rest) in PAGES.items():
    out = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page(lang), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))

# sitemap: replace the life tops (written as plain entries by build_lang_pages.py) with entries carrying their alternates
sm_path = ROOT / "sitemap.xml"
sm = sm_path.read_text(encoding="utf-8")
mine = {SITE + v[0] for v in PAGES.values()}
alts = "".join(f'<xhtml:link rel="alternate" hreflang="{v[1]}" href="{SITE}{v[0]}"/>' for v in PAGES.values())
alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/"/>'
kept = [u for u in re.findall(r"<url>.*?</url>", sm, flags=re.S) if re.search(r"<loc>(.*?)</loc>", u).group(1) not in mine]
urls = "".join(f"<url><loc>{SITE}{v[0]}</loc>{alts}</url>\n" for v in PAGES.values()) + "".join(u + "\n" for u in kept)
sm_path.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                   'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + "</urlset>\n", encoding="utf-8")
print("wrote sitemap.xml")
