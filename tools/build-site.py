#!/usr/bin/env python3
"""Builds the Hearth website pages in /site/ from shared parts (run: python3 tools/build-site.py).
Edit CONTACT below once the real phone and email are ready, then rerun."""
import pathlib, html
OUT = pathlib.Path(__file__).resolve().parent.parent / 'site'

CONTACT = dict(
    phone='(555) 010-0100', tel='+15550100100', email='hello@example.com',
    sample=True,  # set False once real details are filled in
)
TOWNS = ['Indianapolis', 'Carmel', 'Fishers', 'Zionsville', 'Westfield', 'Noblesville', 'Geist', 'Greenwood', 'Avon', 'Brownsburg']

LOGO = '''<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M5 19.5 20 6l15 13.5" fill="none" stroke="#F4F5F2" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M9 16.5V34h22V16.5" fill="none" stroke="#F4F5F2" stroke-width="2.4" stroke-linejoin="round"/><path d="M20 31.5c-3.5 0-5.8-2.3-5.8-5.4 0-3.1 2.5-4.6 3.5-7.8 1.5 1.3 2.1 2.9 1.9 4.5 1-.6 1.8-1.8 2-3.1 2.3 1.9 4.2 4.1 4.2 6.6 0 2.9-2.3 5.2-5.8 5.2z" fill="#F2C46D"/></svg>'''

PAGES = [('index.html', 'Home'), ('home-watch.html', 'Home watch'), ('concierge.html', 'Concierge'),
         ('plans.html', 'Plans & pricing'), ('about.html', 'About'), ('contact.html', 'Contact')]


