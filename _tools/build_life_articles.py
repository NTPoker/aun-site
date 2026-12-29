#!/usr/bin/env python3
"""Articles about the app (the life in Tokyo), in the light look of the app tops (life.css + the block below).

kaiwa decisions 12/02: NT 「リアリティのある、この AUN についての記事を書いていくべき」. First article: what AUN is,
written for search and AI answers: facts first, realistic scenes, why talking more makes you speak, who it suits, what it is not.
Only what the app really has (the store listing v4 is the reference). /ja/<slug> and /<slug> (English).

Run: python3 _tools/build_life_articles.py   (after build_life_pages.py; it adds its pages to the sitemap)
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://aunjapanese.com"
IOS = "https://apps.apple.com/app/id6831656467"
PLAY = "https://play.google.com/store/apps/details?id=com.aunjapanese.app"
V = "20261229a"
ISO = "2026-12-02"
PREFIX = {"en": "/", "ja": "/ja/"}

ABOUT = {
"en": dict(
    slug="what-is-aun.html",
    title="What is AUN? An AI app for Japanese conversation practice",
    desc="See how AUN works on iPhone and Android. Practise Japanese with AI characters, say what you mean in your own language and try again in Japanese.",
    kick="About AUN", h1="What is AUN?", sub="AUN is a free iPhone and Android app for practising spoken Japanese with AI characters in everyday Tokyo settings.",
    by="AUN, run by 1900 Co., Ltd. (Tokyo)", upd="Last updated", toc="In this article",
    facts=[("What you do", "Speak Japanese, by voice or by typing, in everyday scenes in Tokyo."),
           ("Who you talk to", "AI characters: your housemate Kenta, the izakaya owner, and Aya, the regular on the next stool."),
           ("When you get stuck", "Say it in your own language. AUN turns it into natural Japanese for you to say."),
           ("After each talk", "Look back at the whole conversation and say it again the better way."),
           ("Price", "Free. There is a daily limit on how much you can talk."),
           ("Languages", "Explanations and menus in English, Japanese, Chinese, Korean, Vietnamese, Indonesian and Thai.")],
    body="""
<h2 id="real">A realistic Tokyo, not a textbook</h2>
<p>You have just moved into a share house in Tokyo. You ring the doorbell, introduce yourself to your housemate Kenta, and in the evening you head to the little izakaya round the corner. The owner is behind the counter, and the woman on the next stool, Aya, asks where you are from. She works at a maid cafe in Akihabara, and if you ask, she tells you what the job is really like.</p>
{SHOT_IZAKAYA}
<p>The people talk the way people in Tokyo talk. A textbook might teach you 「お国はどちらですか」. At the izakaya, Aya just says 「どこから来たの？」. The characters' jobs and daily lives are based on research into real life in Tokyo.</p>
<p>They also answer what you actually said. Say something different, and the conversation goes somewhere different. Your housemates remember what you told them, and the people you meet send you messages afterwards.</p>

<h2 id="why">Why talking more makes you speak</h2>
<p>Most learners know more Japanese than they can say. The words are there, but they do not come out in time. AUN is built around one loop: say it, fix it, and say it again right away.</p>
<ol class="steps">
<li><b>Talk.</b> Answer by voice or by typing. Kanji have furigana, and you can play every line, slowly if you like.</li>
<li><b>Stuck? Use your language.</b> Say it in your own language and AUN gives it back in natural Japanese. You say that, and the talk goes on.</li>
<li><b>Look back, say it again.</b> After the talk you see the whole conversation: what got across, what you managed with a hint, and a more natural way to say the rest. You say it again on the spot.</li>
</ol>
{SHOT_REVIEW}
<p>In the review above, a learner said 「日本に来るは初めてです」 (it is my first time coming to Japan). The review shows the more natural 「日本に来るのは初めてです」, with の after 来る. You say it again right there, and take it into the next conversation.</p>

<h2 id="who">Who it suits</h2>
<ul>
<li>People who have studied Japanese, maybe passed the JLPT, but freeze when they have to speak.</li>
<li>Beginners: you choose your level when you start, and your own language is always there when you are stuck.</li>
<li>People coming to Japan to work or study, who want to practise the everyday Japanese of introductions, small talk and the izakaya before they arrive.</li>
</ul>

