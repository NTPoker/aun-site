#!/usr/bin/env python3
"""The top pages of the app (live in Tokyo, speak Japanese): / (English), /zh/, /zh-tw/, /ja/.

kaiwa decisions 12/02 (LP の作り直し): the form of the old story page (/ja/ until 12/02: the picture, one line,
glowing answers; three numbered cards; the black closing band; the FAQ) with the app's Tokyo life inside.
The speaking test's pages moved to /test/, /zh/test/, /zh-tw/test/ (and /ja/test/), made by build_lang_pages.py.
/ko/ /vi/ /id/ keep the test as their top until those languages get this page.

Run: python3 _tools/build_life_pages.py   (after build_lang_pages.py, which writes the sitemap; this one adds its pages to it)
Japanese lines are written 漢字[かな]: on the pages for learners the kana become furigana; on /ja/ they are dropped.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://aunjapanese.com"
IOS = "https://apps.apple.com/app/id6831656467"
PLAY = "https://play.google.com/store/apps/details?id=com.aunjapanese.app"
V = "20261202a"

PAGES = {   # language -> path, hreflang, locale, badge file suffix
    "en": ("/", "en", "en_US", "en"),
    "zh": ("/zh/", "zh-Hans", "zh_CN", "zh"),
    "zh-TW": ("/zh-tw/", "zh-Hant", "zh_TW", "zh-tw"),
    "ja": ("/ja/", "ja", "ja_JP", "ja"),
}
TEST_TOP = {"en": "/test/", "zh": "/zh/test/", "zh-TW": "/zh-tw/test/", "ja": "/ja/test/"}
OTHER_TOPS = {"ko": "/ko/", "vi": "/vi/", "id": "/id/"}   # still the test: only for the language redirect on /, no hreflang

# The hero: Aya at the izakaya asks where you are from. The place differs by page (a learner reading in that language).
PLACE = {
    "en": {"from": "アメリカから[]来[き]ました。", "um": "えっと…アメリカです。", "re0": "へえ、アメリカ！ どこの町[まち]？", "re1": "アメリカなんだ！ ゆっくりでいいよ。", "re2": "えー、どこだろう…オーストラリア？"},
    "zh": {"from": "上海[シャンハイ]から来[き]ました。", "um": "えっと…上海[シャンハイ]です。", "re0": "へえ、上海[シャンハイ]！ 去年[きょねん]、旅行[りょこう]で行[い]ったよ。", "re1": "上海[シャンハイ]なんだ！ ゆっくりでいいよ。", "re2": "えー、どこだろう…韓国[かんこく]？"},
    "zh-TW": {"from": "台湾[たいわん]から来[き]ました。", "um": "えっと…台湾[たいわん]です。", "re0": "へえ、台湾[たいわん]！ 去年[きょねん]、台北[タイペイ]に行[い]ったよ。", "re1": "台湾[たいわん]なんだ！ ゆっくりでいいよ。", "re2": "えー、どこだろう…韓国[かんこく]？"},
    "ja": {"from": "台湾[たいわん]から来[き]ました。", "um": "えっと…台湾[たいわん]です。", "re0": "へえ、台湾[たいわん]！ 去年[きょねん]、台北[タイペイ]に行[い]ったよ。", "re1": "台湾[たいわん]なんだ！ ゆっくりでいいよ。", "re2": "えー、どこだろう…韓国[かんこく]？"},
}
# Japanese lines shared by every page
JP = {
    "ask": "どこから来[き]たの？", "guess": "当[あ]ててみて！",
    "k1": "仕事[しごと]、何[なに]してるの？", "me1": "ホテルで働[はたら]きます。", "k2": "へえ、ホテルか！ どこの？",
    "k3": "おかえり！ 今日[きょう]もホテル、忙[いそが]しかった？", "me3": "はい、すごく忙[いそが]しかったです。",
    "was": "ホテルで働[はたら]きます。", "now": "ホテルで働[はたら]いています。",
    "end": "週末[しゅうまつ]、どこか行[い]くの？",
}

T = {
"ja": dict(
    title="阿吽 AUN｜東京で暮らして、日本語を話せるようになる。",
    desc="アプリの中の東京のシェアハウスで、住人と毎日日本語で話す。声でも文字でも。言えない時は母語で言ってもいい。話し終わったら、言えなかった所の言い方が分かる。日本語を学ぶ人のためのアプリです。",
    ogTitle="東京で暮らして、日本語を話せるようになる。｜阿吽 AUN", ogDesc="アプリの中のシェアハウスで、住人と毎日日本語で話す。",
    pain="勉強してきたのに、話そうとすると言葉が出てこない。",
    h1a="東京で暮らして、", h1b="日本語を話せるようになる。",
    sub="アプリの中のシェアハウスで、住人と毎日日本語で話す。声でも、文字でも。",
    sceneAlt="居酒屋のカウンター。アヤがビールのジョッキを持って笑っている", aya="アヤ", kenta="ケンタ",
    q="選ぶと、アヤの返事が変わる。", redo="もう一度",
    afterA="アプリでは、", afterB="自分の言葉で話す。",
    whyK="なぜ、話せるようになるのか", whyA="暮らしの中で、", whyB="毎日話すから。",
    lead="教科書の会話は、だれかの会話です。ここでは、住人に自分のことを、自分の日本語で話します。終わったら、言えなかった所の言い方が分かります。",
    s1L="話す", s1A="自分で考えて、", s1B="声で返す。", s1D="台本はありません。あなたの答え方で、相手の返事が変わります。住人は AI が演じます。", mic="話す",
    s2L="次の日も", s2A="住人は、", s2B="あなたを覚えている。", s2D="話したことは、次の会話につながります。同じ家に住む人として、また声をかけてきます。",
    s3L="終わったら", s3A="言えなかった日本語が、", s3B="次の一言になる。", s3D="言えた所には ✓。言いにくかった所には、その場で自然な言い方と、短い理由が出ます。", rv="ふりかえり", next="次はこう言う", why="今の仕事を言う時は「働いています」",
    chip1="言えない時は母語で", chip2="日本語にはふりがな", chip3="迷ったらヒント",
    plK="アプリの中で行ける場所", plA="シェアハウスと居酒屋で、", plB="日本語を話す。", pl1="シェアハウス", pl2="居酒屋",
    endA="あなたなら、", endB="日本語で", endC="どう返す？",
    faqH="よくある質問",
    faq=[("無料で使える？", "いまは無料です。登録なしで始められて、記録を残す時に Apple か Google でログインします。"),
         ("どのレベルから使える？", "初めての人から使えます。日本語の文にはふりがなが付き、日本語で言えない時は母語で言っても話が進みます。迷った時はヒントも出せます。"),
         ("声で話す？ 文字でもいい？", "どちらでも話せます。"),
         ("住人は AI？", "はい。住人は AI が演じます。人の話し相手につながるサービスではありません。"),
         ("話した内容は、どうなる？", "会話は残り、あとで読み返せます。返事を作るために、あなたの文と声を AI の会社（OpenAI、米国）に送ります。くわしくは<a href=\"/privacy.html\">プライバシーポリシー</a>へ。")],
    testK="日本語スピーキングテスト", testT="今の話す力を、日本人に聞いてもらう約10分のテストは<a href=\"{test}\">こちら</a>。",
    appleAlt="App Store からダウンロード", playAlt="Google Play で手に入れよう",
    tr={},
),
"en": dict(
    title="AUN | Live in Tokyo, learn to speak Japanese",
    desc="In the app, you live in a share house in Tokyo and talk with your housemates in Japanese every day, by voice or text. Stuck? Say it in your own language. After each talk, see how to say what you couldn't. An app for Japanese learners.",
    ogTitle="Live in Tokyo, learn to speak Japanese | AUN", ogDesc="Talk with your housemates in Japanese every day, in a share house in the app.",
    pain="You've studied, but when you try to speak, the words won't come.",
    h1a="Live in Tokyo,", h1b="learn to speak Japanese.",
    sub="In the app's share house, talk with your housemates in Japanese every day. By voice or text.",
    sceneAlt="An izakaya counter. Aya is smiling, holding a mug of beer", aya="Aya", kenta="Kenta",
    q="Pick one. Aya's reply changes.", redo="Again",
    afterA="In the app, ", afterB="you say it in your own words.",
    whyK="Why you'll learn to speak", whyA="You talk every day,", whyB="as part of daily life.",
    lead="Textbook dialogues are someone else's conversation. Here you tell your housemates about yourself, in your own Japanese. After each talk, you see how to say what you couldn't.",
    s1L="Talk", s1A="Think for yourself,", s1B="answer out loud.", s1D="There's no script. How you answer changes what they say. The housemates are played by AI.", mic="Speak",
    s2L="The next day", s2A="Your housemates", s2B="remember you.", s2D="Your housemates remember what you've told them and bring it up in later conversations.",
    s3L="Afterwards", s3A="What you couldn't say", s3B="becomes your next line.", s3D="What you said well gets a ✓. If you struggled with a phrase, you'll see a natural way to say it and a short reason.", rv="Look back", next="Next time, say", why="For the job you have now, use 働いています.",
    chip1="Stuck? Say it in your language", chip2="Furigana on the Japanese", chip3="Hints when you need them",
    plK="Places in the app", plA="Speak Japanese at the", plB="share house and the izakaya.", pl1="Share house", pl2="Izakaya",
    endA="What would you", endB="say back", endC="in Japanese?",
    faqH="FAQ",
    faq=[("Is it free?", "It's free for now. You can start without signing up, and log in with Apple or Google to keep your records."),
         ("What level do I need?", "You can start as a beginner. Japanese lines have furigana, and if you can't say something in Japanese, you can say it in your own language and the talk goes on. Hints are there when you're stuck."),
         ("Do I speak, or can I type?", "Either one."),
         ("Are the housemates AI?", "Yes. The housemates are played by AI. It doesn't connect you with real people."),
         ("What happens to what I say?", "Your conversations are saved so you can read them again. To make the replies, what you say and write is sent to an AI company (OpenAI, United States). See the <a href=\"/privacy.html\">Privacy Policy</a>.")],
    testK="Japanese speaking test", testT="Want a Japanese listener to hear how you speak now? Take the 10-minute test <a href=\"{test}\">here</a>.",
    appleAlt="Download on the App Store", playAlt="Get it on Google Play",
    tr={"ask": "Where are you from?", "from": "I'm from the US.", "um": "Um... the US.", "guess": "Guess!",
        "re0": "Oh, the US! Which city?", "re1": "The US! Take your time.", "re2": "Hmm, where... Australia?",
        "k1": "What do you do for work?", "me1": "I work at a hotel.", "k2": "Oh, a hotel! Which one?",
        "k3": "Welcome home! Was the hotel busy again today?", "me3": "Yes, it was really busy.", "end": "Going anywhere this weekend?"},
),
"zh": dict(
    title="阿吽 AUN｜在东京生活，学会说日语",
    desc="在应用中的东京合租房里生活，每天用日语和室友聊天。可以说，也可以打字。说不出来时，用母语说也可以。聊完后，你会知道没说出来的地方该怎么说。为学日语的人做的应用。",
    ogTitle="在东京生活，学会说日语｜阿吽 AUN", ogDesc="在应用里的合租房，每天用日语和室友聊天。",
    pain="学了很久，一开口还是说不出来。",
    h1a="在东京生活，", h1b="学会说日语。",
    sub="在应用里的合租房，每天用日语和室友聊天。可以说，也可以打字。",
    sceneAlt="居酒屋的吧台。Aya 拿着啤酒杯在笑", aya="Aya", kenta="Kenta",
    q="选一个，Aya 的回答会不一样。", redo="再来一次",
    afterA="在应用里，", afterB="用你自己的话说。",
    whyK="为什么能学会说", whyA="因为在生活里，", whyB="每天都在说。",
    lead="课本里的对话，是别人的对话。在这里，你用自己的日语，和室友聊你自己的事。聊完后，你会知道没说出来的地方该怎么说。",
    s1L="说", s1A="自己想，", s1B="开口回答。", s1D="没有剧本。你怎么回答，对方的反应就会不同。室友由 AI 扮演。", mic="说话",
    s2L="第二天", s2A="室友", s2B="记得你。", s2D="室友会记住你聊过的事，下次见面时还会接着聊。",
    s3L="聊完后", s3A="没说出来的日语，", s3B="变成你的下一句。", s3D="说对的地方打 ✓。说得不顺的地方，会给出自然的说法和简短的理由。", rv="回顾", next="下次这样说", why="说现在的工作时用「働いています」",
    chip1="说不出来就用母语", chip2="日语带假名注音", chip3="卡住时有提示",
    plK="应用里能去的地方", plA="在合租房和居酒屋，", plB="说日语。", pl1="合租房", pl2="居酒屋",
    endA="如果是你，", endB="会用日语", endC="怎么回答？",
    faqH="常见问题",
    faq=[("免费吗？", "目前免费。不用注册就能开始，想保存记录时用 Apple 或 Google 登录。"),
         ("需要什么水平？", "零基础也能开始。日语句子带假名注音，说不出日语时用母语说，对话也能继续。卡住时还可以看提示。"),
         ("要开口说吗？可以打字吗？", "说和打字都可以。"),
         ("室友是 AI 吗？", "是的。室友由 AI 扮演，不会把你连到真人。"),
         ("我说的内容会怎样？", "对话会保存，之后可以再看。为了生成回答，你说的话和写的字会发送给 AI 公司（OpenAI，美国）。详见<a href=\"/privacy.html\">隐私政策</a>。")],
    testK="日语口语测试", testT="想让日本人听听你现在的口语？约10分钟的测试在<a href=\"{test}\">这里</a>。",
    appleAlt="在 App Store 下载", playAlt="在 Google Play 获取",
    tr={"ask": "你从哪里来？", "from": "我从上海来。", "um": "嗯……上海。", "guess": "你猜！",
        "re0": "哇，上海！我去年去那里旅游过。", "re1": "上海啊！慢慢说就好。", "re2": "嗯，哪里呢……韩国？",
        "k1": "你做什么工作？", "me1": "我在酒店工作。", "k2": "哦，酒店！哪一家？",
        "k3": "回来啦！今天酒店也很忙吗？", "me3": "是的，非常忙。", "end": "周末要去哪儿吗？"},
),
"zh-TW": dict(
    title="阿吽 AUN｜在東京生活，學會說日文",
    desc="在 App 裡東京的分租公寓生活，每天用日文和室友聊天。可以用說的，也可以打字。說不出來時，用母語說也可以。聊完後，你會知道沒說出來的地方該怎麼說。為學日文的人做的 App。",
    ogTitle="在東京生活，學會說日文｜阿吽 AUN", ogDesc="在 App 裡的分租公寓，每天用日文和室友聊天。",
    pain="學了很久，一開口還是說不出來。",
    h1a="在東京生活，", h1b="學會說日文。",
    sub="在 App 裡的分租公寓，每天用日文和室友聊天。可以用說的，也可以打字。",
    sceneAlt="居酒屋的吧檯。Aya 拿著啤酒杯在笑", aya="Aya", kenta="Kenta",
    q="選一個，Aya 的回答會不一樣。", redo="再一次",
    afterA="在 App 裡，", afterB="用你自己的話說。",
    whyK="為什麼能學會說", whyA="因為在生活裡，", whyB="每天都在說。",
    lead="課本裡的對話，是別人的對話。在這裡，你用自己的日文，和室友聊你自己的事。聊完後，你會知道沒說出來的地方該怎麼說。",
    s1L="說", s1A="自己想，", s1B="開口回答。", s1D="沒有劇本。你怎麼回答，對方的反應就會不同。室友由 AI 扮演。", mic="說話",
    s2L="第二天", s2A="室友", s2B="記得你。", s2D="室友會記得你聊過的事，下次見面時還會接著聊。",
    s3L="聊完後", s3A="沒說出來的日文，", s3B="變成你的下一句。", s3D="說對的地方打 ✓。說得不順的地方，會給出自然的說法和簡短的理由。", rv="回顧", next="下次這樣說", why="說現在的工作時用「働いています」",
    chip1="說不出來就用母語", chip2="日文附假名注音", chip3="卡住時有提示",
    plK="App 裡能去的地方", plA="在分租公寓和居酒屋，", plB="說日文。", pl1="分租公寓", pl2="居酒屋",
    endA="如果是你，", endB="會用日文", endC="怎麼回答？",
    faqH="常見問題",
    faq=[("免費嗎？", "目前免費。不用註冊就能開始，想保存紀錄時用 Apple 或 Google 登入。"),
         ("需要什麼程度？", "零基礎也能開始。日文句子附假名注音，說不出日文時用母語說，對話也能繼續。卡住時還可以看提示。"),
         ("要開口說嗎？可以打字嗎？", "用說的、打字都可以。"),
         ("室友是 AI 嗎？", "是的。室友由 AI 扮演，不會幫你連到真人。"),
         ("我說的內容會怎樣？", "對話會保存，之後可以再看。為了產生回答，你說的話和寫的字會傳送給 AI 公司（OpenAI，美國）。詳見<a href=\"/privacy.html\">隱私權政策</a>。")],
    testK="日文口說測驗", testT="想讓日本人聽聽你現在的口說？約10分鐘的測驗在<a href=\"{test}\">這裡</a>。",
    appleAlt="在 App Store 下載", playAlt="在 Google Play 取得",
    tr={"ask": "你從哪裡來？", "from": "我從台灣來。", "um": "嗯……台灣。", "guess": "你猜！",
        "re0": "哇，台灣！我去年去過台北。", "re1": "台灣啊！慢慢說就好。", "re2": "嗯，哪裡呢……韓國？",
        "k1": "你做什麼工作？", "me1": "我在飯店工作。", "k2": "喔，飯店！哪一家？",
        "k3": "回來啦！今天飯店也很忙嗎？", "me3": "對，非常忙。", "end": "週末要去哪裡嗎？"},
),
}


def jp(s: str, furigana: bool) -> str:
    """漢字[かな] -> <ruby> (learners) or plain (the Japanese page). 'アメリカから[]' marks nothing."""
    s = html.escape(s, quote=False).replace("[]", "")
    if furigana:
        return re.sub(r"([一-龯々ァ-ヶー]+)\[([^\]]+)\]", r"<ruby>\1<rt>\2</rt></ruby>", s)
    return re.sub(r"\[[^\]]*\]", "", s)


def page(lang: str) -> str:
    t = T[lang]
    path, hreflang, locale, bsuf = PAGES[lang]
    fur = lang != "ja"
    lines = {**JP, **PLACE[lang]}
    J = lambda k: jp(lines[k], fur)
    tr = t["tr"]
    TL = {"en": "en", "zh": "zh-Hans", "zh-TW": "zh-Hant"}.get(lang, "ja")
    TR = lambda k: (f'<span class="tr" lang="{TL}">{html.escape(tr[k])}</span>' if k in tr else "")
    e = lambda s: html.escape(s, quote=True)
    test = TEST_TOP[lang]
    alts = "\n".join(f'<link rel="alternate" hreflang="{v[1]}" href="{SITE}{v[0]}" data-lang="{k}">' for k, v in PAGES.items())
    alts += "\n" + "\n".join(f'<link rel="alternate" href="{SITE}{p}" data-lang="{k}">' for k, p in OTHER_TOPS.items())
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}/">'
    def badges(pos: str) -> str:
        ref = f"utm_source%3Daun_site%26utm_medium%3Dlp%26utm_campaign%3D{pos}_{bsuf}"
        return (f'<div class="badges" data-pos="{pos}"><a class="st-ios" href="{IOS}" target="_blank" rel="noopener"><img class="apple" src="/badges/appstore-{bsuf}.svg" alt="{e(t["appleAlt"])}"></a>'
                f'<a class="st-android" href="{PLAY}&amp;referrer={ref}" target="_blank" rel="noopener"><img class="play" src="/badges/play-{bsuf}.png" alt="{e(t["playAlt"])}"></a></div>')
    hero = {"face": "/img/life/bar_aya.webp", "who": t["aya"], "tl": TL,
            "ch": [{"say": J("from"), "re": J("re0"), "tsay": tr.get("from", ""), "tre": tr.get("re0", "")},
                   {"say": J("um"), "re": J("re1"), "tsay": tr.get("um", ""), "tre": tr.get("re1", "")},
                   {"say": jp(JP["guess"], fur), "re": J("re2"), "tsay": tr.get("guess", ""), "tre": tr.get("re2", "")}]}
    faq = "\n".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in t["faq"])
    home_attr = ' data-lang-home' if path == "/" else ""
    return f"""<!doctype html>
