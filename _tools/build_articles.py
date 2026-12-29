#!/usr/bin/env python3
"""Build the long-form articles: how-it-works.html (the test, in detail) and scoring.html (how results are decided).

Text first, with a few pictures. Each page holds Japanese and English (other site languages see English), like the
legal pages. The phone pictures come from _tools/index.src.html filled from i18n.js, so they match the landing page.
Every statement must be true of the shipped product: check app/web/kaiwa_web (exam.py, s_exam.py, account.py,
instant.py) and docs 70/72/73 in the kaiwa repo before changing a fact.
Run after editing this file, _tools/index.src.html or i18n.js:  python3 _tools/build_articles.py
"""
import html, json, re, subprocess
from pathlib import Path

from build_life_articles import ABOUT, ISO as ABOUT_ISO

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://aunjapanese.com"
DATE = "2026-11-12"   # first publication, unless the article sets iso=
MONTHS = "January February March April May June July August September October November December".split()


def day(iso: str, lang: str) -> str:
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{y}年{m}月{d}日" if lang == "ja" else f"{d} {MONTHS[m - 1]} {y}"
T = json.loads(subprocess.run(
    ["node", "-e", 'global.window={};require("./i18n.js");process.stdout.write(JSON.stringify(window.AUN_I18N))'],
    cwd=ROOT, check=True, capture_output=True, text=True).stdout)
SRC = (ROOT / "_tools/index.src.html").read_text(encoding="utf-8")
LP = (ROOT / "ja/index.html").read_text(encoding="utf-8")
V = lambda name: re.search(re.escape(name) + r"\?v=([0-9a-z]+)", SRC).group(1)
CSS_V = "20261113a"
ART_V = "20261229c"


def fill(s: str, d: dict) -> str:
    def one(m):
        tag, is_html, key, close = m.group(1), m.group(2), m.group(3), m.group(4)
        v = d.get(key, "")
        return re.sub(r'\sdata-i(-html)?="[\w-]+"', "", tag) + (v if is_html else html.escape(v)) + close
    return re.sub(r'(<[^>]*?\sdata-i(-html)?="([\w-]+)"[^>]*>)(</)', one, s)


def pictures(lang: str) -> list:
    """The three phone pictures of the landing page's steps, with this language's text."""
    pics = re.findall(r'<div class="lp-sv pz" data-a>.*?</div></div></div>(?=\n</article>)', SRC, flags=re.S)
    assert len(pics) == 3, len(pics)
    return [fill(p.replace(' data-a', ''), T[lang]).replace('src="listener-nt2.jpg"', 'src="/listener-nt2.jpg"') for p in pics]


SCORES = [4, 3, 3, 2, 3, 4]  # the same sample as the landing page's step 3 (next to fix: grammar)
HEX = ('<svg viewBox="30 20 240 260" aria-hidden="true"><polygon class="g" points="150.0,79.2 211.3,114.6 211.3,185.4 150.0,220.8 88.7,185.4 88.7,114.6"/>'
       '<polygon class="g" points="150.0,32.0 252.2,91.0 252.2,209.0 150.0,268.0 47.8,209.0 47.8,91.0"/>'
       '<polygon class="poly" points="150.0,55.6 211.3,114.6 211.3,185.4 150.0,197.2 88.7,185.4 68.2,102.8"/></svg>')
MARK = {"o": "○", "n": "△", "x": "×"}
SIX = {"ja": ["伝わる内容", "まとまり", "流暢さ", "文法", "語彙", "発音"],
       "en": ["Content", "Organisation", "Fluency", "Grammar", "Vocabulary", "Pronunciation"]}
SCENES = {"ja": [("自己紹介", "o", ""), ("雑談", "o", ""), ("電話で予約", "o", ""), ("接客", "n", "あと少し：文法"), ("面接", "n", "あと少し：文法"), ("打ち合わせ・会議", "x", "")],
          "en": [("Introducing yourself", "o", ""), ("Small talk", "o", ""), ("Booking by phone", "o", ""), ("Customer service", "n", "Almost: grammar"), ("Job interview", "n", "Almost: grammar"), ("Meetings", "x", "")]}
EG = {"ja": ("結果の例｜点は 0〜5", "結果の例｜場面は一部", "次に直す"), "en": ("Sample result | scores are 0 to 5", "Sample result | some of the situations", "Fix next")}


