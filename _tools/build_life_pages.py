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
V = "20261202c"

PAGES = {   # language -> path, hreflang, locale, badge/shot suffix, html lang, test page
    "en": ("/", "en", "en_US", "en", "en", "/test/"),
    "zh": ("/zh/", "zh-Hans", "zh_CN", "zh", "zh-Hans", "/zh/test/"),
    "zh-TW": ("/zh-tw/", "zh-Hant", "zh_TW", "zh-tw", "zh-Hant", "/zh-tw/test/"),
    "ja": ("/ja/", "ja", "ja_JP", "ja", "ja", "/ja/test/"),
}
OTHER_TOPS = {"ko": "/ko/", "vi": "/vi/", "id": "/id/"}   # still the test: only for the language redirect on /, no hreflang

T = {
"ja": dict(
    title="阿吽 AUN｜話すほど、話せる。東京で AI と日本語を話すアプリ",
    desc="東京のシェアハウスと居酒屋で、AI の住人と毎日日本語で話すアプリ。言えない所は母語で言えて、ふりかえってその場で言い直せる。東京の日本人がつくっています。",
    h1a="話すほど、", h1b="話せる。", sub="東京の家と居酒屋で、AI と日本語で話そう。",
    loopK="なぜ、話すほど話せる？", loopH="言えなかった所を、その場で言い直すから。",
    loop=[("talk", "話す", "声でも、文字でも。"),
          ("own", "詰まっても、母語で大丈夫", "自然な日本語にして返します。"),
          ("review", "ふりかえって、言い直す", "伝わった所と、自然な言い方が分かる。")],
    barH="居酒屋では、知らない人とも。", barP="隣の席のアヤは、秋葉原のメイドカフェで働いている。仕事の話も聞ける。", barLine="どこから来たの？",
    homeH="住人は、あなたを覚えている。", homeP="会った人から、メッセージも届く。",
    realK="東京の日本人がつくっています", realH="リアルな東京で、リアルな会話。",
    real=["教科書じゃない、東京の言い方", "言ったことに、本気で返す", "本当にありそうな、東京の暮らし"],
    hint="アヤに返してみよう", afterA="アプリでは、", afterB="自分の言葉で話す。", redo="もう一度",
    shotAlt={"talk": "アヤとの会話の画面", "own": "母語で言った文が日本語になる画面", "review": "会話のふりかえりの画面", "home": "家で同居人のケンタが話しかける画面", "izakaya": "居酒屋で隣のアヤが話しかける画面"},
    aya="アヤ", endH="東京の部屋、用意してあります。",
    faqH="よくある質問",
    faq=[("無料で使える？", "無料です。1日に話せる量には上限があります。"),
         ("どのレベルから使える？", "初めてでも使えます。漢字にはふりがな、言えない時は母語で。始める時にレベルを選べます。"),
         ("話した内容は、どうなる？", "返事を作るために、AI の会社（OpenAI、米国）に送ります。くわしくは<a href=\"/privacy.html\">プライバシーポリシー</a>へ。")],
    appleAlt="App Store からダウンロード", playAlt="Google Play で手に入れよう",
),
"en": dict(
    title="AUN | Talk more. Speak better. Japanese with AI characters in Tokyo",
    desc="An app where you speak Japanese every day with AI housemates in a Tokyo share house and the izakaya next door. Say it in your own language when you're stuck, look back, and say it again. Made in Tokyo by native Japanese speakers.",
    h1a="Talk more.", h1b="Speak better.", sub="Speak Japanese with AI characters in a Tokyo share house and izakaya.",
    loopK="Why talking works", loopH="You fix what you couldn't say, right away.",
    loop=[("talk", "Talk", "By voice or by typing."),
          ("own", "Stuck? Your language is fine", "Get it back in natural Japanese."),
          ("review", "Look back, say it again", "See what you got across and how to say it more naturally.")],
    barH="Meet someone new at the izakaya.", barP="Aya, on the next stool, works at a maid cafe in Akihabara. Ask her about her job.", barLine="Where are you from?",
    homeH="Your housemates remember you.", homeP="People you meet send you messages, too.",
    realK="Made by native speakers in Tokyo", realH="Real Tokyo. Real conversations.",
    real=["How Tokyo really talks", "Real replies to what you say", "Everyday Tokyo life and work"],
    hint="Answer Aya", afterA="In the app, ", afterB="you answer in your own words.", redo="Again",
    shotAlt={"talk": "A conversation with Aya", "own": "A line said in English turned into Japanese", "review": "Looking back at a conversation", "home": "Housemate Kenta talking to you at home", "izakaya": "Aya talking to you at the izakaya"},
    aya="Aya", endH="Your room in Tokyo is ready.",
    faqH="FAQ",
    faq=[("Is it free?", "Yes. There's a daily limit on how much you can talk."),
         ("What level do I need?", "Beginners welcome. Furigana over kanji, your own language when you're stuck, and you choose your level when you start."),
         ("What happens to what I say?", "To make the replies, it's sent to an AI company (OpenAI, United States). See the <a href=\"/privacy.html\">Privacy Policy</a>.")],
    appleAlt="Download on the App Store", playAlt="Get it on Google Play",
),
"zh": dict(
    title="阿吽 AUN｜越说，越会说。在东京和 AI 说日语",
    desc="在东京的合租房和附近的居酒屋，每天和 AI 室友用日语聊天的应用。说不出来时可以用母语，回顾后当场再说一遍。由在东京的日本人制作。",
    h1a="越说，", h1b="越会说。", sub="在东京的家和居酒屋，和 AI 用日语聊天。",
    loopK="为什么越说越会说？", loopH="说不出的地方，当场改、马上再说。",
    loop=[("talk", "开口说", "可以说，也可以打字。"),
          ("own", "卡住了？用母语也没关系", "把你想说的话转成自然的日语。"),
          ("review", "回顾，再说一遍", "了解哪些意思表达清楚了，以及怎样说更自然。")],
    barH="在居酒屋，也能和陌生人聊。", barP="坐在旁边的 Aya 在秋叶原的女仆咖啡店工作。可以听她聊聊工作。", barLine="你从哪里来？",
    homeH="室友会记得你。", homeP="认识的人还会给你发消息。",
    realK="由东京的日本人制作", realH="真实的东京，真实的对话。",
    real=["东京日常的自然说法", "对你说的话认真回应", "以东京的日常生活和工作为背景"],
    hint="回答 Aya", afterA="在应用里，", afterB="用你自己的话说。", redo="再来一次",
    shotAlt={"talk": "和 Aya 聊天的画面", "own": "用母语说的话变成日语的画面", "review": "回顾对话的画面", "home": "室友 Kenta 在家和你说话的画面", "izakaya": "在居酒屋 Aya 和你搭话的画面"},
    aya="Aya", endH="东京的房间，已经为你准备好了。",
    faqH="常见问题",
    faq=[("免费吗？", "免费。每天能聊的量有上限。"),
         ("需要什么水平？", "零基础也可以。汉字带假名注音，说不出来时可以用母语，开始时可以选择难度。"),
         ("我说的内容会怎样？", "为了生成回答，会发送给 AI 公司（OpenAI，美国）。详见<a href=\"/privacy.html\">隐私政策</a>。")],
    appleAlt="在 App Store 下载", playAlt="在 Google Play 获取",
),
"zh-TW": dict(
    title="阿吽 AUN｜越說，越會說。在東京和 AI 說日文",
    desc="在東京的分租公寓和附近的居酒屋，每天和 AI 室友用日文聊天的 App。說不出來時可以用母語，回顧後當場再說一次。由在東京的日本人製作。",
    h1a="越說，", h1b="越會說。", sub="在東京的家和居酒屋，和 AI 用日文聊天。",
    loopK="為什麼越說越會說？", loopH="說不出的地方，當場改、馬上再說。",
    loop=[("talk", "開口說", "可以用說的，也可以打字。"),
          ("own", "卡住了？用母語也沒關係", "把你想說的話轉成自然的日文。"),
          ("review", "回顧，再說一次", "了解哪些意思表達清楚了，以及怎麼說更自然。")],
    barH="在居酒屋，也能和陌生人聊。", barP="坐在旁邊的 Aya 在秋葉原的女僕咖啡廳工作。可以聽她聊聊工作。", barLine="你從哪裡來？",
    homeH="室友會記得你。", homeP="認識的人還會傳訊息給你。",
    realK="由東京的日本人製作", realH="真實的東京，真實的對話。",
    real=["東京日常的自然說法", "對你說的話認真回應", "以東京的日常生活和工作為背景"],
    hint="回答 Aya", afterA="在 App 裡，", afterB="用你自己的話說。", redo="再一次",
    shotAlt={"talk": "和 Aya 聊天的畫面", "own": "用母語說的話變成日文的畫面", "review": "回顧對話的畫面", "home": "室友 Kenta 在家和你說話的畫面", "izakaya": "在居酒屋 Aya 和你搭話的畫面"},
    aya="Aya", endH="東京的房間，已經為你準備好了。",
    faqH="常見問題",
    faq=[("免費嗎？", "免費。每天能聊的量有上限。"),
         ("需要什麼程度？", "零基礎也可以。漢字附假名注音，說不出來時可以用母語，開始時可以選擇難度。"),
         ("我說的內容會怎樣？", "為了產生回答，會傳送給 AI 公司（OpenAI，美國）。詳見<a href=\"/privacy.html\">隱私權政策</a>。")],
    appleAlt="在 App Store 下載", playAlt="在 Google Play 取得",
),
}