<!-- 生成ファイル（_tools/build_life_pages.py）。直すのはそちら。アプリの東京の暮らしのトップ（kaiwa decisions 12/02） -->
<html lang="{'zh-Hans' if lang == 'zh' else 'zh-Hant' if lang == 'zh-TW' else lang}" data-fixed-lang="{lang}" data-kind="life"{home_attr}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('consent','default',{{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',region:['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IS','IE','IT','LV','LI','LT','LU','MT','NL','NO','PL','PT','RO','SK','SI','ES','SE','GB','CH']}});
gtag('consent','default',{{analytics_storage:'granted',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'}});
if(/^(localhost|127\\.0\\.0\\.1)$/.test(location.hostname)&&!/[?&]track=1/.test(location.search))window['ga-disable-G-T49S0CQFE1']=true;
gtag('js',new Date());gtag('config','G-T49S0CQFE1');
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-T49S0CQFE1"></script>
<script src="/consent.js" defer></script>
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{SITE}{path}">
{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="阿吽 AUN">
<meta property="og:title" content="{e(t["ogTitle"])}">
<meta property="og:description" content="{e(t["ogDesc"])}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:locale" content="{locale}">
<meta property="og:image" content="{SITE}/og/life-{bsuf}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#121212">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"MobileApplication","name":"AUN (阿吽)","operatingSystem":"iOS, Android","applicationCategory":"EducationalApplication","inLanguage":"ja","url":"{SITE}{path}","offers":{{"@type":"Offer","price":"0","priceCurrency":"USD"}},"publisher":{{"@type":"Organization","name":"1900 Co., Ltd.","url":"{SITE}/"}}}}</script>
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;700;800&family=Zen+Old+Mincho:wght@700;900&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap">
<script>if(!matchMedia("(prefers-reduced-motion: reduce)").matches&&"IntersectionObserver" in window)document.documentElement.classList.add("mo")</script>
<link rel="stylesheet" href="/lp.css?v=20261122a">
<link rel="stylesheet" href="/site.css?v=20261121a">
<link rel="stylesheet" href="/life.css?v={V}">
</head>
<body class="lp">
<header id="site-top" class="s-top"></header><script src="/site.js?v={V}"></script>

<main>
<section class="hp" aria-label="{e(t['sceneAlt'])}">
<div class="hp-in">
<div class="hp-txt">
<p class="hp-pain">{e(t["pain"])}</p>
<h1 class="hp-h"><span class="nw">{e(t["h1a"])}</span><br><span class="nw"><em>{e(t["h1b"])}</em></span></h1>
<p class="hp-sub">{e(t["sub"])}</p>
{badges("hero")}
</div>
<div class="hp-play" id="hp-play">
<figure class="hp-scene"><img src="/img/life/bg_izakaya.jpg" alt="" class="hp-bg" width="1000" height="1778"><img src="/img/life/bar_aya.webp" alt="{e(t['sceneAlt'])}" class="hp-who" width="491" height="900"><figcaption><p lang="ja">{J("ask")}{TR("ask")}</p></figcaption></figure>
<button type="button" class="hp-redo" id="hp-redo" aria-label="{e(t['redo'])}" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5V2L7 6l5 4V7a5 5 0 1 1-5 5H5a7 7 0 1 0 7-7z" fill="currentColor"/></svg></button>
<p class="hp-q" id="hp-q">{e(t["q"])}</p>
<div class="hp-area" id="hp-area" tabindex="-1"></div><p class="hp-sr" id="hp-sr" aria-live="polite"></p>
<div class="hp-after" id="hp-after" hidden><p class="hp-ah">{e(t["afterA"])}<em>{e(t["afterB"])}</em></p>{badges("tried")}</div>
</div>
</div>
</section>

<section class="lp-sec lp-method">
<div class="lp-in">
<p class="lp-kick lp-mk">{e(t["whyK"])}</p>
<h2 class="lp-cap lp-mh" data-a><span class="nw">{e(t["whyA"])}</span><br><span class="nw"><em>{e(t["whyB"])}</em></span></h2>
<p class="mlead">{e(t["lead"])}</p>
<div class="lp-steps">
<article class="lp-step">
<div class="lp-st"><p class="lp-sl"><b>1</b><span>{e(t["s1L"])}</span></p><h3><span class="nw">{e(t["s1A"])}</span><br><em>{e(t["s1B"])}</em></h3><p class="lp-sd">{e(t["s1D"])}</p></div>
<div class="lp-sv pz" data-a><div class="ph" aria-hidden="true"><div class="scr"><p class="st-who"><img src="/img/life/home_kenta.webp" alt="">{e(t["kenta"])}</p><p class="st-b" lang="ja">{J("k1")}{TR("k1")}</p><p class="st-me" lang="ja">ホテルで<s>{jp("働[はたら]きます", fur)}</s>。{TR("me1")}</p><p class="st-who"><img src="/img/life/home_kenta.webp" alt="">{e(t["kenta"])}</p><p class="st-b" lang="ja">{J("k2")}{TR("k2")}</p><p class="st-mic"><i></i>{e(t["mic"])}</p></div></div></div>
</article>
<article class="lp-step">
<div class="lp-st"><p class="lp-sl"><b>2</b><span>{e(t["s2L"])}</span></p><h3><span class="nw">{e(t["s2A"])}</span><br><em>{e(t["s2B"])}</em></h3><p class="lp-sd">{e(t["s2D"])}</p></div>
<div class="lp-sv pz" data-a><div class="ph" aria-hidden="true"><div class="scr"><p class="st-who"><img src="/img/life/home_kenta.webp" alt="">{e(t["kenta"])}</p><p class="st-b" lang="ja">{J("k3")}{TR("k3")}</p><p class="st-me" lang="ja">{J("me3")}{TR("me3")}</p></div></div></div>
</article>
<article class="lp-step me">
<div class="lp-st"><p class="lp-sl"><b>3</b><span>{e(t["s3L"])}</span></p><h3><span class="nw">{e(t["s3A"])}</span><br><em>{e(t["s3B"])}</em></h3><p class="lp-sd">{e(t["s3D"])}</p></div>
<div class="lp-sv pz" data-a><div class="ph" aria-hidden="true"><div class="scr"><p class="st-h">{e(t["rv"])}</p><div class="st-card ok"><p lang="ja">✓ {J("from")}</p></div><div class="st-card"><p class="q" lang="ja">{e(t["kenta"])}「{J("k1")}」</p><p class="was" lang="ja">ホテルで<s>{jp("働[はたら]きます", fur)}</s>。</p><span class="k">{e(t["next"])}</span><p class="now" lang="ja">{J("now")}</p><p class="pt">{e(t["why"])}</p></div></div></div></div>
</article>
</div>
<ul class="sp"><li>{e(t["chip1"])}</li><li>{e(t["chip2"])}</li><li>{e(t["chip3"])}</li></ul>
</div>
</section>

<section class="lp-sec sr">
<div class="lp-in">
<p class="lp-kick">{e(t["plK"])}</p>
<h2 class="lp-cap" data-a><span class="nw">{e(t["plA"])}</span><br><span class="nw"><em>{e(t["plB"])}</em></span></h2>
<ul class="pl">
<li><img src="/img/life/home_tokyo.jpg" alt="" width="506" height="900" loading="lazy"><b>{e(t["pl1"])}</b></li>
<li><img src="/img/life/izakaya_cover.jpg" alt="" width="600" height="900" loading="lazy"><b>{e(t["pl2"])}</b></li>
</ul>
</div>
</section>

<section class="lp-sec lp-end" id="start">
<div class="lp-in">
<p class="eq"><img src="/img/life/home_kenta.webp" alt="" width="160" height="160"><span><small>{e(t["kenta"])}</small><b lang="ja">{J("end")}</b>{TR("end")}</span></p>
<h2 class="lp-cap" data-a><span class="nw">{e(t["endA"])}</span><br><span class="nw">{e(t["endB"])}<em>{e(t["endC"])}</em></span></h2>
{badges("end")}
</div>
</section>

<section class="lp-sec lp-more">
<div class="lp-in">
<div class="lp-faq" id="faq">
<h2>{e(t["faqH"])}</h2>
{faq}
</div>
<p class="lp-test"><b>{e(t["testK"])}</b><br>{t["testT"].format(test=test)}</p>
</div>
</section>
</main>
<footer id="site-foot" class="s-foot"></footer>

<script>
(function(){{var h=document.documentElement;if(!h.classList.contains("mo"))return;var els=[].slice.call(document.querySelectorAll("[data-a]")),fired=false;
function showAll(){{els.forEach(function(e){{e.classList.add("on")}})}}
function start(){{var io=new IntersectionObserver(function(es){{fired=true;es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add("on");io.unobserve(e.target)}}}})}},{{threshold:.2,rootMargin:"0px 0px -6% 0px"}});els.forEach(function(e){{io.observe(e)}});setTimeout(function(){{if(!fired)showAll()}},1500)}}
if(h.classList.contains("s-intro-on")){{var mo=new MutationObserver(function(){{if(!h.classList.contains("s-intro-on")){{mo.disconnect();start()}}}});mo.observe(h,{{attributes:true,attributeFilter:["class"]}});setTimeout(function(){{mo.disconnect();start()}},4000)}}else start();
}})();
</script>
<script>
// 冒頭：アヤの「どこから来たの？」に、3つの答えから返す。答えでアヤの返事が変わる。返事の後に「アプリでは、自分の言葉で話す。」とストアのバッジ
(function(){{
var H={json.dumps(hero, ensure_ascii=False)};
var area=document.getElementById("hp-area");if(!area)return;
var sr=document.getElementById("hp-sr"),q=document.getElementById("hp-q"),redo=document.getElementById("hp-redo"),after=document.getElementById("hp-after"),play=document.getElementById("hp-play");
var still=matchMedia("(prefers-reduced-motion: reduce)").matches,run=0,timers=[];
function wait(ms){{return new Promise(function(ok){{timers.push(setTimeout(ok,still?0:ms))}})}}
function tr(t){{return t?'<span class="tr" lang="'+H.tl+'">'+t.replace(/[&<>"]/g,function(c){{return{{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}}[c]}})+'</span>':""}}
function el(cls,html){{var d=document.createElement("div");d.className=cls;d.innerHTML=html;area.appendChild(d);return d}}
function start(){{run++;timers.forEach(clearTimeout);timers=[];area.innerHTML="";sr.textContent="";q.hidden=false;redo.hidden=true;after.hidden=true;play.appendChild(redo);
 H.ch.forEach(function(c,i){{var b=document.createElement("button");b.type="button";b.className="hp-ch";b.lang="ja";b.innerHTML=c.say+tr(c.tsay);b.addEventListener("click",function(e){{pick(i,e.detail===0)}});area.appendChild(b)}})}}
function pick(i,kb){{var id=run,c=H.ch[i];if(window.gtag)gtag("event","hero_play",{{page:"life",choice:i}});
 area.innerHTML="";q.hidden=true;if(kb)area.focus({{preventScroll:true}});el("hp-m me",'<p lang="ja">'+c.say+tr(c.tsay)+'</p>');
 var d=el("hp-m",'<b aria-hidden="true"></b><p>・・・</p>');
 wait(800).then(function(){{if(id!==run)return;var p=d.querySelector("p");p.lang="ja";p.innerHTML=c.re+tr(c.tre);var x=p.cloneNode(true);x.querySelectorAll("rt,.tr").forEach(function(n){{n.remove()}});sr.innerHTML=H.who+': <span lang="ja">'+x.textContent+'</span>'+(c.tre?' <span lang="'+H.tl+'">'+c.tre.replace(/[&<>"]/g,"")+'</span>':"");return wait(500)}})
  .then(function(){{if(id!==run)return;area.appendChild(redo);redo.hidden=false;after.hidden=false}})}}
redo.addEventListener("click",function(){{start();var b=area.querySelector("button");if(b)b.focus({{preventScroll:true}})}});
start();
}})();
</script>
<script>
// ストアのバッジ：どこで押されたか（GA4）
document.addEventListener("click",function(e){{var a=e.target.closest(".badges a");if(!a||!window.gtag)return;var b=a.closest(".badges");gtag("event","store_click",{{page:"life",lang:"{lang}",dest:a.classList.contains("st-ios")?"ios":"android",pos:b?b.getAttribute("data-pos"):"other"}})}});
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
