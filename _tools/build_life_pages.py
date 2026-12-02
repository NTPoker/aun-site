#!/usr/bin/env python3
"""The top pages of the app (speak Japanese in a share house in Tokyo): / (English), /zh/, /zh-tw/, /ja/.

kaiwa decisions 12/02: a light, clean page built on the app's real screens (the store's raw shots,
app/mobile/docs/store/v4/raw -> img/life/shots/<lang>/). One line per block; the screens do the explaining.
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
V = "20261202b"

PAGES = {   # language -> path, hreflang, locale, badge/shot suffix, html lang
    "en": ("/", "en", "en_US", "en", "en"),
    "zh": ("/zh/", "zh-Hans", "zh_CN", "zh", "zh-Hans"),
    "zh-TW": ("/zh-tw/", "zh-Hant", "zh_TW", "zh-tw", "zh-Hant"),
    "ja": ("/ja/", "ja", "ja_JP", "ja", "ja"),
}
OTHER_TOPS = {"ko": "/ko/", "vi": "/vi/", "id": "/id/"}   # still the test: only for the language redirect on /, no hreflang

T = {
"ja": dict(
    title="阿吽 AUN｜東京で、日本語を話す毎日。",
    desc="東京のシェアハウスで、AI の住人と日本語で話すアプリ。声でも文字でも。言えない時は母語で言えて、話したあとはふりかえりで自然な言い方が分かります。",
    h1a="東京で、", h1b="日本語を話す毎日。", sub="AI の住人と話して、話せるようになる。",
    f=[("talk", "住人と、日本語で話す。", "声でも、文字でも。"),
       ("own", "言えない時は、母語で。", "自然な日本語にして返します。"),
       ("review", "話したあとに、ふりかえり。", "伝わった所と、もっと自然な言い方。"),
       ("home", "住人は、あなたを覚えている。", "朝は家で、夜は近くの居酒屋で。")],
    shotAlt={"talk": "アヤとの会話の画面", "own": "母語で言った文が日本語になる画面", "review": "会話のふりかえりの画面", "home": "家で同居人のケンタが話しかける画面", "izakaya": "居酒屋で隣のアヤが話しかける画面"},
    endH="東京の部屋、用意してあります。",
    faqH="よくある質問",
    faq=[("無料で使える？", "いまは無料です。"),
         ("どのレベルから使える？", "初めてでも使えます。漢字にはふりがなが付き、言えない時は母語で言えます。"),
         ("話した内容は、どうなる？", "返事を作るために、AI の会社（OpenAI、米国）に送ります。くわしくは<a href=\"/privacy.html\">プライバシーポリシー</a>へ。")],
    appleAlt="App Store からダウンロード", playAlt="Google Play で手に入れよう",
),
"en": dict(
    title="AUN | Speak Japanese, every day in Tokyo",
    desc="An app where you speak Japanese with AI housemates in a share house in Tokyo, by voice or text. Say it in your own language when you're stuck, and look back after every talk.",
    h1a="Speak Japanese,", h1b="every day in Tokyo.", sub="Talk with AI housemates and learn to speak.",
    f=[("talk", "Talk with your housemates.", "By voice or by typing."),
       ("own", "Stuck? Say it in your language.", "AUN turns it into natural Japanese."),
       ("review", "Review each conversation.", "See what worked and how to sound more natural."),
       ("home", "They remember you.", "Mornings at home, evenings at the izakaya.")],
    shotAlt={"talk": "A conversation with Aya", "own": "A line said in English turned into Japanese", "review": "Looking back at a conversation", "home": "Housemate Kenta talking to you at home", "izakaya": "Aya talking to you at the izakaya"},
    endH="Your room in Tokyo is ready.",
    faqH="FAQ",
    faq=[("Is it free?", "It's free for now."),
         ("What level do I need?", "Beginners welcome. Kanji have furigana, and you can say it in your own language when stuck."),
         ("What happens to what I say?", "To make the replies, it's sent to an AI company (OpenAI, United States). See the <a href=\"/privacy.html\">Privacy Policy</a>.")],
    appleAlt="Download on the App Store", playAlt="Get it on Google Play",
),
"zh": dict(
    title="阿吽 AUN｜在东京，每天说日语",
    desc="在东京的合租房里，和 AI 室友用日语聊天的应用。可以说，也可以打字。说不出来时可以用母语，聊完后还能回顾。",
    h1a="在东京，", h1b="每天说日语。", sub="和 AI 室友聊天，学会开口说。",
    f=[("talk", "和室友用日语聊天。", "可以说，也可以打字。"),
       ("own", "说不出来？用母语说。", "把你想说的话转成自然的日语。"),
       ("review", "每次聊完都能回顾。", "看看哪些话表达清楚，哪些可以说得更自然。"),
       ("home", "室友会记得你。", "早上在家，晚上去附近的居酒屋。")],
    shotAlt={"talk": "和 Aya 聊天的画面", "own": "用母语说的话变成日语的画面", "review": "回顾对话的画面", "home": "室友 Kenta 在家和你说话的画面", "izakaya": "在居酒屋 Aya 和你搭话的画面"},
    endH="东京的房间，已经为你准备好了。",
    faqH="常见问题",
    faq=[("免费吗？", "目前免费。"),
         ("需要什么水平？", "零基础也可以。汉字带假名注音，说不出来时可以用母语。"),
         ("我说的内容会怎样？", "为了生成回答，会发送给 AI 公司（OpenAI，美国）。详见<a href=\"/privacy.html\">隐私政策</a>。")],
    appleAlt="在 App Store 下载", playAlt="在 Google Play 获取",
),
"zh-TW": dict(
    title="阿吽 AUN｜在東京，每天說日文",
    desc="在東京的分租公寓裡，和 AI 室友用日文聊天的 App。可以用說的，也可以打字。說不出來時可以用母語，聊完後還能回顧。",
    h1a="在東京，", h1b="每天說日文。", sub="和 AI 室友聊天，學會開口說。",
    f=[("talk", "和室友用日文聊天。", "可以用說的，也可以打字。"),
       ("own", "說不出來？用母語說。", "把你想說的話轉成自然的日文。"),
       ("review", "每次聊完都能回顧。", "看看哪些話表達清楚，哪些可以說得更自然。"),
       ("home", "室友會記得你。", "早上在家，晚上去附近的居酒屋。")],
    shotAlt={"talk": "和 Aya 聊天的畫面", "own": "用母語說的話變成日文的畫面", "review": "回顧對話的畫面", "home": "室友 Kenta 在家和你說話的畫面", "izakaya": "在居酒屋 Aya 和你搭話的畫面"},
    endH="東京的房間，已經為你準備好了。",
    faqH="常見問題",
    faq=[("免費嗎？", "目前免費。"),
         ("需要什麼程度？", "零基礎也可以。漢字附假名注音，說不出來時可以用母語。"),
         ("我說的內容會怎樣？", "為了產生回答，會傳送給 AI 公司（OpenAI，美國）。詳見<a href=\"/privacy.html\">隱私權政策</a>。")],
    appleAlt="在 App Store 下載", playAlt="在 Google Play 取得",
),
}


def page(lang: str) -> str:
    t = T[lang]
    path, hreflang, locale, suf, hl = PAGES[lang]
    e = lambda s: html.escape(s, quote=True)
    shot = lambda k: f"/img/life/shots/{suf}/{k}.webp"
    alts = "\n".join(f'<link rel="alternate" hreflang="{v[1]}" href="{SITE}{v[0]}" data-lang="{k}">' for k, v in PAGES.items())
    alts += "\n" + "\n".join(f'<link rel="alternate" href="{SITE}{p}" data-lang="{k}">' for k, p in OTHER_TOPS.items())
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}/">'

    def badges(pos: str) -> str:
        ref = f"utm_source%3Daun_site%26utm_medium%3Dlp%26utm_campaign%3D{pos}_{suf}"
        return (f'<div class="badges" data-pos="{pos}"><a class="st-ios" href="{IOS}" target="_blank" rel="noopener"><img class="apple" src="/badges/appstore-{suf}.svg" alt="{e(t["appleAlt"])}"></a>'
                f'<a class="st-android" href="{PLAY}&amp;referrer={ref}" target="_blank" rel="noopener"><img class="play" src="/badges/play-{suf}.png" alt="{e(t["playAlt"])}"></a></div>')

    phone = lambda k, cls="": f'<figure class="ph{cls}"><img src="{shot(k)}" alt="{e(t["shotAlt"][k])}" width="600" height="1298" loading="{"eager" if k in ("izakaya", "home") else "lazy"}"></figure>'
    feats = "\n".join(
        f'<section class="ft{" rev" if i % 2 == 0 else ""}"><div class="ft-in"><div class="ft-txt"><h2>{e(h)}</h2><p>{e(p)}</p></div>{phone(k, " crop" if k == "own" else "")}</div></section>'
        for i, (k, h, p) in enumerate(t["f"][1:3]))
    faq = "\n".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in t["faq"])
    home_attr = ' data-lang-home' if path == "/" else ""
    k0, h0, p0 = t["f"][0]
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
<div class="hero-ph">{phone("home", " back")}{phone("izakaya", " front")}</div>
</div>
</section>

<section class="ft first"><div class="ft-in"><div class="ft-txt"><h2>{e(h0)}</h2><p>{e(p0)}</p></div>{phone(k0)}</div></section>
{feats}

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
