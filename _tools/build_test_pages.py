#!/usr/bin/env python3
"""The speaking test's pages in the light look of the app tops: /test/ (English) and /ja/test/ (Japanese).

kaiwa decisions 12/02: NT 「テスト部分もちゃんとしたい」「安心感を与えたい」. Runs after build_lang_pages.py and overwrites
those two pages (the other languages keep the old test page until they are translated).
Facts as on the old page: about 10 minutes on a phone; the AI asks follow-ups; an AI review (no scores) right away;
if you ask (once a week, free for now) a Japanese listener (Namba, the founder, not a teacher) returns six skills 0-5,
○△× for 13 situations and the one thing to fix next, in a few days; recordings kept on Google Cloud in Tokyo.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://aunjapanese.com"
V = "20261229a"
ALTS = {"ja": "/ja/test/", "en": "/test/", "zh": "/zh/test/", "zh-TW": "/zh-tw/test/", "ko": "/ko/test/", "vi": "/vi/test/", "id": "/id/test/"}
HREFLANG = {"zh": "zh-Hans", "zh-TW": "zh-Hant"}
SKILLS = {"ja": ["伝わる内容", "まとまり", "流暢さ", "文法", "語彙", "発音"],
          "en": ["Content", "Organisation", "Fluency", "Grammar", "Vocabulary", "Pronunciation"]}
SCORES = [4, 3, 3, 2, 3, 4]

T = {
"ja": dict(
    path="/ja/test/", title="阿吽の日本語スピーキングテスト｜あなたの日本語、日本人に伝わる？",
    desc="スマホで約10分、声で答える日本語スピーキングテスト。すぐに AI の振り返り、希望すれば日本人が聞いて、6つの力の点・13の場面・次に直すことを返します。いまは無料。",
    kick="日本語スピーキングテスト", h1a="あなたの日本語、", h1b="日本人に伝わる？", sub="スマホで約10分。声で答えるだけ。いまは無料。", cta="無料でテストを受ける",
    sample="日本人が聞いた結果の例（0〜5）", when="希望した人に、数日で届きます", said="あなたが言った文", fix="次に直す", fixv="文法", marks=("できる", "あと少し", "まだ"), counts=(7, 4, 2), scale="0〜5",
    sits=[("自己紹介", "o"), ("雑談", "o"), ("電話で予約", "o"), ("接客", "n"), ("面接", "n"), ("会議", "x")],
    stepsH="受け方", steps=[("話す", "約10分。AI があなたの答えに合わせて聞き返します。"), ("すぐに AI の振り返り", "聞き取った文と、伝わりにくいかもしれない所。点数はありません。"),
                         ("日本人が聞く（希望した時だけ）", "週1回、いまは無料。数日で、アプリかメールに届きます。")],
    getH="日本人が聞いた結果", getP="6つの力の点（0〜5）、13の場面ごとの ○△×、次に直すこと1つ。", sitsL="場面（一部）",
    whoH="聞くのは", whoP="阿吽をつくった難波です。日本語の先生ではありません。一人の日本人として、どこまで伝わるかを聞きます。", whoA="点の決め方", whoAlt="聞き手の難波",
    notH="このテストではないもの", nots=["公式の資格ではありません（ビザ・入学・就職には使えません）", "合否や順位はありません", "読む・聞く・書く・敬語は測りません"],
    recH="録音の扱い", recs=[("置き場所", "Google Cloud（東京）"), ("文字起こしと AI の振り返り", "OpenAI（米国）へ送ります"), ("日本人の判定を頼んだ録音", "結果を返した日から30日で削除（返せなかった時は90日）"),
                            ("頼まなかった録音", "1年で削除"), ("改善への協力を選んだ場合", "最長5年（あとで変えられます）"),
                            ("消してほしい時", "アプリの 設定 → アカウントを削除、または<a href=\"/contact.html\">お問い合わせ</a>から。くわしくは<a href=\"/privacy.html\">プライバシーポリシー</a>")],
    faqH="よくある質問", faq=[("料金は？", "いまは無料です。"), ("何回受けられる？", "テストはいつでも受けられます。日本人が聞くのは週1回までです。"),
                            ("何で受ける？", "スマホのブラウザか、阿吽のアプリ（設定から）で受けられます。予約は要りません。"), ("結果はいつ届く？", "AI の振り返りはすぐ。日本人が聞いた結果は数日で届きます。")],
    endH="いまの日本語を、確かめてみる。", app="阿吽のアプリの設定からも受けられます。", more=("テストの中身", "/ja/how-it-works.html"), more2=("点の決め方", "/ja/scoring.html"),
),
"en": dict(
    path="/test/", title="AUN Japanese speaking test | Can a Japanese listener understand you?",
    desc="A 10-minute Japanese speaking test you answer out loud on your phone. An AI review right away; if you ask, a Japanese listener returns scores for six skills, marks for 13 situations and the one thing to fix next. Free for now.",
    kick="Japanese speaking test", h1a="Can a Japanese listener", h1b="understand you?", sub="About 10 minutes on your phone. Just answer out loud. Free for now.", cta="Take the free test",
    sample="Sample listener result (0–5)", when="Sent in a few days, if you ask", said="What you said", fix="Fix next", fixv="Grammar", marks=("Can do", "Almost", "Not yet"), counts=(7, 4, 2), scale="0–5",
    sits=[("Introducing yourself", "o"), ("Small talk", "o"), ("Booking by phone", "o"), ("Customer service", "n"), ("Job interview", "n"), ("Meetings", "x")],
    stepsH="How it works", steps=[("Speak", "About 10 minutes. The AI asks follow-up questions based on your answers."), ("AI review, right away", "What we heard, and places that may be hard to understand. No scores."),
                               ("A Japanese listener (only if you ask)", "Once a week, free for now. Arrives in a few days, in the app or by email.")],
    getH="What the listener sends back", getP="Scores for six skills (0 to 5), ○△× for 13 situations, and the one thing to fix next.", sitsL="Situations (some)",
    whoH="Who listens", whoP="Namba, who founded AUN. He isn't a Japanese teacher. He listens as a native speaker to see how much comes across.", whoA="How scores are decided", whoAlt="Namba, the listener",
    notH="What this test is not", nots=["Not an official certificate (it can't be used for visas, admissions or jobs)", "No pass or fail, no ranking", "It doesn't measure reading, listening, writing or keigo"],
    recH="Your recordings", recs=[("Where", "Google Cloud (Tokyo)"), ("Transcript and AI review", "Sent to OpenAI (United States)"), ("If you asked for a listener", "Deleted 30 days after your result (90 days if no result could be returned)"),
                                 ("If you didn't", "Deleted after 1 year"), ("If you chose to help improve scoring", "Up to 5 years (you can change this later)"),
                                 ("To delete them", "In the app: Settings → Delete account, or via <a href=\"/contact.html\">Contact</a>. See the <a href=\"/privacy.html\">Privacy Policy</a>")],
    faqH="FAQ", faq=[("How much does it cost?", "It's free for now."), ("How often can I take it?", "Anytime. A Japanese listener hears it up to once a week."),
                     ("What do I need?", "A phone browser, or the AUN app (from Settings). No booking."), ("When do results arrive?", "The AI review right away; the listener's result in a few days.")],
    endH="See how your Japanese comes across.", app="You can also take it from Settings in the AUN app.", more=("How the test works", "/how-it-works.html"), more2=("How scores are decided", "/scoring.html"),
),
}
MARK = {"o": "○", "n": "△", "x": "×"}


def page(lang: str) -> str:
    t = T[lang]
    e = lambda s: html.escape(s, quote=True)
    url = SITE + t["path"]
    home = t["path"].removesuffix("test/")
    alts = "\n".join(f'<link rel="alternate" hreflang="{HREFLANG.get(k, k)}" href="{SITE}{p}" data-lang="{k}">' for k, p in ALTS.items())
    bars = "".join(f'<li><span>{e(n)}</span><i style="--v:{v / 5:.2f}"></i><b>{v}</b></li>' for n, v in zip(SKILLS[lang], SCORES))
    sits = "".join(f'<li class="m-{m}"><b>{MARK[m]}</b>{e(n)}</li>' for n, m in t["sits"])
    steps = "".join(f'<li><p class="n">{i + 1}</p><h3>{e(h)}</h3><p>{e(p)}</p></li>' for i, (h, p) in enumerate(t["steps"]))
    nots = "".join(f"<li>{e(x)}</li>" for x in t["nots"])
    recs = "".join(f"<tr><th>{e(k)}</th><td>{v}</td></tr>" for k, v in t["recs"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    card = f'''<figure class="rcard" aria-label="{e(t["sample"])}">
<p class="rk">{e(t["sample"])}</p>
<p class="rw">{e(t["when"])}</p>
<p class="rs"><small>{e(t["said"])}</small><span lang="ja">会社に、<u>おそいました</u>。</span></p>
<p class="rf"><small>{e(t["fix"])}</small><b>{e(t["fixv"])}</b></p>
<ul class="bars">{bars}</ul>
<p class="rm"><span class="m-o">○ {e(t["marks"][0])} {t["counts"][0]}</span><span class="m-n">△ {e(t["marks"][1])} {t["counts"][1]}</span><span class="m-x">× {e(t["marks"][2])} {t["counts"][2]}</span></p>
</figure>'''
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": t["title"], "description": t["desc"], "url": url, "inLanguage": lang},
          {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}]
    return f"""<!doctype html>