# The hero: Aya at the izakaya asks where you are from; three answers, each gets its own reply (decisions 12/02).
# Japanese lines are written 漢字[かな]: on the learners' pages the kana become furigana; on /ja/ they are dropped.
PLACE = {
    "en": {"from": "アメリカから[]来[き]ました。", "um": "えっと…アメリカです。", "re0": "へえ、アメリカ！ どこの町[まち]？", "re1": "アメリカなんだ！ ゆっくりでいいよ。", "re2": "えー、どこだろう…オーストラリア？"},
    "zh": {"from": "上海[シャンハイ]から来[き]ました。", "um": "えっと…上海[シャンハイ]です。", "re0": "へえ、上海[シャンハイ]！ 去年[きょねん]、旅行[りょこう]で行[い]ったよ。", "re1": "上海[シャンハイ]なんだ！ ゆっくりでいいよ。", "re2": "えー、どこだろう…韓国[かんこく]？"},
    "zh-TW": {"from": "台湾[たいわん]から来[き]ました。", "um": "えっと…台湾[たいわん]です。", "re0": "へえ、台湾[たいわん]！ 去年[きょねん]、台北[タイペイ]に行[い]ったよ。", "re1": "台湾[たいわん]なんだ！ ゆっくりでいいよ。", "re2": "えー、どこだろう…韓国[かんこく]？"},
}
PLACE["ja"] = PLACE["zh-TW"]
ASK, GUESS = "どこから来[き]たの？", "当[あ]ててみて！"
HTR = {
    "en": {"ask": "Where are you from?", "from": "I'm from the US.", "um": "Um... the US.", "guess": "Guess!", "re0": "Oh, the US! Which city?", "re1": "The US! Take your time.", "re2": "Hmm, where... Australia?"},
    "zh": {"ask": "你从哪里来？", "from": "我从上海来。", "um": "嗯……上海。", "guess": "你猜！", "re0": "哇，上海！我去年去那里旅游过。", "re1": "上海啊！慢慢说就好。", "re2": "嗯，哪里呢……韩国？"},
    "zh-TW": {"ask": "你從哪裡來？", "from": "我從台灣來。", "um": "嗯……台灣。", "guess": "你猜！", "re0": "哇，台灣！我去年去過台北。", "re1": "台灣啊！慢慢說就好。", "re2": "嗯，哪裡呢……韓國？"},
    "ja": {},
}