def header(cur):
    links = ''.join(
        f'<a href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in PAGES[1:])
    return f'''<header class="top"><div class="wrap">
 <a class="brand" href="index.html" aria-label="Hearth home watch and concierge, home page">{LOGO}<div><b>Hearth</b><span>Home watch &amp; concierge</span></div></a>
 <nav class="menu" id="menu" aria-label="Main">{links}<a href="../portal.html">Client sign-in</a></nav>
 <a class="btn lamp" href="contact.html">Book a walk-through</a>
 <button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="menu"><svg viewBox="0 0 24 24"><path d="M3 6h18M3 12h18M3 18h18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>
</div></header>'''


def footer():
    c = CONTACT
    sample = '<span>Sample phone and email shown until our business line is set up.</span>' if c['sample'] else ''
    pages = ''.join(f'<a href="{h}">{t}</a>' for h, t in PAGES[1:])
    return f'''<footer class="foot"><div class="wrap">
 <div><a class="brand" href="index.html" style="margin:0 0 14px">{LOGO}<div><b>Hearth</b><span>Home watch &amp; concierge</span></div></a>
  <p>A family-run home watch and concierge service for the Indianapolis area.</p></div>
 <nav aria-label="Footer">{pages}<a href="../portal.html">Client sign-in</a></nav>
 <div style="display:grid;gap:8px;align-content:start"><a href="tel:{c['tel']}">{c['phone']}</a><a href="mailto:{c['email']}">{c['email']}</a><span>Serving the Indianapolis area</span></div>
 <div class="fine"><span>© 2026 Hearth Home Watch &amp; Concierge</span><span>Home watch visits are visual checks, not home inspections.</span>{sample}</div>
</div></footer>
<div class="bar"><a class="btn line" href="tel:{c['tel']}">Call us</a><a class="btn lamp" href="contact.html">Book a walk-through</a></div>
<script src="site.js"></script>'''


def page(fn, title, desc, body, extra_head=''):
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#1A2230">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/newsreader.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
{extra_head}</head>
<body>
<a href="#main" class="btn lamp" style="position:absolute;left:-9999px" onfocus="this.style.left='12px';this.style.top='12px';this.style.zIndex=99" onblur="this.style.left='-9999px'">Skip to content</a>
{header(fn)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''
    (OUT / fn).write_text(doc)


def closer(h='See if Hearth is right for your home', p='Book a free walk-through. We’ll tour the house with you, talk through your travel, and suggest a plan. There’s no obligation.'):
    return f'''<section class="band dark closer"><div class="wrap">
 <div><h2>{h}</h2><p class="lead">{p}</p></div>
 <div class="ctas" style="margin:0"><a class="btn lamp" href="contact.html">Book a walk-through</a><a class="btn line" href="tel:{CONTACT['tel']}">Call {CONTACT['phone']}</a></div>
</div></section>'''


STREET = '''<svg class="street" viewBox="0 0 1200 290" preserveAspectRatio="xMidYMax slice" role="img" aria-label="A quiet street at night. One house has its windows lit.">
 <defs><radialGradient id="g" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#F2C46D" stop-opacity=".55"/><stop offset="1" stop-color="#F2C46D" stop-opacity="0"/></radialGradient><filter id="soft" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="2.5"/></filter></defs>
 <g class="px" data-k=".35"><g class="clouds" fill="#2A3446"><path class="cl1" d="M140 70q10-22 34-16 10-16 32-8 24-2 26 20 16 4 12 16H136q-14-6 4-12z"/><path class="cl2" d="M760 104q8-18 28-13 9-13 27-7 20-2 22 17 13 3 10 13H756q-12-5 4-10z"/></g><circle cx="1060" cy="58" r="34" fill="#E8ECEF" opacity=".06"/><circle cx="1060" cy="58" r="18" fill="#E8ECEF" opacity=".85"/>
 <g fill="#C3CDD8" opacity=".55"><circle cx="80" cy="30" r="1.6"/><circle cx="210" cy="64" r="1.2"/><circle cx="330" cy="22" r="1.4"/><circle cx="560" cy="48" r="1.2"/><circle cx="700" cy="18" r="1.6"/><circle cx="860" cy="58" r="1.3"/><circle cx="990" cy="26" r="1.5"/><circle cx="1120" cy="70" r="1.2"/></g></g>
 <!-- trees: bare branches in winter, leaves the rest of the year -->
 <g stroke="#2E3A4D" stroke-width="3" stroke-linecap="round" fill="none"><path d="M60 250V150M60 185l-22-22M60 172l20-24M60 205l18-14"/><path d="M1140 250V140M1140 178l-24-26M1140 165l22-22M1140 200l-18-16"/><path d="M596 250V176M596 200l-14-14M596 192l13-15"/></g>
 <g class="leaf"><g class="c1"><circle cx="48" cy="160" r="26"/><circle cx="74" cy="150" r="28"/><circle cx="60" cy="128" r="24"/><circle cx="1128" cy="150" r="27"/><circle cx="1154" cy="142" r="26"/><circle cx="1140" cy="120" r="24"/><circle cx="588" cy="184" r="17"/><circle cx="604" cy="178" r="18"/><circle cx="596" cy="164" r="15"/></g>
  <g class="c2"><circle cx="66" cy="168" r="14"/><circle cx="40" cy="140" r="12"/><circle cx="1150" cy="162" r="14"/><circle cx="1124" cy="132" r="12"/><circle cx="600" cy="190" r="9"/></g>
  <g class="bloom"><circle cx="44" cy="150" r="3"/><circle cx="70" cy="136" r="3"/><circle cx="58" cy="118" r="2.6"/><circle cx="82" cy="160" r="2.6"/><circle cx="1132" cy="138" r="3"/><circle cx="1158" cy="150" r="2.6"/><circle cx="1144" cy="112" r="3"/><circle cx="592" cy="170" r="2.4"/><circle cx="608" cy="184" r="2.4"/></g></g>
 <!-- house 1 -->
 <path d="M120 250V170l70-52 70 52v80Z" fill="#27313F"/><path d="M110 176l80-60 80 60" class="cap" fill="none" stroke="#E8ECEF" stroke-width="6" stroke-linejoin="round"/>
 <rect x="146" y="190" width="26" height="24" fill="#1D2532"/><rect x="208" y="190" width="26" height="24" fill="#1D2532"/>
 <!-- house 2: the lit one -->
 <circle class="glow" cx="440" cy="196" r="170" fill="url(#g)"/>
 <path d="M330 250V158l110-78 110 78v92Z" fill="#2C3748"/><path d="M318 166l122-88 122 88" class="cap" fill="none" stroke="#E8ECEF" stroke-width="7" stroke-linejoin="round"/>
 <rect x="482" y="92" width="22" height="40" fill="#2C3748"/><rect class="capf" x="478" y="88" width="30" height="7" fill="#E8ECEF"/>
 <g class="smoke" fill="#C3CDD8" filter="url(#soft)"><circle cx="493" cy="82" r="5"/><circle cx="493" cy="82" r="5"/><circle cx="493" cy="82" r="5"/></g>
 <g fill="#1D2532"><rect x="362" y="176" width="40" height="34"/><rect x="478" y="176" width="40" height="34"/><rect x="420" y="120" width="40" height="30"/><rect x="424" y="206" width="32" height="44"/></g>
 <g class="warm" fill="#F2C46D"><rect x="362" y="176" width="40" height="34"/><rect x="478" y="176" width="40" height="34"/><rect x="420" y="120" width="40" height="30"/></g>
 <g class="warm" stroke="#2C3748" stroke-width="3"><path d="M382 176v34M362 193h40M498 176v34M478 193h40M440 120v30"/></g>
 <circle class="warm" cx="450" cy="229" r="2.2" fill="#F2C46D"/>
 <!-- house 3 -->
 <path d="M640 250V186l58-44 58 44v64Z" fill="#252F3D"/><path d="M630 192l68-52 68 52" class="cap" fill="none" stroke="#E8ECEF" stroke-width="6" stroke-linejoin="round"/>
 <rect x="684" y="200" width="28" height="24" fill="#1D2532"/>
 <!-- house 4 -->
 <path d="M820 250V164h150v86Z" fill="#29333F"/><path d="M806 168l89-62 89 62" fill="#29333F"/><path d="M806 168l89-62 89 62" class="cap" fill="none" stroke="#E8ECEF" stroke-width="6" stroke-linejoin="round"/>
 <g fill="#1D2532"><rect x="846" y="184" width="30" height="28"/><rect x="914" y="184" width="30" height="28"/></g>
 <!-- snow ground -->
 <path class="ground" d="M0 246Q300 232 600 244T1200 238V290H0Z" fill="#E8ECEF"/>
</svg>'''

REPORT = '''<figure style="margin:0;justify-self:end;width:100%;max-width:520px">
<div class="report" role="img" aria-label="Sample visit report for a demonstration home. Most items are OK, two were serviced, and the gutter needs attention soon, with Approve and Decline buttons.">
 <div class="rh"><small>Hearth visit report</small><h3>Sample home, Weekly Watch</h3><p>Tuesday, January 12 · Arrived 9:02 AM · Left 9:46 AM · 8 photos</p>
  <div class="tally"><div><b>6</b>All good</div><div><b>2</b>Serviced today</div><div><b>1</b>Needs attention soon</div></div></div>
 <div class="note"><b>Your home is warm and dry.</b> We replaced the furnace filter, ran the water and brought in two packages. One item needs your OK below.</div>
 <div class="row"><span>Doors, windows and locks</span><i class="chip c-ok">OK</i></div>
 <div class="row"><span>Furnace running, house at 62°F<small>Filter replaced (photo)</small></span><i class="chip c-svc">Serviced</i></div>
 <div class="row"><span>Sump pump and basement</span><i class="chip c-ok">OK</i></div>
 <div class="row"><span>Faucets run, toilets flushed</span><i class="chip c-svc">Serviced</i></div>
 <div class="row"><span>Gutters<small>Ice building up at the back corner (photo)</small></span><i class="chip c-soon">Soon</i></div>
 <div class="ask"><p><b>Needs your OK:</b> clear the ice dam at the back gutter. Licensed vendor quote: $185.</p><div><i>Approve</i><i>Decline</i></div></div>
</div>
<figcaption class="caption">Sample report for a demonstration home</figcaption></figure>'''

PLANS_ROWS = [
    ('Check-In', 'For condos, newer homes and lower-risk stretches.', 'Two visits a month', '$119', False, ''),
    ('Weekly Watch', 'The right fit for most empty homes.', 'A visit every week', '$179', False, ''),
    ('Snowbird Season', 'For a long stretch away, like a winter somewhere warm.', 'Weekly visits, plus closing the house when you leave and getting it ready before you return', '$189', False, ''),
    ('Concierge', 'For homes that need more than a check.', 'Weekly visits, two hours of errands or vendor meetings each month, and opening and closing included', '$279', False, ''),
]


def plans_table(compact=False):
    rows = ''
    for n, who, inc, p, pick, tag in PLANS_ROWS:
        t = f'<span class="tag">{tag}</span>' if tag else ''
        rows += f'<tr{" class=pick" if pick else ""}><td><span class="name">{n}</span><span class="who">{who}</span>{t}</td><td>{inc}</td><td><span class="price">{p}<small> a month</small></span></td></tr>'
    return f'<table class="plans"><thead><tr><th style="width:36%">Plan</th><th>What’s included</th><th style="width:16%">Price</th></tr></thead><tbody>{rows}</tbody></table>'


ADDONS = [('Open or close a home', '$95'), ('Extra storm or freeze check', '$75'), ('Meet a repair person or delivery', '$45 an hour'),
          ('Groceries before you arrive', '$45 an hour, plus groceries'), ('Errands', '$45 an hour'), ('Pet drop-in', '$25 a visit')]


def addons():
    return '<div class="list2">' + ''.join(f'<div><span>{a}</span><b>{b}</b></div>' for a, b in ADDONS) + '</div>'


FAQ = [
    ('What does a visit include?', 'We walk through the inside and outside of your home using a checklist we build with you: doors, windows and locks, signs of leaks, mold, pests or storm damage, the furnace or AC, the water heater and sump pump, running water, the thermostat, and anything specific to your house. You can add extra tasks to your checklist, like changing filters or watering plants, at a price you approve first.'),
    ('How will I know you were there?', 'Every visit has time-stamped arrival and departure photos and a report in your client portal. Each report can be downloaded as a PDF for your records or your insurance company.'),
    ('What happens if you find a problem?', 'If it’s urgent, we call you right away. If we can’t reach you, we call the emergency contacts you choose. For anything that needs a licensed professional, you approve the vendor first, and we can meet them at the house.'),
    ('Is a visit the same as a home inspection?', 'No. Our visits are thorough visual checks of your home. If you need a full licensed inspection, such as when buying or selling, we can help you find a licensed inspector.'),
    ('Do you do repairs?', 'No. We check your home and tell you what we find. Plumbing, electrical, heating and cooling, and roofing work goes to licensed professionals you approve. You see every quote and every receipt.'),
    ('What does the concierge service cover?', 'Errands, groceries before you arrive, letting in deliveries and service people, getting the house ready for guests, and seasonal help. You can add it by the hour or choose the Concierge plan.'),
    ('How are my keys and codes protected?', 'Keys are tagged with a code, never your name or address. Alarm and lockbox codes are never written on paper.'),
    ('Do I have to sign a long contract?', 'No. Plans are month to month and can be cancelled with notice.'),
    ('How do I pay?', 'You get a monthly statement in your client portal and can pay by card or bank transfer. We never store your card details.'),
]


def faq(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'


# ---------------- Home ----------------
page('index.html', 'Hearth | Home watch and concierge in the Indianapolis area',
     'Hearth is a family-run home watch and concierge service in the Indianapolis area. We look after your home while you’re away, catch problems early, and send a detailed report after every visit.',
     f'''<section class="hero"><canvas class="snow" aria-hidden="true"></canvas><div class="wrap">
 <h1>Someone’s keeping an eye on home</h1>
 <p class="lead">Hearth is a family-run home watch and concierge service in the Indianapolis area. While you’re away, we look after your house as carefully as if it were our own. We follow a checklist built around your needs and preferences, catch problems before they become costly, and send you a detailed report after every visit.</p>
 <div class="ctas"><a class="btn lamp" href="contact.html">Book a free walk-through</a><a class="btn line" href="#yours">How we tailor every visit</a></div>
 </div>
 {STREET}
</section>

<section class="band tight"><div class="wrap facts">
 <div><b>A checklist built around your home</b><span>You tell us what matters, and we check it on every visit</span></div>
 <div><b>A detailed report after every visit</b><span>Time-stamped photos and notes in your own client portal</span></div>
 <div><b>The same family team every time</b><span>You’ll talk to an owner, and the same faces visit your home</span></div>
</div></section>

<section class="band" style="padding-top:clamp(24px,4vw,48px)"><div class="wrap">
 <h2>Two ways we look after your home</h2>
 <p class="lead">Whether you’re away for the season, traveling for work, or live in another state, we look after your Indianapolis-area home. Concierge help is there for everything around it, even when you’re home but short on time.</p>
 <div class="duo">
  <article class="svc"><h3>Home watch</h3><p class="mute">Regular visits to an empty home, so small problems are caught before they become expensive ones.</p>
   <ul><li>Inside and outside checks on a set schedule</li><li>Heat, pipes, sump pump and water checked in winter</li><li>Bulbs, filters and detector batteries handled</li><li>Storm and freeze checks when the weather turns</li><li>A report after every visit</li></ul>
   <a class="more" href="home-watch.html">What every visit includes</a></article>
  <article class="svc"><h3>Concierge</h3><p class="mute">The errands and in-person tasks a home needs, whether you’re across the country or across town.</p>
   <ul><li>Groceries stocked and the house ready before you arrive</li><li>Letting in deliveries, cleaners and service people</li><li>Mail, packages and errands</li><li>Seasonal help, from patio furniture to holiday lights</li><li>Opening and closing the house for the season</li></ul>
   <a class="more" href="concierge.html">See concierge services</a></article>
 </div>
</div></section>

<section class="band stone"><div class="wrap">
 <h2>Getting started</h2>
 <ol class="steps">
  <li><b>Free walk-through</b><p>We tour your home with you and photograph how everything looks normally.</p></li>
  <li><b>Your own checklist</b><p>You tell us what matters most, and we build your checklist around it.</p></li>
  <li><b>One clear agreement</b><p>Pick a plan, share your emergency contacts and the pros you already use, and hand us a key.</p></li>
  <li><b>Visits and reports</b><p>We visit on schedule and send a report after every visit.</p></li>
 </ol>
</div></section>

<section class="band dark" id="yours"><div class="wrap split al-top">
 <div>
  <h2>Your home, your checklist</h2>
  <p class="lead">No two houses are the same, so no two checklists are either. At your walk-through, you tell us what you worry about and what matters most. We add it to your checklist, check it on every visit, and report on it by name.</p>
  <p class="lead">Your checklist can change any time, whether it’s a new appliance, a season change or something you just remembered.</p>
 </div>
 <div class="tailor" role="list" aria-label="Examples of what clients ask us to check">
  <div role="listitem"><q>The basement took on water last spring.</q><span>Sump pump tested and basement walls checked on every visit</span></div>
  <div role="listitem"><q>There’s a freezer full of food in the garage.</q><span>Freezer running and cold, with a photo of the thermometer</span></div>
  <div role="listitem"><q>The back gate doesn’t always latch.</q><span>Gate checked and latched before we leave</span></div>
  <div role="listitem"><q>Please water the fiddle-leaf fig.</q><span>Plants watered on the schedule you choose</span></div>
  <div role="listitem"><q>The piano and the paintings are in the front room.</q><span>Room temperature and humidity noted, blinds kept closed</span></div>
 </div>
</div></section>

<section class="band stone"><div class="wrap split">
 <div>
  <h2>A report that follows your checklist</h2>
  <p class="lead">Every visit ends with a report in your client portal, organized around the same list you helped build. If something needs attention, you’ll see a photo and our note, and you decide what happens next.</p>
  <div class="feat">
   <div><b>Time-stamped photos</b><p>Arrival and departure photos, plus anything we serviced or flagged.</p></div>
   <div><b>Every item marked clearly</b><p>OK, Serviced, Soon or Urgent, with a short note on what we found.</p></div>
   <div><b>Approve repairs with one tap</b><p>See the quote, then choose Approve or Decline. Nothing happens without your OK.</p></div>
   <div><b>Upkeep reminders</b><p>Furnace tune-ups, softener salt and filter changes are tracked so nothing slips.</p></div>
  </div>
 </div>
 {REPORT}
</div></section>



<section class="band dark" id="vendors"><div class="wrap">
 <h2>Need a repair? Use your pros, or we’ll help you find one</h2>
 <p class="lead">When something needs more than routine upkeep, you don’t have to find someone from out of town or take a day off to let them in.</p>
 <div class="ways">
  <div><h3>Already have people you trust?</h3><p>Tell us at your walk-through who you use: your plumber, HVAC company, electrician, landscaper or cleaner. We keep them on file, call them first, and meet them at the house.</p></div>
  <div><h3>Need someone new?</h3><p>We help you find a licensed professional, gather quotes and bring them to you to choose from. We coordinate the visit from start to finish.</p></div>
 </div>
 <ol class="steps five">
  <li><b>We tell you what we found</b><p>Photos and a clear note in your report.</p></li>
  <li><b>We call the right pro</b><p>Someone you already use, or a licensed professional we help you find.</p></li>
  <li><b>You approve the quote</b><p>Nothing happens without your OK.</p></li>
  <li><b>We let them in</b><p>We meet them at the house and stay while they work.</p></li>
  <li><b>We check the work</b><p>We look it over on our next visit and note it in your report.</p></li>
 </ol>
 <p class="lead small" style="margin-top:28px">You hire the professional directly. Time we spend waiting with a vendor is billed at our hourly rate unless your plan includes it.</p>
</div></section>

<section class="band"><div class="wrap">
 <h2>What sets Hearth apart</h2>
 <div class="cols">
  <div><b>Built around your home</b><p>Your checklist starts with what you care about, not a generic form, and every report follows it.</p></div>
  <div><b>Proof, every visit</b><p>Time-stamped photos and clear notes, so you never have to wonder whether someone checked.</p></div>
  <div><b>The same people, every time</b><p>A small family team that learns your house and notices when something changes.</p></div>
  <div><b>More than a walk-through</b><p>Bulbs, filters, detector batteries and softener salt are handled on visits, so the house stays healthy.</p></div>
  <div><b>You approve every repair</b><p>See the photo and the quote, then choose. You see every receipt.</p></div>
  <div><b>Simple and flexible</b><p>Month to month, with no long contracts. Pause when you’re home.</p></div>
 </div>
 <div class="ctas"><a class="btn ink" href="plans.html">See plans and pricing</a></div>
</div></section>

<section class="band stone"><div class="wrap split al-top">
 <div><h2>Family-run, right here in the Indianapolis area</h2></div>
 <div><p class="lead" style="margin-top:0">Hearth is a family-run business. We take care of every home the way we’d want our own family’s home looked after, with care, attention to detail and honest communication.</p>
 <p class="lead">When you call, you reach one of us. The same small team visits your home every time, and everything we do is in writing.</p>
 <div class="ctas"><a class="btn line" href="about.html">More about us</a></div></div>
</div></section>

<section class="band"><div class="wrap">
 <h2>Common questions</h2>
 {faq(FAQ[:5])}
 <p style="margin-top:22px"><a href="about.html#faq">See all questions</a></p>
</div></section>
{closer()}''')

# ---------------- Home watch ----------------
page('home-watch.html', 'Home watch | Hearth, Indianapolis area',
     'What a Hearth home watch visit includes: inside and outside checks, winter freeze protection, routine upkeep and a detailed report after every visit.',
     f'''<section class="pagehero"><div class="wrap">
 <h1>Home watch for whenever you’re away</h1>
 <p class="lead">An empty house can’t call you when the furnace quits or a pipe starts to leak. We visit on a set schedule, check the whole house, and tell you exactly what we found.</p>
 <div class="ctas"><a class="btn lamp" href="contact.html">Book a free walk-through</a><a class="btn line" href="plans.html">See plans</a></div>
</div></section>

<section class="band"><div class="wrap">
 <h2>What every visit includes</h2>
 <p class="lead">This is where your checklist starts. At your walk-through, you tell us what matters in your home, from the basement that once flooded to the plants that need water, and we add it. Your report follows the same list, and you can change it any time.</p>
 <div class="areas">
  <div><h3>Outside</h3><ul><li>Doors, windows and locks</li><li>Roof, gutters and downspouts, from the ground</li><li>Signs of storm damage or break-in</li><li>Snow, ice and fallen branches noted</li><li>Packages, flyers and door hangers removed</li></ul></div>
  <div><h3>Inside</h3><ul><li>Every room walked through</li><li>Ceilings and walls checked for water stains</li><li>Signs of mold, pests or animals</li><li>Smoke and CO detectors: no chirping or warning lights</li></ul></div>
  <div><h3>Water</h3><ul><li>Faucets run and toilets flushed</li><li>Under sinks, checked for leaks</li><li>Around the water heater and softener, checked for leaks</li><li>Sump pump checked</li><li>Washer hoses checked for leaks</li></ul></div>
  <div><h3>Heating and cooling</h3><ul><li>Furnace or AC running</li><li>Thermostat at your setting</li><li>Indoor temperature and humidity noted</li></ul></div>
  <div><h3>Add to your checklist</h3><p>Want more done on each visit? Add it to your checklist, and we’ll quote a price for it before your first visit.</p><ul><li>Lights rotated so the house looks lived in</li><li>Plants watered</li><li>Sump pump run-tested</li><li>Furnace filter changed</li><li>Anything specific to your home</li></ul></div>
  <div><h3>Every time</h3><ul><li>Time-stamped arrival and departure photos</li><li>Photos of anything serviced or flagged</li><li>A report in your client portal</li><li>A downloadable PDF of each report</li></ul></div>
 </div>
</div></section>

<section class="band dark"><div class="wrap split al-top">
 <div><h2>Ready for every Indiana season</h2><p class="lead">Each season brings its own risks for an empty house. We adjust your checklist as the weather changes, and we can add an extra visit after a hard freeze or a big storm.</p></div>
 <div class="cols" style="grid-template-columns:minmax(0,1fr);margin-top:0">
  <div><b>Winter</b><p>Furnace running and the house holding temperature, watching for signs of frozen pipes, and checking for ice dams and that snow removal was done.</p></div>
  <div><b>Spring and summer</b><p>Storm damage, sump pump and basement after heavy rain, AC running and humidity in check.</p></div>
  <div><b>Fall</b><p>Gutters and downspouts, fallen branches, and outdoor faucets and hoses checked before the first freeze.</p></div>
 </div>
</div></section>

<section class="band"><div class="wrap">
 <h2>When we find a problem</h2>
 <ol class="steps">
  <li><b>We document it</b><p>Photos and a clear note go into your report.</p></li>
  <li><b>We tell you</b><p>Urgent problems get a phone call right away. Everything else is in your report.</p></li>
  <li><b>You decide</b><p>We help you find a licensed professional, or use your own. You approve the quote, and we can meet them at the house.</p></li>
  <li><b>We follow up</b><p>We check the work on our next visit and note it in your report.</p></li>
 </ol>
 <p class="lead" style="margin-top:32px">If there’s an emergency and we can’t reach you, we call the emergency contacts you choose.</p>
</div></section>

<section class="band stone"><div class="wrap">
 <h2>Common questions</h2>
 {faq([FAQ[0], FAQ[3], FAQ[4], FAQ[2]])}
</div></section>
{closer()}''')

# ---------------- Concierge ----------------
page('concierge.html', 'Concierge | Hearth, Indianapolis area',
     'Hearth concierge services in the Indianapolis area: groceries before you arrive, letting in deliveries and service people, errands, seasonal help and opening and closing your home.',
     f'''<section class="pagehero"><div class="wrap">
 <h1>Concierge help for your home</h1>
 <p class="lead">For the things a house needs someone to show up for. We help homeowners who are away, whether for a season, a trip or because they live in another state, and busy families and older homeowners who are home but short on time.</p>
 <div class="ctas"><a class="btn lamp" href="contact.html">Ask about concierge help</a><a class="btn line" href="#pricing">See pricing</a></div>
</div></section>

<section class="band"><div class="wrap">
 <h2>What we can take care of</h2>
 <div class="areas">
  <div><h3>Arriving and leaving</h3><ul><li>Groceries stocked before you arrive</li><li>Heat or AC set, lights on, the house aired out</li><li>Closing up when you leave: water, thermostat, trash, fridge</li><li>Opening the house for the season</li></ul></div>
  <div><h3>Letting people in</h3><ul><li>Deliveries and large purchases</li><li>Cleaners, cable and internet installers</li><li>Repair people and their follow-up visits</li><li>We stay until they leave and lock up</li></ul></div>
  <div><h3>Errands</h3><ul><li>Mail and package pickup</li><li>Returns, dry cleaning and prescriptions</li><li>Shipping things to you while you’re away</li><li>Dropping off or picking up keys</li></ul></div>
  <div><h3>Seasonal help</h3><ul><li>Patio furniture in and out</li><li>Holiday decorations up and down</li><li>Starting a parked car so the battery stays charged</li><li>Watering plants</li></ul></div>
  <div><h3>Guests and family</h3><ul><li>Getting the house ready for visiting family</li><li>Fresh groceries and supplies</li><li>Letting guests in and showing them around</li></ul></div>
  <div><h3>Repairs and vendors</h3><ul><li>Calling the pros you already use</li><li>Help finding a licensed professional</li><li>Collecting quotes for you to approve</li><li>Meeting them at the house and locking up after</li><li>Checking the work afterward</li></ul></div>
  <div><h3>Pets</h3><ul><li>Drop-in visits for feeding and fresh water</li><li>A quick note and photo after each visit</li></ul></div>
 </div>
</div></section>

<section class="band stone" id="pricing"><div class="wrap">
 <h2>Pricing</h2>
 <p class="lead">Book concierge help by the task or the hour, or choose the Concierge plan if you need help every month. Groceries and purchases are billed at cost, with receipts.</p>
 {addons()}
 <div class="offer"><div><h3>The Concierge plan, $279 a month</h3><p>Weekly home watch visits, two hours of errands or vendor meetings each month, and opening and closing the house included.</p></div><a class="btn lamp" href="plans.html">Compare all plans</a></div>
</div></section>

<section class="band"><div class="wrap split al-top">
 <div><h2>How it works</h2></div>
 <ol class="steps" style="grid-template-columns:minmax(0,1fr);margin-top:0">
  <li><b>Text, call or message us</b><p>Tell us what you need and when. Clients can also send requests through the portal.</p></li>
  <li><b>We confirm the time and cost</b><p>You’ll know what it costs before we do it.</p></li>
  <li><b>We take care of it</b><p>You get a note and photos when it’s done, with any receipts.</p></li>
 </ol>
</div></section>
{closer('Need a hand with something at home?', 'Tell us what you need. We’ll let you know if we can help and what it will cost.')}''')

# ---------------- Plans ----------------
page('plans.html', 'Plans and pricing | Hearth, Indianapolis area',
     'Hearth home watch plans from $119 a month, month to month, plus concierge add-ons and a founding-client discount.',
     f'''<section class="pagehero"><div class="wrap">
 <h1>Plans and pricing</h1>
 <p class="lead">Simple monthly plans, month to month. Every plan includes a checklist built around your home, a report after every visit and routine upkeep, with parts at cost.</p>
</div></section>

<section class="band"><div class="wrap">
 <h2>Monthly plans</h2>
 {plans_table()}
 <div class="cols">
  <div><b>Included in every plan</b><p>A free walk-through and photo inventory, your own checklist, detailed reports with time-stamped photos, upkeep reminders and a client portal.</p></div>
  <div><b>Routine upkeep, at cost</b><p>Bulbs, filters, detector batteries and softener salt are handled on visits. You only pay for the parts.</p></div>
  <div><b>Month to month</b><p>No long contracts. Change or pause your plan as your travel changes, and cancel with notice.</p></div>
 </div>
</div></section>

<section class="band stone"><div class="wrap">
 <h2>Add-ons and concierge help</h2>
 <p class="lead">Available to any client, booked when you need them.</p>
 {addons()}
 <div class="offer"><div><h3>10% off for our first 10 families</h3><p>Founding clients get 10% off any plan for their first 12 months and a direct line to an owner.</p></div><a class="btn lamp" href="contact.html">Claim a founding spot</a></div>
</div></section>

<section class="band"><div class="wrap">
 <h2>Questions about pricing</h2>
 {faq([FAQ[4], FAQ[7], FAQ[8], ('What if I’m only gone for a few weeks?', 'Choose any plan for the months you’re away, then pause it when you’re home. For a single trip, ask us about a short-term schedule.')])}
</div></section>
{closer()}''')

# ---------------- About ----------------
towns = ''.join(f'<li>{t}</li>' for t in TOWNS)
page('about.html', 'About us | Hearth, Indianapolis area',
     'Hearth is a family-run home watch and concierge business in the Indianapolis area.',
     f'''<section class="pagehero"><div class="wrap">
 <h1>A family-run business in the Indianapolis area</h1>
 <p class="lead">Hearth is run by our family, here in the Indianapolis area. Finding someone you trust with your house is hard, and we want to be that someone: careful with your home, clear about what we find, and easy to reach.</p>
</div></section>

<section class="band"><div class="wrap">
 <h2>How we work</h2>
 <div class="cols">
  <div><b>The same people every time</b><p>A small team visits your home, so we know what normal looks like and notice when something changes.</p></div>
  <div><b>Everything in writing</b><p>One clear agreement covers what each visit includes and how your keys and codes are protected.</p></div>
  <div><b>You approve the work</b><p>We handle routine upkeep. Anything bigger goes to a licensed professional you approve, and you see every quote and receipt.</p></div>
 </div>
</div></section>

<section class="band dark"><div class="wrap split al-top">
 <div><h2>Where we work</h2><p class="lead">We serve the Indianapolis area, including these communities. If you don’t see yours, ask us.</p></div>
 <ul class="towns">{towns}</ul>
</div></section>

<section class="band" id="faq"><div class="wrap">
 <h2>Common questions</h2>
 {faq(FAQ)}
</div></section>
{closer()}''')

# ---------------- Contact ----------------
c = CONTACT
sample_note = '<p class="small mute" style="margin-top:18px">Sample phone and email shown until our business line is set up. The request form works now.</p>' if c['sample'] else ''
page('contact.html', 'Book a free walk-through | Hearth, Indianapolis area',
     'Request a free walk-through with Hearth home watch and concierge in the Indianapolis area.',
     f'''<section class="pagehero"><div class="wrap">
 <h1>Book a free walk-through</h1>
 <p class="lead">Tell us about your home and when you’re away. We’ll set up a time to walk through the house with you. There’s no obligation.</p>
</div></section>

<section class="band"><div class="wrap split al-top">
 <div>
  <h2>Talk to us directly</h2>
  <div class="direct">
   <div><span>Call or text</span><a href="tel:{c['tel']}">{c['phone']}</a></div>
   <div><span>Email</span><a href="mailto:{c['email']}">{c['email']}</a></div>
   <div><span>Service area</span><b style="font-size:21px">The Indianapolis area</b></div>
  </div>
  {sample_note}
  <h3 style="margin-top:44px">What happens next</h3>
  <ol class="steps" style="grid-template-columns:minmax(0,1fr);margin-top:20px">
   <li><b>We reach out</b><p>Within one business day, by phone or email, whichever you prefer.</p></li>
   <li><b>We walk through your home</b><p>About an hour together, and we build your checklist.</p></li>
   <li><b>You choose a plan</b><p>Sign one agreement and get your first report.</p></li>
  </ol>
 </div>
 <form class="form" id="requestForm" novalidate>
  <h2 style="font-size:30px">Request a walk-through</h2>
  <label>Your name<input name="name" autocomplete="name" required></label>
  <div class="two"><label>Email<input name="email" type="email" autocomplete="email"></label><label>Phone<input name="phone" type="tel" autocomplete="tel"></label></div>
  <label>Home address or neighborhood <span>We only use this to plan the visit.</span><input name="address" autocomplete="street-address"></label>
  <label>What are you looking for?<select name="service"><option>Home watch while I’m away</option><option>Concierge help</option><option>Both</option><option>Not sure yet</option></select></label>
  <label>When are you usually away? <span>Optional</span><input name="away" placeholder="For example, January through March"></label>
  <label>Anything else we should know? <span>Optional</span><textarea name="message"></textarea></label>
  <label class="hp" aria-hidden="true">Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label>
  <p class="msg" role="status" tabindex="-1" hidden></p>
  <button class="btn ink" type="submit">Request a walk-through</button>
  <p class="small mute">Please don’t include alarm codes or lockbox codes. We’ll collect those securely in person.</p>
 </form>
</div></section>''',
     extra_head='<script src="../supabase.js" defer></script>\n')

# favicon
(OUT / 'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="9" fill="#1A2230"/>' + LOGO.split('aria-hidden="true">')[1])
print('built', [p for p, _ in PAGES])