<!-- 生成ファイル（_tools/build_test_pages.py）。直すのはそちら -->
<html lang="{lang}" data-fixed-lang="{lang}" data-kind="test">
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
{alts}
<link rel="alternate" hreflang="x-default" href="{SITE}/test/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="阿吽 AUN">
<meta property="og:title" content="{e(t["h1a"] + (" " if lang == "en" else "") + t["h1b"])}">
<meta property="og:description" content="{e(t["sub"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og/og3-{lang}.png">
<meta name="twitter:card" content="summary_large_image">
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
<header id="site-top" class="s-top"><div class="s-top-in"><a href="{home}" class="s-brand"><span>AUN</span></a></div></header><script src="/site.js?v=20261229c"></script>
<main class="tp">
<section class="hero">
<div class="hero-in">
<div class="hero-txt">
<p class="tk">{e(t["kick"])}</p>
<h1><span class="nw">{e(t["h1a"])}</span><br><span class="nw">{e(t["h1b"])}</span></h1>
<p class="lead">{e(t["sub"])}</p>
<a class="cta" href="/test.html" data-pos="hero">{e(t["cta"])}</a>
</div>
{card}
</div>
</section>

<section class="tsec">
<div class="tin">
<h2>{e(t["stepsH"])}</h2>
<ol class="tsteps">{steps}</ol>
</div>
</section>

