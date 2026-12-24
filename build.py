#!/usr/bin/env python3
"""Generates the static HTML pages for the AR2 Energy Advisory site."""
from pathlib import Path
OUT = Path(__file__).parent

# ---- Contact details & links (edit here, used on every page) ----
EMAIL = "info@ar2energyadvisory.com"
PHONE = "+1 (832) 671-8079"
TEL = "+18326718079"
LOCATION = "The Woodlands (Houston), TX"
LINKEDIN = "https://www.linkedin.com/in/alvaro-ruiz-348431"
BOARD_BIO = "downloads/Alvaro_Ruiz_Board_Bio.pdf"
SHERPA_URL = "https://www.sherpa.social/"
BIO_BTN = lambda cls="btn btn-sky": f'<a class="{cls}" href="{BOARD_BIO}" download>Download Board Bio</a>'

NAV = [("index.html","Home"),("about.html","About Alvaro"),("board-service.html","Board Service"),
       ("advisory-services.html","Advisory Services"),("experience.html","Experience")]

def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="#14123d">
<link rel="icon" href="icons/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://api.fontshare.com" crossorigin>
<link href="https://api.fontshare.com/v2/css?f[]=cabinet-grotesk@700&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/styles.css">
</head>
<body>
'''

def header(active, dark=False):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==active else ""}>{t}</a>' for h,t in NAV)
    mlinks = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==active else ""}>{t}</a></li>' for h,t in NAV)
    return f'''<header class="site-header{" dark" if dark else ""}">
  <div class="bar">
    <a class="logo" href="index.html" aria-label="AR2 Energy Advisory home"><img class="lg-light" src="icons/logo-light.svg" alt=""><img class="lg-dark" src="icons/logo-dark.svg" alt=""></a>
    <nav class="nav" aria-label="Primary">{links}</nav>
    <a class="btn hdr-cta" href="contact.html">Contact</a>
    <div class="hdr-mobile">
      <a class="mc" href="contact.html">Contact</a>
      <button class="burger" aria-label="Open navigation" aria-expanded="false" aria-controls="mnav"><img class="ic-open" src="icons/hamburger.svg" alt=""><img class="ic-close" src="icons/close.svg" alt=""></button>
    </div>
  </div>
</header>
<div class="scrim"></div>
<nav class="mnav" id="mnav" aria-label="Mobile">
  <p class="mtitle">Menu</p>
  <ul>{mlinks}</ul>
  <a class="mcontact" href="contact.html">Contact <img src="icons/arrow-white.svg" alt=""></a>
</nav>
<main>
'''

def cta(eyebrow, title, text, btn=None, href="contact.html", short=False):
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    b = f'<a class="btn btn-sky" href="{href}">{btn}</a>' if btn else ""
    return f'''<section class="cta{" short" if short else ""}" data-r="scale">
  <div class="cta-in">{eb}
    <div class="cta-copy"><h2{' class="one-line"' if len(title) <= 60 else ""}>{title}</h2><p>{text}</p>{b}</div>
  </div>
</section>
'''

sherpa = f'<a href="{SHERPA_URL}" target="_blank" rel="noopener">Designed by Social Sherpa</a>' if SHERPA_URL else '<p>Designed by Social Sherpa</p>'
FOOTER = f'''<footer class="footer">
  <div class="wrap">
    <div class="ftop" data-r><a href="index.html" aria-label="AR2 Energy Advisory home"><img class="flogo" src="icons/logo-footer.svg" alt="AR2 Energy Advisory"></a><p>Independent advice. Bankable outcomes.</p></div>
    <div class="fnav" data-stagger>
      <div class="fcol"><h4>Navigation</h4><ul><li><a href="index.html">Home</a></li><li><a href="about.html">About Alvaro</a></li><li><a href="board-service.html">Board Service</a></li><li><a href="advisory-services.html">Advisory Services</a></li><li><a href="experience.html">Experience</a></li><li><a href="contact.html">Contact</a></li></ul></div>
      <div class="fcol"><h4>Services</h4><ul><li><a href="board-service.html">Independent Board Service</a></li><li><a href="advisory-services.html#energy">Energy &amp; Infrastructure</a></li><li><a href="advisory-services.html#cross-border">Cross-Border Expansion</a></li><li><a href="advisory-services.html#transactions">Transactions &amp; Deal Brokering</a></li><li><a href="advisory-services.html#interim">Interim Executive Leadership</a></li></ul></div>
      <!-- Industries column hidden for now (QA sheet) -->
      <div class="fcol"><h4>get in touch</h4><ul>
        <li><a class="ci" href="mailto:{EMAIL}"><span class="ib"><img src="icons/mail.svg" alt=""></span><span class="ct">{EMAIL}</span></a></li>
        <li><a class="ci" href="tel:{TEL}"><span class="ib"><img src="icons/call.svg" alt=""></span><span class="ct">{PHONE}</span></a></li>
        <li><span class="ci"><span class="ib"><img src="icons/location.svg" alt=""></span><span class="ct">{LOCATION}</span></span></li>
        <li><a class="ci" href="{LINKEDIN}" target="_blank" rel="noopener"><span class="ib"><img src="icons/linkedin.svg" alt=""></span><span class="ct">LinkedIn</span></a></li></ul></div>
    </div>
    <div class="fmeta"><p>© 2026 AR2 Energy Advisory. All Rights Reserved.</p>{sherpa}<a href="privacy.html">Privacy Policy</a></div>
  </div>
</footer>
</main>
<script src="js/main.js" defer></script>
</body>
</html>
'''

def hero(cls, img, eyebrow, title, sub, btns="", alt="", ovw=None):
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    style = f' style="--ovw:{ovw}"' if ovw else ""
    tag = "h1"
    return f'''<section class="hero {cls}">
  <div class="hero-media"><img src="img/{img}" alt="{alt}" fetchpriority="high"><div class="ov"{style}></div></div>
  <div class="hero-content">
    <div class="hero-copy">{eb}<{tag} class="h2">{title}</{tag}><p class="sub">{sub}</p></div>
    {f'<div class="btn-row">{btns}</div>' if btns else ""}
  </div>