def cards(lang: str) -> str:
    six = "".join(f'<li{" class=nx" if SCORES[i] == min(SCORES) else ""}><b>{SCORES[i]}</b><strong>{n}</strong></li>' for i, n in enumerate(SIX[lang]))
    sc = "".join(f'<li class="{m}"><i>{MARK[m]}</i><strong>{n}</strong>{f"<span>{w}</span>" if w else ""}</li>' for n, m, w in SCENES[lang])
    e = EG[lang]
    return (f'<div class="hw-cards" aria-hidden="true"><div class="hw-card hw-sixc"><p class="hw-eg">{e[0]}</p><div class="hw-hex">{HEX}</div><ul class="hw-sixl">{six}</ul></div>'
            f'<div class="hw-card"><p class="hw-eg">{e[1]}</p><ul class="hw-scl">{sc}</ul><p class="hw-next"><span>{e[2]}</span><strong>{SIX[lang][3]}</strong></p></div></div>')


def fig(pic: str, cap: str) -> str:
    return f'<figure class="art-fig">{pic}<figcaption>{cap}</figcaption></figure>'


# ---------------------------------------------------------------------------------------------------------------------
# Article 1: the test, in detail
# ---------------------------------------------------------------------------------------------------------------------
HOW = {
"ja": dict(
    title="日本人が聞く日本語スピーキングテストの受け方と結果の見方",
    desc="阿吽の日本語スピーキングテストは、スマホで約10分。質問の例や、すぐに届くAIの振り返り、希望すると日本人が録音を聞いて返す結果の見方を紹介します。",
    kick="阿吽のスピーキングテスト",
    cta="無料でテストを受ける", by="阿吽（AUN）運営・株式会社1900", upd="最終更新日",
    toc="この記事の内容", rel="あわせて読む", more="記事の一覧", rels=("scoring.html", "jlpt-speaking-test.html"),
    body=None),
"en": dict(
    title="How the Japanese speaking test works and what your results mean",
    desc="The AUN speaking test takes about 10 minutes on your phone. See sample questions and learn how to understand your results. You get an instant AI review and can request feedback from a native Japanese speaker.",
    kick="The AUN speaking test",
    cta="Take the test free", by="AUN, run by 1900 Co., Ltd.", upd="Last updated",
    toc="In this article", rel="Read next", more="All articles", rels=("scoring.html", "jlpt-speaking-test.html"),
    body=None),
}

