// Articles: keep the existing view and test CTA events, and measure exits separately in GA.
import { src } from "./src.js";

let send = null;
const early = [];
const track = (...a) => { if (send) send(...a); else if (early.length < 20) early.push(a); };
import("./fb.js?v=20261112c").then(m => { send = m.track; early.splice(0).forEach(a => send(...a)); }).catch(() => { early.length = 0; });

track("view");
// Until 11/12 both languages shared one address and headings were #ja-result, #en-levels: old links still land.
const old = /^#(ja|en)-([\w-]+)$/.exec(location.hash);
if (old && document.getElementById(old[2])) location.replace("#" + old[2]);
const tag = src();
const tagged = !tag.startsWith("ref:") && tag !== "direct" && tag !== "other";

function exitEvent(dest) {
  // The English article can have a shared menu in another language.
  if (/^\/(?:ja\/|ko\/|zh\/|zh-tw\/|vi\/|id\/|th\/)?$/.test(dest)) return "article_app_click";
  if (/^\/(?:ja\/)?what-is-aun\.html$/.test(dest)) return "article_about_click";
  if (dest === "/test.html" || /^\/(?:ja\/|ko\/|zh\/|zh-tw\/|vi\/|id\/)?test\/$/.test(dest)) return "article_test_click";
}

function trackExit(a, event) {
  if (typeof window.gtag !== "function") return;
  const placement = a.closest("#site-top") ? "header" : a.closest("#site-foot") ? "footer" :
    a.closest(".art-ctaw.end") ? "end" : a.closest(".art-ctaw") ? "top" :
    a.closest(".art-list") ? "list" : "article";
  window.gtag("event", event, {
    article: location.pathname, lang: document.documentElement.lang, placement, dest: a.pathname
  });
}

document.addEventListener("click", e => {
  const a = e.target.closest && e.target.closest("a[href]");
  if (!a || a.origin !== location.origin) return;
  const event = exitEvent(a.pathname);
  const art = /^(\/ja)?\/(how-it-works|scoring|jlpt-speaking-test|japanese-speaking-levels|passed-jlpt-cant-speak|articles)\.html([?#]|$)/.test(a.getAttribute("href"));
  if (tagged && (event || art)) {
    const url = new URL(a.href);
    if (!url.searchParams.has("src") && !url.searchParams.has("ref")) {
      url.searchParams.set("src", tag);
      a.href = url.href;
    }
  }
  if (event) trackExit(a, event);
  if (a.pathname !== "/test.html") return;
  track("cta", {}, { placement: a.closest("header") ? "header" : a.closest("footer") ? "footer" : "article" });
});