</section>
'''

def shead(eyebrow, title, desc="", btn="", w="", tight=True, h="h3"):
    d = ""
    if desc or btn:
        d = f'<div class="desc"><p class="lead">{desc}</p>{btn}</div>' if desc else f'<div class="desc">{btn}</div>'
    return f'''<div class="shead" data-r><div class="heading {w}"><p class="eyebrow">{eyebrow}</p><h2 class="{h}{" tight" if tight else ""}">{title}</h2></div>{d}</div>'''

def tags(lst, tw=250):
    return f'<div class="tags" style="--tw:{tw}px">' + "".join(f'<span class="tag">{t}</span>' for t in lst) + "</div>"

def cs_card(img, tg, title, text, tw=250, dim=False):
    return f'''<article class="cs-card"><div class="cs-media{" dim" if dim else ""}"><img src="img/{img}" alt="" loading="lazy">{tags(tg, tw)}</div>
  <div class="t"><h3 class="h6">{title}</h3><p>{text}</p></div></article>'''

# Experience in Action — six cards, in the client's order (shared by Home and Experience; each page uses its own photos)
XIA = [
 (["Restructuring","Chapter 11","Ownership transition"],"Guiding a public company through Chapter 11 and into private equity ownership","As proxy CEO, guided a Nasdaq-listed specialty refiner through a Chapter 11 reorganization and its transition to private equity ownership, and was the only legacy executive retained by the new owners.",330),
 (["Corporate strategy","Portfolio transformation","Alternative fuels"],"Tripling revenue through strategic transformation","At Vertex Energy, helped lead the transition from a traditional refining business toward a portfolio focused primarily on alternative fuels, contributing to a threefold increase in revenue.",268),
 (["Capital strategy","Recapitalization","Liquidity"],"Strengthening the balance sheet","Led preferred equity raises and recapitalizations that improved liquidity and supported the company's long-term strategy.",250),
 (["Joint venture","Marine fuels","Growth"],"Scaling production through a joint venture","Initiated a joint venture that grew compliant marine fuel production fivefold across three sites, supplying 27 ports.",250),
 (["Integration","M&amp;A","US expansion"],"Integrating a major US acquisition","Led the integration of a US business with more than 250 employees across 23 states, developing new service lines and a long-term project pipeline.",250),
 (["Operational restructuring","P&amp;L management","Turnaround"],"Returning an underperforming business to profitability","Restructured a regional industrial waste division across eight profit centers, cutting operating costs by 20% and restoring profitability.",250),
]
def xia_cards(imgs):
    return [cs_card(img, tg, t, d, tw, True) for img,(tg,t,d,tw) in zip(imgs, XIA)]

def carousel(items):
    return f'''<div class="carousel" data-r><div class="track">{"".join(items)}</div>
  <div class="ctrls"><div class="dots"></div><div class="arrows"><button class="prev" aria-label="Previous"><img src="icons/arrow-right.svg" alt=""></button><button class="next" aria-label="Next"><img src="icons/arrow-right.svg" alt=""></button></div></div></div>'''

def icard(img, title, text):
    return f'<article class="icard card"><div class="zoom"><img src="img/{img}" alt="" loading="lazy"></div><div class="t"><h3>{title}</h3><p>{text}</p></div></article>'

def ccard(img, date, title, cat="other"):
    return f'''<a class="ccard card" href="case-study.html" data-cat="{cat}"><div class="zoom"><img src="img/{img}" alt="" loading="lazy"></div>
  <div class="b"><div><p class="date">{date}</p><h3>{title}</h3></div><span class="lm">Learn More</span></div></a>'''

def page(name, title, desc, active, body, dark=False):
    (OUT/name).write_text(head(title, desc) + header(active, dark) + body + FOOTER)

# ================= HOME =================
# Board contribution — 8 areas, same wording on Home (accordion) and Board Service (carousel)
BOARD_AREAS = [
 ("Public-Company Readiness","Preparing organizations for public markets, stronger governance and investor expectations.","bc-public.jpg"),
 ("Scaling &amp; Capital Strategy","Evaluating growth opportunities, capital allocation and financing strategies.","bc-scaling.jpg"),
 ("Finance, Audit &amp; Risk Oversight","Bringing financial understanding and operational insight to risk and performance oversight.","bc-finance.jpg"),
 ("M&amp;A &amp; Strategic Transactions","Supporting acquisition strategy, transaction evaluation and long-term value creation.","bc-ma.jpg"),
 ("Regulatory &amp; Stakeholder Relations","Understanding regulatory environments and stakeholder relationships that influence business strategy.","bc-regulatory.jpg"),
 ("Energy &amp; The Energy Transition","Three decades across refining, fuels and environmental services, from conventional operations to alternative fuels.","bc-energy.jpg"),
 ("Cross-Border Expansion","Connecting businesses across the US, Spain, the rest of Europe and Latin America.","bc-crossborder.jpg"),
 ("Restructuring &amp; Ownership Transitions","Guiding companies through recapitalization, Chapter 11 reorganization and the move to private equity ownership.","csl-4.jpg"),
]
# Key facts strip (Experience page, carried to Home)
KEY_FACTS = [("Experience","30+ years"),("Lifecycle","Startup to public company to restructuring"),("Transactions","M&amp;A &amp; joint ventures"),("Special situations","Turnarounds &amp; Chapter 11"),("Bilingual","EN/ES")]
ACC = [(f"{n}. {t}", d) for n,(t,d,_) in enumerate(BOARD_AREAS, 1)]
acc = "".join(f'''<div class="acc-item{" open" if i==0 else ""}"><button class="acc-btn" aria-expanded="{"true" if i==0 else "false"}">{t}<img src="icons/{"minus" if i==0 else "plus"}.svg" alt=""></button><div class="acc-panel"><div><p>{d}</p></div></div></div>''' for i,(t,d) in enumerate(ACC))

home = hero("hero-home","home-hero.jpg","",
  "Governance, capital and growth, from the boardroom to the deal table.",
  "Alvaro Ruiz brings senior operating, financial and public-company experience to boards and leadership teams navigating capital raising, restructuring, ownership transitions and cross-border expansion, with deep roots in energy.",
  '<a class="btn btn-sky" href="board-service.html">Explore Board Service</a><a class="btn btn-white" href="advisory-services.html">Explore Advisory Services</a>') + f'''