def jp(s: str, furigana: bool) -> str:
    s = html.escape(s, quote=False).replace("[]", "")
    if furigana:
        return re.sub(r"([一-龯々ァ-ヶー]+)\[([^\]]+)\]", r"<ruby>\1<rt>\2</rt></ruby>", s)
    return re.sub(r"\[[^\]]*\]", "", s)


def page(lang: str) -> str:
    t = T[lang]
    path, hreflang, locale, suf, hl, test = PAGES[lang]
    e = lambda s: html.escape(s, quote=True)
    shot = lambda k: f"/img/life/shots/{suf}/{k}.webp"
    alts = "\n".join(f'<link rel="alternate" hreflang="{v[1]}" href="{SITE}{v[0]}" data-lang="{k}">' for k, v in PAGES.items())
    alts += "\n" + "\n".join(f'<link rel="alternate" href="{SITE}{p}" data-lang="{k}">' for k, p in OTHER_TOPS.items())
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}/">'

    def badges(pos: str) -> str:
        ref = f"utm_source%3Daun_site%26utm_medium%3Dlp%26utm_campaign%3D{pos}_{suf}"
        return (f'<div class="badges" data-pos="{pos}"><a class="st-ios" href="{IOS}" target="_blank" rel="noopener"><img class="apple" src="/badges/appstore-{suf}.svg" alt="{e(t["appleAlt"])}"></a>'
                f'<a class="st-android" href="{PLAY}&amp;referrer={ref}" target="_blank" rel="noopener"><img class="play" src="/badges/play-{suf}.png" alt="{e(t["playAlt"])}"></a></div>')

    def phone(k: str, cls: str = "", eager: bool = False) -> str:
        return (f'<figure class="ph{cls}"><img src="{shot(k)}" alt="{e(t["shotAlt"][k])}" width="600" height="1298" '
                f'loading="{"eager" if eager else "lazy"}"></figure>')

    loop = "\n".join(
        f'<li>{phone(k, " crop" if k == "own" else "")}<p class="n">{i + 1}</p><h3>{e(h)}</h3><p>{e(p)}</p></li>'
        for i, (k, h, p) in enumerate(t["loop"]))
    import json
    fur, P, tr = lang != "ja", PLACE[lang], HTR[lang]
    TL = {"en": "en", "zh": "zh-Hans", "zh-TW": "zh-Hant"}.get(lang, "ja")
    TR = lambda k: (f'<span class="tr" lang="{TL}">{html.escape(tr[k])}</span>' if k in tr else "")
    hero = {"tl": TL, "who": t["aya"], "ch": [
        {"say": jp(P["from"], fur), "re": jp(P["re0"], fur), "ts": tr.get("from", ""), "tr": tr.get("re0", "")},
        {"say": jp(P["um"], fur), "re": jp(P["re1"], fur), "ts": tr.get("um", ""), "tr": tr.get("re1", "")},
        {"say": jp(GUESS, fur), "re": jp(P["re2"], fur), "ts": tr.get("guess", ""), "tr": tr.get("re2", "")}]}
    ICONS = ['<path d="M5 6h14a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2h-6l-4 3v-3H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2z"/>',
             '<path d="M9 14 4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 6 6v3"/>',
             '<path d="M4 11 12 4l8 7"/><path d="M6 10v9h12v-9"/><path d="M10 19v-5h4v5"/>']
    real = "\n".join(f'<li><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[i]}</svg><span>{x.format(test=test)}</span></li>' for i, x in enumerate(t["real"]))
    faq = "\n".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in t["faq"])
    home_attr = ' data-lang-home' if path == "/" else ""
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
<meta property="og:title" content="{e(t["h1a"] + t["h1b"])}">
<meta property="og:description" content="{e(t["sub"])}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:locale" content="{locale}">
<meta property="og:image" content="{SITE}/og/life-{suf}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FFFFFF">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"MobileApplication","name":"AUN (阿吽)","operatingSystem":"iOS, Android","applicationCategory":"EducationalApplication","url":"{SITE}{path}","offers":{{"@type":"Offer","price":"0","priceCurrency":"USD"}},"publisher":{{"@type":"Organization","name":"1900 Co., Ltd.","url":"{SITE}/"}}}}</script>
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700;800&family=Noto+Sans+JP:wght@400;500;700;800&display=swap">
<link rel="stylesheet" href="/site.css?v=20261121a">
<link rel="stylesheet" href="/life.css?v={V}">
</head>
<body class="life">
<header id="site-top" class="s-top"></header><script src="/site.js?v=20261202a"></script>