<section class="tsec sky">
<div class="tin two">
<div class="txt"><h2>{e(t["getH"])}</h2><p>{e(t["getP"])}</p></div>
<div class="sits"><p class="rk">{e(t["sitsL"])}</p><ul>{sits}</ul></div>
</div>
</section>

<section class="tsec">
<div class="tin two who">
<img src="/listener-nt.jpg" alt="{e(t["whoAlt"])}" width="800" height="980" loading="lazy">
<div class="txt"><h2>{e(t["whoH"])}</h2><p>{e(t["whoP"])}</p><a class="more" href="{t["more2"][1]}">{e(t["whoA"])}</a></div>
</div>
</section>

<section class="tsec sky">
<div class="tin">
<h2>{e(t["notH"])}</h2>
<ul class="nots">{nots}</ul>
</div>
</section>

<section class="tsec">
<div class="tin">
<h2>{e(t["recH"])}</h2>
<table class="recs">{recs}</table>
</div>
</section>

<section class="faq" id="faq">
<div class="faq-in">
<h2>{e(t["faqH"])}</h2>
{faq}
<p class="tlinks"><a href="{t["more"][1]}">{e(t["more"][0])}</a><a href="{t["more2"][1]}">{e(t["more2"][0])}</a></p>
</div>
</section>

<section class="end" id="signup">
<div class="end-in" id="app">
<h2>{e(t["endH"])}</h2>
<p class="tapp">{e(t["app"])}</p>
<a class="cta" href="/test.html" data-pos="end">{e(t["cta"])}</a>
</div>
</section>
</main>
<footer id="site-foot" class="s-foot"></footer>
<script>
document.addEventListener("click",function(e){{var a=e.target.closest("a.cta");if(a&&window.gtag)gtag("event","test_cta",{{lang:"{lang}",pos:a.getAttribute("data-pos")}})}});
</script>
<script type="module">
import {{ src }} from "/src.js";
const tag = src();
if (!tag.startsWith("ref:") && tag !== "direct" && tag !== "other") {{
  document.addEventListener("click", e => {{
    const a = e.target.closest('a[href="/test.html"]');
    if (a) a.href = "/test.html?src=" + encodeURIComponent(tag);
  }});
}}
</script>
</body>
</html>
"""


for lang, t in T.items():
    out = ROOT / t["path"].strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(lang), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))