<section class="leader"><div class="wrap">
  <div class="leader-grid">
    <div class="portrait-card" data-r="scale"><img src="img/portrait-home.webp" alt="Alvaro Ruiz" loading="lazy">
      <div class="pcap"><div><p class="nm">Alvaro Ruiz</p><p class="rl">Founder &amp; Managing Director, AR2 Energy Advisory</p></div><a href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="Alvaro Ruiz on LinkedIn"><img src="icons/linkedin-color.svg" alt="" width="24" height="24"></a></div></div>
    <div class="leader-copy">
      <div class="hdr stack g24" data-r><p class="eyebrow">ABOUT ALVARO</p><h2 class="h3">Experience that connects the boardroom to the real world.</h2></div>
      <p class="intro" data-r>Alvaro Ruiz is a board director and C-suite executive with more than 30 years of experience across energy, environmental services, telecom and industrial technology, in public companies, private equity–backed businesses and startups.</p>
      <div class="body" data-r><p>As Chief Strategy Officer and ex officio board member of Nasdaq-listed Vertex Energy, he helped lead the company’s transformation and multiple recapitalizations. When Vertex entered Chapter 11, he served as proxy CEO through the reorganization and the transition to private equity ownership, and was the only legacy executive retained by the new owners. Earlier, at Grupo FCC, he led the integration of Hydrocarbon Recovery Services, acquired from Siemens, and served on the board of FCC Environmental USA.</p><p>Alvaro holds the NACD Directorship Certification, is a graduate of Columbia Business School's Corporate Governance Program and is a member of the Latino Corporate Directors Association and the Private Directors Association. Born in Bilbao, Spain and based in The Woodlands, Texas, he is fully bilingual in English and Spanish.</p></div>
      <div data-r><a class="btn btn-sky" href="experience.html">Discover Alvaro's Experience</a></div>
    </div>
  </div>
  <div class="statrow" data-stagger>
    {"".join(f'<div class="stat"><p class="eyebrow">{k}</p><p class="v"{" data-count" if v[0].isdigit() else ""}>{v}</p></div>' for k,v in KEY_FACTS)}
  </div>
</div></section>

<section class="panel sky diff"><div class="wrap inner">
  {shead("INDEPENDENT BOARD SERVICE","Bringing clarity and perspective to the boardroom.","Effective governance goes beyond oversight; it demands the ability to question assumptions, assess risks, identify opportunities, and assist leadership in making decisions that foster long-term value, a perspective Alvaro provides with his operational insight, financial discipline, and independent judgment.")}
  <div class="diff-grid">
    <div data-r><div class="acc">{acc}</div>
      <div class="btn-row g12"><a class="btn btn-sky ring-light t-navy" href="board-service.html">Explore Board Service</a>{BIO_BTN("btn btn-white ring-light t-navy")}</div></div>
    <div class="diff-img zoom" data-r="scale"><img src="img/csl-8.jpg" alt="Boardroom" loading="lazy"></div>
  </div>
  <p class="footnote" data-r>Board roles and advisory engagements are kept separate to protect independence and avoid conflicts of interest.</p>
</div></section>

<section class="sec"><div class="wrap stack g40">
  {shead("AR2 ENERGY ADVISORY","Strategic advice for businesses navigating their next move.","At AR2 Energy Advisory, Alvaro helps clients make informed strategic and financial decisions drawing on decades of operating, financial and transaction experience.",'<a class="btn btn-sky ring-light t-navy d-only" href="advisory-services.html">Explore Advisory Services</a>',"w577")}
  <div class="sol-grid" data-stagger>
    {"".join(f'<article class="sol-card card"><a href="advisory-services.html#{a}" class="sol-media"><div class="zoom"><img src="img/{i}" alt="" loading="lazy"></div></a><div><h3>{t}</h3><div class="txt"><p>{p}</p><a class="link" href="advisory-services.html#{a}">Learn More</a></div></div></article>' for i,t,p,a in [
      ("home-energy.jpg","Energy &amp; Infrastructure","Making complex projects more financeable, structured and investment-ready.","energy"),
      ("sol-crossborder.jpg","Cross-Border Expansion","Connecting Spanish and European businesses with opportunities in the US.","cross-border"),
      ("sol-transactions.jpg","Transactions &amp; Deal Brokering","Creating value through the right strategic connections.","transactions"),
      ("sol-interim.jpg","Interim Executive Leadership","Interim C-suite positions and transition roles.","interim")])}
  </div>
  <div class="m-only m-cta"><a class="btn btn-sky t-navy" href="advisory-services.html">Explore Advisory Services</a></div>
</div></section>

<section class="sec"><div class="wrap stack g40">
  {shead("EXPERIENCE IN ACTION","A track record shaped by consequential decisions.","Alvaro navigates complex business challenges, focusing on strategy, finance, and impactful decision-making.","","w577")}
  {carousel(xia_cards(["csl-featured.jpg","home-wind.jpg","cs-capital.jpg","home-texas.jpg","csl-5.jpg","cs-markets.jpg"]))}
</div></section>
''' + cta("START A CONVERSATION","Better decisions begin with the right perspective.","Whether you are considering a board appointment, exploring a strategic transaction or navigating your next stage of growth, Alvaro brings the experience and independent judgment to help move the conversation forward.","Get in Touch")
page("index.html","AR2 Energy Advisory | Alvaro Ruiz — Board Director &amp; Strategic Advisor","Governance, capital and growth, from the boardroom to the deal table. Independent board service and energy advisory from Alvaro Ruiz.","index.html",home)

# ================= ABOUT =================
# Professional Journey — short narrative (the full timeline now lives on the Experience page)
JOURNEY_TEXT = [
 "Alvaro began his career as an engineer at CYS Telecomm in Spain, rising to Marketing &amp; Sales Manager and helping set up infrastructure in Brazil for Telefónica. He went on to build early-stage satellite telemetry and telecontrol networks at URSAT Communications, and to lead Vishay Intertechnology's business in Spain and Portugal.",
 "At Grupo FCC he moved from restructuring operations in Northern Spain to leading the integration of a major US acquisition and serving on the board of FCC Environmental USA. As Chief Strategy Officer of Nasdaq-listed Vertex Energy, he helped transform the company toward alternative fuels and later guided it as proxy CEO through Chapter 11 and into private equity ownership.",
]
about = f'''<section class="ab-hero">
  <div class="ab-portrait"><img src="img/portrait-about.jpg" alt="Alvaro Ruiz" fetchpriority="high"></div>
  <div class="ab-content">
    <div class="stack g24"><p class="eyebrow">ABOUT ALVARO RUIZ</p><h1 class="h1">Leadership shaped by experience. Perspective built across industries.</h1><p class="sub">An executive, board director and strategic advisor with experience navigating complex business environments, leading transformation and helping organizations identify opportunities for sustainable growth.</p></div>
    <div class="btn-row g12"><a class="btn btn-navy ring-light" href="board-service.html">Explore Board Service</a><a class="btn btn-off ring-light" href="experience.html">View Professional Experience</a></div>
  </div>