# ---------------------------------------------------------------------------------------------------------------------
# Article 2: how results are decided
# ---------------------------------------------------------------------------------------------------------------------
LV = {
"ja": [
 ("伝わる内容", "聞かれたことに答えて、言いたいことがどこまで具体的に、正しく伝わったか。", ["単語から、話題がなんとなく分かる。中身は聞き手がかなり補う。", "言いたいことの中心（何を・どこで など）は分かるが、詳しいことは伝わらない。", "中心に加えて、理由や気持ち、いくつかの詳しいことが伝わる。ところどころ聞き手が補う。", "具体例や詳しいことまで、誤解なく伝わる。補う必要はほとんどない。", "細かいニュアンスや、条件・ただし書きまで正確に伝わる。"]),
 ("まとまり", "話の順番とつながりを、迷わずに追えるか。", ["単語や短い言葉がばらばら。つながりが追えない。", "「そして」「でも」などで、短い文を並べられる。", "出来事などを順番に、筋が追える形で話せる。", "理由・例・結論がはっきりつながり、聞き手が頭の中で並べ直さなくてよい。", "長い話でも組み立てがはっきりし、話の切り替えや要点のまとめも自然。"]),
 ("流暢さ", "止まらずに話し続けられるか。", ["一言ずつ。長く止まり、話がとぎれる。", "短い答えなら言える。止まりや言い直しは多いが、待てば分かる。", "間や言い直しはあるが、話は途切れずに続く。", "ほぼ会話のテンポ。迷っても、長く止まることは少ない。", "苦労なく、自然にすらすら。難しい話題でも流れが止まらない。"]),
 ("文法", "文を正しく組み立てられるか。どこまで複雑な文が言えるか。", ["ほとんど単語や決まった言い方を並べるだけ。", "短い文で言える。崩れは多いが、言いたいことは分かる。", "よく使う形で文をつなげて言える（〜て・〜から・〜とき）。崩れはときどきで、誤解にはならない。", "理由・条件・比べるなど、少し複雑な文も使える。誤解につながる崩れはほとんどない。", "複雑な文も正確に使い分ける。崩れはまれで、すぐ自分で直す。"]),
 ("語彙", "言いたいことに合う言葉が出るか。", ["決まった言葉しか出ず、言葉が出ずに止まる。", "身近なことを、よく使う簡単な言葉で言える。言葉が足りずに止まることがある。", "身近な話題なら、言いたい言葉がだいたい出る。出ない時も言い換えて続けられる。", "意見や説明に合う言葉が出て、くり返しが少ない。選び違いで誤解しそうになることはほとんどない。", "話題が広がっても言葉に困らない。言い回しを選び、細かい違いも言い分ける。"]),
 ("発音", "音が、聞き返さずに分かるか。", ["別の言葉に聞こえる所が多く、聞く側がかなり補う。", "聞き返したい所がときどきある。注意して聞けば分かる。", "だいたい楽に分かる。聞き返したい所はまれ。", "聞く側の負担はほとんどない。区切りや抑揚も分かりやすい。", "負担がない。抑揚で気持ちや強調も伝わる。"]),
],
"en": [
 ("Content", "Whether you answered the question, and how specifically and accurately your point came across.", ["The topic can be guessed from single words. The listener has to fill in most of the meaning.", "The core of what you mean (what, where and so on) is clear, but details do not come across.", "Beyond the core, reasons, feelings and some details come across. The listener fills in here and there.", "Examples and details come across without misunderstanding. Almost nothing needs filling in.", "Fine shades of meaning, conditions and caveats come across accurately."]),
 ("Organisation", "Whether the listener can follow the order of what you say and how the parts connect.", ["Words and short phrases are scattered. The connection cannot be followed.", "Short sentences are lined up with words like “and” and “but”.", "Events and the like are told in order, in a way that can be followed.", "Reasons, examples and conclusions connect clearly; the listener does not have to rearrange them.", "Even a long answer is clearly built, with natural shifts of topic and summing up."]),
 ("Fluency", "Whether you can keep talking without stopping.", ["One word at a time. Long stops; the talk breaks off.", "Short answers are possible. Many stops and restarts, but understandable if the listener waits.", "There are pauses and restarts, but the talk keeps going.", "Close to conversational pace. Even when unsure, long stops are rare.", "Effortless and natural. The flow does not stop even on difficult topics."]),
 ("Grammar", "Whether you build sentences correctly, and how complex a sentence you can say.", ["Mostly single words and fixed phrases put side by side.", "Short sentences. Many errors, but the meaning is clear.", "Sentences are joined with common forms (〜て, 〜から, 〜とき). Errors are occasional and do not cause misunderstanding.", "Somewhat complex sentences are used, such as reasons, conditions and comparisons. Errors that could mislead are rare.", "Complex sentences are used accurately. Errors are rare and quickly self-corrected."]),
 ("Vocabulary", "Whether you find words that fit what you want to say.", ["Only fixed words come out; you stop because words do not come.", "Familiar things can be said in common, simple words. You sometimes stop for lack of a word.", "On familiar topics, the words you need mostly come. When they do not, you rephrase and carry on.", "Words that fit opinions and explanations come out, with little repetition. Wrong word choices that could mislead are rare.", "You are not short of words even as the topic widens. You choose your wording and express fine differences."]),
 ("Pronunciation", "Whether your sounds can be understood without the listener asking again.", ["Many parts sound like other words; the listener has to fill in a lot.", "The listener sometimes wants to ask again, but can understand by listening carefully.", "Mostly easy to understand. The listener rarely wants to ask again.", "Almost no effort for the listener. Phrasing and intonation are easy to follow.", "No effort for the listener. Intonation carries feeling and emphasis."]),
],
}


def levels(lang: str) -> str:
    """One table per skill, levels 1 to 5 (level 0 is the same for every skill and is explained once in the text)."""
    out = []
    for name, what, rows in LV[lang]:
        trs = "".join(f"<tr><th>{i + 1}</th><td>{r}</td></tr>" for i, r in enumerate(rows))
        out.append(f'<h3>{name}</h3><p>{what}</p><table class="art-lv">{trs}</table>')
    return "\n".join(out)


