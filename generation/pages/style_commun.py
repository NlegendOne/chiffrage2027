# -*- coding: utf-8 -*-
"""Feuille de style commune aux pages « Le budget » et « Et pour moi ? ».
Chaque script de page l'intègre telle quelle dans son HTML (page autonome)."""

CSS = r"""
:root{
  /* Plan : papier clair, encre graphite, une couleur d'interface (pétrole) pour tout ce qui est vérifié ou cliquable ;
     couleurs sémantiques réservées aux verdicts, jamais à un candidat ; une colonne mobile, deux au-delà de 760 px */
  --bg:#f3f4f2; --surface:#ffffff; --ink:#191c1f; --ink-2:#3f464e; --muted:#5b636c;
  --line:#d7dadd; --track:#eceeed; --mark:#0d6e75; --mark-soft:#d9eeee; --mark-2:#8a949e; --focus:#0d6e75;
  --accent:#0d6e75; --accent-ink:#ffffff; --accent-tint:#e2f1f1;
  --warn:#9a5d00; --warn-tint:#fbf1de;
  --v-ok:#2b8a57; --v-over:#b06c00; --v-under:#7656c9; --v-risk:#c4314b; --v-nv:#6e7b8a;
  --v-ok-t:#e5f3eb; --v-over-t:#faefdc; --v-under-t:#eeeafa; --v-risk-t:#fbe6ea; --v-nv-t:#eceff2;
  --font-display:"Iowan Old Style","Palatino Linotype",Palatino,"Book Antiqua",Georgia,serif;
  --font-body:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  --r:12px; --gap:16px; --shadow:0 1px 2px rgba(20,30,40,.06),0 4px 14px rgba(20,30,40,.06);
  color-scheme:light;
}
@media (prefers-color-scheme:dark){
  :root:not([data-theme="light"]){
    --bg:#131618; --surface:#1c2023; --ink:#eceef0; --ink-2:#c4c9ce; --muted:#a0a7ae;
    --line:#343a40; --track:#262b2f; --mark:#4fb3b9; --mark-soft:#173336; --mark-2:#7d8792; --focus:#4fb3b9;
    --accent:#4fb3b9; --accent-ink:#0e1517; --accent-tint:#173336;
    --warn:#e0a648; --warn-tint:#2e2414;
    --v-ok:#38a06a; --v-over:#bf821a; --v-under:#9583e3; --v-risk:#de5a73; --v-nv:#7f8b98;
    --v-ok-t:#163024; --v-over-t:#2f2513; --v-under-t:#241f3a; --v-risk-t:#371a21; --v-nv-t:#252b31;
    --shadow:none; color-scheme:dark;
  }
}
:root[data-theme="dark"]{
  --bg:#131618; --surface:#1c2023; --ink:#eceef0; --ink-2:#c4c9ce; --muted:#a0a7ae;
  --line:#343a40; --track:#262b2f; --mark:#4fb3b9; --mark-soft:#173336; --mark-2:#7d8792; --focus:#4fb3b9;
  --accent:#4fb3b9; --accent-ink:#0e1517; --accent-tint:#173336;
  --warn:#e0a648; --warn-tint:#2e2414;
  --v-ok:#38a06a; --v-over:#bf821a; --v-under:#9583e3; --v-risk:#de5a73; --v-nv:#7f8b98;
  --v-ok-t:#163024; --v-over-t:#2f2513; --v-under-t:#241f3a; --v-risk-t:#371a21; --v-nv-t:#252b31;
  --shadow:none; color-scheme:dark;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 var(--font-body)}
a{color:var(--ink);text-underline-offset:2px}
:focus-visible{outline:2px solid var(--focus);outline-offset:2px;border-radius:4px}
.wrap{max-width:1080px;margin:0 auto;padding:0 16px}
h1,h2,h3{font-family:var(--font-display);font-weight:600;line-height:1.2;text-wrap:balance;margin:0}
h1{font-size:clamp(1.65rem,6vw,2.5rem)}
h2{font-size:clamp(1.3rem,4.4vw,1.75rem)}
h3{font-size:1.05rem;font-family:var(--font-body)}
p{margin:0}
.lede{color:var(--ink-2);max-width:65ch}
.small{font-size:.875rem}
.muted{color:var(--muted)}
.tab{font-variant-numeric:tabular-nums}
header.top{padding:28px 0 12px;display:grid;gap:10px}
.kicker{font-size:.8rem;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.meta-line{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:.875rem;color:var(--ink-2)}
nav.sections{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line)}
nav.sections ul{list-style:none;margin:0 auto;padding:8px 16px;display:flex;gap:8px;overflow-x:auto;max-width:1080px;scrollbar-width:none}
nav.sections a{display:block;white-space:nowrap;padding:6px 12px;border:1px solid var(--line);border-radius:999px;text-decoration:none;font-size:.875rem;background:var(--surface)}
section.panel{padding:28px 0;border-bottom:1px solid var(--line);display:grid;gap:14px;scroll-margin-top:56px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:14px}
.notice{display:flex;gap:12px;align-items:flex-start;justify-content:space-between;background:var(--surface);border:1px dashed var(--mark-2);border-radius:var(--r);padding:12px 14px;font-size:.9rem;margin:8px 0 4px}
.notice[hidden]{display:none}
.btn{font:inherit;font-size:.875rem;color:var(--ink);background:var(--surface);border:1px solid var(--mark-2);border-radius:8px;padding:6px 12px;cursor:pointer;min-height:36px}
.btn:hover{border-color:var(--ink)}
.num{font:inherit;color:inherit;background:none;border:0;padding:0;margin:0;cursor:pointer;text-decoration:underline dotted;text-decoration-thickness:1px;text-underline-offset:3px;font-variant-numeric:tabular-nums}
.num:hover{text-decoration-style:solid}
.src{font:inherit;font-size:.78rem;color:var(--ink-2);background:var(--track);border:0;border-radius:6px;padding:2px 7px;cursor:pointer;min-height:24px}
.src:hover{color:var(--ink)}
.nul{font-style:italic;color:var(--muted)}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:12px}
.tile{display:grid;gap:6px;align-content:start}
.tile .lab{font-size:.8rem;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
.tile .big{font-family:var(--font-display);font-size:clamp(1.7rem,7vw,2.3rem);line-height:1.1}
.tile .per{font-size:.82rem;color:var(--ink-2)}
.tile .exp{font-size:.88rem;color:var(--ink-2)}
.legend{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:.85rem;color:var(--ink-2);align-items:center}
.k-dot{display:inline-block;width:12px;height:12px;border-radius:50%;background:var(--ink);box-shadow:0 0 0 2px var(--surface);vertical-align:-1px;margin-right:6px}
.k-bar{display:inline-block;width:22px;height:10px;border-radius:4px;background:var(--mark);vertical-align:0;margin-right:6px}
.k-line{display:inline-block;width:0;height:14px;border-left:2px solid var(--ink);vertical-align:-2px;margin-right:6px}
.k-dash{display:inline-block;width:0;height:14px;border-left:2px dashed var(--ink-2);vertical-align:-2px;margin-right:6px}
.chart{display:grid;gap:10px}
.axis{position:relative;height:20px;font-size:.75rem;color:var(--muted)}
.axis-row{padding:0 15px}
.axis span{position:absolute;transform:translateX(-50%);white-space:nowrap}
.axis span:first-child{transform:none}
.axis span:last-child{transform:translateX(-100%)}
.axis-cap{font-size:.78rem;color:var(--muted)}
.row{display:grid;gap:8px}
.who{display:flex;flex-wrap:wrap;gap:2px 10px;align-items:baseline}
.who strong{font-size:1rem}
.who .ver{font-size:.8rem;color:var(--muted)}
.who .ver button{font-size:.8rem}
.track{position:relative;height:30px;background:var(--track);border-radius:6px}
.track .tick{position:absolute;top:0;bottom:0;width:1px;background:var(--line)}
.track .zero{position:absolute;top:-3px;bottom:-3px;width:2px;background:var(--mark-2)}
.track .bar{position:absolute;top:8px;height:14px;border-radius:4px;background:var(--mark);border:0;padding:0;cursor:pointer;min-width:4px}
.track .dot{position:absolute;top:8px;width:14px;height:14px;margin-left:-7px;border-radius:50%;background:var(--ink);box-shadow:0 0 0 2px var(--surface);border:0;padding:0;cursor:pointer}
.track .need{position:absolute;top:-4px;bottom:-4px;width:0;border-left:2px solid var(--ink)}
.track .need.pi{border-left:2px dashed var(--ink-2)}
.vals{display:grid;gap:4px 16px;grid-template-columns:1fr;margin:0;font-size:.9rem}
.vals div{display:flex;flex-wrap:wrap;gap:0 8px}
.vals dt{color:var(--muted)}
.vals dd{margin:0}
.calc{font-size:.82rem;color:var(--ink-2)}
.apart{font-size:.85rem;border-left:3px double var(--mark-2);padding:4px 0 4px 10px;display:grid;gap:4px}
.tip{position:relative;display:inline-block}
.tip-btn{font:inherit;font-size:.75rem;line-height:1;width:20px;height:20px;border-radius:50%;border:1px solid var(--mark-2);background:var(--surface);color:var(--ink);cursor:pointer;padding:0;vertical-align:1px}
.tip-body{position:fixed;z-index:6;left:16px;right:16px;bottom:16px;background:var(--surface);color:var(--ink);border:1px solid var(--mark-2);border-radius:8px;padding:10px 12px;font-size:.82rem;line-height:1.4;box-shadow:0 6px 20px rgba(0,0,0,.18)}
.tip-body[hidden]{display:none}
.sep{border:0;border-top:1px solid var(--line);margin:4px 0}
.nc-list{display:grid;gap:10px}
.filters{display:grid;gap:8px}
.chips{display:flex;gap:6px;overflow-x:auto;padding-bottom:4px;scrollbar-width:thin}
.chip{font:inherit;font-size:.82rem;white-space:nowrap;color:var(--ink);background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:5px 11px;cursor:pointer;min-height:32px}
.chip[aria-pressed="true"]{background:var(--ink);color:var(--surface);border-color:var(--ink)}
.cards{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:2px 2px 10px;scrollbar-width:thin}
.cards .card{flex:0 0 86%;scroll-snap-align:start;display:grid;grid-template-columns:minmax(0,1fr);gap:8px;align-content:start}
.card .who strong{font-size:.95rem}
.card .mes{font-weight:600;font-size:.95rem}
.card dl{margin:0;display:grid;gap:6px;font-size:.88rem}
.card dt{font-size:.75rem;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
.card dd{margin:0}
.verdict{display:inline-flex;align-items:center;gap:6px;font-size:.82rem;font-weight:600;border-radius:6px;padding:3px 8px;border:1.5px solid var(--ink-2);width:fit-content;max-width:100%}
.verdict .sym{font-size:.9rem;line-height:1}
.v-coherent{border-style:solid}
.v-surestime,.v-sous-estime{background:var(--track)}
.v-a-risque{border-style:dashed}
.v-non-verifiable{border-style:dotted;color:var(--ink-2)}
.count{font-size:.85rem;color:var(--muted)}
.rank-list{display:grid;gap:10px}
.rk{display:grid;gap:8px;grid-template-columns:auto 1fr;align-items:start}
.rk .pos{font-family:var(--font-display);font-size:1.5rem;line-height:1;min-width:2.2ch;text-align:right}
.rk .pos small{display:block;font-family:var(--font-body);font-size:.7rem;color:var(--muted);text-align:right}
.rk .body{display:grid;gap:6px}
.rk .tot{font-size:.95rem}
.crit{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:2px 14px;font-size:.84rem}
.crit span.pips{letter-spacing:2px;margin:0 4px}
.chk{list-style:none;padding:0;margin:4px 0;display:grid;gap:4px;font-size:.86rem}
.chk .yn{display:inline-block;min-width:3ch;font-weight:600;color:var(--accent)}
.chk .yn.no{color:var(--muted)}
.rkd{margin-top:4px;font-size:.88rem}
.rkd h4{margin:10px 0 4px;font-size:.92rem}
.mini{border-collapse:collapse;width:100%;font-size:.84rem;margin:4px 0}
.mini th,.mini td{text-align:left;padding:4px 6px;border-bottom:1px solid var(--track);vertical-align:top}
.mini td:nth-child(n+2),.mini th:nth-child(n+2){text-align:right;white-space:nowrap}
.mini small{color:var(--muted)}
.badge{display:inline-block;font-size:.75rem;border:1px solid var(--mark-2);border-radius:6px;padding:1px 7px;margin-right:6px;color:var(--ink-2)}
.badge.warn{border-style:dashed;color:var(--ink)}
.explain{display:grid;gap:8px;max-width:72ch;font-size:.93rem}
.explain ul{margin:0;padding-left:20px;display:grid;gap:4px}
footer.foot{padding:28px 0 48px;display:grid;gap:16px;font-size:.9rem}
footer.foot ol,footer.foot ul{margin:0;padding-left:20px;display:grid;gap:4px}
footer .mention{font-weight:600}
details summary{cursor:pointer}
.srclist{display:grid;gap:6px;margin-top:8px;font-size:.84rem}
.sheet-back{position:fixed;inset:0;background:rgba(0,0,0,.35);z-index:20;display:flex;align-items:flex-end;justify-content:center}
.sheet-back[hidden]{display:none}
.sheet{background:var(--surface);color:var(--ink);width:100%;max-width:560px;max-height:80vh;overflow:auto;border-radius:14px 14px 0 0;padding:16px 16px 22px;display:grid;gap:10px;box-shadow:0 -6px 30px rgba(0,0,0,.25)}
.sheet h3{font-family:var(--font-display);font-size:1.1rem}
.sheet .s-item{display:grid;gap:2px;font-size:.88rem;border-top:1px solid var(--line);padding-top:8px}
.sheet .s-calc{font-size:.9rem;background:var(--track);border-radius:8px;padding:8px 10px}

/* ---- couche visuelle ---- */
header.top{padding:24px 0 10px}
.hero{background:linear-gradient(180deg,var(--accent-tint),var(--bg));border-bottom:1px solid var(--line)}
.kicker{color:var(--accent);font-weight:600}
.strip{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-top:6px}
.strip .st{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:10px 12px;box-shadow:var(--shadow);display:grid;gap:2px}
.strip .st b{font-family:var(--font-display);font-size:1.7rem;line-height:1.1;color:var(--accent);font-weight:600}
.strip .st span{font-size:.82rem;color:var(--ink-2)}
.notice{background:var(--warn-tint);border:1px solid var(--line);border-left:4px solid var(--warn)}
.card{box-shadow:var(--shadow);border-radius:var(--r)}
nav.sections a{border-color:var(--line)}
nav.sections a:hover{border-color:var(--accent);color:var(--accent)}
h2 .n{display:inline-grid;place-items:center;width:1.6em;height:1.6em;border-radius:50%;background:var(--accent);color:var(--accent-ink);font-family:var(--font-body);font-size:.7em;font-weight:700;margin-right:.45em;vertical-align:.12em}
.takeaway{border-left:4px solid var(--accent);background:var(--surface);border-radius:0 var(--r) var(--r) 0;padding:10px 14px;font-size:.95rem;max-width:72ch;box-shadow:var(--shadow)}
.num{text-decoration-color:var(--accent)}
.src{background:var(--accent-tint);color:var(--accent);font-weight:600}
.src:hover{background:var(--accent);color:var(--accent-ink)}
.tile{border-top:4px solid var(--accent)}
.tile .big{color:var(--ink)}
.mini{display:grid;gap:4px;font-size:.75rem;color:var(--muted)}
.gauge{position:relative;height:10px;border-radius:5px;background:var(--track)}
.gauge .fill{position:absolute;left:0;top:0;bottom:0;border-radius:5px;background:var(--accent)}
.gauge .mk{position:absolute;top:-4px;bottom:-4px;border-left:2px dashed var(--ink-2)}
.pair{display:grid;grid-template-columns:auto 1fr auto;gap:4px 8px;align-items:center}
.pair i{display:block;height:8px;border-radius:4px;background:var(--accent)}
.pair i.alt{background:var(--mark-2)}
.track .bar{background:var(--mark)}
.k-bar{background:var(--mark)}
.apart{border-left:4px solid var(--v-risk);background:var(--v-risk-t);border-radius:0 8px 8px 0;padding:8px 10px}
.apart.none{border-left-color:var(--line);background:var(--track)}
.pill{display:inline-flex;align-items:center;gap:6px;font-size:.86rem;font-weight:600;border-radius:999px;padding:4px 10px;width:max-content;max-width:100%}
.pill.ok{background:var(--v-ok-t);color:var(--v-ok)}
.pill.mid{background:var(--v-over-t);color:var(--v-over)}
.pill.ko{background:var(--v-risk-t);color:var(--v-risk)}
.pill.nv{background:var(--v-nv-t);color:var(--ink-2)}
.distrib{display:flex;height:34px;border-radius:8px;overflow:hidden;gap:2px;background:var(--surface)}
.distrib button{border:0;padding:0;cursor:pointer;color:#fff;font:600 .8rem var(--font-body);min-width:22px;display:grid;place-items:center}
.distrib button[aria-pressed="true"]{outline:3px solid var(--ink);outline-offset:-3px}
.dl{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:.84rem;color:var(--ink-2)}
.dl span i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:6px;vertical-align:0}
.c-ok{background:var(--v-ok)} .c-over{background:var(--v-over)} .c-under{background:var(--v-under)} .c-risk{background:var(--v-risk)} .c-nv{background:var(--v-nv)}
.verdict{border:0}
.v-coherent{background:var(--v-ok-t);color:var(--v-ok)}
.v-surestime{background:var(--v-over-t);color:var(--v-over)}
.v-sous-estime{background:var(--v-under-t);color:var(--v-under)}
.v-a-risque{background:var(--v-risk-t);color:var(--v-risk)}
.v-non-verifiable{background:var(--v-nv-t);color:var(--ink-2)}
.cards .card{border-top:5px solid var(--v-nv)}
.cards .card.s-coherent{border-top-color:var(--v-ok)}
.cards .card.s-surestime{border-top-color:var(--v-over)}
.cards .card.s-sous-estime{border-top-color:var(--v-under)}
.cards .card.s-a-risque{border-top-color:var(--v-risk)}
.chip[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:var(--accent-ink)}
.score{display:grid;grid-template-columns:1fr auto;gap:10px;align-items:center}
.score .sb{height:12px;border-radius:6px;background:var(--track);overflow:hidden}
.score .sb i{display:block;height:100%;background:var(--accent);border-radius:6px}
.crit span.pips{color:var(--accent)}
.rk .pos{color:var(--accent)}
.rk.top1{border-left:5px solid var(--accent)}
.badge.warn{border-color:var(--warn);color:var(--warn);background:var(--warn-tint)}
footer.foot{border-top:4px solid var(--accent);margin-top:12px}
@media (min-width:760px){
  .strip{grid-template-columns:repeat(4,minmax(0,1fr))}
  .tip{position:relative}
  .tip-body{position:absolute;left:-8px;right:auto;bottom:auto;top:26px;width:300px}
  .sheet-back{align-items:center}
  .sheet{border-radius:14px}
  .vals{grid-template-columns:repeat(2,minmax(0,1fr))}
  .row{grid-template-columns:220px 1fr;column-gap:20px}
  .row > .who{grid-row:span 4;flex-direction:column;gap:2px}
  .row > :not(.who){grid-column:2}
  .axis-row{grid-template-columns:220px 1fr;column-gap:20px;display:grid}
  .axis-row > .axis{grid-column:2}
  .cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));overflow:visible}
  .cards .card{flex:none}
}
@media (prefers-reduced-motion:no-preference){
  .chip,.btn,.num,.bar,.dot{transition:background-color .15s ease,color .15s ease,border-color .15s ease}
  .sheet{animation:up .18s ease-out}
  @keyframes up{from{transform:translateY(12px);opacity:.6}to{transform:none;opacity:1}}
}
"""


def write(path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(CSS)