</section>
<section class="wrap ab-intro">
  <div class="sdiv" data-r><p>Beyond the Title</p></div>
  <div class="intro-grid">
    <div class="stack g24" data-r><p class="eyebrow">THE PERSON BEHIND THE EXPERIENCE</p><h2 class="h3">A career built around understanding business, creating value and navigating change.</h2></div>
    <div class="intro-copy" data-r><p>Alvaro Ruiz is a business strategist, C-suite executive and independent board director with extensive experience across the energy, environmental services and technology sectors.</p><p>Throughout his career, he has worked with businesses at different stages of their development, from early-stage ventures and market expansion to large-scale corporate operations, acquisitions and restructuring.</p><p>His experience spans corporate strategy, P&amp;L management, capital transactions, mergers and acquisitions, investor relations and governance. Having worked closely with CEOs, private equity groups and other stakeholders, Alvaro brings an understanding of both the strategic decisions and operational realities that shape business performance.</p><p>Today, he combines this experience with an independent perspective, supporting boards and leadership teams as they navigate growth, transformation and complex business decisions.</p></div>
  </div>
  <div class="creds" data-stagger>
    <div class="cred"><span class="n">01</span><div><h3 class="h6">C-suite executive</h3><p>Corporate strategy and transformation</p></div></div>
    <div class="cred"><span class="n">02</span><div><h3 class="h6">Independent board director</h3><p>Governance and strategic oversight</p></div></div>
    <div class="cred"><span class="n">03</span><div><h3 class="h6">Strategic advisor</h3><p>Growth across industries and markets</p></div></div>
  </div>
</section>
<section class="panel journey"><div class="inner">
  {shead("PROFESSIONAL JOURNEY","From engineering foundations to enterprise leadership.","Alvaro's career has taken him across industries, markets and business environments, providing a broad perspective on how organizations operate, evolve and create value.",w="w577",tight=False)}
  <div class="jgrid jstatic"><div class="jimg zoom" data-r="scale"><img src="img/journey.jpg" alt="" loading="lazy"></div>
    <div class="jtext" data-r><div class="b2">{"".join(f"<p>{x}</p>" for x in JOURNEY_TEXT)}</div>
      <a class="btn btn-navy ring-light" href="experience.html#career">View the Full Career Timeline</a></div></div>
</div></section>
<section class="wrap works">
  <div class="left" data-r><div class="stack g24"><p class="eyebrow">BOARDROOM APPROACH</p><h2 class="h3">How Alvaro Works</h2><p class="lead">Alvaro's approach is shaped by experience across the boardroom, executive leadership and complex business transactions. He brings together strategic thinking, financial understanding and operational experience to assess challenges from multiple perspectives.</p></div>
    <p class="quote">“My role in the boardroom is to be the truth serum: cut through panic and hype, and keep everyone focused on long-term value.” — Alvaro Ruiz</p>
    <a class="btn btn-navy ring-light" href="contact.html">Get in Touch</a></div>
  <div class="pcards" data-stagger>
    <div><span class="picon"><img src="icons/strategy.svg" alt=""></span><div><h3>Steady hand</h3><p>When markets panic or a crisis hits, Alvaro keeps boards and management focused on fundamentals rather than the moment. He has guided companies through hyper-growth, recapitalizations and Chapter 11, and knows the cycle always turns.</p></div></div>
    <div><span class="picon"><img src="icons/paid.svg" alt=""></span><div><h3>Truth serum</h3><p>Alvaro cuts through hype, panic and wishful thinking. He asks the hard questions, challenges assumptions and holds management and the board accountable to long-term shareholder value over ego.</p></div></div>
    <div><span class="picon"><img src="icons/finance.svg" alt=""></span><div><h3>Crisis-tested</h3><p>Alvaro has lived the full “hero to zero” cycle, from startup to Nasdaq-listed company to Chapter 11 and private equity ownership. That experience is most valuable when things get difficult.</p></div></div>
  </div>
</section>
<section class="wrap markets">
  <div class="mgrid"><div class="left" data-r><div class="stack g24"><p class="eyebrow">INTERNATIONAL EXPERIENCE</p><h2 class="h3 tight">A perspective shaped by working across markets.</h2></div>
    <div class="lead"><p>Born and raised in Bilbao, Spain, Alvaro's professional journey has taken him across Europe, Latin America and the United States. Having worked with organizations across different markets and business environments, he understands the commercial, operational and cultural considerations involved in international growth.</p><p>Fluent in English and Spanish, he brings a cross-border perspective to business strategy, strategic relationships and opportunities connecting the US, Spain, the rest of Europe and Latin America.</p></div></div>
    <div class="mimg zoom" data-r="scale"><img src="img/about-bilbao.jpg" alt="Guggenheim Museum, Bilbao" loading="lazy"></div></div>
  <div class="mrow" data-r><p class="eyebrow">MARKETS OF EXPERIENCE</p><p>United States   ·   Spain &amp; Portugal   ·   Mexico   ·   Brazil &amp; Latin America   ·   Europe</p></div>
</section>
<section class="panel edu"><div class="inner">
  <div class="edu-head" data-r><p class="eyebrow">EDUCATION &amp; PROFESSIONAL DEVELOPMENT</p><h2 class="h3" style="max-width:621px;margin-top:8px">A foundation of technical knowledge and business leadership.</h2><p class="lead">Alvaro's academic background combines engineering, business management and executive education, complemented by specialized training in corporate governance.</p></div>
  <div class="edu-grid">
    <div class="ebox" data-r><p class="eyebrow">Academic Qualifications</p><div class="elist">
      <div class="eitem"><span class="elogo"><img src="img/logo-valladolid.webp" alt="University of Valladolid"></span><div><h3>University of Valladolid, Spain</h3><p>Bachelor's in Electrical &amp; Electronics Engineering, with a minor in Business Administration.</p></div></div>
      <div class="eitem"><span class="elogo"><img src="img/logo-esic.jpg" alt="ESIC University" style="height:38px"></span><div><h3>ESIC University, Madrid</h3><p>Master's in Marketing &amp; Sales Management.</p></div></div>
      <div class="eitem"><span class="elogo"><img src="img/logo-ie.webp" alt="IE Business School" style="height:59px"></span><div><h3>IE Business School</h3><p>Executive Master of Business Administration.</p></div></div></div></div>
    <div class="ebox tint" data-r style="--d:.1s"><p class="eyebrow">Governance &amp; Professional Certifications</p><div class="elist">
      <div class="eitem"><span class="elogo"><img src="img/logo-nacd.webp" alt="NACD" style="height:19px"></span><div><h3>National Association of Corporate Directors (NACD)</h3><p>NACD Directorship Certification.</p></div></div>
      <div class="eitem"><span class="elogo"><img src="img/logo-columbia.jpg" alt="Columbia Business School" style="height:22px"></span><div><h3>Columbia Business School</h3><p>Corporate Governance Program.</p></div></div>
      <div class="eitem"><span class="elogo"><img src="img/logo-lcda.jpg" alt="LCDA" style="height:52px"></span><div><h3>Latino Corporate Directors Association</h3><p>Active Member.</p></div></div>
      <div class="eitem"><span class="elogo elogo-text" aria-hidden="true">PDA</span><div><h3>Private Directors Association</h3><p>Member.</p></div></div></div></div>
  </div>