SCORING = {
"ja": dict(
    title="阿吽のスピーキングテストの採点方法｜6つの力と0〜5の評価",
    desc="阿吽のスピーキングテストの結果がどう決まるかを説明します。6つの力（伝わる内容・まとまり・流暢さ・文法・語彙・発音）の0〜5の評価がどんな話し方を指すか、日本人の聞き手がどう採点するか、場面ごとの○△×がどう決まるか、AIの役割とテストの限界を紹介します。",
    kick="点の決まり方", h1="阿吽のスピーキングテストの採点方法<br>6つの力と0〜5の評価",
    cta="無料でテストを受ける", by="阿吽（AUN）運営・株式会社1900", upd="最終更新日",
    toc="この記事の内容", rel="あわせて読む", more="記事の一覧", rels=("how-it-works.html", "japanese-speaking-levels.html"),
    body=None),
"en": dict(
    title="How the AUN speaking test is scored",
    desc="Learn how a native Japanese speaker scores six skills from 0 to 5 on the AUN speaking test, what the ○△× marks mean in each situation, what AI does and what the test cannot measure.",
    kick="How scoring works",
    cta="Take the test free", by="AUN, run by 1900 Co., Ltd.", upd="Last updated",
    toc="In this article", rel="Read next", more="All articles", rels=("how-it-works.html", "japanese-speaking-levels.html"),
    body=None),
}


# ---------------------------------------------------------------------------------------------------------------------
# Article 3: does the JLPT have a speaking test? (answers a question people search for; facts from the official sites)
# ---------------------------------------------------------------------------------------------------------------------
JLPT = {
"ja": dict(
    title="JLPT に話す試験はある？ 日本語の話す力を確かめる3つの方法",
    desc="日本語能力試験（JLPT）には、N1〜N5 のどのレベルにも話す試験がありません。科目は言語知識・読解・聴解で、追加の予定も今のところありません。N2・N1 でも話せるとは限らない理由と、話す力を確かめる3つの方法。",
    top_cta=False, kick="JLPT と話す力", h1='<span class="nw">JLPT に</span><span class="nw">話す試験はある？</span><br><span class="nw">日本語の話す力を</span><span class="nw">確かめる3つの方法</span>',
    cta="無料でテストを受ける", by="阿吽（AUN）運営・株式会社1900", upd="最終更新日",
    toc="この記事の内容", rel="あわせて読む", more="記事の一覧", rels=("passed-jlpt-cant-speak.html", "japanese-speaking-levels.html", "how-it-works.html"),
    body=None),
"en": dict(
    title="Does the JLPT have a speaking test? No: three ways to check your spoken Japanese",
    desc="The JLPT has no speaking test at any level, N1 to N5. Its sections are language knowledge, reading and listening, and there are currently no plans to add speaking. Why passing N2 or N1 does not necessarily mean you can speak, and three ways to check your spoken Japanese.",
    top_cta=False, kick="The JLPT and speaking", h1="Does the JLPT have a speaking test?<br>Three ways to check your spoken Japanese",
    cta="Take the test free", by="AUN, run by 1900 Co., Ltd.", upd="Last updated",
    toc="In this article", rel="Read next", more="All articles", rels=("passed-jlpt-cant-speak.html", "japanese-speaking-levels.html", "how-it-works.html"),
    body=None),
}


# ---------------------------------------------------------------------------------------------------------------------
# Article 4: speaking levels (CEFR, ACTFL, and what the JLPT's CEFR reference does not cover). Facts from the official sites.
# ---------------------------------------------------------------------------------------------------------------------
LEVELS_ART = {
"ja": dict(
    title="日本語の話す力のレベル：CEFR の A1〜C2 は、どんな話し方か",
    desc="日本語の話す力のレベルを表す目安の1つに、CEFR の A1〜C2 の6段階があります。各レベルがどんな話し方か、JLPT の N1〜N5 と CEFR の参考表示の関係、ACTFL のレベル、自分のレベルを知る3つの方法をまとめました。",
    iso="2026-11-13", top_cta=False, kick="話す力のレベル", h1='<span class="nw">日本語の</span><span class="nw">話す力のレベル</span><br><span class="nw">CEFR の A1〜C2 は、</span><span class="nw">どんな話し方か</span>',
    cta="無料でテストを受ける", by="阿吽（AUN）運営・株式会社1900", upd="最終更新日",
    toc="この記事の内容", rel="あわせて読む", more="記事の一覧", rels=("jlpt-speaking-test.html", "scoring.html"),
    body=None),
"en": dict(
    title="Japanese speaking levels: what CEFR A1 to C2 sound like, and how JLPT levels relate",
    desc="One scale used to describe Japanese speaking levels is the CEFR, A1 to C2. What each level sounds like, how JLPT N5 to N1 and the CEFR reference on score reports relate to speaking, the ACTFL levels, and three ways to find out your own level.",
    iso="2026-11-13", top_cta=False, kick="Speaking levels", h1="Japanese speaking levels:<br>what CEFR A1 to C2 sound like",
    cta="Take the test free", by="AUN, run by 1900 Co., Ltd.", upd="Last updated",
    toc="In this article", rel="Read next", more="All articles", rels=("jlpt-speaking-test.html", "scoring.html"),
    body=None),
}

