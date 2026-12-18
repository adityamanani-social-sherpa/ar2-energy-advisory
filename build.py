#!/usr/bin/env python3
"""Generates the static HTML pages for the AR2 Energy Advisory site."""
from pathlib import Path
OUT = Path(__file__).parent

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
<link rel="icon" href="icons/logo-dark.svg" type="image/svg+xml">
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

FOOTER = '''<footer class="footer">
  <div class="wrap">
    <div class="ftop" data-r><a href="index.html" aria-label="AR2 Energy Advisory home"><img class="flogo" src="icons/logo-footer.svg" alt="AR2 Energy Advisory"></a><p>Independent advice. Bankable outcomes.</p></div>
    <div class="fnav" data-stagger>
      <div class="fcol"><h4>Navigation</h4><ul><li><a href="index.html">Home</a></li><li><a href="about.html">About Alvaro</a></li><li><a href="board-service.html">Board Service</a></li><li><a href="advisory-services.html">Advisory Services</a></li><li><a href="experience.html">Experience</a></li><li><a href="contact.html">Contact</a></li></ul></div>
      <div class="fcol"><h4>Services</h4><ul><li><a href="board-service.html">Independent Board Service</a></li><li><a href="advisory-services.html#energy">Energy &amp; Infrastructure</a></li><li><a href="advisory-services.html#cross-border">Cross-Border Expansion</a></li><li><a href="advisory-services.html#transactions">Transactions &amp; Deal Brokering</a></li><li><a href="advisory-services.html#interim">Interim Executive Leadership</a></li></ul></div>
      <div class="fcol"><h4>Industries</h4><ul><li>Oil, Gas &amp; LNG</li><li>Refining &amp; Fuels</li><li>Energy Transition</li><li>Environmental Services</li><li>Industrial Technology</li><li>Infrastructure</li></ul></div>
      <div class="fcol"><h4>get in touch</h4><ul>
        <li><a class="ci" href="mailto:alvaro@ar2energyadvisory.com"><span class="ib"><img src="icons/mail.svg" alt=""></span>alvaro@ar2energyadvisory.com</a></li>
        <li><a class="ci" href="tel:+18326718079"><span class="ib"><img src="icons/call.svg" alt=""></span>+1 832 671 8079</a></li>
        <li><span class="ci"><span class="ib"><img src="icons/location.svg" alt=""></span>The Woodlands (Houston), TX.</span></li>
        <li><a class="ci" href="https://www.linkedin.com/" target="_blank" rel="noopener"><span class="ib"><img src="icons/linkedin.svg" alt=""></span>LinkedIn</a></li></ul></div>
    </div>
    <div class="fmeta"><p>© 2026 AR2 Energy Advisory. All Rights Reserved.</p><p>Designed by Social Sherpa</p><a href="#">Privacy Policy</a></div>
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

def cs_card(img, tg, title, text, tw=250, dim=False, href="case-study.html"):
    return f'''<article class="cs-card"><a href="{href}" class="cs-media{" dim" if dim else ""}"><img src="img/{img}" alt="" loading="lazy">{tags(tg, tw)}</a>
  <div class="t"><h3 class="h6">{title}</h3><div class="more"><p>{text}</p><a class="link navy" href="{href}">Learn More</a></div></div></article>'''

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
ACC = [
 ("1. Public-Company Readiness","Supporting organizations preparing for public listings, greater scrutiny and the demands of public-company governance."),
 ("2. Scaling &amp; Capital Strategy","Evaluating growth opportunities, capital allocation and financing strategies."),
 ("3. Finance, Audit &amp; Risk Oversight","Bringing financial understanding and operational insight to risk and performance oversight."),
 ("4. M&amp;A &amp; Strategic Transactions","Supporting acquisition strategy, transaction evaluation and long-term value creation."),
 ("5. Regulatory &amp; Stakeholder Relations","Understanding regulatory environments and stakeholder relationships that influence business strategy."),
 ("6. Energy &amp; The Energy Transition","Three decades across refining, fuels and environmental services, from conventional operations to alternative fuels."),
 ("7. Cross-Border Expansion","Connecting businesses across the US, Spain and Europe, with experience across Latin America."),
 ("8. Restructuring &amp; Ownership Transitions","Guiding companies through recapitalization, Chapter 11 reorganization and the move to private equity ownership."),
]
acc = "".join(f'''<div class="acc-item{" open" if i==0 else ""}"><button class="acc-btn" aria-expanded="{"true" if i==0 else "false"}">{t}<img src="icons/{"minus" if i==0 else "plus"}.svg" alt=""></button><div class="acc-panel"><div><p>{d}</p></div></div></div>''' for i,(t,d) in enumerate(ACC))

home = hero("hero-home","home-hero.jpg","",
  "Governance, capital and growth, from the boardroom to the deal table.",
  "Alvaro Ruiz brings senior operating, financial and public-company experience to boards and leadership teams navigating capital raising, restructuring, ownership transitions and cross-border expansion, with deep roots in energy.",
  '<a class="btn btn-sky" href="board-service.html">Explore Board Service</a><a class="btn btn-white" href="advisory-services.html">Explore Advisory Services</a>') + f'''
