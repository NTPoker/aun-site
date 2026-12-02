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
    title="阿吽 AUN｜話すたびに、言える日本語が増えていく。",
    desc="東京のシェアハウスと居酒屋で、AI の住人と毎日日本語で話すアプリ。言えない所は母語で言えて、ふりかえってその場で言い直せる。東京の日本人がつくっています。",
    h1a="話すたびに、", h1b="言える日本語が増えていく。", sub="東京のシェアハウスと居酒屋で、AI のキャラクターと毎日日本語で話す。",
    loopH="くり返すほど、言えるようになる。",
    loop=[("talk", "話す", "声でも、文字でも。"),
          ("own", "言えない所は母語で", "自然な日本語にして返します。"),
          ("review", "ふりかえって、言い直す", "伝わった所と、自然な言い方が分かる。")],
    barH="居酒屋では、知らない人とも。", barP="隣の席のアヤは、秋葉原のメイドカフェで働いている。仕事の話も聞ける。", barLine="どこから来たの？",
    homeH="住人は、あなたを覚えている。", homeP="会った人から、メッセージも届く。",
    realK="本物の日本語で", realH="東京の日本人がつくっています。",
    real=["教科書の言い方ではなく、東京で本当に話される日本語。", "人物の仕事や暮らしは、調べた事実をもとにしています。", "日本人が聞いて判定する<a href=\"{test}\">日本語スピーキングテスト</a>も、アプリから受けられます。"],
    shotAlt={"talk": "アヤとの会話の画面", "own": "母語で言った文が日本語になる画面", "review": "会話のふりかえりの画面", "home": "家で同居人のケンタが話しかける画面", "izakaya": "居酒屋で隣のアヤが話しかける画面"},
    aya="アヤ", endH="東京の部屋、用意してあります。",
    faqH="よくある質問",
    faq=[("無料で使える？", "無料です。1日に話せる量には上限があります。"),
         ("どのレベルから使える？", "初めてでも使えます。漢字にはふりがな、言えない時は母語で。始める時にレベルを選べます。"),
         ("話した内容は、どうなる？", "返事を作るために、AI の会社（OpenAI、米国）に送ります。くわしくは<a href=\"/privacy.html\">プライバシーポリシー</a>へ。")],
    appleAlt="App Store からダウンロード", playAlt="Google Play で手に入れよう",
),
"en": dict(
    title="AUN | The more you talk, the more you can say in Japanese",
    desc="An app where you speak Japanese every day with AI housemates in a Tokyo share house and the izakaya next door. Say it in your own language when you're stuck, look back, and say it again. Made in Tokyo by native Japanese speakers.",
    h1a="The more you talk,", h1b="the more you can say in Japanese.", sub="Speak Japanese every day with AI characters, in a Tokyo share house and the izakaya next door.",
    loopH="Say it. Fix it. Say it again.",
    loop=[("talk", "Talk", "By voice or by typing."),
          ("own", "Stuck? Use your language", "Get it back in natural Japanese."),
          ("review", "Look back, say it again", "See what got across, and a more natural way.")],
    barH="Meet someone new at the izakaya.", barP="Aya, on the next stool, works at a maid cafe in Akihabara. Ask her about her job.", barLine="Where are you from?",
    homeH="Your housemates remember you.", homeP="People you meet send you messages, too.",
    realK="Real Japanese", realH="Made in Tokyo by native Japanese speakers.",
    real=["Not textbook phrases: Japanese the way people in Tokyo actually talk.", "Characters' jobs and daily lives are based on research.", "Take the <a href=\"{test}\">speaking test</a>, judged by a native Japanese listener, from the app."],
    shotAlt={"talk": "A conversation with Aya", "own": "A line said in English turned into Japanese", "review": "Looking back at a conversation", "home": "Housemate Kenta talking to you at home", "izakaya": "Aya talking to you at the izakaya"},
    aya="Aya", endH="Your room in Tokyo is ready.",
    faqH="FAQ",
    faq=[("Is it free?", "Yes. There's a daily limit on how much you can talk."),
         ("What level do I need?", "Beginners welcome. Furigana over kanji, your own language when you're stuck, and you choose your level when you start."),
         ("What happens to what I say?", "To make the replies, it's sent to an AI company (OpenAI, United States). See the <a href=\"/privacy.html\">Privacy Policy</a>.")],
    appleAlt="Download on the App Store", playAlt="Get it on Google Play",
),
"zh": dict(
    title="阿吽 AUN｜说得越多，会说的日语就越多",
    desc="在东京的合租房和附近的居酒屋，每天和 AI 室友用日语聊天的应用。说不出来时可以用母语，回顾后当场再说一遍。由在东京的日本人制作。",
    h1a="说得越多，", h1b="会说的日语就越多。", sub="在东京的合租房和居酒屋，每天和 AI 角色用日语聊天。",
    loopH="说、改、再说一遍。",
    loop=[("talk", "开口说", "可以说，也可以打字。"),
          ("own", "说不出来就用母语", "把你想说的话转成自然的日语。"),
          ("review", "回顾，再说一遍", "知道哪些说清楚了，哪些可以更自然。")],
    barH="在居酒屋，也能和陌生人聊。", barP="坐在旁边的 Aya 在秋叶原的女仆咖啡店工作。可以听她聊聊工作。", barLine="你从哪里来？",
    homeH="室友会记得你。", homeP="认识的人还会给你发消息。",
    realK="地道的日语", realH="由在东京的日本人制作。",
    real=["不是课本上的说法，而是东京人真正在说的日语。", "人物的工作和生活，都以调查到的事实为基础。", "还能在应用里参加由日本人评定的<a href=\"{test}\">日语口语测试</a>。"],
    shotAlt={"talk": "和 Aya 聊天的画面", "own": "用母语说的话变成日语的画面", "review": "回顾对话的画面", "home": "室友 Kenta 在家和你说话的画面", "izakaya": "在居酒屋 Aya 和你搭话的画面"},
    aya="Aya", endH="东京的房间，已经为你准备好了。",
    faqH="常见问题",
    faq=[("免费吗？", "免费。每天能聊的量有上限。"),
         ("需要什么水平？", "零基础也可以。汉字带假名注音，说不出来时可以用母语，开始时可以选择难度。"),
         ("我说的内容会怎样？", "为了生成回答，会发送给 AI 公司（OpenAI，美国）。详见<a href=\"/privacy.html\">隐私政策</a>。")],
    appleAlt="在 App Store 下载", playAlt="在 Google Play 获取",
),
"zh-TW": dict(
    title="阿吽 AUN｜說得越多，會說的日文就越多",
    desc="在東京的分租公寓和附近的居酒屋，每天和 AI 室友用日文聊天的 App。說不出來時可以用母語，回顧後當場再說一次。由在東京的日本人製作。",
    h1a="說得越多，", h1b="會說的日文就越多。", sub="在東京的分租公寓和居酒屋，每天和 AI 角色用日文聊天。",
    loopH="說、改、再說一次。",
    loop=[("talk", "開口說", "可以用說的，也可以打字。"),
          ("own", "說不出來就用母語", "把你想說的話轉成自然的日文。"),
          ("review", "回顧，再說一次", "知道哪些說清楚了，哪些可以更自然。")],
    barH="在居酒屋，也能和陌生人聊。", barP="坐在旁邊的 Aya 在秋葉原的女僕咖啡廳工作。可以聽她聊聊工作。", barLine="你從哪裡來？",
    homeH="室友會記得你。", homeP="認識的人還會傳訊息給你。",
    realK="道地的日文", realH="由在東京的日本人製作。",
    real=["不是課本上的說法，而是東京人真正在說的日文。", "人物的工作和生活，都以查證過的事實為基礎。", "還能在 App 裡參加由日本人評分的<a href=\"{test}\">日文口說測驗</a>。"],
    shotAlt={"talk": "和 Aya 聊天的畫面", "own": "用母語說的話變成日文的畫面", "review": "回顧對話的畫面", "home": "室友 Kenta 在家和你說話的畫面", "izakaya": "在居酒屋 Aya 和你搭話的畫面"},
    aya="Aya", endH="東京的房間，已經為你準備好了。",
    faqH="常見問題",
    faq=[("免費嗎？", "免費。每天能聊的量有上限。"),
         ("需要什麼程度？", "零基礎也可以。漢字附假名注音，說不出來時可以用母語，開始時可以選擇難度。"),
         ("我說的內容會怎樣？", "為了產生回答，會傳送給 AI 公司（OpenAI，美國）。詳見<a href=\"/privacy.html\">隱私權政策</a>。")],
    appleAlt="在 App Store 下載", playAlt="在 Google Play 取得",
),
}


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
    real = "\n".join(f"<li>{x.format(test=test)}</li>" for x in t["real"])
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
<div class="hero-ph">{phone("review", " back", True)}{phone("izakaya", " front", True)}</div>
</div>
</section>

<section class="loop">
<div class="loop-in">
<h2>{e(t["loopH"])}</h2>
<ol>
{loop}
</ol>
</div>
</section>

<section class="bar">
<div class="bar-in">
<figure class="scene"><img src="/img/life/bg_izakaya.jpg" alt="" class="bg" loading="lazy"><img src="/img/life/bar_aya.webp" alt="" class="who" loading="lazy"><figcaption><small>{e(t["aya"])}</small><span lang="ja">どこから来たの？</span>{"" if lang == "ja" else f'<em>{e(t["barLine"])}</em>'}</figcaption></figure>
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