<h2 id="ai">The people are AI</h2>
<p>The people you talk to in AUN are AI characters, not real people or teachers. From Settings you can also take the AUN Japanese speaking test (about 10 minutes, answered out loud), where a native Japanese listener judges your level. What you say and type is sent to OpenAI (United States) to write the replies and to turn your voice into text. See the <a href="/privacy.html">Privacy Policy</a>.</p>

<h2 id="faq">FAQ</h2>
<div class="faq-list">
<h3>Is AUN free?</h3><p>Yes. There is a daily limit on how much you can talk. You can start without an account and sign in with Apple or Google to keep your progress.</p>
<h3>Do I have to speak out loud?</h3><p>No. You can speak or type.</p>
<h3>Can a beginner use it?</h3><p>Yes. Kanji have furigana, you can say things in your own language when you are stuck, and you choose your level when you start.</p>
<h3>Who made AUN?</h3><p>1900 Co., Ltd., a company in Ginza, Tokyo, run by native Japanese speakers.</p>
</div>
""",
    endH="Your room in Tokyo is ready.", appleAlt="Download on the App Store", playAlt="Get it on Google Play",
    alt={"izakaya": "The izakaya: the owner behind the counter and Aya on the next stool", "review": "The review after a conversation"},
),
"ja": dict(
    slug="what-is-aun.html",
    title="阿吽（あうん・AUN）とは？AIと話す日本語会話アプリの使い方",
    desc="阿吽（AUN）は、AIと日本語で話せるiPhone・Androidアプリです。居酒屋での会話例や、母語で伝えたことを日本語で言い直す練習の流れを、アプリの画面とともに紹介します。",
    kick="阿吽について", h1="阿吽（AUN）とは", sub="阿吽（AUN）は、東京の暮らしを舞台に、AI のキャラクターと日本語の会話を練習する無料の iPhone・Android アプリです。",
    by="阿吽（AUN）運営・株式会社1900（東京・銀座）", upd="最終更新日", toc="この記事の内容",
    facts=[("すること", "東京の毎日の場面で、日本語を話す。声でも、文字でも。"),
           ("話す相手", "AI のキャラクター。同居人のケンタ、居酒屋の大将、隣の席のアヤ。"),
           ("詰まったら", "母語で言えば、自然な日本語にして返します。"),
           ("話したあと", "会話をふりかえって、もっと自然な言い方で言い直す。"),
           ("料金", "無料。1日に話せる量には上限があります。"),
           ("言語", "説明とメニューは日本語・英語・中国語・韓国語・ベトナム語・インドネシア語・タイ語。")],
    body="""
<h2 id="real">教科書じゃない、リアルな東京</h2>
<p>東京のシェアハウスに引っ越してきたところから始まります。チャイムを鳴らして同居人のケンタに自己紹介し、夜は近くの小さな居酒屋へ。カウンターには大将がいて、隣の席のアヤが「どこから来たの？」と聞いてきます。アヤは秋葉原のメイドカフェで働いていて、聞けば仕事の話もしてくれます。</p>
{SHOT_IZAKAYA}
<p>話し方は、東京で人が実際に話す言い方です。教科書なら「お国はどちらですか」と習うところを、居酒屋のアヤは「どこから来たの？」と聞きます。人物の仕事や暮らしは、東京の実際の暮らしを調べた事実をもとにしています。</p>
<p>相手は、あなたが実際に言ったことに返します。違うことを言えば、会話も違う方へ進みます。同居人は話したことを覚えていて、会った人からはあとでメッセージも届きます。</p>