<section class="leader"><div class="wrap">
  <div class="leader-grid">
    <div class="portrait-card" data-r="scale"><img src="img/portrait-home.webp" alt="Alvaro Ruiz" loading="lazy">
      <div class="pcap"><div><p class="nm">Alvaro Ruiz</p><p class="rl">Founder, AR2 Energy Advisory | NACD-Certified<br>Board Director</p></div><a href="https://www.linkedin.com/" target="_blank" rel="noopener" aria-label="LinkedIn"><img src="icons/linkedin-color.svg" alt="" width="24" height="24"></a></div></div>
    <div class="leader-copy">
      <div class="hdr stack g24" data-r><p class="eyebrow">ABOUT ALVARO</p><h2 class="h3">Experience that connects the boardroom to the real world.</h2></div>
      <p class="intro" data-r>Alvaro Ruiz is a board director and C-suite executive with more than 30 years of experience across energy, environmental services, telecom and industrial technology, in public companies, private equity–backed businesses and startups.</p>
      <div class="body" data-r><p>As Chief Strategy Officer and ex officio board member of Nasdaq-listed Vertex Energy, he helped lead the company's transformation, multiple recapitalizations and a $500 million capital stack with BlackRock and Macquarie. When Vertex entered Chapter 11, he served as proxy CEO through the reorganization and the transition to private equity ownership, and was the only legacy executive retained by the new owners. Earlier, at Grupo FCC, he helped integrate the $182 million acquisition of Hydrocarbon Recovery Services from Siemens and served on the board of FCC Environmental USA.</p><p>Alvaro holds the NACD Directorship Certification, is a graduate of Columbia Business School's Corporate Governance Program and is a member of the Latino Corporate Directors Association. Born in Bilbao, Spain and based in The Woodlands, Texas, he is fully bilingual in English and Spanish.</p></div>
      <div data-r><a class="btn btn-sky" href="experience.html">Discover Alvaro's Experience</a></div>
    </div>
  </div>
  <div class="statrow" data-stagger>
    <div class="stat"><p class="eyebrow">Experience</p><p class="v" data-count>30+ years</p></div>
    <div class="stat"><p class="eyebrow">Capital Stack</p><p class="v" data-count>$500M</p></div>
    <div class="stat"><p class="eyebrow">OWNERSHIP TRANSITION</p><p class="v">Chapter 11 to PE ownership</p></div>
    <div class="stat"><p class="eyebrow">Certified</p><p class="v">NACD Certified</p></div>
    <div class="stat"><p class="eyebrow">Bilingual</p><p class="v">EN/ES</p></div>
  </div>
</div></section>

<section class="panel sky diff"><div class="wrap inner">
  {shead("INDEPENDENT BOARD SERVICE","Bringing clarity and perspective to the boardroom.","Effective governance goes beyond oversight; it demands the ability to question assumptions, assess risks, identify opportunities, and assist leadership in making decisions that foster long-term value, a perspective Alvaro provides with his operational insight, financial discipline, and independent judgment.")}
  <div class="diff-grid">
    <div data-r><div class="acc">{acc}</div>
      <div class="btn-row g12"><a class="btn btn-sky ring-light t-navy" href="board-service.html">Explore Board Service</a><a class="btn btn-white ring-light t-navy" href="contact.html?type=board">Download Board Bio</a></div></div>
    <div class="diff-img zoom" data-r="scale"><img src="img/boardroom.jpg" alt="Boardroom" loading="lazy"></div>
  </div>
  <p class="footnote" data-r>Board roles and advisory engagements are kept separate to protect independence and avoid conflicts of interest.</p>
</div></section>

<section class="sec"><div class="wrap stack g40">
  {shead("AR2 ENERGY ADVISORY","Strategic advice for businesses navigating their next move.","At AR2 Energy Advisory, Alvaro helps clients make informed strategic and financial decisions drawing on decades of operating, financial and transaction experience.",'<a class="btn btn-sky ring-light t-navy d-only" href="advisory-services.html">Explore Advisory Services</a>',"w577")}
  <div class="sol-grid" data-stagger>
    {"".join(f'<article class="sol-card card"><a href="advisory-services.html#{a}" class="sol-media"><div class="zoom"><img src="img/{i}" alt="" loading="lazy"></div></a><div><h3>{t}</h3><div class="txt"><p>{p}</p><a class="link" href="advisory-services.html#{a}">Learn More</a></div></div></article>' for i,t,p,a in [
      ("sol-energy.jpg","Energy &amp; Infrastructure","Making complex projects more financeable, structured and investment-ready.","energy"),
      ("sol-crossborder.jpg","Cross-Border Expansion","Connecting Spanish and European businesses with opportunities in the US.","cross-border"),
      ("sol-transactions.jpg","Transactions &amp; Deal Brokering","Creating value through the right strategic connections.","transactions"),
      ("sol-interim.jpg","Interim Executive Leadership","Interim C-suite positions and transition roles.","interim")])}
  </div>
  <div class="m-only m-cta"><a class="btn btn-sky t-navy" href="advisory-services.html">Explore Advisory Services</a></div>
</div></section>

<section class="sec"><div class="wrap stack g40">
  {shead("EXPERIENCE IN ACTION","A track record shaped by consequential decisions.","Alvaro navigates complex business challenges, focusing on strategy, finance, and impactful decision-making.",'<a class="btn btn-sky ring-light t-navy d-only" href="case-studies.html">View All Case Studies</a>',"w577")}
  {carousel([
    cs_card("cs-chapter11.jpg",["Restructuring","Chapter 11","Ownership transition","Stakeholder alignment"],"Guiding a public company through Chapter 11 and into private equity ownership","As proxy CEO and board member, Alvaro guided a Nasdaq-listed specialty refiner through Chapter 11 reorganization and its transition to private equity ownership.",370),
    cs_card("cs-capital.jpg",["Public-company strategy","Governance","Capital markets"],"Reshaping capital to support the next chapter","Executive experience leading major recapitalization initiatives and navigating complex financing decisions to reposition businesses for their next phase."),
    cs_card("cs-markets.jpg",["Restructuring","Strategic transformation","Stakeholder alignment"],"Connecting strategic opportunities across markets","Experience in acquisitions and cross-border transactions, bringing commercial, financial and strategic perspectives to opportunities across the Americas and Europe.",250,True),
    cs_card("cs-public.jpg",["M&amp;A","Governance","Capital markets"],"Preparing for the demands of public markets","Experience supporting the strategic, financial and organizational considerations involved in public-company environments, including capital markets, governance and investor expectations."),
  ])}
  <div class="m-only m-cta"><a class="btn btn-sky t-navy" href="case-studies.html">View All Case Studies</a></div>