# ---------------------------------------------------------------------------------------------------------------------
# Article 5: passed the JLPT but cannot speak (the six skills as a way to see where one gets stuck, and a self-check)
# ---------------------------------------------------------------------------------------------------------------------
CANT = {
"ja": dict(
    title="JLPT N2 に受かったのに話せないのはなぜ？ 「話せない」を6つに分けて確かめる",
    desc="JLPT は話す力を測っていないので、N2 や N1 に受かっても、話す力がどのくらいかは合格からは分かりません。「話せない」を6つ（伝わる内容・まとまり・流暢さ・文法・語彙・発音）に分けて、録音で自分で確かめる手順をまとめました。",
    iso="2026-11-13", top_cta=False, kick="JLPT と話す力", h1='<span class="nw">JLPT N2 に受かったのに</span><span class="nw">話せないのはなぜ？</span><br><span class="nw">「話せない」を</span><span class="nw">6つに分けて確かめる</span>',
    cta="無料でテストを受ける", by="阿吽（AUN）運営・株式会社1900", upd="最終更新日",
    toc="この記事の内容", rel="あわせて読む", more="記事の一覧", rels=("jlpt-speaking-test.html", "japanese-speaking-levels.html"),
    body=None),
"en": dict(
    title="Passed JLPT N2 but can’t speak Japanese? Six things to check",
    desc="The JLPT does not measure speaking, so passing N2 or N1 does not tell you how well you speak. Split “can’t speak” into six skills (content, organisation, fluency, grammar, vocabulary, pronunciation) and check them yourself with a one-minute recording.",
    iso="2026-11-13", top_cta=False, kick="The JLPT and speaking", h1="Passed JLPT N2 but can’t speak Japanese?<br>Six things to check",
    cta="Take the test free", by="AUN, run by 1900 Co., Ltd.", upd="Last updated",
    toc="In this article", rel="Read next", more="All articles", rels=("jlpt-speaking-test.html", "japanese-speaking-levels.html"),
    body=None),
}


def label_cells(body: str) -> str:
    """Comparison tables: copy each column heading onto its cells (data-label), so phones can show a row as a stacked card."""
    def table(m):
        rows = re.findall(r"<tr>(.*?)</tr>", m.group(0), flags=re.S)
        heads = re.findall(r"<th>(.*?)</th>", rows[0])
        out = m.group(0)
        for r in rows[1:]:
            cells = re.findall(r"<td>(.*?)</td>", r, flags=re.S)
            new = r
            for h, c in zip(heads[1:], cells):
                new = new.replace(f"<td>{c}</td>", f'<td data-label="{html.escape(re.sub("<[^>]+>", "", h), quote=True)}">{c}</td>', 1)
            out = out.replace(r, new, 1)
        return out
    return re.sub(r'<table class="art-cmp[^"]*">.*?</table>', table, body, flags=re.S)


# Each pair of translations shares a revision date, separate from first publication.
for _name, _c, _modified in (
    ("how", HOW, "2026-12-29"),
    ("scoring", SCORING, "2026-12-29"),
    ("jlpt", JLPT, "2026-12-29"),
    ("levels", LEVELS_ART, "2026-12-29"),
    ("cant", CANT, "2026-12-29"),
):
    for _lang in ("ja", "en"):
        _c[_lang]["modified"] = _modified
        _c[_lang]["body"] = (ROOT / f"_tools/articles/{_name}.{_lang}.html").read_text(encoding="utf-8")


PREFIX = {"ja": "/ja/", "en": "/"}   # like the landing page: English at the root, Japanese under /ja/
HUB = "articles.html"
# In the order of the list page: first the questions people search for, then the two about AUN itself.
REG = {"jlpt-speaking-test.html": JLPT, "passed-jlpt-cant-speak.html": CANT, "japanese-speaking-levels.html": LEVELS_ART,
       "how-it-works.html": HOW, "scoring.html": SCORING}
ARTICLES = tuple(REG)
HUB_MODIFIED = max(ABOUT_ISO, *(c["ja"]["modified"] for c in REG.values()))


def link(href: str, lang: str) -> str:
    """Site-absolute link: the two articles live per language, everything else at the root."""
    if re.match(r"https?:|/|#|mailto:", href):
        return href
    return (PREFIX[lang] if href.split("#")[0] in ARTICLES + (HUB,) else "/") + href