</div></section>
''' + cta("CONTINUE THE CONVERSATION","Experience brings perspective. The right perspective moves business forward.","Whether you are evaluating a potential board appointment, navigating a complex business decision or exploring a strategic opportunity, Alvaro brings an informed, independent perspective shaped by experience.","Get in Touch")
page("about.html","About Alvaro Ruiz | AR2 Energy Advisory","Executive, board director and strategic advisor with experience across energy, environmental services and technology.","about.html",about,dark=True)

# ================= BOARD =================
# Boardroom Experience — wording still being confirmed by the client; edit here.
CURRENT_ROLES = [
 ("ThermaFuels | 2025–Present","Senior Executive Advisor, Advisory Board","Advises the leadership team on strategy, project development, financing and governance.","https://www.thermafuels.com","www.thermafuels.com"),
 ("Black2Green Solutions | 2025–Present","Member, Board of Advisors","Advises the company on strategy, project financing and governance as it grows.","",""),
]
BOARD_ROLES = [
 ("Vertex Energy | 2013–2025","Ex Officio Board Director · Chief Strategy Officer","Contributed to corporate strategy, capital transactions, acquisitions and business transformation. Served as Proxy CEO during the company's Chapter 11 reorganization and transition to private equity ownership.","",""),
 ("Grupo FCC | 2008–2013","Board Director, FCC Environmental USA","Led the integration of the US business acquired from Siemens (Hydrocarbon Recovery Services), with more than 250 employees across 23 states.","",""),
 ("URSAT Communications &amp; Services | 1999–2001","Board Director","Contributed to early-stage business strategy, market development and the growth of satellite-based telemetry and tele-control networks.","",""),
]
def bcard(label, title, text, url, url_text):
    link = f'<a class="link navy blink" href="{url}" target="_blank" rel="noopener">{url_text}</a>' if url else ""
    return f'<div class="bcard"><p class="eyebrow">{label}</p><div><h3>{title}</h3><p>{text}</p>{link}</div></div>'

board = hero("hero-board","board-hero.jpg","INDEPENDENT BOARD SERVICE","Independent judgment. Executive experience. A perspective built for the boardroom.",
  "Alvaro Ruiz brings senior executive, financial and operational experience to boards navigating growth, capital strategy, public-company readiness and complex business transitions.",
  BIO_BTN() + '<a class="btn btn-white" href="contact.html?type=board">Discuss a Board Opportunity</a>') + f'''
<section class="sec"><div class="wrap stack g40">
  {shead("BOARD CONTRIBUTION","Beyond oversight. An experienced voice in consequential decisions.","With experience across executive leadership, finance, transactions and transformation, Alvaro brings a practical perspective to boardroom discussions and long-term business decisions.",w="w588",tight=False)}
  {carousel([icard(img,t,d) for t,d,img in BOARD_AREAS])}
</div></section>
<section class="panel bexp"><div class="inner">
  <div class="stack g16" data-r><p class="eyebrow">BOARDROOM EXPERIENCE</p><h2 class="h3" style="margin-top:8px">Executive experience. Board-level perspective.</h2><p class="b2" style="color:var(--dgrey)">Alvaro's experience spans corporate strategy, board involvement, major transactions and complex business transitions.</p></div>
  <div class="bexp-grid">
    <p class="bgroup" data-r>Current Advisory Roles</p>
    <div class="brow" data-stagger>{"".join(bcard(*c) for c in CURRENT_ROLES)}</div>
    <p class="bgroup" data-r>Board Roles</p>
    <div class="brow three" data-stagger>{"".join(bcard(*c) for c in BOARD_ROLES)}</div>
  </div>
</div></section>
<section class="sec"><div class="wrap">
  {shead("A PRACTICAL APPROACH TO GOVERNANCE","Strong governance starts with independent thinking.","Alvaro's perspective is shaped by experience across public markets, private equity, rapid growth and corporate restructuring.",w="w588",tight=False)}
  <div class="split"><div class="zoom" data-r="scale"><img src="img/board-gov.jpg" alt="Modern boardroom" loading="lazy"></div>
    <div class="plist" data-stagger>
      <div><h3>Independence Over Familiarity</h3><p>Encouraging objective oversight, constructive challenge and accountability.</p></div>
      <div><h3>Strategy Beyond the Moment</h3><p>Balancing long-term business fundamentals with short-term market pressures.</p></div>
      <div><h3>Governance That Evolves</h3><p>Building board structures that grow with the scale and complexity of an organization.</p></div>
      <div><h3>Leadership Through Complexity</h3><p>Maintaining clarity and direction through uncertainty, restructuring and change.</p></div></div></div>
</div></section>
<section class="wrap bio">
  <div class="left"><div class="stack g16" data-r><p class="eyebrow">PROFESSIONAL PROFILE</p><h2 class="h3" style="margin-top:8px">Experience across strategy, finance and governance.</h2><p class="lead">Alvaro combines senior operating experience with financial strategy, corporate governance and international business leadership.</p></div>
    <ul class="blist" data-stagger><li>Executive MBA, IE Business School</li><li>Corporate Governance Program, Columbia Business School</li><li>NACD Directorship Certification</li><li>Master's in Marketing &amp; Sales Management, ESIC University</li><li>Bachelor's in Electrical &amp; Electronics Engineering, University of Valladolid</li><li>Member, Latino Corporate Directors Association</li><li>Member, Private Directors Association</li></ul>
    <p class="footnote bnote">Board roles and advisory engagements are kept separate to protect independence and avoid conflicts of interest.</p></div>
  <div class="zoom bportrait" data-r="scale"><img src="img/portrait-home.webp" alt="Alvaro Ruiz" loading="lazy"></div>
</section>
<section class="sec"><div class="wrap stack g40">
  <div class="stack g24" data-r><p class="eyebrow">BOARD OPPORTUNITIES</p><h2 class="h3">The right experience makes a difference at the board level.</h2></div>
  <div class="icard-grid" data-stagger>{"".join(icard(i,t,p) for i,t,p in [
    ("wk-chairs.jpg","Board Chairs &amp; Nominating Committees","Seeking independent judgment and strategic perspective."),
    ("board-search.jpg","Executive Search Firms","Identifying experienced candidates for board appointments."),
    ("wk-pe.jpg","Private Equity Owners &amp; Investors","Supporting portfolio companies through growth, transactions and transformation."),
    ("wk-growing.jpg","Growing &amp; Public Companies","Strengthening governance, preparing for public markets and navigating strategic change.")])}</div>