</div></section>
''' + cta("START A CONVERSATION","Better decisions begin with the right perspective.","Whether you are considering a board appointment, exploring a strategic transaction or navigating your next stage of growth, Alvaro brings the experience and independent judgment to help move the conversation forward.","Get in Touch")
page("index.html","AR2 Energy Advisory | Alvaro Ruiz — Board Director &amp; Strategic Advisor","Governance, capital and growth, from the boardroom to the deal table. Independent board service and energy advisory from Alvaro Ruiz.","index.html",home)

# ================= ABOUT =================
JOURNEY_STAGES = [
 ("journey.jpg","01. Engineering &amp; Early Foundations",
  ["Alvaro began his career as an engineer with Spain's CYS Telecommunications, progressing into business leadership and helping establish the company's infrastructure in Brazil on behalf of Telefónica.",
   "This early experience established the foundation for his international career, combining technical understanding with commercial and operational responsibilities."]),
 ("sol-crossborder.jpg","02. Building Businesses Across Markets",
  ["At URSAT Communications &amp; Services, Alvaro contributed to early-stage business strategy and market development for satellite-based telemetry and tele-control networks, with corporate and subsidiary board engagement.",
   "Alongside his role at Vishay Intertechnology, these years broadened his commercial and international perspective across technology and industrial markets."]),
 ("cs-platform.jpg","03. Environmental Services &amp; US Expansion",
  ["At Grupo FCC, Alvaro led the operational restructuring of a $30M regional industrial waste management division in Northern Spain, reducing operating expenditure by 20%.",
   "He then moved to the US, where he scouted and orchestrated the $182M acquisition of Hydrocarbon Recovery Services from Siemens and served on the board of FCC Environmental USA."]),
 ("cs-transform.jpg","04. Public-Company Strategy &amp; Transformation",
  ["As Chief Strategy Officer and ex officio board member of Nasdaq-listed Vertex Energy, Alvaro helped transition the business toward alternative fuels, tripling revenues.",
   "He led preferred capital raises and recapitalization initiatives, including a $500 million capital stack with BlackRock and Macquarie."]),
 ("gov-board.jpg","05. Board Leadership &amp; Independent Advisory",
  ["When Vertex entered Chapter 11, Alvaro served as proxy CEO through the reorganization and the transition to private equity ownership, and was the only legacy executive retained by the new owners.",
   "Today, as an NACD-certified director and founder of AR2 Energy Advisory, he brings this experience to boards and leadership teams navigating growth and change."]),
]
JOURNEY = "".join(f'''<div class="jslide{" on" if n==0 else ""}" aria-hidden="{"false" if n==0 else "true"}"><div class="jgrid"><div class="jimg zoom"><img src="img/{img}" alt="" loading="lazy"></div>
    <div class="jtext"><h3 class="h4">{t}</h3><div class="b2">{"".join(f"<p>{x}</p>" for x in ps)}</div></div></div></div>''' for n,(img,t,ps) in enumerate(JOURNEY_STAGES))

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
  <div class="jslider" data-r>{JOURNEY}
    <div class="jctrls"><div class="jdots"></div><div class="jarrows"><button class="prev" aria-label="Previous stage"><img src="icons/arrow-right.svg" alt=""></button><button class="next" aria-label="Next stage"><img src="icons/arrow-right.svg" alt=""></button></div></div>
  </div>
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
    <div class="lead"><p>Born and raised in Bilbao, Spain, Alvaro's professional journey has taken him across Europe, Latin America and the United States. Having worked with organizations across different markets and business environments, he understands the commercial, operational and cultural considerations involved in international growth.</p><p>Fluent in English and Spanish, he brings a cross-border perspective to business strategy, strategic relationships and opportunities connecting the US, Spain and Europe.</p></div></div>
    <div class="mimg zoom" data-r="scale"><img src="img/markets.jpg" alt="" loading="lazy"></div></div>
  <div class="mrow" data-r><p class="eyebrow">MARKETS OF EXPERIENCE</p><p>United States   ·   Spain   ·   Portugal   ·   Brazil   ·   Latin America   ·   Europe</p></div>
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
      <div class="eitem"><span class="elogo"><img src="img/logo-lcda.jpg" alt="LCDA" style="height:52px"></span><div><h3>Latino Corporate Directors Association</h3><p>Active Member.</p></div></div></div></div>
  </div>
</div></section>
''' + cta("CONTINUE THE CONVERSATION","Experience brings perspective. The right perspective moves business forward.","Whether you are evaluating a potential board appointment, navigating a complex business decision or exploring a strategic opportunity, Alvaro brings an informed, independent perspective shaped by experience.","Get in Touch")
page("about.html","About Alvaro Ruiz | AR2 Energy Advisory","Executive, board director and strategic advisor with experience across energy, environmental services and technology.","about.html",about,dark=True)

