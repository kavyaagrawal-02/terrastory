"""Build the Terrastory site from data.py.  Usage: python3 gen.py <repo_dir>"""
import sys, os, re, json, html
sys.path.insert(0, os.path.dirname(__file__))
from data import AUDIENCES, STYLES, FORMATS

R = sys.argv[1]
SITE = "https://kavyaagrawal-02.github.io/terrastory/"
E = lambda s: html.escape(s, quote=True)

src = open(os.path.join(R, "index.html")).read()
SYMBOLS = src[src.index("  <!-- Reusable symbols -->"):src.index('  <header class="site-header"')]
_h = src.index('<svg class="hero-contours"')
CONTOURS = src[_h:src.index("</svg>", _h) + 6]
_l = src.index("    <!-- LAYERS -->")
LAYERS = src[_l:src.index("</section>", _l) + 10]
LAYERS = LAYERS.replace("We bring the right ones together", "We bring the right ones together")

ALL = [(a, s) for a in AUDIENCES for s in a["services"]]


def icon(a, cls="aud-icon"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{a["icon"]}</svg>'


def money(n):
    return "₹{:,}".format(n)


def price_text(a, p):
    if isinstance(p, tuple):
        return f"{money(p[0])} – {money(p[1])}"
    return f"From {money(p)}"


def price_min(p):
    return p[0] if isinstance(p, tuple) else p


# ------------------------------------------------------------------ chrome
def head(title, desc, page, ld=None, noindex=False):
    url = SITE + ("" if page == "index.html" else page)
    lds = "".join('\n  <script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + "</script>" for o in (ld or []))
    robots = '<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'
    return f'''<!doctype html>
<html lang="en-IN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{E(title)}</title>
  <meta name="description" content="{E(desc)}">
  {robots}
  <meta name="theme-color" content="#F6F1E7" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#14202B" media="(prefers-color-scheme: dark)">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="images/apple-touch-icon.png">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Terrastory">
  <meta property="og:title" content="{E(title)}">
  <meta property="og:description" content="{E(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}images/og-image.jpg">
  <meta property="og:locale" content="en_IN">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..650;1,9..144,300..500&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Kalam:wght@400&display=swap">
  <link rel="stylesheet" href="style.css">
  <script>try {{ var t = localStorage.getItem('ts-theme'); if (t) document.documentElement.dataset.theme = t; }} catch (e) {{}}</script>{lds}
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
'''


def header(active=""):
    aud_active = any(a["page"] == active for a in AUDIENCES)
    subs = "\n".join(
        f'              <li><a href="{a["page"]}"{" aria-current=\"page\"" if a["page"] == active else ""}>{icon(a, "sub-icon")}<span class="sub-title">{E(a["name"])}</span><span class="sub-text">{E(a["door"])}</span></a></li>'
        for a in AUDIENCES)
    nav = [("services.html", "All services"), ("index.html#work", "Work"), ("index.html#about", "About")]
    lis = "\n".join(f'          <li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in nav)
    return f'''  <header class="site-header" id="top">
    <div class="wrap header-inner">
      <a class="brand" href="index.html" aria-label="Terrastory home">
        <svg class="brand-mark" aria-hidden="true"><use href="#compass"/></svg>
        <span class="brand-name">Terrastory</span>
      </a>
      <nav class="site-nav" id="site-nav" aria-label="Main">
        <ul>
          <li class="has-sub{' is-current' if aud_active else ''}">
            <button class="sub-toggle" type="button" aria-expanded="false" aria-controls="who-menu">Who it's for<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5"/></svg></button>
            <ul class="submenu submenu-wide" id="who-menu">
{subs}
            </ul>
          </li>
{lis}
          <li class="nav-order"><a class="btn btn-primary" href="enquire.html">Enquire</a></li>
        </ul>
      </nav>
      <div class="header-actions">
        <button class="theme-toggle" type="button" aria-label="Switch to night map" title="Night map">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path class="sun" d="M12 4V2m0 20v-2m8-8h2M2 12h2m13.7-5.7 1.4-1.4M4.9 19.1l1.4-1.4m0-11.4L4.9 4.9m14.2 14.2-1.4-1.4M12 17a5 5 0 1 0 0-10 5 5 0 0 0 0 10z"/><path class="moon" d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>
        </button>
        <button class="viewing" type="button" data-chooser-open hidden><span class="viewing-label">Viewing as</span> <span class="viewing-name"></span></button>
        <a class="btn btn-primary btn-sm header-cta" href="enquire.html">Enquire</a>
        <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu">
          <span></span><span></span>
        </button>
      </div>
    </div>
  </header>'''


def footer():
    half = (len(AUDIENCES) + 1) // 2
    col = lambda xs: "\n".join(f'          <li><a href="{a["page"]}">{E(a["name"])}</a></li>' for a in xs)
    return f'''  <footer class="site-footer">
    <div class="wrap footer-grid footer-grid-4">
      <div class="footer-brand">
        <a class="brand" href="index.html">
          <svg class="brand-mark" aria-hidden="true"><use href="#compass"/></svg>
          <span class="brand-name">Terrastory</span>
        </a>
        <p>Every place has a story. We map it.</p>
      </div>
      <nav aria-label="Who it's for">
        <h2 class="footer-h">Who it's for</h2>
        <ul>
{col(AUDIENCES[:half])}
        </ul>
      </nav>
      <nav aria-label="More audiences">
        <h2 class="footer-h footer-h-spacer" aria-hidden="true">&nbsp;</h2>
        <ul>
{col(AUDIENCES[half:])}
        </ul>
      </nav>
      <nav aria-label="Company">
        <h2 class="footer-h">Studio</h2>
        <ul>
          <li><a href="services.html">All services</a></li>
          <li><a href="index.html#work">Work</a></li>
          <li><a href="index.html#about">About</a></li>
          <li><a href="index.html#faq">FAQ</a></li>
          <li><a href="enquire.html">Enquire</a></li>
          <li><a href="privacy.html">Privacy</a></li>
          <li><a href="terms.html">Terms</a></li>
          <li data-requires="email"><a data-email href="enquire.html">Email</a></li>
          <li data-requires="instagram"><a data-instagram href="#" rel="noopener">Instagram</a></li>
          <li data-requires="linkedin"><a data-linkedin href="#" rel="noopener">LinkedIn</a></li>
        </ul>
      </nav>
    </div>
    <div class="wrap footer-fine">
      <p>Data credits: Contains modified Copernicus Sentinel data; Landsat imagery courtesy of USGS; map data © OpenStreetMap contributors. India boundaries as per Survey of India.</p>
      <p>Maps and reports are for information and design purposes. They are not legal, survey or engineering documents.</p>
      <p>© 2026 Terrastory. All rights reserved.</p>
    </div>
  </footer>'''


def chooser():
    opts = "\n".join(f'''        <li><a class="pick" href="{a["page"]}" data-pick="{a["id"]}">{icon(a, "pick-icon")}<span class="pick-name">{E(a["name"])}</span><span class="pick-text">{E(a["door"])}</span></a></li>''' for a in AUDIENCES)
    return f'''  <dialog class="chooser" id="chooser" aria-labelledby="chooser-title">
    <div class="chooser-inner">
      <button class="chooser-close" type="button" data-chooser-close aria-label="Close">×</button>
      <p class="coord">28.61°N · 77.21°E <span>Welcome to Terrastory</span></p>
      <h2 id="chooser-title">Who are you looking for maps as?</h2>
      <p class="chooser-sub">Choose one and we'll show you only the maps made for you. You can change this anytime.</p>
      <ul class="picks" role="list">
{opts}
      </ul>
      <div class="chooser-foot">
        <a class="btn btn-ghost" href="services.html" data-pick="all">Show me all services</a>
        <a class="btn btn-ghost" href="enquire.html" data-pick="other">Something else</a>
      </div>
    </div>
  </dialog>'''


def strip_coords(body):
    # keep the first coordinate line on pages with a page hero; drop the rest
    pat = re.compile(r'[ \t]*<p class="coord">[^\n]*?</p>\n')
    first = [True]
    def rep(m):
        if first[0] and '<section class="page-hero' in body[:m.start()]:
            first[0] = False
            return m.group(0)
        return ""
    return pat.sub(rep, body)


def page(name, title, desc, body, active="", ld=None, noindex=False):
    if not name in ("privacy.html", "terms.html", "404.html"):
        body = strip_coords(body)
    out = (head(title, desc, name, ld, noindex) + SYMBOLS + header(active) + '\n\n  <main id="main">\n' + body
           + '\n  </main>\n\n' + chooser() + '\n' + footer() + '\n\n  <script src="script.js" defer></script>\n</body>\n</html>\n')
    open(os.path.join(R, name), "w").write(out)


# ------------------------------------------------------------------ blocks
GENERAL_FAQ = [
    ("Do I need to know anything about maps or GIS?", "No. Send a location and tell us what the map is for. We handle the rest."),
    ("What do you deliver?", "High-resolution digital and print-ready files in the formats you need. We don't ship physical prints, but printing can be arranged as a custom order."),
    ("How is the price decided?", "Smaller items start from the price shown. Larger projects show a range, and the final price is customised after we understand your place and needs."),
    ("How do I pay?", "After you approve the quote. Personal orders are paid upfront; projects are 50% in advance and 50% on delivery."),
    ("How many revisions are included?", "Two rounds of revisions are included. Extra rounds are quoted separately."),
    ("Are your maps legal or survey documents?", "No. Our maps and reports are for information, design and screening. They are not legal, survey, valuation or engineering documents."),
    ("Can I ask for something that isn't listed?", "Yes. Tell us your place and your idea, and we'll suggest what's possible."),
]


def faq_block(items, coord="22.57°N 88.36°E", place="Kolkata", title="Questions", sid="faq"):
    d = "\n".join(f'''          <details>
            <summary>{E(q)}</summary>
            <p>{E(a)}</p>
          </details>''' for q, a in items)
    return f'''    <section class="section" id="{sid}">
      <div class="wrap faq-grid">
        <div>
          <p class="coord">{coord} <span>{place}</span></p>
          <h2>{title}</h2>
        </div>
        <div class="faq-list">
{d}
        </div>
      </div>
    </section>
'''


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


STEPS = [("Tell us the place", "A Google Maps pin, an address or coordinates, and what the map is for."),
         ("Get a quote", "We suggest the right map, style and format, and confirm price and timing."),
         ("Approve a preview", "You see a watermarked preview. Two rounds of changes are included."),
         ("Receive your files", "Final digital and print-ready files, delivered after payment.")]


def steps_block(coord="12.97°N 77.59°E", place="Bengaluru"):
    lis = "\n".join(f'''          <li class="step">
            <span class="step-num" aria-hidden="true">{i:02d}</span>
            <h3>{a}</h3>
            <p>{b}</p>
          </li>''' for i, (a, b) in enumerate(STEPS, 1))
    return f'''    <section class="section" id="how">
      <div class="wrap">
        <p class="coord">{coord} <span>{place}</span></p>
        <h2>How it works</h2>
        <ol class="steps">
{lis}
        </ol>
      </div>
    </section>
'''


def divider():
    return '    <div class="divider wrap" aria-hidden="true"><svg><use href="#scalebar"/></svg></div>\n'


def svc_card(a, s):
    sid, name, line, what, gets, delivery, price = s
    gl = "".join(f"<li>{E(g)}</li>" for g in gets)
    fm = ", ".join(a["formats"][:3])
    note = "Final price customised to your project." if isinstance(price, tuple) else "Final price depends on size and detail."
    return f'''          <details class="svc" id="{sid}" data-price="{price_min(price)}">
            <summary>
              <span class="svc-main"><span class="svc-name">{E(name)}</span><span class="svc-line">{E(line)}</span></span>
              <span class="svc-price">{price_text(a, price)}</span>
            </summary>
            <div class="svc-body">
              <p class="svc-what">{E(what)}</p>
              <div class="svc-cols">
                <div>
                  <p class="svc-h">You get</p>
                  <ul class="svc-gets">{gl}</ul>
                </div>
                <dl class="svc-facts">
                  <div><dt>Price</dt><dd>{price_text(a, price)}<br><span class="muted">{note}</span></dd></div>
                  <div><dt>Delivery</dt><dd>{E(delivery)}</dd></div>
                  <div><dt>Formats</dt><dd>{E(fm)}, and more</dd></div>
                </dl>
              </div>
              <a class="btn btn-primary" href="enquire.html?service={sid}">Enquire about this</a>
            </div>
          </details>'''


def chips_block():
    return '''        <div class="filter-bar" role="group" aria-label="Filter by price">
          <span class="filter-label">Budget</span>
          <button class="chip is-on" type="button" data-band="all" aria-pressed="true">All</button>
          <button class="chip" type="button" data-band="0-999" aria-pressed="false">Under ₹1,000</button>
          <button class="chip" type="button" data-band="1000-2499" aria-pressed="false">₹1,000 – ₹2,499</button>
          <button class="chip" type="button" data-band="2500-999999" aria-pressed="false">₹2,500 and above</button>
        </div>
'''


def formats_styles(intro_formats=None):
    f = "\n".join(f'          <li><h3>{E(a)}</h3><p>{E(b)}</p></li>' for a, b in FORMATS)
    st = "\n".join(f'          <li><span class="style-swatch style-{i}" aria-hidden="true"></span><span><strong>{E(a)}</strong> {E(b)}</span></li>' for i, (a, b) in enumerate(STYLES))
    return f'''    <section class="section section-tint" id="formats">
      <div class="wrap">
        <p class="coord">23.26°N 77.41°E <span>Bhopal</span></p>
        <h2>Any map, in the form you need</h2>
        <p class="lede">Every service can be delivered in any of these formats and styles. Mix them as you like.</p>
        <ul class="fmt-grid" role="list">
{f}
        </ul>
        <h3 class="sub-head">Styles</h3>
        <ul class="style-list" role="list">
{st}
        </ul>
      </div>
    </section>
'''


def something_else(current=None):
    others = " ".join(f'<a class="chip chip-link" href="{a["page"]}">{E(a["short"])}</a>' for a in AUDIENCES if a["id"] != current)
    return f'''    <section class="section cta" aria-labelledby="else-title">
      <div class="wrap">
        <h2 id="else-title">Looking for something else?</h2>
        <p class="cta-sub">Every place is different. Tell us yours.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="enquire.html">Send a custom request</a>
          <a class="btn btn-ghost" href="services.html">Browse all services</a>
        </div>
        <p class="others-label">Or explore maps for</p>
        <div class="chip-row">{others}</div>
      </div>
    </section>'''


# ------------------------------------------------------------------ audience pages
for a in AUDIENCES:
    n = len(a["services"])
    cards = "\n".join(svc_card(a, s) for s in a["services"])
    note = ("Prices are a guide. Every project is quoted after we understand your place and needs."
            if a["mode"] == "range" else "Prices start from the amount shown and depend on size and detail.")
    fmts = "".join(f"<li>{E(x)}</li>" for x in a["formats"])
    body = f'''    <section class="page-hero" aria-labelledby="page-title">
      <div class="wrap page-hero-grid">
        <div>
          <p class="crumb"><a href="index.html">Terrastory</a> <span aria-hidden="true">/</span> {E(a["name"])} <span class="crumb-sep" aria-hidden="true">·</span> <button class="text-btn" type="button" data-chooser-open>Not you? Change</button> <span class="crumb-sep" aria-hidden="true">·</span> <a href="services.html">Explore all services</a></p>
          <p class="coord">{a["coord"]} <span>{a["place"]}</span></p>
          <h1 id="page-title">{E(a["h1"])}</h1>
          <p class="hero-sub">{E(a["intro"])}</p>
          <div class="btn-row">
            <a class="btn btn-primary" href="#list">See {n} map types</a>
            <a class="btn btn-ghost" href="enquire.html?for={a["id"]}">Enquire</a>
          </div>
        </div>
        <figure class="print print-tilt-r page-hero-print">
          <img src="images/{a["img"]}" width="1200" height="900" alt="{E(a["img_alt"])}">
          <figcaption>Studio sample</figcaption>
          <span class="tape" aria-hidden="true"></span>
        </figure>
      </div>
      <div class="wrap">
        <aside class="hand-note" aria-label="A tip from the studio">
          {icon(a, "hand-icon")}<p>{E(a["tip"])}</p>
        </aside>
      </div>
    </section>

    <section class="section section-flush" id="list" aria-labelledby="list-title">
      <div class="wrap">
        <div class="section-head">
          <div>
            <h2 id="list-title">What we make for you</h2>
            <p class="section-note">{n} map types. Tap any one for full details. {note}</p>
          </div>
        </div>
{chips_block() if a["filter"] else ""}        <div class="svc-list" data-filterable>
{cards}
        </div>
        <p class="empty-note" hidden>Nothing in this budget yet. <a href="enquire.html?for={a["id"]}">Tell us what you need</a> and we'll suggest options.</p>
        <div class="fmt-inline">
          <p class="svc-h">Delivered as</p>
          <ul class="tag-list">{fmts}</ul>
        </div>
      </div>
    </section>
'''
    body += steps_block()
    items = a["faq"] + GENERAL_FAQ[1:3] + GENERAL_FAQ[5:6]
    body += faq_block(items)
    body += something_else(a["id"])
    ld = [{"@context": "https://schema.org", "@type": "OfferCatalog", "name": a["name"] + " maps by Terrastory",
           "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s[1], "description": s[3]},
                                "priceCurrency": "INR", "price": str(price_min(s[6]))} for s in a["services"]]},
          faq_ld(items)]
    names = ", ".join(s[1] for s in a["services"][:4])
    body = f'    <span hidden data-audience-page="{a["id"]}" data-audience-name="{E(a["name"])}"></span>\n' + body
    page(a["page"], f'{a["name"]} Maps | Terrastory',
         f'{a["intro"]} Includes {names} and more.', body, a["page"], ld)

# ------------------------------------------------------------------ all services
groups = []
for a in AUDIENCES:
    rows = "\n".join(
        f'            <li class="cat-row" data-aud="{a["id"]}" data-text="{E((s[1] + " " + s[2] + " " + s[3] + " " + a["name"]).lower())}"><a href="{a["page"]}#{s[0]}"><span class="cat-name">{E(s[1])}</span><span class="cat-line">{E(s[2])}</span><span class="cat-price">{price_text(a, s[6])}</span></a></li>'
        for s in a["services"])
    groups.append(f'''        <section class="cat-group" data-group="{a["id"]}" aria-labelledby="g-{a["id"]}">
          <h2 id="g-{a["id"]}"><a href="{a["page"]}">{E(a["name"])}</a></h2>
          <ul class="cat-list" role="list">
{rows}
          </ul>
        </section>''')
chips = " ".join(f'<button class="chip" type="button" data-aud="{a["id"]}" aria-pressed="false">{E(a["short"])}</button>' for a in AUDIENCES)
body = f'''    <section class="page-hero page-hero-compact" aria-labelledby="page-title">
      <div class="wrap">
        <p class="crumb"><a href="index.html">Terrastory</a> <span aria-hidden="true">/</span> All services</p>
        <p class="coord">20.59°N 78.96°E <span>India</span></p>
        <h1 id="page-title">Every map we make.</h1>
        <p class="hero-sub">{len(ALL)} map types for {len(AUDIENCES)} kinds of people and organisations. Search, filter, or tap any map for full details.</p>
      </div>
    </section>

    <section class="section section-flush">
      <div class="wrap">
        <div class="catalog-tools">
          <label class="search">
            <span class="visually-hidden">Search all services</span>
            <svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg>
            <input type="search" id="cat-search" placeholder="Search: wedding, trek, NDVI, plot, campus…" autocomplete="off">
          </label>
          <div class="filter-bar" role="group" aria-label="Filter by who it's for">
            <button class="chip is-on" type="button" data-aud="all" aria-pressed="true">All</button>
            {chips}
          </div>
          <p class="cat-count" aria-live="polite"></p>
        </div>
{chr(10).join(groups)}
        <p class="empty-note" hidden>No exact match. <a href="enquire.html">Describe what you need</a> and we'll suggest the right map.</p>
      </div>
    </section>
'''
body += something_else()
page("services.html", "All Services: Custom Maps, GIS & Satellite Mapping | Terrastory",
     f"Browse all {len(ALL)} map types by Terrastory: gifts, weddings, hotels, treks, real estate, farms, research, NGOs, businesses and media.",
     body, "services.html")

# ------------------------------------------------------------------ enquire
opts = "\n".join(
    f'                <optgroup label="{E(a["name"])}">' + "".join(f'<option value="{s[0]}" data-aud="{a["id"]}">{E(s[1])}</option>' for s in a["services"]) + "</optgroup>"
    for a in AUDIENCES)
aud_opts = "".join(f'<option value="{a["id"]}">{E(a["name"])}</option>' for a in AUDIENCES)
body = f'''    <section class="page-hero page-hero-compact" aria-labelledby="page-title">
      <div class="wrap">
        <p class="crumb"><a href="index.html">Terrastory</a> <span aria-hidden="true">/</span> Enquire</p>
        <p class="coord">28.61°N 77.21°E <span>New Delhi</span></p>
        <h1 id="page-title">Tell us about your place.</h1>
        <p class="hero-sub">Choose a service or describe your own idea. We'll reply with options, a price and a timeline. No maps or GIS knowledge needed.</p>
      </div>
    </section>

    <section class="section section-flush">
      <div class="wrap enquire-grid">
        <form class="enquiry" id="enquiry" novalidate>
          <div class="field-row">
            <label class="field"><span>Your name *</span><input name="name" required autocomplete="name"></label>
            <label class="field"><span>Email or phone *</span><input name="contact" required autocomplete="email"></label>
          </div>
          <div class="field-row">
            <label class="field"><span>I am…</span>
              <select name="audience" id="f-aud"><option value="">Choose one</option>{aud_opts}<option value="other">Something else</option></select>
            </label>
            <label class="field"><span>Service</span>
              <select name="service" id="f-svc">
                <option value="">Not sure yet / custom request</option>
{opts}
              </select>
            </label>
          </div>
          <label class="field"><span>Place</span><input name="place" placeholder="Google Maps link, address or coordinates"></label>
          <label class="field"><span>What is it for? *</span><textarea name="details" rows="5" required placeholder="Tell us the occasion or purpose, any names or text for the map, and anything else we should know."></textarea></label>
          <div class="field-row">
            <label class="field"><span>Needed by</span><input name="deadline" type="date"></label>
            <label class="field"><span>Budget (optional)</span>
              <select name="budget"><option value="">Prefer not to say</option><option>Under ₹1,000</option><option>₹1,000 – ₹2,500</option><option>₹2,500 – ₹10,000</option><option>₹10,000 – ₹50,000</option><option>Above ₹50,000</option></select>
            </label>
          </div>
          <p class="form-error" role="alert" hidden></p>
          <button class="btn btn-primary" type="submit">Send enquiry</button>
          <p class="form-note">We use your details only to reply to this enquiry. See our <a href="privacy.html">privacy policy</a>.</p>
        </form>
        <div class="form-done" id="enquiry-done" hidden tabindex="-1">
          <h2>Enquiry ready.</h2>
          <p class="lede" id="done-text">Thank you. We'll reply within one working day.</p>
        </div>
        <aside class="enquire-side">
          <h2>What happens next</h2>
          <ol class="mini-steps">
            <li>We read your request and reply within one working day.</li>
            <li>We suggest the right map, style and format, with a price.</li>
            <li>You approve a preview. Two rounds of changes are included.</li>
            <li>You receive your final files.</li>
          </ol>
          <p class="side-more">Not sure what to ask for? <a href="services.html">Browse all {len(ALL)} services</a>.</p>
          <ul class="side-contacts" role="list">
            <li data-requires="email">Email: <a data-email href="#">—</a></li>
            <li data-requires="whatsapp"><a data-wa="Hi Terrastory! I'd like to enquire about a map." href="#">Chat on WhatsApp</a></li>
            <li data-requires="instagram"><a data-instagram href="#" rel="noopener">Instagram</a></li>
          </ul>
        </aside>
      </div>
    </section>
'''
page("enquire.html", "Enquire | Terrastory Custom Maps",
     "Send Terrastory an enquiry for a custom map: choose a service or describe your idea, and get a quote.", body, "enquire.html")

# ------------------------------------------------------------------ home
doors = "\n".join(f'''          <li><a class="door" href="{a["page"]}">
            {icon(a, "door-icon")}
            <span class="door-name">{E(a["name"])}</span>
            <span class="door-text">{E(a["door"])}</span>
            <span class="door-count">{len(a["services"])} map types</span>
          </a></li>''' for a in AUDIENCES)
gallery = [("work-1.webp", "Hometown map · Gifts", "Sample hometown map of a village with fields, roads, a river and a pin on the family home.", "gifts.html"),
           ("work-2.webp", "Around Us guest map · Hotels", "Sample guest map for a hill resort with contours, a dotted trail and numbered stops.", "hotels.html"),
           ("work-3.webp", "Plot Through Time · Real estate", "Sample satellite comparison of the same plot in 2000 and 2026.", "real-estate.html"),
           ("work-4.webp", "Land use map · Research", "Sample land use and land cover research map with legend, north arrow and scale bar.", "research.html"),
           ("work-5.webp", "Celebration map · Weddings", "Sample celebration map on a night-blue background with glowing lights over a town.", "weddings.html"),
           ("work-6.webp", "Green cover map · Farms", "Sample green cover map shading land from bare ground to dense vegetation, with a river.", "farms.html")]
tilts = ["print-tilt-l", "", "print-tilt-r", "", "print-tilt-l", "print-tilt-r"]
gal = "\n".join(f'''          <li><a class="print-link" href="{p}"><figure class="print {t}">
            <img src="images/{img}" width="1200" height="900" loading="lazy" decoding="async" alt="{E(alt)}">
            <figcaption>{E(cap)}</figcaption>
            <span class="tape" aria-hidden="true"></span>
          </figure></a></li>''' for (img, cap, alt, p), t in zip(gallery, tilts))
home_faq = GENERAL_FAQ
body = f'''    <section class="hero" aria-labelledby="hero-title">
      {CONTOURS}
      <div class="wrap hero-inner">
        <p class="coord coord-hero" data-type>28.61°N · 77.21°E</p>
        <h1 id="hero-title" class="hero-title">Every place has a story. We map it.</h1>
        <p class="hero-hindi" lang="hi">हर जगह की एक कहानी होती है।</p>
        <p class="hero-sub">Your nani's village. The trail behind your homestay. The plot your family bought in 1998. The study site of your thesis. We read the place from satellite data, then draw it by hand.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="#who">Find maps for you</a>
          <a class="btn btn-ghost" href="services.html">Browse all {len(ALL)} services</a>
        </div>
        <p class="hero-note">Designed by hand · Digital and print-ready files · Across India</p>
      </div>
    </section>

    <section class="section" id="who" aria-labelledby="who-title">
      <div class="wrap">
        <p class="coord">25.32°N 82.97°E <span>Varanasi</span></p>
        <div class="welcome-back" hidden>
          <p>Your maps: <a class="welcome-link" href="#"></a></p>
          <button class="text-btn" type="button" data-chooser-open>Change</button>
        </div>
        <h2 id="who-title">Who is this for?</h2>
        <p class="lede">Pick the one that sounds like you. We'll show you every map we make for it, with details and prices.</p>
        <ul class="doors" role="list">
{doors}
          <li><a class="door door-alt" href="services.html">
            <span class="door-name">See everything</span>
            <span class="door-text">All {len(ALL)} map types in one place, with search.</span>
            <span class="door-count">Browse all</span>
          </a></li>
          <li><a class="door door-alt door-accent" href="enquire.html">
            <span class="door-name">Something else?</span>
            <span class="door-text">Don't see your need? Describe your place and idea.</span>
            <span class="door-count">Custom request</span>
          </a></li>
        </ul>
      </div>
    </section>

{divider()}
{LAYERS}

{divider()}
{formats_styles()}
    <section class="section" id="work" aria-labelledby="work-title">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="coord">15.50°N 73.83°E <span>Goa</span></p>
            <h2 id="work-title">Work</h2>
          </div>
          <p class="section-note">Studio samples showing our styles. Tap one to see that service. Client work joins this wall as it's delivered.</p>
        </div>
        <ul class="gallery" role="list">
{gal}
        </ul>
      </div>
    </section>

{divider()}
{steps_block()}
    <section class="section section-tint" id="about" aria-labelledby="about-title">
      <div class="wrap about-grid">
        <div>
          <p class="coord">27.18°N 78.01°E <span>Agra</span></p>
          <h2 id="about-title">About Terrastory</h2>
        </div>
        <div class="about-copy">
          <p class="about-lede">Terrastory is a map studio built on geography. We turn satellite imagery and real geographic data into maps people keep, share and use.</p>
          <p>Every map starts from data: satellite images, terrain, water, green cover and how a place has changed over the years. Then it goes to the drawing table, where we choose what to keep, what to name and what to leave out, so the map is as beautiful as it is accurate. We work digitally with families, hotels, planners, developers, farmers, researchers and organisations across India.</p>
          <ul class="values" role="list">
            <li><h3>Accurate first</h3><p>Real data, clear sources, and honesty about what a map can and can't tell you.</p></li>
            <li><h3>Made by hand</h3><p>No templates. Every map is designed around its place and its purpose.</p></li>
            <li><h3>Easy to order</h3><p>Send a place and an idea. No maps or GIS knowledge needed.</p></li>
          </ul>
          <aside class="studio-note" aria-label="A note from the founder">
            <p>"I started Terrastory because a map can hold a memory as well as a measurement. Every map we send out is checked against real data and finished by hand, one place at a time."</p>
            <p class="signature">Kavya Agrawal</p>
            <p class="sig-role">Founder · geographer and cartographer</p>
          </aside>
        </div>
      </div>
    </section>

{faq_block(home_faq)}
    <section class="section cta" id="order" aria-labelledby="cta-title">
      <div class="wrap">
        <p class="coord">28.61°N · 77.21°E</p>
        <h2 id="cta-title">Have a place in mind?</h2>
        <p class="cta-sub">Let's find its story.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="enquire.html">Enquire now</a>
          <a class="btn btn-ghost" href="services.html">Browse all services</a>
        </div>
      </div>
    </section>'''
ld_home = [{"@context": "https://schema.org", "@type": "ProfessionalService", "name": "Terrastory",
            "slogan": "Every place has a story. We map it.",
            "description": "A map studio turning satellite imagery and geographic data into custom maps for gifts, weddings, hotels, travel, real estate, farms, research, NGOs, businesses and media.",
            "url": SITE, "image": SITE + "images/og-image.jpg", "logo": SITE + "favicon.svg",
            "areaServed": {"@type": "Country", "name": "India"},
            "founder": {"@type": "Person", "name": "Kavya Agrawal"}}, faq_ld(home_faq)]
page("index.html", "Terrastory | Custom Maps, Satellite Maps & GIS Mapping Studio",
     "Terrastory makes custom maps from satellite imagery and real geographic data: map gifts, wedding maps, hotel guest maps, trek routes, real estate location maps, farm maps, research maps and more. Across India.",
     body, "index.html", ld_home)

# ------------------------------------------------------------------ legal
PRIV = '''      <p class="coord">Last updated 5 December 2026</p>
      <h1>Privacy</h1>
      <p>Terrastory is a map studio. We collect only what you send us, and only so we can reply to you and make your map.</p>
      <h2>What we collect</h2>
      <ul>
        <li>Your name and how to reach you (email or phone).</li>
        <li>The place you want mapped: a Google Maps pin, address, coordinates or boundary.</li>
        <li>Anything you choose to add, such as names, dates, a message, photos or data files.</li>
        <li>Payment confirmation details, such as a transaction reference. We never see or store your bank or card details.</li>
      </ul>
      <h2>How we use it</h2>
      <p>To reply to your enquiry, make and deliver your order, and support you afterwards. Nothing else.</p>
      <h2>What we never do</h2>
      <p>We never sell, rent or trade your information, and we don't use it for advertising. Research and project data you share stays confidential.</p>
      <h2>Where it's kept</h2>
      <p>Enquiries and files are kept in the email, form and storage tools we use to run orders. These services handle data under their own privacy policies.</p>
      <h2>Deleting your information</h2>
      <p>Ask us at any time and we'll delete your details and files, except basic payment records the law requires us to keep.</p>
      <h2>Your map in our portfolio</h2>
      <p>We may show finished maps in our portfolio. We never show personal contact details or exact home addresses, and we'll leave your map out entirely if you ask.</p>
      <h2>This website</h2>
      <p>This site doesn't use advertising or tracking cookies. Your browser remembers only your day or night map choice. Fonts load from Google Fonts.</p>
      <h2>Questions</h2>
      <p>Reach us through our <a href="enquire.html">enquiry page</a>.</p>
'''
TERMS = '''      <p class="coord">Last updated 5 December 2026</p>
      <h1>Terms</h1>
      <p>These terms cover maps, map designs, reports and other work ordered from Terrastory. By placing an order, you agree to them.</p>
      <h2>Quotes and prices</h2>
      <ul>
        <li>Prices shown as "from" are starting prices. Final prices depend on size, detail and format.</li>
        <li>Prices shown as a range are a guide. Larger projects are quoted after we understand your needs.</li>
        <li>Quotes are valid for 14 days. Prices are in Indian rupees.</li>
      </ul>
      <h2>Payment</h2>
      <ul>
        <li>Personal orders, such as gifts, are paid in full before work starts.</li>
        <li>Projects are 50% in advance and 50% on delivery, unless agreed otherwise in writing.</li>
      </ul>
      <h2>Previews and revisions</h2>
      <ul>
        <li>You'll see a watermarked preview before final delivery.</li>
        <li>Two rounds of revisions are included. Extra rounds are quoted separately.</li>
        <li>A change of place or a new brief after work has started counts as a new order.</li>
      </ul>
      <h2>Delivery</h2>
      <ul>
        <li>We deliver digital and print-ready files after payment is complete.</li>
        <li>We don't ship physical products. Printing can be arranged as a custom order, at extra cost.</li>
        <li>Delivery times shown are typical times from when we have your details and payment.</li>
      </ul>
      <h2>Refunds</h2>
      <p>You can cancel for a full refund until work has started. After that, payments aren't refundable, because every map is made to order.</p>
      <h2>Using your map</h2>
      <ul>
        <li>Personal maps are for personal use. Business maps can be used in the client's own marketing, website, signage and printed materials.</li>
        <li>Terrastory keeps the copyright in the design and the creative work, may credit itself on the map, and may show the work in its portfolio unless you ask us not to.</li>
        <li>Reselling a map or its design, or using it as a product for sale, needs our written permission.</li>
      </ul>
      <h2>What our maps are, and are not</h2>
      <p>Our maps, analyses and reports are made for information, design and screening purposes from satellite imagery and public geographic data. They are not legal, survey, engineering, valuation or statutory documents.</p>
      <h2>Data sources</h2>
      <p>Maps may contain modified Copernicus Sentinel data, Landsat imagery courtesy of USGS, and map data © OpenStreetMap contributors. India boundaries are shown as per the Survey of India.</p>
      <h2>Contact</h2>
      <p>Questions about an order? Reach us through our <a href="enquire.html">enquiry page</a>.</p>
'''
NF = '''      <p class="coord">0.00°N 0.00°E <span>Off the map</span></p>
      <h1>This page isn't on our map.</h1>
      <p>The link may be old or mistyped.</p>
      <p class="btn-row"><a class="btn btn-primary" href="index.html">Back to Terrastory</a> <a class="btn btn-ghost" href="services.html">See all services</a></p>
'''
for fn, t, d, inner, ni in [("privacy.html", "Privacy | Terrastory", "How Terrastory handles the information you send us.", PRIV, False),
                            ("terms.html", "Terms | Terrastory", "Quotes, payment, revisions, delivery, refunds and usage terms for Terrastory maps.", TERMS, False),
                            ("404.html", "Page not found | Terrastory", "This page could not be found.", NF, True)]:
    page(fn, t, d, f'    <section class="legal">\n      <div class="wrap">\n{inner}      </div>\n    </section>', "", None, ni)

# ------------------------------------------------------------------ redirects for old pages
for old, new in [("resorts.html", "hotels.html"), ("land.html", "real-estate.html"),
                 ("professionals.html", "services.html"), ("contact.html", "enquire.html"), ("founder.html", "index.html#about")]:
    open(os.path.join(R, old), "w").write(f'''<!doctype html>
<html lang="en-IN"><head><meta charset="utf-8"><title>Moved | Terrastory</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{new}">
<meta http-equiv="refresh" content="0; url={new}"></head>
<body><p>This page has moved. <a href="{new}">Continue to the new page</a>.</p></body></html>
''')

# ------------------------------------------------------------------ sitemap
pages = ["", "services.html"] + [a["page"] for a in AUDIENCES] + ["enquire.html", "privacy.html", "terms.html"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for p in pages:
    pr = "1.0" if p == "" else "0.3" if p in ("privacy.html", "terms.html") else "0.8"
    sm += f"  <url><loc>{SITE}{p}</loc><lastmod>2026-12-05</lastmod><priority>{pr}</priority></url>\n"
open(os.path.join(R, "sitemap.xml"), "w").write(sm + "</urlset>\n")
print("built", len(ALL), "services across", len(AUDIENCES), "audiences")