def toc(body: str, label: str) -> str:
    items = re.findall(r'<h2 id="([\w-]+)">(.*?)</h2>', body)
    return f'<nav class="art-toc" aria-label="{label}"><p>{label}</p><ol>' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items) + "</ol></nav>"


def article_end(lang: str) -> str:
    home = PREFIX[lang]
    if lang == "ja":
        heading = "覚えた日本語を、実際に話してみませんか？"
        intro = "阿吽（AUN）は、東京のシェアハウスや居酒屋を舞台に、AIのキャラクターと日本語で話すアプリです。言葉に詰まったら、母語で伝えて、日本語で言い直せます。"
        app = "AIと日本語を話すアプリを見る"
        test = f'今の話す力を確かめたい方は、<a href="{home}test/">スピーキングテストの内容をご覧ください</a>。アプリの設定からも受けられます。'
    else:
        heading = "Ready to put your Japanese into practice?"
        intro = "Practise Japanese with AI characters in a Tokyo share house and a neighbourhood izakaya. When you get stuck, say what you mean in your own language, then try again in Japanese."
        app = "Explore the AUN app"
        test = f'Want to check your speaking level? <a href="{home}test/">See how the speaking test works</a>. You can also take it from Settings in the app.'
    return f"""<section class="art-ctaw end">
<h2>{heading}</h2>
<p>{intro}</p>
<p><a href="{home}" class="lp-cta">{app}</a></p>
<p>{test}</p>
</section>"""


def section(c: dict, lang: str, extra: dict, other: str) -> str:
    body = c["body"]
    for k, v in extra.items():
        body = body.replace("{" + k + "}", v)
    assert not re.search(r"\{(?!TOC\})[A-Z0-9]+\}", body), re.findall(r"\{[A-Z0-9]+\}", body)
    body = label_cells(body)
    body = re.sub(r'<a href="([^"]+)"', lambda m: f'<a href="{link(m.group(1), lang)}"', body)
    t = toc(body, c["toc"])
    assert body.count("{TOC}") == 1   # where the button and the contents list go: after the lead (and the facts table)
    # The button sits above the contents list, except where the article has not yet said what the test is (top_cta=False).
    body = body.replace("{TOC}", (f'<p class="art-ctaw"><a href="/test.html" class="lp-cta">{c["cta"]}</a></p>\n' if c.get("top_cta", True) else "") + t)
    return f'''<article class="art" lang="{lang}">
<header class="art-head">
<p class="lp-kick">{c["kick"]}</p>
<h1>{c.get("h1", c["title"])}</h1>
<p class="art-meta">{c["by"]}　｜　{c["upd"]}：<time datetime="{c["modified"]}">{day(c["modified"], lang)}</time>　｜　<a href="{other}" hreflang="{"en" if lang == "ja" else "ja"}" lang="{"en" if lang == "ja" else "ja"}">{"English" if lang == "ja" else "日本語"}</a></p>
</header>
{body}
<aside class="art-rel"><p>{c["rel"]}</p>{"".join(f'<a href="{link(r, lang)}">{REG[r][lang]["title"]}</a>' for r in c["rels"])}<a class="more" href="{link(HUB, lang)}">{c["more"]}</a></aside>
{article_end(lang)}
</article>'''


OG_LOCALE = {"ja": "ja_JP", "en": "en_US"}
SITE_NAME = {"ja": "阿吽 AUN", "en": "AUN"}
OTHER_LANGS = ("id", "vi", "zh", "zh-TW", "ko")   # no article in these yet: the language picker sends them to the English one