# ================= BOARD =================
board = hero("hero-board","boardroom.jpg","INDEPENDENT BOARD SERVICE","Independent judgment. Executive experience. A perspective built for the boardroom.",
  "Alvaro Ruiz brings senior executive, financial and operational experience to boards navigating growth, capital strategy, public-company readiness and complex business transitions.",
  '<a class="btn btn-sky" href="contact.html?type=board">Download Board Bio</a><a class="btn btn-white" href="contact.html?type=board">Discuss a Board Opportunity</a>') + f'''
<section class="sec"><div class="wrap stack g40">
  {shead("BOARD CONTRIBUTION","Beyond oversight. An experienced voice in consequential decisions.","With experience across executive leadership, finance, transactions and transformation, Alvaro brings a practical perspective to boardroom discussions and long-term business decisions.",w="w588",tight=False)}
  {carousel([icard(i,t,p) for i,t,p in [
    ("bc-public.jpg","Public-Company Readiness","Preparing organizations for public markets, stronger governance and investor expectations."),
    ("bc-scaling.jpg","Scaling &amp; Capital Strategy","Evaluating growth opportunities, capital allocation and financing strategies."),
    ("bc-finance.jpg","Finance, Audit &amp; Risk Oversight","Bringing financial understanding and operational insight to risk and performance oversight."),
    ("bc-ma.jpg","M&amp;A &amp; Strategic Transactions","Supporting acquisition strategy, transaction evaluation and long-term value creation."),
    ("bc-regulatory.jpg","Regulatory &amp; Government Relations","Understanding regulatory environments and stakeholder relationships that influence business strategy.")]])}
</div></section>
<section class="panel bexp"><div class="inner">
  <div class="stack g16" data-r><p class="eyebrow">BOARDROOM EXPERIENCE</p><h2 class="h3" style="margin-top:8px">Executive experience. Board-level perspective.</h2><p class="b2" style="color:var(--dgrey)">Alvaro's experience spans corporate strategy, board involvement, major transactions and complex business transitions.</p></div>
  <div class="bexp-grid">
    <div class="brow" data-stagger>
      <div class="bcard"><p class="eyebrow">Vertex Energy | 2013–2025</p><div><h3>Ex Officio Board Director · Chief Strategy Officer</h3><p>Contributed to corporate strategy, capital transactions, acquisitions and business transformation. Served as Proxy CEO during the company's Chapter 11 reorganization and transition to private equity ownership.</p></div></div>
      <div class="bcard"><p class="eyebrow">Grupo FCC | 2008</p><div><h3>Board Involvement Following the HRS Acquisition</h3><p>Following his role in the $182 million acquisition of Hydrocarbon Recovery Services, Alvaro was invited to join the board and support governance development and business expansion.</p></div></div>
    </div>
    <div class="brow joined" data-r>
      <div class="bcard"><p class="eyebrow">URSAT Communications &amp; Services</p><div><h3>Corporate &amp; Subsidiary Board Engagement</h3><p>Contributed to early-stage business strategy, market development and the growth of satellite-based telemetry and tele-control networks.</p></div></div>
      <div class="bcard"><p class="eyebrow" style="opacity:0" aria-hidden="true">&nbsp;</p><div><h3>Board &amp; Committee Appointments</h3><p>Space for approved current and past board appointments, committee memberships and dates.</p></div></div>
    </div>
  </div>
</div></section>
<section class="sec"><div class="wrap">
  {shead("A PRACTICAL APPROACH TO GOVERNANCE","Strong governance starts with independent thinking.","Alvaro's perspective is shaped by experience across public markets, private equity, rapid growth and corporate restructuring.",w="w588",tight=False)}
  <div class="split"><div class="zoom" data-r="scale"><img src="img/gov-board.jpg" alt="" loading="lazy"></div>
    <div class="plist" data-stagger>
      <div><h3>Independence Over Familiarity</h3><p>Encouraging objective oversight, constructive challenge and accountability.</p></div>
      <div><h3>Strategy Beyond the Moment</h3><p>Balancing long-term business fundamentals with short-term market pressures.</p></div>
      <div><h3>Governance That Evolves</h3><p>Building board structures that grow with the scale and complexity of an organization.</p></div>
      <div><h3>Leadership Through Complexity</h3><p>Maintaining clarity and direction through uncertainty, restructuring and change.</p></div></div></div>
</div></section>
<section class="wrap bio">
  <div class="left"><div class="stack g16" data-r><p class="eyebrow">PROFESSIONAL PROFILE</p><h2 class="h3" style="margin-top:8px">Experience across strategy, finance and governance.</h2><p class="lead">Alvaro combines senior operating experience with financial strategy, corporate governance and international business leadership.</p></div>
    <ul class="blist" data-stagger><li>Executive MBA, IE Business School</li><li>Corporate Governance Program, Columbia Business School</li><li>NACD Directorship Certification</li><li>Master's in Marketing &amp; Sales Management, ESIC University</li><li>Bachelor's in Electrical &amp; Electronics Engineering, University of Valladolid</li></ul></div>
  <div class="zoom" data-r="scale"><img src="img/profile-board.jpg" alt="" loading="lazy"></div>
</section>
<section class="sec"><div class="wrap stack g40">
  <div class="stack g24" data-r><p class="eyebrow">BOARD OPPORTUNITIES</p><h2 class="h3">The right experience makes a difference at the board level.</h2></div>
  <div class="icard-grid" data-stagger>{"".join(icard(i,t,p) for i,t,p in [
    ("wk-chairs.jpg","Board Chairs &amp; Nominating Committees","Seeking independent judgment and strategic perspective."),
    ("wk-search.jpg","Executive Search Firms","Identifying experienced candidates for board appointments."),
    ("wk-pe.jpg","Private Equity Owners &amp; Investors","Supporting portfolio companies through growth, transactions and transformation."),
    ("wk-growing.jpg","Growing &amp; Public Companies","Strengthening governance, preparing for public markets and navigating strategic change.")])}</div>
</div></section>
''' + cta("BOARD APPOINTMENTS &amp; OPPORTUNITIES","An experienced perspective for the decisions that matter.","Considering a new board appointment? Connect with Alvaro to discuss how his executive and strategic experience can contribute to your board.","Discuss a Board Opportunity","contact.html?type=board")
page("board-service.html","Independent Board Service | AR2 Energy Advisory","Independent judgment and executive experience for boards navigating growth, capital strategy and complex transitions.","board-service.html",board)