</div></section>
''' + cta("BOARD APPOINTMENTS &amp; OPPORTUNITIES","An experienced perspective for the decisions that matter.","Considering a new board appointment? Connect with Alvaro to discuss how his executive and strategic experience can contribute to your board.","Discuss a Board Opportunity","contact.html?type=board")
page("board-service.html","Independent Board Service | AR2 Energy Advisory","Independent judgment and executive experience for boards navigating growth, capital strategy and complex transitions.","board-service.html",board)

# ================= ADVISORY =================
TABS = [
 ("energy","Energy &amp; Infrastructure","Structuring opportunities. Building bankable projects.","Supporting energy and infrastructure businesses through project development, financing strategy and governance.",
  ["Project structuring and development strategy","Capital and financing strategy","Commercial and investment evaluation","Governance and stakeholder alignment","Strategic partnerships and project opportunities"],"sol-energy.jpg"),
 ("cross-border","Cross-Border Expansion","Connecting markets. Opening doors in the US.","Connecting Spanish and European businesses with opportunities in the US, drawing on decision-maker relationships across the US, Spain, Europe and Latin America.",
  ["US market entry and expansion strategy","Commercial positioning and partner identification","Introductions to decision-makers and stakeholders","Operational, cultural and regulatory considerations","Bilingual support across English and Spanish"],"adv-tab-crossborder.jpg"),
 ("transactions","Transactions &amp; Deal Brokering","Originating opportunities. Executing transactions.","Creating value through the right strategic connections, from origination and evaluation through to execution.",
  ["Deal origination and strategic introductions","Acquisition and investment evaluation","Practical deal terms, positioning and risk evaluation","Capital raises, recapitalizations and joint ventures","Integration and governance after closing"],"csl-9.jpg"),
 ("interim","Interim Executive Leadership","Experienced leadership. When it matters most.","Interim C-suite positions and transition roles for businesses navigating change, restructuring or a leadership gap.",
  ["Interim C-suite and transition roles","Leadership through restructuring and reorganization","Stakeholder, lender and investor communication","Strategy and operations during ownership transitions","Handover to permanent leadership"],"csl-7.jpg"),
]
tabbtns = "".join(f'<button role="tab" class="{"on" if i==0 else ""}" aria-selected="{"true" if i==0 else "false"}">{t[1]}</button>' for i,t in enumerate(TABS))
tabpanels = "".join(f'''<div class="tpanel" id="{k}" role="tabpanel"{"" if i==0 else " hidden"}><div class="l"><p class="eyebrow">{i+1}. {n}</p><div class="desc"><h3 class="h5">{h}</h3><p class="b2">{p}</p></div><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></div><div class="zoom"><img src="img/{img}" alt="" loading="lazy"></div></div>''' for i,(k,n,h,p,li,img) in enumerate(TABS))
STEPS=[("01. Understand","Assessing the business context, objectives, challenges and strategic priorities."),("02. Evaluate","Examining commercial, financial and operational considerations to identify opportunities and potential risks."),("03. Structure","Developing a practical approach to capital, partnerships, transactions or market expansion."),("04. Advance","Supporting discussions, aligning stakeholders and helping move the opportunity toward execution.")]
adv = hero("hero-adv","adv-hero.jpg","AR2 ENERGY ADVISORY","Strategic perspective for complex business decisions.",
  "From structuring energy projects and expanding into new markets to originating and executing strategic transactions, Alvaro Ruiz brings decades of operating, financial and transaction experience to businesses navigating their next stage of growth.",
  '<a class="btn btn-sky" href="contact.html?type=advisory">Discuss an Advisory Opportunity</a><a class="btn btn-white" href="#practice">Explore Practice Areas</a>',ovw="70.4%") + f'''
<section class="wrap aintro">
  <div class="aintro-top"><div class="heading" data-r><p class="eyebrow">ADVISORY APPROACH</p><h2 class="h3">Experience that connects strategy with execution.</h2></div>
    <div class="copy" data-r><p class="b1">Successful decisions require more than a sound strategy—they demand an understanding of markets, capital, operations and the relationships that bring deals together.</p><p class="b3">Through AR2 Energy Advisory, Alvaro partners with business owners, investors and leadership teams to evaluate opportunities, navigate complexity and move high-stakes initiatives forward.</p></div></div>
  <div class="astats" data-stagger>
    <div><h3 class="b1">Senior Operating Depth</h3><p>Decades of P&amp;L, asset and transformation leadership.</p></div><i></i>
    <div><h3 class="b1">Financial &amp; Capital Rigor</h3><p>Bankable project structuring and capital stack alignment.</p></div><i></i>
    <div><h3 class="b1">Commercial Execution</h3><p>Practical deal terms, positioning and risk evaluation.</p></div><i></i>
    <div><h3 class="b1">International Network</h3><p>Decision-maker relationships across the US, Spain, Europe and Latin America.</p></div>
  </div>
</section>
<section class="panel practice" id="practice" data-tabs><div class="inner">
  {shead("AREAS OF ADVISORY","Four areas. <br>One strategic perspective.","AR2 focuses on opportunities where experience, commercial understanding and the right relationships can make a meaningful difference.",tight=False)}
  <div class="tabs" role="tablist" data-r>{tabbtns}</div>
  <div data-r>{tabpanels}</div>
</div></section>
<section class="wrap process">
  <div class="stack g16" data-r><p class="eyebrow">A PRACTICAL APPROACH</p><h2 class="h3" style="margin-top:8px">From opportunity to informed action.</h2><p class="b2" style="color:var(--dgrey)">Every engagement begins with understanding the business, the opportunity and the decisions ahead.</p></div>
  <div class="ptrack" data-r><div class="steps"><div class="pline" aria-hidden="true"><i></i></div>{"".join(f'<button class="step"><span class="h5">{t}</span><span class="sq"></span><p>{p}</p></button>' for t,p in STEPS)}</div><div class="pctrls"><div class="pdots">{"".join(f'<button aria-label="Step {i+1}"></button>' for i in range(len(STEPS)))}</div><div class="arrows"><button class="prev" aria-label="Previous step"><img src="icons/arrow-right.svg" alt=""></button><button class="next" aria-label="Next step"><img src="icons/arrow-right.svg" alt=""></button></div></div></div>
</section>
<section class="sec"><div class="wrap">
  {shead("A CLEAR COMMITMENT TO INDEPENDENCE","Independent judgment. <br>Clearly defined engagements.","Integrity and fiduciary clarity anchor every relationship. Board service and advisory mandates are strictly separated to protect independence.",w="w588",tight=False)}
  <div class="split"><div class="zoom" style="--h:384px" data-r="scale"><img src="img/adv-gov.jpg" alt="" loading="lazy"></div>
    <div class="plist lined" data-stagger>
      <div><h3>Strict Separation of Board &amp; Advisory Roles</h3><p>Board directorships and AR2 Energy Advisory engagements are kept strictly separate to protect fiduciary independence and avoid conflicts of interest.</p></div>
      <div><h3>Conflict Screening Before Every Engagement</h3><p>Every potential engagement is assessed independently on its own merits prior to commitment, ensuring objective counsel.</p></div>
      <div><h3>Defined Scope &amp; Transparent Governance</h3><p>Clear responsibilities, deliverables and governance standards are established upfront and maintained throughout every mandate.</p></div></div></div>