def write(name: str, lang: str, title: str, desc: str, urls: dict, ld: list, main: str, og_type: str) -> int:
    """One page in one language: the landing page's head, this page's meta, the shared header and footer."""
    e = lambda s: html.escape(s, quote=True)
    url = urls[lang]
    head = LP.split("<title>")[0].split("<!-- meta:start -->")[0]
    # Japanese is its own page (fixed). The English page also serves the languages that have no article, so the
    # header keeps the visitor's language. No automatic redirect: each address always shows its own language (a link under the title leads to the other).
    attrs = 'lang="ja" data-fixed-lang="ja"' if lang == "ja" else 'lang="en"'
    head = re.sub(r"<html[^>]*>", f'<html {attrs} data-kind="article">', head)
    head = re.sub(r"<!-- 生成ファイル.*?-->", "<!-- 生成ファイル（_tools/build_articles.py）。直すのは _tools/build_articles.py と _tools/articles/ -->", head)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{u}" data-lang="{l}">\n' for l, u in urls.items())
    alts += f'<link rel="alternate" hreflang="x-default" href="{urls["en"]}">\n'
    if lang == "ja":   # for the language picker only (no hreflang: these are not translations)
        alts += "".join(f'<link rel="alternate" href="{urls["en"]}" data-lang="{l}">\n' for l in OTHER_LANGS)
    out = head + f"""<title>{e(title)}｜{SITE_NAME[lang]}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{alts}<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{SITE_NAME[lang]}">
<meta property="og:locale" content="{OG_LOCALE[lang]}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og/og3-{lang}.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="theme-color" content="#0F0F0F">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;700;800&family=Zen+Old+Mincho:wght@700;900&family=Zen+Kaku+Gothic+New:wght@400;500;700&display=swap">
<link rel="stylesheet" href="/lp.css?v={V("lp.css")}">
<link rel="stylesheet" href="/site.css?v={V("site.css")}">
<link rel="stylesheet" href="/how.css?v={CSS_V}">
</head>
<body class="lp hw">
<header id="site-top" class="s-top"></header><script src="/site.js?v={V("site.js")}"></script>
<main>
{main}
</main>
<footer id="site-foot" class="s-foot"></footer>
<script type="module" src="/art.js?v={ART_V}"></script>
</body>
</html>
"""
    dest = ROOT / PREFIX[lang].strip("/") / name
    dest.write_text(out, encoding="utf-8")
    return len(out)


HUB_T = {
"ja": dict(title="阿吽の記事：日本語の話す力と、その確かめ方", name="記事", kick="記事", h1="日本語の話す力と、<br>その確かめ方",
           desc="日本語の話す力について、阿吽（AUN）が書いた記事の一覧です。JLPT に話す試験はあるか、受かったのに話せない理由、話す力のレベルの目安、阿吽のテストの中身と点の決まり方。",
           lead="日本語の話す力について、よく調べられている問いに答える記事です。ほかの試験や枠組みについての説明は、公式サイトで確かめて、出典にリンクしています。",
           groups=("話す力を知る", "阿吽（AUN）について"), upd="更新", last_updated="最終更新日"),
"en": dict(title="AUN articles: Japanese speaking, and how to check it", name="Articles", kick="Articles", h1="Japanese speaking,<br>and how to check it",
           desc="Articles by AUN about spoken Japanese: whether the JLPT has a speaking test, why you can pass and still not speak, what the speaking levels mean, and how the AUN test and its scoring work.",
           lead="Articles that answer common questions about spoken Japanese. Statements about other tests and frameworks are checked on the official sites and linked to the source.",
           groups=("Understanding your speaking", "About AUN"), upd="Updated", last_updated="Last updated"),
}