<h2 id="why">なぜ、話すほど話せるようになるのか</h2>
<p>多くの学習者は、言える日本語より知っている日本語の方がずっと多いものです。言葉は頭にあるのに、話す時に間に合わない。阿吽は「言う、直す、すぐもう一度言う」をくり返す作りです。</p>
<ol class="steps">
<li><b>話す。</b>声でも文字でも答えられます。漢字にはふりがなが付き、どの文も聞けます（ゆっくりも）。</li>
<li><b>詰まっても、母語で大丈夫。</b>母語で言えば、自然な日本語にして返します。それを言えば、会話は続きます。</li>
<li><b>ふりかえって、言い直す。</b>話したあとに会話全体を見て、伝わった所、ヒントで言えた所、もっと自然な言い方が分かります。その場でもう一度言えます。</li>
</ol>
{SHOT_REVIEW}
<p>上のふりかえりでは、学習者が「日本に来るは初めてです」と言った所に、もっと自然な「日本に来るのは初めてです」が出ています（来るの後に「の」）。その場で言い直して、次の会話に持っていけます。</p>

<h2 id="who">こんな人に向いています</h2>
<ul>
<li>日本語を勉強してきた（JLPT に受かった）のに、話そうとすると言葉が出てこない人。</li>
<li>初めての人。始める時にレベルを選べて、詰まったらいつでも母語で言えます。</li>
<li>仕事や留学で日本に来る前に、自己紹介や雑談、居酒屋での日本語を練習しておきたい人。</li>
</ul>

<h2 id="ai">話す相手は AI です</h2>
<p>阿吽で話す相手は AI のキャラクターで、実在の人や先生ではありません。設定からは、日本語を母語とする人がレベルを判定する、約10分の日本語スピーキングテストも受けられます。返事を作るためと、声を文字にするために、話した内容は OpenAI（米国）に送ります。くわしくは<a href="/privacy.html">プライバシーポリシー</a>へ。</p>

<h2 id="faq">よくある質問</h2>
<div class="faq-list">
<h3>無料で使える？</h3><p>無料です。1日に話せる量には上限があります。アカウントなしで始められ、記録を残す時は Apple か Google でログインします。</p>
<h3>声に出さないとだめ？</h3><p>いいえ。声でも文字でも話せます。</p>
<h3>初めてでも使える？</h3><p>使えます。漢字にはふりがなが付き、詰まったら母語で言えて、始める時にレベルを選べます。</p>
<h3>誰がつくっている？</h3><p>東京・銀座の株式会社1900 です。日本語を母語とする人たちがつくっています。</p>
</div>
""",
    endH="東京の部屋、用意してあります。", appleAlt="App Store からダウンロード", playAlt="Google Play で手に入れよう",
    alt={"izakaya": "居酒屋の画面。カウンターの大将と、隣の席のアヤ", "review": "会話のあとのふりかえりの画面"},
),
}


def badges(lang: str, pos: str, t: dict) -> str:
    ref = f"utm_source%3Daun_site%26utm_medium%3Darticle%26utm_campaign%3D{pos}_{lang}"
    e = lambda s: html.escape(s, quote=True)
    return (f'<div class="badges" data-pos="{pos}"><a class="st-ios" href="{IOS}" target="_blank" rel="noopener"><img class="apple" src="/badges/appstore-{lang}.svg" alt="{e(t["appleAlt"])}"></a>'
            f'<a class="st-android" href="{PLAY}&amp;referrer={ref}" target="_blank" rel="noopener"><img class="play" src="/badges/play-{lang}.png" alt="{e(t["playAlt"])}"></a></div>')


def page(lang: str, t: dict) -> str:
    e = lambda s: html.escape(s, quote=True)
    url = f"{SITE}{PREFIX[lang]}{t['slug']}"
    other = "ja" if lang == "en" else "en"
    shot = lambda k: f'<figure class="art-shot"><img src="/img/life/shots/{lang}/{k}.webp" alt="{e(t["alt"][k])}" width="600" height="1298" loading="lazy"><figcaption>{e(t["alt"][k])}</figcaption></figure>'
    body = t["body"].replace("{SHOT_IZAKAYA}", shot("izakaya")).replace("{SHOT_REVIEW}", shot("review"))
    toc = "".join(f'<li><a href="#{i}">{x}</a></li>' for i, x in re.findall(r'<h2 id="([\w-]+)">(.*?)</h2>', body))
    facts = "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in t["facts"])
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    faq = re.findall(r"<h3>(.*?)</h3><p>(.*?)</p>", body)
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": t["title"], "description": t["desc"], "inLanguage": lang,
           "datePublished": ISO, "dateModified": ISO, "mainEntityOfPage": url, "image": f"{SITE}/og/life-{lang}.png",
           "author": {"@type": "Organization", "name": "AUN (阿吽)", "url": SITE + "/"},
           "publisher": {"@type": "Organization", "name": "1900 Co., Ltd.", "alternateName": "株式会社1900", "url": SITE + "/about.html"}},
          {"@context": "https://schema.org", "@type": "MobileApplication", "name": "AUN (阿吽)", "operatingSystem": "iOS, Android",
           "applicationCategory": "EducationalApplication", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
           "downloadUrl": [IOS, PLAY]},
          {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
           "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faq]}]
    return f"""<!doctype html>