</div></section>
<section class="sec"><div class="wrap stack g40">
  <div class="stack g24" data-r><p class="eyebrow">Who We Work With</p><h2 class="h3">Working with businesses at pivotal moments.</h2></div>
  <div class="icard-grid" data-stagger>{"".join(icard(i,t,p) for i,t,p in [
    ("adv-owners.jpg","Business Owners &amp; Founders","Evaluating growth, expansion and strategic opportunities."),
    ("au-investors.jpg","Investors &amp; Private Equity","Assessing investments, transactions and business transformation."),
    ("au-energy.jpg","Energy &amp; Infrastructure Companies","Structuring projects, capital and strategic partnerships."),
    ("adv-madrid.jpg","Spanish &amp; European Businesses","Establishing and expanding operations in the United States.")])}</div>
</div></section>
''' + cta("START A CONVERSATION","The next opportunity starts with the right perspective.","Whether you are structuring an energy project, planning US market expansion or evaluating a strategic transaction, let's discuss how experience and the right connections can move things forward.","Discuss an Advisory Opportunity","contact.html?type=advisory")
page("advisory-services.html","Advisory Services | AR2 Energy Advisory","Strategic perspective for energy & infrastructure, cross-border expansion, transactions and interim executive leadership.","advisory-services.html",adv)

# ================= EXPERIENCE =================
ENT = [
 ("AR2 Energy Advisory","2025–Present","Founder &amp; Managing Director","Founded AR2 Energy Advisory to provide independent board service and strategic advisory on energy, cross-border expansion, transactions and interim leadership. Current advisory roles:",
  ["ThermaFuels – Senior Executive Advisor, Advisory Board","Black2Green Solutions – Member, Board of Advisors"]),
 ("Vertex Energy","2013–2025","Chief Strategy Officer | Proxy CEO (2024–2025)","Led corporate strategy, capital transactions, acquisitions and business transformation for a publicly traded specialty refiner and marketer.",
  ["Led preferred equity raises and recapitalizations that strengthened liquidity and supported the company’s long-term strategy.","Initiated a marine fuels joint venture and directed due diligence and bidding for refinery acquisitions."]),
 ("Grupo FCC / FCC Environmental","2005–2013","SVP, Business Development &amp; Marketing, US | Regional Area Manager, Northern Spain","Led operational restructuring in Spain before moving to the US to develop the company's environmental and industrial services business.",
  ["Returned a 150-person industrial waste division in Northern Spain to profitability.","Built a US project pipeline, alliances and joint ventures."]),
 ("Vishay Intertechnology","2001–2005","Country Manager, Spain &amp; Portugal","Led the business in Spain and Portugal for the NYSE-listed electronic components manufacturer, delivering sustained 15% annual growth.",[]),
 ("URSAT Communications &amp; Services","1999–2001","Director, Marketing, Sales &amp; Business Development | Board Director","Helped shape the early-stage go-to-market strategy of this startup developer of satellite-based telemetry and telecontrol networks.",[]),
 ("CYS Telecomm","1994–1999","Engineer to Marketing &amp; Sales Manager","Progressed from engineer to Marketing &amp; Sales Manager, including setting up infrastructure in Brazil for Telefónica.",[]),
]
def entry(c,y,r,d,b):
    top = f'<div class="hd"><h3 class="h4">{c}</h3><span class="chip">{y}</span></div>' + (f'<p class="role">{r}</p>' if r else "")
    return f'<article class="entry"><div class="top"><div>{top}</div>{f"<p>{d}</p>" if d else ""}</div>{"<ul>"+"".join(f"<li>{x}</li>" for x in b)+"</ul>" if b else ""}</article>'
exp = hero("hero-exp","exp-hero.jpg","PROFESSIONAL EXPERIENCE","Experience across industries. Leadership through complexity.",
  "From building businesses and leading international operations to executing major transactions and navigating corporate restructuring, Alvaro Ruiz brings a career shaped by consequential business decisions.",
  '<a class="btn btn-sky" href="#career">Explore Career</a><a class="btn btn-white" href="contact.html?type=board">Discuss a Board Opportunity</a>',ovw="70.4%") + f'''
<section class="wrap xstats"><div class="row" data-stagger>
  {"".join(f'<div><p class="eyebrow">{k}</p><p class="h5"{" data-count" if v[0].isdigit() else ""}>{v}</p></div>' for k,v in KEY_FACTS)}</div></section>
<section class="wrap xintro">
  <div class="stack g16" data-r><p class="eyebrow">A CAREER BUILT THROUGH EXPERIENCE</p><h2 class="h3" style="margin-top:8px">From business growth to corporate transformation.</h2><p class="b2" style="color:var(--dgrey)">Alvaro's career spans more than three decades across energy, environmental services, technology and telecommunications.</p></div>
  <div class="right" data-r><div class="b3"><p>He has worked across the full business lifecycle, from early-stage ventures and international expansion to public-company leadership, acquisitions, recapitalizations and restructuring.</p><p style="margin-top:24px">His experience combines strategic direction with hands-on execution, bringing together financial, operational and commercial perspectives.</p></div></div>
</section>
<section class="career" id="career">
  <div class="left"><div class="stack g24" data-r><p class="eyebrow">LEADERSHIP JOURNEY</p><h2 class="h3">Building, scaling and transforming businesses.</h2></div>
    <div class="tl" data-stagger>{"".join(f'<button class="{"on" if i==0 else ""}"><span class="eyebrow">{y}</span><span>{c}</span></button>' for i,(c,y,*_ ) in enumerate(ENT))}</div></div>
  <div class="entries" data-r>{"".join(entry(*e) for e in ENT)}</div>
</section>
<section class="sec"><div class="wrap stack g40">
  <div class="stack g24" data-r><p class="eyebrow">EXPERIENCE IN ACTION</p><h2 class="h3">Business challenges. Strategic decisions. Measurable outcomes.</h2></div>
  {carousel(xia_cards(["cs-chapter11.jpg","ex-refinery.jpg","ex-tanks.jpg","ex-tanker.jpg","cs-transform.jpg","ex-tower.jpg"]))}