# ================= ADVISORY =================
TABS = [
 ("energy","Energy &amp; Infrastructure","Structuring opportunities. Building bankable projects.","Supporting energy and infrastructure businesses through project development, financing strategy and governance.",
  ["Project structuring and development strategy","Capital and financing strategy","Commercial and investment evaluation","Governance and stakeholder alignment","Strategic partnerships and project opportunities"],"sol-energy.jpg"),
 ("cross-border","Cross-Border Expansion","Connecting markets. Opening doors in the US.","Connecting Spanish and European businesses with opportunities in the US, drawing on decision-maker relationships across the US, Spain and Europe.",
  ["US market entry and expansion strategy","Commercial positioning and partner identification","Introductions to decision-makers and stakeholders","Operational, cultural and regulatory considerations","Bilingual support across English and Spanish"],"sol-crossborder.jpg"),
 ("transactions","Transactions &amp; Deal Brokering","Originating opportunities. Executing transactions.","Creating value through the right strategic connections, from origination and evaluation through to execution.",
  ["Deal origination and strategic introductions","Acquisition and investment evaluation","Practical deal terms, positioning and risk evaluation","Capital raises, recapitalizations and joint ventures","Integration and governance after closing"],"sol-transactions.jpg"),
 ("interim","Interim Executive Leadership","Experienced leadership. When it matters most.","Interim C-suite positions and transition roles for businesses navigating change, restructuring or a leadership gap.",
  ["Interim C-suite and transition roles","Leadership through restructuring and reorganization","Stakeholder, lender and investor communication","Strategy and operations during ownership transitions","Handover to permanent leadership"],"sol-interim.jpg"),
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
    <div><h3 class="b1">International Network</h3><p>Decision-maker relationships across the US, Spain and Europe.</p></div>
  </div>
</section>
<section class="panel practice" id="practice" data-tabs><div class="inner">
  {shead("AREAS OF ADVISORY","Four areas. <br>One strategic perspective.","AR2 focuses on opportunities where experience, commercial understanding and the right relationships can make a meaningful difference.",tight=False)}
  <div class="tabs" role="tablist" data-r>{tabbtns}</div>
  <div data-r>{tabpanels}</div>
</div></section>
<section class="wrap process">
  <div class="stack g16" data-r><p class="eyebrow">A PRACTICAL APPROACH</p><h2 class="h3" style="margin-top:8px">From opportunity to informed action.</h2><p class="b2" style="color:var(--dgrey)">Every engagement begins with understanding the business, the opportunity and the decisions ahead.</p></div>
  <div class="ptrack" data-r><div class="steps"><div class="pline" aria-hidden="true"><i></i></div>{"".join(f'<button class="step"><span class="h5">{t}</span><span class="sq"></span><p>{p}</p></button>' for t,p in STEPS)}</div><div class="pdots">{"".join(f'<button aria-label="Step {i+1}"></button>' for i in range(len(STEPS)))}</div></div>
</section>
<section class="sec"><div class="wrap">
  {shead("A CLEAR COMMITMENT TO INDEPENDENCE","Independent judgment. <br>Clearly defined engagements.","Integrity and fiduciary clarity anchor every relationship. Board service and advisory mandates are strictly separated to protect independence.",w="w588",tight=False)}
  <div class="split"><div class="zoom" style="--h:384px" data-r="scale"><img src="img/adv-gov.jpg" alt="" loading="lazy"></div>
    <div class="plist lined" data-stagger>
      <div><h3>Strict Separation of Board &amp; Advisory Roles</h3><p>Board directorships and AR2 Energy Advisory engagements are kept strictly separate to protect fiduciary independence and avoid conflicts of interest.</p></div>
      <div><h3>Merit-Based Conflict Screening</h3><p>Every potential engagement is assessed independently on its own merits prior to commitment, ensuring objective counsel.</p></div>
      <div><h3>Defined Scope &amp; Transparent Governance</h3><p>Clear responsibilities, deliverables and governance standards are established upfront and maintained throughout every mandate.</p></div></div></div>
</div></section>
<section class="sec"><div class="wrap stack g40">
  <div class="stack g24" data-r><p class="eyebrow">Who We Work With</p><h2 class="h3">Working with businesses at pivotal moments.</h2></div>
  <div class="icard-grid" data-stagger>{"".join(icard(i,t,p) for i,t,p in [
    ("au-owners.jpg","Business Owners &amp; Founders","Evaluating growth, expansion and strategic opportunities."),
    ("au-investors.jpg","Investors &amp; Private Equity","Assessing investments, transactions and business transformation."),
    ("au-energy.jpg","Energy &amp; Infrastructure Companies","Structuring projects, capital and strategic partnerships."),
    ("wk-growing.jpg","Spanish &amp; European Businesses","Establishing and expanding operations in the United States.")])}</div>
</div></section>
''' + cta("START A CONVERSATION","The next opportunity starts with the right perspective.","Whether you are structuring an energy project, planning US market expansion or evaluating a strategic transaction, let's discuss how experience and the right connections can move things forward.","Discuss an Advisory Opportunity","contact.html?type=advisory")
page("advisory-services.html","Advisory Services | AR2 Energy Advisory","Strategic perspective for energy & infrastructure, cross-border expansion, transactions and interim executive leadership.","advisory-services.html",adv)

# ================= EXPERIENCE =================
ENT = [
 ("Vertex Energy","2013-2025","Chief Strategy Officer | Proxy CEO (2024–2025)","Led corporate strategy, capital transactions, acquisitions and business transformation for a publicly traded specialty refiner and marketer.",
  ["Helped transition the business toward alternative fuels, tripling revenues.","Led preferred capital raises and recapitalization initiatives.","Directed refinery investment evaluations and strategic acquisitions.","Served as Proxy CEO during the Chapter 11 reorganization and transition to private equity ownership"]),
 ("Grupo FCC / FCC Environmental","2005-2013","Regional Area Manager, Northern Spain | SVP, Business Development &amp; Marketing, US","Led operational restructuring in Spain before moving to the US to develop the company's environmental and industrial services business.",
  ["Restructured a $30M regional industrial waste management division across eight profit centers, reducing operating expenditure by 20%.","Scouted and orchestrated the $182M acquisition of Hydrocarbon Recovery Services from Siemens.","Led integration and business development, cultivating a $50M long-term project pipeline.","Served on the board of FCC Environmental USA."]),
 ("Vishay Intertechnology","1999-2005","","",[]),
 ("URSAT Communications &amp; Services","1999-2001","Corporate &amp; Subsidiary Board Engagement","Contributed to early-stage business strategy, market development and the growth of satellite-based telemetry and tele-control networks.",[]),
 ("CYS Telecommunications","1994-1999","Engineer","Began his career as an engineer, progressing into business leadership and helping establish the company's infrastructure in Brazil on behalf of Telefónica.",[]),
]
def entry(c,y,r,d,b):
    top = f'<div class="hd"><h3 class="h4">{c}</h3><span class="chip">{y}</span></div>' + (f'<p class="role">{r}</p>' if r else "")
    return f'<article class="entry"><div class="top"><div>{top}</div>{f"<p>{d}</p>" if d else ""}</div>{"<ul>"+"".join(f"<li>{x}</li>" for x in b)+"</ul>" if b else ""}</article>'
exp = hero("hero-exp","exp-hero.jpg","PROFESSIONAL EXPERIENCE","Experience across industries. Leadership through complexity.",
  "From building businesses and leading international operations to executing major transactions and navigating corporate restructuring, Alvaro Ruiz brings a career shaped by consequential business decisions.",
  '<a class="btn btn-sky" href="#career">Explore Career</a><a class="btn btn-white" href="contact.html?type=board">Discuss a Board Opportunity</a>',ovw="70.4%") + f'''
<section class="wrap xstats"><div class="row" data-stagger>
  <div><p class="eyebrow">Experience</p><p class="h5" data-count>30+ years</p></div>
  <div><p class="eyebrow">Capital Stack</p><p class="h5" data-count>$500M</p></div>
  <div><p class="eyebrow">OWNERSHIP TRANSITION</p><p class="h5">Chapter 11 to PE ownership</p></div>
  <div><p class="eyebrow">Certified</p><p class="h5">NACD Certified</p></div>
  <div><p class="eyebrow">Bilingual</p><p class="h5">EN/ES</p></div></div></section>
<section class="wrap xintro">
  <div class="stack g16" data-r><p class="eyebrow">A CAREER BUILT THROUGH EXPERIENCE</p><h2 class="h3" style="margin-top:8px">From business growth to corporate transformation.</h2><p class="b2" style="color:var(--dgrey)">Alvaro's career spans more than three decades across energy, environmental services, technology and telecommunications.</p></div>
  <div class="right" data-r><div class="b3"><p>He has worked across the full business lifecycle, from early-stage ventures and international expansion to public-company leadership, acquisitions, recapitalizations and restructuring.</p><p style="margin-top:24px">His experience combines strategic direction with hands-on execution, bringing together financial, operational and commercial perspectives.</p></div><a class="btn btn-sky ring-light t-navy" href="case-studies.html">View Case Studies</a></div>
</section>
<section class="career" id="career">
  <div class="left"><div class="stack g24" data-r><p class="eyebrow">LEADERSHIP JOURNEY</p><h2 class="h3">Building, scaling and transforming businesses.</h2></div>
    <div class="tl" data-stagger>{"".join(f'<button class="{"on" if i==0 else ""}"><span class="eyebrow">{y}</span><span>{c}</span></button>' for i,(c,y,*_ ) in enumerate(ENT))}</div></div>
  <div class="entries" data-r>{"".join(entry(*e) for e in ENT)}</div>
</section>
<section class="sec"><div class="wrap stack g40">
  <div class="stack g24" data-r><p class="eyebrow">EXPERIENCE IN ACTION</p><h2 class="h3">Business challenges. Strategic decisions. Measurable outcomes.</h2></div>
  {carousel([
    cs_card("cs-chapter11.jpg",["Restructuring","Chapter 11","Ownership transition","Stakeholder alignment"],"Guiding a public company through Chapter 11 and into private equity ownership","As proxy CEO and board member, Alvaro guided a Nasdaq-listed specialty refiner through a Chapter 11 reorganization and its transition to private equity ownership. He was the only legacy executive retained by the new owners.",370),
    cs_card("cs-transform.jpg",["Corporate strategy","Portfolio transformation","Alternative fuels"],"Tripling revenue through strategic transformation","At Vertex Energy, helped lead the transition from a traditional refining business toward a portfolio focused primarily on alternative fuels, contributing to a threefold increase in revenue.",268,True),
    cs_card("cs-profit.jpg",["Operational restructuring","P&amp;L management","Integration"],"Returning an underperforming business to profitability","At Grupo FCC, restructured a $30M regional industrial waste management division across eight profit centers, reducing operating expenditure by 20% and improving business performance.",250,True),
    cs_card("cs-platform.jpg",["Market expansion","Business development","Strategic partnerships"],"Building a diversified environmental services platform","Following the HRS acquisition, led integration and business development efforts that established a stronger US market presence, developed new service lines and cultivated a $50M long-term project pipeline.",260,True),
    cs_card("cs-recap.jpg",["Capital strategy","Recapitalization","Financial restructuring"],"Strengthening financial position through recapitalization","At Vertex Energy, facilitated preferred equity raises and capital restructuring initiatives to improve liquidity, address legacy debt and support the company's strategic direction."),
  ])}
  <div class="m-only m-cta"><a class="btn btn-sky t-navy" href="case-studies.html">View All Case Studies</a></div>
</div></section>
<section class="wrap tx">
  <div class="stack g12" data-r><p class="eyebrow">SELECTED TRANSACTIONS</p><h2 class="h3" style="margin-top:12px">Experience across acquisitions, capital and strategic partnerships.</h2><p class="lead">Alvaro's transaction experience spans M&amp;A, capital raises, recapitalizations, joint ventures and strategic asset investments.</p></div>
  <div class="tx-list" data-stagger>{"".join(f'<div class="tx-row"><div><p class="h4"{" data-count" if m[0]=="$" else ""}>{m}</p><p>{l}</p></div><p>{t}</p></div>' for m,l,t in [
    ("$182M","Hydrocarbon Recovery Services Acquisition","Scouted and orchestrated Grupo FCC's acquisition of HRS from Siemens, followed by integration and governance development for the US business."),
    ("$60M","Distressed Refinery Investments","Leveraged banking relationships to secure an all-cash capital investment across three distressed refineries in Louisiana, Nevada and Ohio."),
    ("$500M","Capital Structure","Collaborated with BlackRock and Macquarie on a capital structure that included the acquisition of the Alabama Shell plant."),
    ("Bunker Holdings","Fuel Production Expansion","Initiated a joint venture that expanded IMO 2020-compliant fuel production from 5,000 to 25,000 barrels per day across three sites, supplying 27 ports.")])}</div>
</section>
''' + cta("START A CONVERSATION","Experience matters most when the decisions are complex.","Whether you are navigating a transaction, evaluating a strategic opportunity or seeking experienced leadership through change, Alvaro brings a practical perspective shaped by decades of business experience.","Discuss a Board Opportunity","contact.html?type=board")
page("experience.html","Professional Experience | AR2 Energy Advisory","Three decades across energy, environmental services, technology and telecommunications — transactions, transformation and restructuring.","experience.html",exp)

# ================= CASE STUDIES =================
CARDS = [("csl-1.jpg","May 09, 2026","Reshaping capital to support the next chapter","recapitalization"),
 ("csl-2.jpg","May 09, 2026","Guiding a public company through Chapter 11 and into private equity ownership","corporate"),
 ("csl-3.jpg","May 09, 2026","Connecting strategic opportunities across markets","other"),
 ("csl-4.jpg","June 15, 2026","Preparing for the demands of public markets","corporate"),
 ("csl-5.jpg","July 02, 2026","Reshaping capital to support the next chapter","recapitalization"),
 ("csl-6.jpg","August 10, 2026","Guiding a public company through Chapter 11 and into private equity ownership","alt-fuels"),
 ("csl-7.jpg","September 21, 2026","Connecting strategic opportunities across markets","other"),
 ("csl-8.jpg","October 05, 2026","Preparing for the demands of public markets","corporate"),
 ("csl-9.jpg","November 12, 2026","Reshaping capital to support the next chapter","alt-fuels")]
CTA_CS = cta("BOARD APPOINTMENTS &amp; OPPORTUNITIES","Experience matters most when the decisions are complex.","Whether you are navigating a transaction, evaluating a strategic opportunity or seeking experienced leadership through change, Alvaro brings a practical perspective shaped by decades of business experience.","Discuss a Board Opportunity","contact.html?type=board")
csl = f'''<section class="wrap csl-top">
  <div data-r><h1 class="h1">Case Studies</h1><p class="lead">A selection of business initiatives that reflect Alvaro's experience in <br>growth, transformation and operational leadership.</p></div>
  <a class="feat card" href="case-study.html" data-r="scale"><div class="zoom"><img src="img/csl-featured.jpg" alt="" fetchpriority="high"></div>
    <div class="c" style="text-align:left"><div class="stack g24"><p class="tl12">Restructuring | Chapter 11 | Ownership transition | Stakeholder alignment</p><h2 class="h4">Guiding a public company through Chapter 11 and into private equity ownership</h2><p class="b2">As proxy CEO and board member, Alvaro guided a Nasdaq-listed specialty refiner through a Chapter 11 reorganization and its transition to private equity ownership. He was the only legacy executive retained by the new owners.</p></div>
    <span class="btn btn-sky ring-light" style="align-self:flex-start">Learn More</span></div></a>
</section>
<section class="wrap" style="padding:0 0 96px">
  <div class="filters" data-r><button class="on" data-f="all">all</button><button data-f="corporate">Corporate strategy</button><button data-f="alt-fuels">Alternative Fuels</button><button data-f="recapitalization">Recapitalization</button><button data-f="other">other</button></div>
  <div class="cgrid" data-stagger>{"".join(ccard(*c) for c in CARDS)}</div>
  <div class="pager" data-r><span class="off">Prev</span><a class="cur" href="#">1</a><a href="#">2</a><span>...</span><a href="#">11</a><a class="nx" href="#">Next</a></div>
</section>
''' + CTA_CS
page("case-studies.html","Case Studies | AR2 Energy Advisory","Business initiatives reflecting Alvaro Ruiz's experience in growth, transformation and operational leadership.","",csl,dark=True)

csi = hero("hero-csi","csi-hero.jpg","Restructuring • Chapter 11 • Ownership transition • Stakeholder alignment","Guiding a public company through Chapter 11 and into private equity ownership",
  "As proxy CEO and board member, Alvaro guided a Nasdaq-listed specialty refiner through a Chapter 11 reorganization and its transition to private equity ownership. He was the only legacy executive retained by the new owners.") + f'''
<section class="wrap article">
  <div class="art-grid">
    <aside class="toc"><p class="eyebrow">In this article</p><nav><a class="on" href="#situation">The situation</a><a href="#role">Alvaro’s role</a><a href="#did">What he did</a><a href="#outcome">The outcome</a></nav></aside>
    <div class="art">
      <section id="situation" data-r><h2>The situation</h2><p>Vertex Energy, a Nasdaq-listed specialty refiner and marketer of conventional and alternative fuels, had grown rapidly through acquisitions and a $500 million capital stack with BlackRock and Macquarie. When market conditions turned, the company faced a liquidity crisis and entered Chapter 11 reorganization in 2024.</p></section>
      <section id="role" data-r><h2>Alvaro’s role</h2><p>As Chief Strategy Officer, ex officio board member and acting proxy CEO, Alvaro worked with the board, lenders and investors to keep the business operating and stakeholders aligned through the process.</p></section>
      <div class="zoom" data-r="scale"><img src="img/csi-article.jpg" alt="" loading="lazy"></div>
      <section id="did" data-r><h2>What he did</h2><div class="bul"><p>• Helped resolve $1.2 billion in legacy liabilities to restore a viable balance sheet.</p><p>• Kept communication steady with lenders, investors and employees while markets reacted.</p><p>• Guided the transition from a public company to a private equity–owned entity.</p></div></section>
      <section id="outcome" data-r><h2>The outcome</h2><p>The company completed its reorganization and transition to private ownership. Alvaro was the only member of the legacy executive team retained by the new owners to lead the next stage of strategy and operations.</p></section>
    </div>
  </div>
  <div class="art-end"></div>
</section>
<section class="wrap related">
  <h2 class="h3" data-r>Related Articles</h2>
  <div class="cgrid" data-stagger>{ccard("csl-1.jpg","May 09, 2026","Reshaping capital to support the next chapter")}{ccard("csl-4.jpg","June 15, 2026","Preparing for the demands of public markets")}{ccard("csl-3.jpg","May 09, 2026","Connecting strategic opportunities across markets")}</div>
</section>
''' + CTA_CS
page("case-study.html","Guiding a public company through Chapter 11 | AR2 Energy Advisory","How Alvaro Ruiz guided a Nasdaq-listed specialty refiner through Chapter 11 and into private equity ownership.","",csi)

# ================= CONTACT =================
OPTS = [("board","A board appointment"),("advisory","An advisory engagement"),("energy","Energy &amp; infrastructure projects"),("cross-border","Cross-border expansion"),("transactions","A transaction or deal opportunity"),("interim","Interim executive leadership"),("other","Something else")]
contact = f'''<section class="wrap contact">
  <div class="left">
    <div class="stack g16" data-r><p class="eyebrow">SEND AN ENQUIRY</p><h1 class="h3" style="margin-top:8px">Let's start a meaningful conversation.</h1><p class="b2">Whether you're exploring a board appointment, considering a strategic opportunity or navigating a complex business decision, we welcome the opportunity to connect.</p></div>
    <div class="direct" data-r><p class="eyebrow">Prefer a direct conversation?</p><ul data-stagger>
      <li><a href="mailto:contact@ar2energyadvisory.com"><span class="ib"><img src="icons/mail-white.svg" alt=""></span>contact@ar2energyadvisory.com</a></li>
      <li><a href="tel:+18326718079"><span class="ib"><img src="icons/call-white.svg" alt=""></span>+1 832 671 8079</a></li>
      <li><a href="https://maps.google.com/?q=Houston,TX" target="_blank" rel="noopener"><span class="ib"><img src="icons/location-white.svg" alt=""></span>Houston, TX, USA</a></li>
      <li><a href="https://www.linkedin.com/" target="_blank" rel="noopener"><span class="ib"><img src="icons/linkedin-white.svg" alt=""></span>LinkedIn</a></li></ul></div>
  </div>
  <form class="form" id="enquiry" novalidate data-r>
    <div class="intro-t"><p class="b1">Tell us a little about what brings you here.</p><p>Share a few details about your enquiry, and we will be in touch.</p></div>
    <div class="fields">
      <div class="frow"><div class="field"><label for="f-name">Full Name*</label><input id="f-name" name="name" placeholder="Your name here" autocomplete="name" required><span class="em">Please enter your name</span></div>
        <div class="field"><label for="f-org">Organization*</label><input id="f-org" name="org" placeholder="Enter company name" autocomplete="organization" required><span class="em">Please enter your organization</span></div></div>
      <div class="frow"><div class="field"><label for="f-phone">Phone number*</label><input id="f-phone" name="phone" type="tel" placeholder="Enter phone number" autocomplete="tel" required><span class="em">Please enter a phone number</span></div>
        <div class="field"><label for="f-email">Email*</label><input id="f-email" name="email" type="email" placeholder="Enter email address" autocomplete="email" required><span class="em">Please enter a valid email</span></div></div>
      <div class="field"><label for="f-type">I’m enquiring about*</label><select id="f-type" name="type" required><option value="">Select an option</option>{"".join(f'<option value="{v}">{t}</option>' for v,t in OPTS)}</select><img class="dd" src="icons/dropdown.svg" alt=""><span class="em">Please select an option</span></div>
      <div class="field"><label for="f-msg">Message <span>(optional)</span></label><textarea id="f-msg" name="message" placeholder="Any additional information you’d like us to know..."></textarea></div>
    </div>
    <button class="btn btn-navy" type="submit">Submit</button>
    <div class="form-ok" role="status"><p class="b1">Thank you — your enquiry is ready to send.</p><p class="b3" style="color:var(--dgrey)">Your email app should open with the details filled in. If it didn't, write to <a class="link navy" href="mailto:contact@ar2energyadvisory.com">contact@ar2energyadvisory.com</a>.</p></div>
  </form>
</section>
''' + cta("","Good decisions begin with the right perspective.","Whether it's a board opportunity or a complex strategic challenge, start the conversation with Alvaro.",short=True)
page("contact.html","Contact | AR2 Energy Advisory","Start a conversation with Alvaro Ruiz about a board appointment, strategic opportunity or complex business decision.","",contact,dark=True)
print("built")