def crumbs(lang: str, *more) -> dict:
    items = [(SITE_NAME[lang], SITE + PREFIX[lang])] + list(more)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def page(name: str, extras) -> None:
    content = REG[name]
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    urls = {l: f"{SITE}{PREFIX[l]}{name}" for l in content}
    for lang, c in content.items():
        faq_html = re.search(r'<div class="art-faq">(.*?)</div>', c["body"], flags=re.S).group(1)
        faq = re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", faq_html, flags=re.S)
        assert faq, (name, lang)
        url, iso = urls[lang], c.get("iso", DATE)
        ld = [{"@context": "https://schema.org", "@type": "Article", "headline": c["title"], "description": c["desc"], "inLanguage": lang,
               "datePublished": iso, "dateModified": c["modified"], "mainEntityOfPage": url, "image": f"{SITE}/og/og3-{lang}.png",
               "author": {"@type": "Organization", "name": "AUN (阿吽)", "url": SITE + "/"},
               "publisher": {"@type": "Organization", "name": "1900 Co., Ltd.", "alternateName": "株式会社1900", "url": SITE + "/about.html"}},
              {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
               "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faq]},
              crumbs(lang, (HUB_T[lang]["name"], SITE + PREFIX[lang] + HUB), (c["title"], url))]
        size = write(name, lang, c["title"], c["desc"], urls, ld,
                     section(c, lang, extras(lang), PREFIX["en" if lang == "ja" else "ja"] + name), "article")
        n = len(strip(c["body"])) if lang == "ja" else len(strip(c["body"]).split())
        print(f"wrote {PREFIX[lang].strip('/')}/{name}: {size} bytes, {n} {'chars' if lang == 'ja' else 'words'}")


def hub() -> None:
    """The list of articles: the way in for readers and for crawlers (every article is one link from here)."""
    urls = {l: f"{SITE}{PREFIX[l]}{HUB}" for l in PREFIX}
    for lang, t in HUB_T.items():
        about = ABOUT[lang]
        entries = {n: c[lang] for n, c in REG.items()}
        entries[about["slug"]] = dict(about, modified=ABOUT_ISO)
        names = [*ARTICLES[:3], about["slug"], *ARTICLES[3:]]

        def card(n):
            entry = entries[n]
            iso = entry["modified"]
            return (f'<li><a href="{PREFIX[lang]}{n}"><strong>{entry["title"]}</strong><span>{entry["desc"]}</span>'
                    f'<time datetime="{iso}">{t["upd"]}：{day(iso, lang)}</time></a></li>')

        other = "en" if lang == "ja" else "ja"
        main = f"""<article class="art art-hub" lang="{lang}">
<header class="art-head">
<p class="lp-kick">{t["kick"]}</p>
<h1>{t["h1"]}</h1>
<p class="art-meta">{t["last_updated"]}：<time datetime="{HUB_MODIFIED}">{day(HUB_MODIFIED, lang)}</time>　｜　<a href="{PREFIX[other]}{HUB}" hreflang="{other}" lang="{other}">{"English" if lang == "ja" else "日本語"}</a></p>
</header>
<p class="art-lead">{t["lead"]}</p>
<h2>{t["groups"][0]}</h2>
<ul class="art-list">{"".join(card(n) for n in names[:3])}</ul>
<h2>{t["groups"][1]}</h2>
<ul class="art-list">{"".join(card(n) for n in names[3:])}</ul>
{article_end(lang)}
</article>"""
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": t["title"], "description": t["desc"], "inLanguage": lang, "url": urls[lang],
               "dateModified": HUB_MODIFIED, "mainEntity": {"@type": "ItemList", "itemListElement": [
                   {"@type": "ListItem", "position": i + 1, "url": f"{SITE}{PREFIX[lang]}{n}", "name": entries[n]["title"]} for i, n in enumerate(names)]}},
              crumbs(lang, (t["name"], urls[lang]))]
        print(f"wrote {PREFIX[lang].strip('/')}/{HUB}: {write(HUB, lang, t['title'], t['desc'], urls, ld, main, 'website')} bytes")


def sitemap() -> None:
    """The articles and their list, each language with its alternates (build_lang_pages.py keeps whatever else is listed)."""
    sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    sm = re.sub(r"<url><loc>[^<]*/(?:" + "|".join(re.escape(a) for a in ARTICLES + (HUB,)) + r")</loc>.*?</url>\n", "", sm)
    add = ""
    for name in (HUB,) + ARTICLES:
        iso = HUB_MODIFIED if name == HUB else REG[name]["ja"]["modified"]
        urls = {l: f"{SITE}{PREFIX[l]}{name}" for l in PREFIX}
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{u}"/>' for l, u in urls.items())
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{urls["en"]}"/>'
        add += "".join(f"<url><loc>{u}</loc><lastmod>{iso}</lastmod>{alts}</url>\n" for u in urls.values())
    (ROOT / "sitemap.xml").write_text(sm.replace("</urlset>", add + "</urlset>"), encoding="utf-8")
    print("updated sitemap.xml")


CAP = {"ja": ["テスト中の画面。答えに足りない所があると、AI が聞き返します。", "AI の振り返りの例。伝わりにくいかもしれない所と、言い換えの例。", "日本人が聞いた結果の例。話せる場面と、6つの力の点。"],
       "en": ["The test screen. If something is missing from an answer, the AI asks a follow-up.", "A sample AI review: a place that may have been hard to understand, and another way to say it.", "A sample result from the Japanese listener: a situation you can handle, and six scores."]}


def how_extras(lang):
    p = pictures(lang)
    return {"PIC1": fig(p[0], CAP[lang][0]), "PIC2": fig(p[1], CAP[lang][1]), "PIC3": fig(p[2], CAP[lang][2]), "CARDS": cards(lang)}


page("how-it-works.html", how_extras)
page("scoring.html", lambda lang: {"LEVELS": levels(lang), "CARDS": cards(lang)})
for _n in ("jlpt-speaking-test.html", "japanese-speaking-levels.html", "passed-jlpt-cant-speak.html"):
    page(_n, lambda lang: {"CARDS": cards(lang)})
hub()
sitemap()