<!-- 生成ファイル（_tools/build_life_articles.py）。直すのはそちら -->
<html lang="{lang}" data-fixed-lang="{lang}" data-kind="life">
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
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}/{t['slug']}" data-lang="en">
<link rel="alternate" hreflang="ja" href="{SITE}/ja/{t['slug']}" data-lang="ja">
<link rel="alternate" hreflang="x-default" href="{SITE}/{t['slug']}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="阿吽 AUN">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og/life-{lang}.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(t["title"])}">
<meta name="twitter:description" content="{e(t["desc"])}">
<meta name="theme-color" content="#FFFFFF">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700;800&family=Noto+Sans+JP:wght@400;500;700;800&display=swap">
<link rel="stylesheet" href="/site.css?v=20261121a">
<link rel="stylesheet" href="/life.css?v={V}">
</head>
<body class="life">
<header id="site-top" class="s-top"><div class="s-top-in"><a href="{PREFIX[lang]}" class="s-brand"><span>AUN</span></a></div></header><script src="/site.js?v=20261229c"></script>
<main>
<article class="la" lang="{lang}">
<header class="la-head">
<p class="la-kick">{e(t["kick"])}</p>
<h1>{e(t["h1"])}</h1>
<p class="la-sub">{e(t["sub"])}</p>
<p class="la-meta">{e(t["by"])}｜{e(t["upd"])}：<time datetime="{ISO}">{ISO}</time>｜<a href="{PREFIX[other]}{t['slug']}" hreflang="{other}" lang="{other}">{"日本語" if other == "ja" else "English"}</a></p>
</header>
<table class="la-facts">{facts}</table>
{badges(lang, "article_top", t)}
{body}
<section class="la-end"><img src="/badges/app-icon-512.png" alt="" width="72" height="72"><h2>{e(t["endH"])}</h2>{badges(lang, "article_end", t)}</section>
</article>
</main>
<footer id="site-foot" class="s-foot"></footer>
<script>
document.addEventListener("click",function(e){{var a=e.target.closest(".badges a");if(!a||!window.gtag)return;var b=a.closest(".badges");gtag("event","store_click",{{page:"article",lang:"{lang}",dest:a.classList.contains("st-ios")?"ios":"android",pos:b?b.getAttribute("data-pos"):"other"}})}});
</script>
</body>
</html>
"""


if __name__ == "__main__":
    for lang, t in ABOUT.items():
        out = ROOT / PREFIX[lang].strip("/") / t["slug"]
        out.write_text(page(lang, t), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))

    sm_path = ROOT / "sitemap.xml"
    sm = sm_path.read_text(encoding="utf-8")
    slug = ABOUT["en"]["slug"]
    sm = re.sub(r"<url><loc>[^<]*/" + re.escape(slug) + r"</loc>.*?</url>\n", "", sm)
    alts = f'<xhtml:link rel="alternate" hreflang="en" href="{SITE}/{slug}"/><xhtml:link rel="alternate" hreflang="ja" href="{SITE}/ja/{slug}"/><xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/{slug}"/>'
    add = "".join(f"<url><loc>{SITE}{p}{slug}</loc><lastmod>{ISO}</lastmod>{alts}</url>\n" for p in PREFIX.values())
    sm_path.write_text(sm.replace("</urlset>", add + "</urlset>"), encoding="utf-8")
    print("updated sitemap.xml")