</div></section>
''' + cta("START A CONVERSATION","Experience matters most when the decisions are complex.","Whether you are navigating a transaction, evaluating a strategic opportunity or seeking experienced leadership through change, Alvaro brings a practical perspective shaped by decades of business experience.","Discuss a Board Opportunity","contact.html?type=board")
page("experience.html","Professional Experience | AR2 Energy Advisory","Three decades across energy, environmental services, technology and telecommunications — transactions, transformation and restructuring.","experience.html",exp)

# ================= CONTACT =================
OPTS = [("board","Board opportunity"),("advisory","Advisory engagement"),("interim","Interim executive leadership"),("cross-border","Cross-border expansion (US, Spain, Europe, Latin America)"),("transactions","Transactions &amp; deal brokering"),("speaking","Speaking or media"),("other","Other")]
contact = f'''<section class="wrap contact">
  <div class="left">
    <div class="stack g16" data-r><p class="eyebrow">SEND AN INQUIRY</p><h1 class="h3" style="margin-top:8px">Let's start a meaningful conversation.</h1><p class="b2">Whether you're exploring a board appointment, considering a strategic opportunity or navigating a complex business decision, we welcome the opportunity to connect.</p></div>
    <div class="direct" data-r><p class="eyebrow">Prefer a direct conversation?</p><ul data-stagger>
      <li><a href="mailto:{EMAIL}"><span class="ib"><img src="icons/mail-white.svg" alt=""></span>{EMAIL}</a></li>
      <li><a href="tel:{TEL}"><span class="ib"><img src="icons/call-white.svg" alt=""></span>{PHONE}</a></li>
      <li><a href="https://maps.google.com/?q=The+Woodlands,+TX" target="_blank" rel="noopener"><span class="ib"><img src="icons/location-white.svg" alt=""></span>{LOCATION}</a></li>
      <li><a href="{LINKEDIN}" target="_blank" rel="noopener"><span class="ib"><img src="icons/linkedin-white.svg" alt=""></span>LinkedIn</a></li></ul></div>
  </div>
  <form class="form" id="enquiry" action="/api/contact" method="post" novalidate data-r>
    <div class="intro-t"><p class="b1">Tell us a little about what brings you here.</p><p>Share a few details about your inquiry, and we will be in touch.</p></div>
    <div class="fields">
      <div class="frow"><div class="field"><label for="f-name">Full Name<span class="req" aria-hidden="true">*</span></label><input id="f-name" name="name" placeholder="Your name here" autocomplete="name" required><span class="em">Please enter your name</span></div>
        <div class="field"><label for="f-org">Organization <span>(optional)</span></label><input id="f-org" name="org" placeholder="Enter company name" autocomplete="organization"></div></div>
      <div class="frow"><div class="field"><label for="f-phone">Phone number <span>(optional)</span></label><input id="f-phone" name="phone" type="tel" placeholder="Enter phone number" autocomplete="tel"></div>
        <div class="field"><label for="f-email">Email<span class="req" aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" placeholder="Enter email address" autocomplete="email" required><span class="em">Please enter a valid email</span></div></div>
      <div class="field"><label for="f-type">I’m inquiring about<span class="req" aria-hidden="true">*</span></label><select id="f-type" name="type" required><option value="">Select an option</option>{"".join(f'<option value="{v}">{t}</option>' for v,t in OPTS)}</select><img class="dd" src="icons/dropdown.svg" alt=""><span class="em">Please select an option</span></div>
      <div class="field"><label for="f-msg">Message <span>(optional)</span></label><textarea id="f-msg" name="message" placeholder="Any additional information you’d like us to know..."></textarea></div>
      <div class="hp" aria-hidden="true"><label for="f-hp">Leave this field empty</label><input id="f-hp" name="_honey" tabindex="-1" autocomplete="off"></div>
    </div>
    <p class="form-err" role="alert" hidden>Sorry, your message could not be sent. Please try again or email <a class="link navy" href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    <button class="btn btn-navy" type="submit"><span class="lbl">Submit</span></button>
    <p class="form-note">By submitting, you agree to our <a class="link navy" href="privacy.html">Privacy Policy</a>.</p>
    <div class="form-ok" role="status" tabindex="-1"><p class="b1">Thank you, your inquiry has been sent.</p><p class="b3" style="color:var(--dgrey)">We will be in touch shortly. If your matter is urgent, call <a class="link navy" href="tel:{TEL}">{PHONE}</a>.</p></div>
  </form>
</section>
''' + cta("","Good decisions begin with the right perspective.","Whether it's a board opportunity or a complex strategic challenge, start the conversation with Alvaro.",short=True)
page("contact.html","Contact | AR2 Energy Advisory","Start a conversation with Alvaro Ruiz about a board appointment, strategic opportunity or complex business decision.","",contact,dark=True)

# ================= PRIVACY POLICY (draft — client to confirm final text) =================
PRIV = [
 ("Who we are", f"This website is operated by AR2 Energy Advisory, based in {LOCATION}. You can contact us at <a class=\"link navy\" href=\"mailto:{EMAIL}\">{EMAIL}</a>."),
 ("What we collect", "When you send an inquiry through our contact form, we collect the information you provide: your name and email address, and optionally your organization, phone number, the topic of your inquiry and your message. We do not ask for sensitive personal information."),
 ("How we use it", "We use this information only to respond to your inquiry and to continue any conversation you start with us. We do not sell, rent or share your personal information for marketing purposes."),
 ("Service providers", "Form submissions are sent to our inbox through Google's email service (Gmail), and the website is hosted by Vercel. Fonts are loaded from Google Fonts and Fontshare. These providers process data only as needed to provide their services."),
 ("Cookies", "This website does not use advertising or tracking cookies. Your browser may store basic technical information needed to display the site."),
 ("How long we keep it", "We keep inquiry emails for as long as needed to respond and maintain our business records, and delete them when they are no longer needed."),
 ("Your rights", f"You can ask us to access, correct or delete the personal information you have sent us by emailing <a class=\"link navy\" href=\"mailto:{EMAIL}\">{EMAIL}</a>."),
 ("Changes to this policy", "We may update this policy from time to time. The date below shows when it was last revised."),
]
privacy = f'''<section class="wrap legal">
  <div class="stack g16" data-r><p class="eyebrow">LEGAL</p><h1 class="h3" style="margin-top:8px">Privacy Policy</h1><p class="b2" style="color:var(--dgrey)">How AR2 Energy Advisory handles the personal information you share with us.</p></div>
  <div class="legal-body" data-r>{"".join(f"<h2>{h}</h2><p>{t}</p>" for h,t in PRIV)}<p class="updated">Last updated: December 2026</p></div>
</section>
'''
page("privacy.html","Privacy Policy | AR2 Energy Advisory","Privacy Policy for the AR2 Energy Advisory website.","",privacy,dark=True)
print("built")