<main>
<section class="hero">
<div class="hero-in">
<div class="hero-txt">
<h1><span class="nw">{e(t["h1a"])}</span><br><span class="nw">{e(t["h1b"])}</span></h1>
<p class="lead">{e(t["sub"])}</p>
{badges("hero")}
</div>
<div class="tryit" id="tryit">
<figure class="scene"><img src="/img/life/bg_izakaya.jpg" alt="" class="bg" width="1000" height="1778"><img src="/img/life/bar_aya.webp" alt="{e(t["shotAlt"]["izakaya"])}" class="who" width="491" height="900"><figcaption><small>{e(t["aya"])}</small><span lang="ja">{jp(ASK, fur)}</span>{TR("ask")}</figcaption></figure>
<p class="hint" id="hint">{e(t["hint"])}</p>
<div class="area" id="area" tabindex="-1"></div><p class="sr" id="sr" aria-live="polite"></p>
<div class="after" id="after" hidden><button type="button" class="redo" id="redo">{e(t["redo"])}</button><p class="ah">{e(t["afterA"])}<em>{e(t["afterB"])}</em></p>{badges("tried")}</div>
</div>
</div>
</section>

<section class="loop">
<div class="loop-in">
<p class="k">{e(t["loopK"])}</p>
<h2>{e(t["loopH"])}</h2>
<ol>
{loop}
</ol>
</div>
</section>

<section class="bar">
<div class="bar-in">
{phone("izakaya")}
<div class="txt"><h2>{e(t["barH"])}</h2><p>{e(t["barP"])}</p></div>
</div>
</section>

<section class="home">
<div class="home-in">
<div class="txt"><h2>{e(t["homeH"])}</h2><p>{e(t["homeP"])}</p></div>
{phone("home")}
</div>
</section>

<section class="real">
<div class="real-in">
<p class="k">{e(t["realK"])}</p>
<h2>{e(t["realH"])}</h2>
<ul>
{real}
</ul>
</div>
</section>

<section class="end">
<div class="end-in">
<img class="end-icon" src="/badges/app-icon-512.png" alt="" width="96" height="96">
<h2>{e(t["endH"])}</h2>
{badges("end")}
</div>
</section>

<section class="faq" id="faq">
<div class="faq-in">
<h2>{e(t["faqH"])}</h2>
{faq}
</div>
</section>
</main>
<footer id="site-foot" class="s-foot"></footer>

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
function start(){{run++;tm.forEach(clearTimeout);tm=[];area.innerHTML="";sr.textContent="";hint.hidden=false;after.hidden=true;
 H.ch.forEach(function(c,i){{var b=document.createElement("button");b.type="button";b.className="ch";b.lang="ja";b.innerHTML=c.say+tr(c.ts);b.addEventListener("click",function(e){{pick(i,e.detail===0)}});area.appendChild(b)}})}}
function pick(i,kb){{var id=run,c=H.ch[i];if(window.gtag)gtag("event","hero_play",{{page:"life",choice:i}});
 area.innerHTML="";hint.hidden=true;if(kb)area.focus({{preventScroll:true}});el("m me",'<p lang="ja">'+c.say+tr(c.ts)+'</p>');
 var d=el("m",'<b aria-hidden="true"></b><p>・・・</p>');
 wait(700).then(function(){{if(id!==run)return;var p=d.querySelector("p");p.lang="ja";p.innerHTML=c.re+tr(c.tr);var x=p.cloneNode(true);x.querySelectorAll("rt,.tr").forEach(function(n){{n.remove()}});sr.textContent=H.who+": "+x.textContent;return wait(450)}})
  .then(function(){{if(id!==run)return;after.hidden=false}})}}
document.getElementById("redo").addEventListener("click",function(){{start();var b=area.querySelector("button");if(b)b.focus({{preventScroll:true}})}});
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
