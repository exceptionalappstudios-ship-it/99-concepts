import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from parts import *
from art import *

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))  # repository root

def write(rel, html):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(html)


# ---------------------------------------------------------------- FAQ
FAQ_HOME = [
  ("What does 99 Concepts do?",
   'We&rsquo;re a creative agency in Vadodara, Gujarat. We help businesses grow online with branding, websites and web apps, and digital marketing, including SEO, Google Ads, Meta Ads and social media. <a href="/services/">See all our services</a>.'),
  ("Where is 99 Concepts located?",
   f'Our office is in Alkapuri, Vadodara, Gujarat. You can call us on <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>, email <a href="mailto:{EMAIL}">{EMAIL}</a> or message us on WhatsApp.'),
  ("Can you help my business show up on Google?",
   'Yes. We improve your website so it ranks higher in Google search (SEO), set up and manage your Google Business Profile so you appear on Google Maps and in &ldquo;near me&rdquo; searches (local SEO), and run Google Ads when you want to be seen straight away.'),
  ("Do you build web apps as well as websites?",
   'Yes. We build business websites, landing pages and online stores, plus custom web apps such as customer portals, booking systems and dashboards. Everything we build works on phones, tablets and desktops.'),
  ("I&rsquo;m not sure which service I need. Can you help?",
   'Yes. Tell us what you want to achieve and we&rsquo;ll suggest the right mix. You don&rsquo;t need to know the answer before you talk to us.'),
  ("Can I meet your team in person in Vadodara?",
   'Yes. Our office is in Alkapuri, Vadodara. Call or WhatsApp us to set a time, and we&rsquo;ll sit down with you to talk through your business and goals.'),
  ("How do I get started?",
   'Book a free call or send us a message through our <a href="/contact/">contact form</a>. We&rsquo;ll get back to you within one business day. From there we follow four steps: discover, strategise, create and grow.'),
]
FAQ_SERVICES = [
  ("Do you offer SEO services in Vadodara?",
   'Yes. We help businesses in Vadodara rank higher on Google, show up on Google Maps and in &ldquo;near me&rdquo; searches, and turn that visibility into calls and enquiries. That includes setting up and managing your Google Business Profile.'),
  ("Do you build websites for businesses in Vadodara?",
   'Yes. We design and build business websites, landing pages, online stores and custom web apps for Vadodara businesses, all made to load fast and work on every screen. <a href="/contact/">Tell us about your project</a>.'),
  ("What is local SEO, and do I need it?",
   'Local SEO helps your business show up when people nearby search for what you offer, for example on Google Maps or in &ldquo;near me&rdquo; searches. If most of your customers are in and around your city, it&rsquo;s usually one of the best places to start.'),
  ("What&rsquo;s the difference between SEO and Google Ads?",
   'SEO helps you rank in Google&rsquo;s free results. It takes time to build, but keeps bringing in visitors without paying for every click. Google Ads puts you at the top of the results straight away, and you pay each time someone clicks. Using both together often works well.'),
  ("Do you run ads on Facebook and Instagram?",
   'Yes. We plan, design and manage Meta Ads on Facebook and Instagram, aimed at the people most likely to become your customers, and track the leads and sales they bring in.'),
  ("Can you redesign my existing website?",
   'Yes. We can turn an old or slow website into one that looks modern, loads fast, works on every screen and makes it easier for visitors to get in touch or buy.'),
  ("Can you create a brand identity for a new business?",
   'Yes. We design your logo, colours, fonts and simple brand guidelines, plus the social media designs and marketing materials you need to launch.'),
]
CHEVRON = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M8 3v10M3 8h10" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
def faq_section(items, num, title_html, sid):
    qa = "\n".join(f'''      <details class="faq-item" data-reveal>
        <summary><h3>{q}</h3><span class="faq-ico">{CHEVRON}</span></summary>
        <div class="faq-a"><p>{a}</p></div>
      </details>''' for q, a in items)
    return f'''<section class="section" id="{sid}" aria-labelledby="{sid}-title">
  <div class="wrap faq-wrap">
    <div class="faq-head">
      <span class="eyebrow" data-reveal><span class="num">{num}</span><span class="bar"></span>FAQ</span>
      <h2 class="display h-lg" id="{sid}-title" data-reveal>{title_html}</h2>
      <p class="lead" data-reveal>Still have a question? <a class="text-link" href="/contact/">Ask our team</a>.</p>
    </div>
    <div class="faq-list">
{qa}
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- LOCAL (Vadodara)
LOCAL_LINKS = [
  ("/services/#digital-marketing", "Digital marketing in Vadodara"),
  ("/services/#digital-marketing", "SEO &amp; local SEO in Vadodara"),
  ("/services/#digital-marketing", "Google &amp; Meta Ads in Vadodara"),
  ("/services/#web", "Website development in Vadodara"),
  ("/services/#web", "Web apps &amp; e-commerce in Vadodara"),
  ("/services/#branding", "Branding &amp; logo design in Vadodara"),
]
def local_section(num):
    links = "".join(f'<a class="tag local-link" href="{h}">{t}</a>' for h, t in LOCAL_LINKS)
    return f'''<section class="section section--tight" id="vadodara" aria-labelledby="local-title">
  <div class="wrap split">
    <div>
      <span class="eyebrow" data-reveal><span class="num">{num}</span><span class="bar"></span>Local team</span>
      <h2 class="display h-lg" id="local-title" data-reveal>Based in <span class="serif text-yellow">Vadodara</span>.<br>Here when you need us.</h2>
      <p class="lead split-lead" data-reveal>Our team works from Alkapuri, Vadodara. Meet us in person, call or message us on WhatsApp, whichever is easiest for you.</p>
      <div class="chip-cloud local-links" data-reveal>{links}</div>
    </div>
    <div class="contact-cards" data-reveal>
      <a class="c-card" href="{MAPS}" target="_blank" rel="noopener noreferrer"><span class="c-ico">{I['pin']}</span><span><small>Visit Us</small><strong>Alkapuri, Vadodara, Gujarat</strong></span></a>
      <a class="c-card" href="tel:{PHONE_TEL}"><span class="c-ico">{I['phone']}</span><span><small>Call Us</small><strong>{PHONE_DISPLAY}</strong></span></a>
      <a class="c-card" href="{WA}" target="_blank" rel="noopener noreferrer"><span class="c-ico">{I['whatsapp']}</span><span><small>WhatsApp</small><strong>Chat with our team</strong></span></a>
      <a class="c-card" href="mailto:{EMAIL}"><span class="c-ico">{I['mail']}</span><span><small>Email Us</small><strong>{EMAIL}</strong></span></a>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- HOME
SVC = [
  ("violet", "01", I['megaphone'], 'Digital<br>Marketing', "Reach the right people, attract more customers and get better results from your marketing.",
   ["Search Engine Optimisation (SEO)", "Local SEO", "Google Ads", "Meta Ads", "Social Media Marketing", "Marketing Strategy"], "digital-marketing"),
  ("yellow", "02", I['monitor'], 'Websites<br>&amp; Web Apps', "Fast, easy-to-use websites and web apps that turn visitors into customers.",
   ["Business Websites", "Landing Pages", "Web Applications", "E-commerce Websites", "Website Redesign", "Conversion-focused Design"], "web"),
  ("pink", "03", I['pen'], 'Branding<br>&amp; Creative', "Build a brand people recognise, trust and remember.",
   ["Brand Identity", "Logo &amp; Visual Design", "Creative Campaigns", "Social Media Creatives", "Marketing Collateral"], "branding"),
]

def svc_cards():
    out = []
    for i, (c, n, ico, title, when, items, anchor) in enumerate(SVC):
        lis = "".join(f"<li>{x}</li>" for x in items)
        out.append(f'''<article class="svc-card svc-card--{c}" data-reveal>
        <div class="svc-top"><span class="svc-num">{n}</span><span class="svc-icon">{ico}</span></div>
        <h3 class="display">{title}</h3>
        <p class="when">{when}</p>
        <ul class="svc-list">{lis}</ul>
        {brands(["google", "googleads", "meta", "instagram", "facebook", "youtube"], "Platforms") if anchor == "digital-marketing" else ""}
        <a class="link-arrow" href="/services/#{anchor}">Explore {title.replace('<br>', ' ').lower()} {ARROW_R}</a>
      </article>''')
    return "\n      ".join(out)

ROWS_HOME = [
  ("01", "Stay ahead of<br>the competition", "Build a stronger online presence and stand out in your market."),
  ("02", "Know where your<br>money goes", "See what&rsquo;s working and where your marketing budget is making a difference."),
  ("03", "Get a plan that<br>fits your business", "No one-size-fits-all solutions. Just the right strategy for your goals."),
]
ROWS_ABOUT = [
  ("01", "Stay ahead of<br>the competition", "Build a stronger presence and give customers more reasons to choose you."),
  ("02", "Know what&rsquo;s<br>working", "Understand your results and make better decisions."),
  ("03", "Get a plan that<br>fits your business", "Focus on the right opportunities instead of trying everything at once."),
]
def rows(data):
    return "\n".join(f'''      <div class="row" data-reveal>
        <span class="row-n">{n}</span>
        <h3 class="display">{t}</h3>
        <div><p>{p}</p></div>
        <span class="row-arrow" aria-hidden="true">{ARROW}</span>
      </div>''' for n, t, p in data)

STEPS_HOME = [
  ("01", "Discover", "We learn about your business, audience and goals."),
  ("02", "Strategise", "We create a plan based on what your business needs."),
  ("03", "Create", "We bring the plan to life with design, content and technology."),
  ("04", "Grow", "We track results, improve what&rsquo;s working and help you grow."),
]
STEPS_SERVICES = [
  ("01", "Discover", "We understand your business and goals."),
  ("02", "Strategise", "We plan the right approach."),
  ("03", "Create", "We design, build and launch."),
  ("04", "Grow", "We measure results and keep improving."),
]
def steps(data):
    return "\n".join(f'''      <div class="step" data-reveal>
        <div class="step-n"><span>Step</span><b>{n}</b></div>
        <h3 class="display">{t}</h3>
        <p>{p}</p>
      </div>''' for n, t, p in data)

CLIENTS = [
  ("hv-balaji-tech.webp", "HV Balaji Tech India Pvt Ltd"),
  ("gac-adani.webp", "GAC Adani"),
  ("hv-engineering.webp", "HV Engineering"),
  ("bk-holidays.webp", "BK Holidays"),
  ("and51.webp", "AND 51 — Nadiad&rsquo;s Famous Live Puff"),
]
# (file, width) of the greyscale logo cut-outs used in the scrolling strip, same order as CLIENTS
CLIENT_MONO = [("hv-balaji-tech-mono.webp", 96), ("gac-adani-mono.webp", 365), ("hv-engineering-mono.webp", 117),
               ("bk-holidays-mono.webp", 116), ("and51-mono.webp", 96)]
def logo_strip():
    """Scrolling row of greyscale client logos. Decorative: the names are in the paragraph below it."""
    imgs = "".join(f'<img src="/assets/img/clients/{f}" alt="" width="{w}" height="96" loading="lazy" decoding="async">' for f, w in CLIENT_MONO) * 2
    return f'    <div class="logo-strip" data-reveal aria-hidden="true"><div class="marquee"><div class="marquee-track">{imgs}</div><div class="marquee-track">{imgs}</div></div></div>'

# Services showcase tiles: (column, css modifier, link, image, width, height, title).
# The artwork in assets/img/services/ is placeholder; swap in real project images with the same names.
WORK_TILES = [
  (0, "light", "/services/#branding", "branding.svg", 800, 800, "Branding"),
  (0, "dark", "/services/#web", "ecommerce.svg", 800, 720, "E-commerce"),
  (1, "dark", "/services/#web", "websites.svg", 800, 1000, "Websites"),
  (1, "light", "/services/#digital-marketing", "seo.svg", 800, 560, "SEO"),
  (2, "light", "/services/#digital-marketing", "social.svg", 800, 900, "Social media"),
  (2, "dark", "/services/#digital-marketing", "ads.svg", 800, 640, "Google &amp; Meta Ads"),
]
def work_grid():
    arrow = '<svg class="work-arrow" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h12M9 3l5 5-5 5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    cols = []
    for c in range(3):
        tiles = "\n".join(f'        <a class="work-tile work-tile--{m}" href="{h}"><img src="/assets/img/services/{f}" alt="" width="{w}" height="{ht}" loading="lazy" decoding="async"><span class="work-title">{t}</span>{arrow}</a>'
                          for col, m, h, f, w, ht, t in WORK_TILES if col == c)
        cols.append(f'      <div class="work-col">\n{tiles}\n      </div>')
    return ('    <h3 class="display work-head" data-reveal>Across every <span class="serif text-yellow">touchpoint</span>.</h3>\n'
            '    <div class="work-grid" data-reveal>\n' + "\n".join(cols) + '\n    </div>')

def clients_section(eyebrow_num="05"):
    names = ", ".join(f"<b>{n.split(' —')[0]}</b>" for _, n in CLIENTS)
    return f'''<section class="section clients" id="clients" aria-labelledby="clients-title">
  <div class="wrap">
    <span class="eyebrow" data-reveal><span class="num">{eyebrow_num}</span><span class="bar"></span>Our clients</span>
    <h2 class="display h-lg" id="clients-title" data-reveal>Trusted by businesses<br>that want to <span class="serif text-yellow">grow</span>.</h2>
{logo_strip()}
    <p class="client-names" data-reveal>Proud to work with {names}.</p>
  </div>
</section>'''

HOME_T = "Branding &amp; Digital Marketing Agency in Vadodara | 99 Concepts"
HOME_D = "We build brands that grow online. Branding, websites, web apps, SEO and Google &amp; Meta ads from one team in Vadodara, Gujarat. Book a free call."
home = head(HOME_T, HOME_D, "/", page_graph("/", HOME_T, HOME_D, faq=FAQ_HOME)) + header("index") + f'''<main id="main">

<!-- ============ HERO ============ -->
<section class="hero" aria-labelledby="hero-title">
  <div class="wrap hero-inner">
    <span class="chip-float chip-float--a" aria-hidden="true">{CURSOR}<span>SEO</span></span>
    <span class="chip-float chip-float--b" aria-hidden="true">{CURSOR}<span>Branding</span></span>
    <span class="chip-float chip-float--c" aria-hidden="true">{CURSOR}<span>Meta Ads</span></span>
    <span class="chip-float chip-float--d" aria-hidden="true">{CURSOR}<span>Web Apps</span></span>

    <span class="pill" data-hero><span class="dot"></span>Digital Marketing Agency <span class="tag">Vadodara</span></span>
    <h1 class="display h-xxl" id="hero-title" data-hero>
      We build<br class="m-br"> brands<br class="d-br"> that<br class="m-br">
      <span class="serif">grow</span> online.
    </h1>
    <p class="lead" data-hero>From getting more leads to building a stronger brand, we help your business grow with the right mix of strategy, creativity and technology.</p>
    <div class="hero-actions" data-hero>
      <a class="btn btn--primary" href="/contact/">Let&rsquo;s Talk<span class="ico">{ARROW}</span></a>
      <a class="btn btn--ghost" href="#clients">Explore Our Work</a>
    </div>

    <div class="fan" aria-label="What we do">
      <a class="fan-card" href="/services/#digital-marketing"><span class="fan-t">Social</span><p>Grow an audience that buys</p>{SOCIAL}</a>
      <a class="fan-card" href="/services/#branding"><span class="fan-t">Branding</span><p>Look like the obvious choice</p>{BRAND}</a>
      <a class="fan-card" href="/services/#web"><span class="fan-t">Websites</span><p>Sites &amp; apps that win customers</p><span class="badge">Get started<i>{ARROW}</i></span>{WEB}</a>
      <a class="fan-card" href="/services/#digital-marketing"><span class="fan-t">SEO</span><p>Get found on Google</p>{brand_chips([("google", "Search"), ("googlemaps", "Maps")])}{SEO}</a>
      <a class="fan-card" href="/services/#digital-marketing"><span class="fan-t">Ads</span><p>More leads from Google &amp; Meta</p>{brand_chips([("googleads", "Google Ads"), ("meta", "Meta")])}{ADS}</a>
    </div>
  </div>
</section>

<!-- ============ RIBBONS ============ -->
<div class="ribbon-zone" aria-hidden="true">
  {ribbon(["Creativity", "Strategy", "Technology", "Results", "Creativity", "Strategy", "Technology", "Results"], "ribbon--yellow")}
  {ribbon(["SEO", "Google Ads", "Meta Ads", "Websites", "Web Apps", "E-commerce", "Branding", "Landing Pages"], "ribbon--dark", reverse=True)}
</div>

<!-- ============ WHO WE ARE ============ -->
<section class="section" aria-labelledby="who-title">
  <div class="wrap">
    <div class="intro-grid">
      <div>
        <span class="eyebrow" data-reveal><span class="num">01</span><span class="bar"></span>Who we are</span>
        <h2 class="sr-only" id="who-title">Who we are</h2>
      </div>
      <div>
        <p class="statement" data-statement>Most businesses don&rsquo;t need more marketing. They need marketing that <span class="serif">works</span>. We help you figure out what that looks like, then we make it happen.</p>
      </div>
    </div>
    <div class="stats" data-reveal>
      <div class="stat"><b><span data-count="17">17</span></b><span>Services across marketing, websites and branding</span></div>
      <div class="stat"><b><span data-count="3">3</span></b><span>Areas of expertise working together on your growth</span></div>
      <div class="stat"><b>1<em>.</em></b><span>Point of contact. No juggling agencies</span></div>
    </div>
  </div>
</section>

<!-- ============ SERVICES ============ -->
<section class="section" id="services" aria-labelledby="svc-title">
  <div class="wrap">
    <div class="sec-head">
      <div>
        <span class="eyebrow" data-reveal><span class="num">02</span><span class="bar"></span>What we do</span>
        <h2 class="display h-xl" id="svc-title" data-reveal>Everything you need<br>to <span class="serif text-yellow">grow</span> online.</h2>
      </div>
      <p class="lead" data-reveal>One team for everything your business needs to build, market and grow online.</p>
    </div>
    <div class="svc-grid">
      {svc_cards()}
    </div>
{work_grid()}
  </div>
</section>

<!-- ============ HOW WE DO IT ============ -->
<section class="section" aria-labelledby="how-title">
  <div class="wrap">
    <div class="sec-head">
      <div>
        <span class="eyebrow" data-reveal><span class="num">03</span><span class="bar"></span>Why work with us</span>
        <h2 class="display h-xl" id="how-title" data-reveal>See what&rsquo;s working.<br>Know what to <span class="nowrap"><span class="highlight">do next</span>.</span></h2>
      </div>
    </div>
    <div class="rows">
{rows(ROWS_HOME)}
    </div>
  </div>
</section>

<!-- ============ AI ============ -->
<section class="section" aria-labelledby="ai-title">
  <div class="wrap">
    <div class="sec-head">
      <div>
        <span class="eyebrow" data-reveal><span class="num">04</span><span class="bar"></span>The benefits</span>
        <h2 class="display h-xl" id="ai-title" data-reveal>Better results.<br><span class="serif text-yellow">Smarter</span> spending.</h2>
      </div>
      <p class="lead" data-reveal>Make every marketing effort count.</p>
    </div>
    <div class="bento">
      <div class="tile tile--hero" data-reveal>
        <svg class="orbit" viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="90" fill="none" stroke="#0d0d0d" stroke-opacity=".18" stroke-dasharray="4 8"/><circle cx="100" cy="100" r="60" fill="none" stroke="#0d0d0d" stroke-opacity=".18"/><circle cx="190" cy="100" r="8" fill="#0d0d0d"/><circle cx="40" cy="100" r="5" fill="#0d0d0d"/></svg>
        <div class="t-body">
          <h3>More done.<br>Less waiting.</h3>
          <p>Work with one team that takes care of everything, from ideas to execution.</p>
        </div>
      </div>
      <div class="tile tile--a" data-reveal>
        <span class="t-ico">{I['brain']}</span>
        <div class="t-body"><h3>Quicker insights</h3><p>We use AI tools to research your market, keywords and competitors faster.</p></div>
      </div>
      <div class="tile tile--b" data-reveal>
        <span class="t-ico">{I['spark']}</span>
        <div class="t-body"><h3>More ideas to test</h3><p>More ad and content options, so you find what works sooner.</p></div>
      </div>
      <div class="tile tile--c" data-reveal>
        <span class="t-ico">{I['cog']}</span>
        <div class="t-body">
          <h3>Start strong. Keep growing.</h3>
          <p>Get the right foundation in place and keep building on it.</p>
          <div class="t-row"><span class="tag">Brand</span><span class="tag">Website</span><span class="tag">Tracking &amp; reports</span><span class="tag">Lead follow-ups</span></div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ============ PROCESS ============ -->
<section class="section" aria-labelledby="process-title">
  <div class="wrap">
    <div class="sec-head">
      <div>
        <span class="eyebrow" data-reveal><span class="num">05</span><span class="bar"></span>Our process</span>
        <h2 class="display h-xl" id="process-title" data-reveal>A simple process.<br><span class="serif text-yellow">Real</span> progress.</h2>
      </div>
    </div>
    <div class="steps">
{steps(STEPS_HOME)}
    </div>
  </div>
</section>

<!-- ============ CLIENTS ============ -->
{clients_section("06")}

<!-- ============ LOCAL ============ -->
{local_section("07")}

<!-- ============ FAQ ============ -->
{faq_section(FAQ_HOME, "08", 'Your questions,<br><span class="serif text-yellow">answered</span>.', "faq")}

<!-- ============ CTA ============ -->
{cta('Ready to <span class="serif">launch</span>?', "Let&rsquo;s talk about your business, your goals and how we can help you get there.")}
</main>
''' + footer()
write("index.html", home)

# ---------------------------------------------------------------- SERVICES
DISC = [
 ("digital-marketing", "01", "Digital Marketing", 'Get found when people<br><span class="serif text-yellow">search</span> for you.',
  "Help the right people discover your business on Google and other platforms.",
  [
   (I['search'], "Search Engine Optimisation (SEO)", "Rank higher on Google", "Show up when people search for what you offer, and get more visitors without paying for every click.", ["google", "googlesearchconsole", "googleanalytics"]),
   (I['pin'], "Local SEO", "Show up in local searches", "Appear on Google Maps and in &ldquo;near me&rdquo; searches with a well-managed Business Profile.", ["googlemaps", "google"]),
   (I['target'], "Google Ads", "Reach people ready to buy", "Ads on Google Search and YouTube that put you in front of people at the moment they&rsquo;re looking.", ["googleads", "youtube"]),
   (I['megaphone'], "Meta Ads", "Get noticed on Facebook &amp; Instagram", "Targeted ads that bring in leads and sales from the people most likely to buy.", ["meta", "facebook", "instagram"]),
   (I['heart'], "Social Media Marketing", "Stay visible and trusted", "Regular, useful content that keeps your brand in front of your audience.", ["instagram", "facebook", "youtube"]),
   (I['chart'], "Marketing Strategy", "Know where to focus", "A clear plan for which channels to use, what to say and how to measure results.", ["googleanalytics"]),
  ]),
 ("web", "02", "Websites &amp; Web Apps", 'Turn more visitors<br>into <span class="serif text-yellow">customers</span>.',
  "Give people a better experience and make it easier for them to choose your business.",
  [
   (I['monitor'], "Business Websites", "Make a strong first impression", "Professional, responsive websites that explain what you do and make it easy to get in touch.", []),
   (I['layout'], "Landing Pages", "Turn ad clicks into enquiries", "Focused pages for campaigns and offers, built to get more from your ad budget.", []),
   (I['app'], "Web Applications", "Make day-to-day work easier", "Custom portals, booking systems, dashboards and tools built around how your business works.", []),
   (I['cart'], "E-commerce Websites", "Sell online, day and night", "Online stores with easy browsing, secure checkout and simple product management.", []),
   (I['devices'], "Website Redesign", "Give your website a fresh start", "Turn an old or slow website into one that looks modern, loads fast and works on every screen.", []),
   (I['funnel'], "Conversion-focused Design", "Get more from the traffic you already have", "Clear layouts, strong calls to action and simple forms that help more visitors take the next step.", []),
  ]),
 ("branding", "03", "Branding &amp; Creative", 'Build a brand people<br><span class="serif text-yellow">remember</span>.',
  "Create a clear, consistent brand that makes your business stand out.",
  [
   (I['eye'], "Brand Identity", "Look consistent everywhere", "Colours, fonts, tone of voice and simple guidelines that keep your brand looking and sounding like you.", []),
   (I['shapes'], "Logo &amp; Visual Design", "Be recognised at a glance", "A distinctive logo and visual style that works everywhere, from your website to your shop sign.", []),
   (I['spark'], "Creative Campaigns", "Give people a reason to act", "Campaign ideas and visuals that grab attention and get your message across.", []),
   (I['grid'], "Social Media Creatives", "Stop the scroll", "Posts, reel covers and ad designs made to stand out on each platform.", ["instagram", "facebook"]),
   (I['doc'], "Marketing Collateral", "Make your offer easy to understand", "Brochures, flyers, catalogues and presentations that explain what you do in seconds.", []),
  ]),
]

def disc_html():
    out = []
    for anchor, n, name, h, lead, offers in DISC:
        cards = []
        for j, (ico, name_, benefit, p, bl) in enumerate(offers):
            right = brands(bl) if bl else f'<span class="o-n">{n}.{j+1:02d}</span>'
            cards.append(f'''<article class="offer" data-reveal><div class="o-top"><span class="o-ico">{ico}</span>{right}</div><span class="o-label">{name_}</span><h3>{benefit}</h3><p>{p}</p></article>''')
        out.append(f'''<section class="discipline" id="{anchor}" aria-labelledby="{anchor}-title">
        <div class="discipline-head">
          <span class="eyebrow" data-reveal><span class="num">{n}</span><span class="bar"></span>{name}</span>
          <h2 class="display h-lg" id="{anchor}-title" data-reveal>{h}</h2>
          <p class="lead" data-reveal>{lead}</p>
        </div>
        <div class="offer-grid">
          {"".join(cards)}
        </div>
      </section>''')
    return "\n      ".join(out)

aside = "".join(f'<a href="#{a}"><b>{n}</b>{nm}</a>' for a, n, nm, *_ in DISC)

SVC_T = "SEO, Ads, Websites &amp; Branding in Vadodara | 99 Concepts"
SVC_D = "SEO, local SEO, Google &amp; Meta ads, websites, web apps, e-commerce and branding from 99 Concepts in Vadodara. Get found and turn visitors into customers."
SERVICE_NODES = [{"@type": "Service", "@id": SITE + f"/services/#{anchor}-{j+1}", "name": plain(o[1]),
                  "serviceType": plain(o[1]), "category": plain(name), "description": plain(o[3]),
                  "provider": {"@id": ORG_ID}, "areaServed": AREA_SERVED,
                  "url": SITE + f"/services/#{anchor}"}
                 for anchor, n, name, h, lead, offers in DISC for j, o in enumerate(offers)]
services = head(SVC_T, SVC_D, "/services/", page_graph("/services/", SVC_T, SVC_D, crumb="Services", faq=FAQ_SERVICES, extra=SERVICE_NODES)) + header("services") + f'''<main id="main">
<section class="page-hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">Services</span></nav>
    <div class="page-hero-grid">
      <h1 class="display h-xxl h1-long" data-reveal>Services that help you get more <span class="serif text-yellow">customers</span>.</h1>
      <p class="lead" data-reveal>From getting noticed online to turning visitors into customers, we help you make the most of your digital presence.</p>
    </div>
  </div>
</section>

<div class="ribbon-zone" aria-hidden="true">
  {ribbon(["Marketing research", "Messaging", "Positioning", "Segmentation", "Strategy", "Design", "Development", "Growth"], "ribbon--yellow")}
</div>

<section class="section section--tight">
  <div class="wrap svc-layout">
    <aside class="svc-aside" aria-label="Service categories">
      {aside}
      <div class="aside-cta">
        <strong>Not sure where to start?</strong>
        <p>Tell us your goal and we&rsquo;ll suggest the right mix.</p>
        <a class="btn btn--primary btn--sm" href="/contact/">Get Advice<span class="ico">{ARROW}</span></a>
      </div>
    </aside>
    <div>
      {disc_html()}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="process-title">
  <div class="wrap">
    <div class="sec-head">
      <div>
        <span class="eyebrow" data-reveal><span class="num">04</span><span class="bar"></span>How we work</span>
        <h2 class="display h-xl" id="process-title" data-reveal>A simple process.<br><span class="serif text-yellow">Real</span> progress.</h2>
      </div>
    </div>
    <div class="steps">
{steps(STEPS_SERVICES)}
    </div>
  </div>
</section>

{faq_section(FAQ_SERVICES, "05", 'Questions about<br>our <span class="serif text-yellow">services</span>.', "services-faq")}

{cta('Let&rsquo;s build your growth <span class="serif">plan</span>.', "Tell us what you&rsquo;re working towards. We&rsquo;ll help you figure out the next steps.", "Talk to Our Team")}
</main>
''' + footer()
write("services/index.html", services)

# ---------------------------------------------------------------- ABOUT
SPECIAL = ["Marketing strategy", "SEO &amp; Local SEO", "Google Ads", "Meta Ads", "Social media", "Websites", "Web apps", "E-commerce", "Brand identity", "Logo &amp; visual design", "Creative campaigns"]

ABOUT_T = "About 99 Concepts | Creative Agency in Vadodara, Gujarat"
ABOUT_D = "Meet 99 Concepts, a creative agency in Alkapuri, Vadodara. We bring strategy, design, marketing and technology together to help businesses grow online."
about = head(ABOUT_T, ABOUT_D, "/about/", page_graph("/about/", ABOUT_T, ABOUT_D, ptype="AboutPage", crumb="About")) + header("about") + f'''<main id="main">
<section class="page-hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">About</span></nav>
    <div class="page-hero-grid">
      <h1 class="display h-xxl" data-reveal>The team behind your <span class="serif text-yellow">growth</span>.</h1>
      <p class="lead" data-reveal>We&rsquo;re 99 Concepts, a creative agency helping businesses build their online presence and grow with confidence.</p>
    </div>
  </div>
</section>

<section class="section section--tight" aria-labelledby="story-title">
  <div class="wrap split">
    <div>
      <span class="eyebrow" data-reveal><span class="num">01</span><span class="bar"></span>Who we are</span>
      <h2 class="big-quote" id="story-title" data-reveal>Helping businesses <span class="serif">grow</span> online.</h2>
    </div>
    <div class="prose" data-reveal>
      <p>We bring strategy, design, marketing and technology together to help businesses get noticed, reach more people and turn opportunities into customers.</p>
      <p>We believe good work should look great <strong>and</strong> deliver real results. That&rsquo;s why we focus on understanding your business before recommending what it needs.</p>
      <p>Our team is based in Alkapuri, Vadodara, so you can always meet the people working on your business.</p>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="values-title">
  <div class="wrap">
    <div class="sec-head">
      <div>
        <span class="eyebrow" data-reveal><span class="num">02</span><span class="bar"></span>Our values</span>
        <h2 class="display h-xl" id="values-title" data-reveal>What you can <span class="nowrap"><span class="highlight">count on</span>.</span></h2>
      </div>
    </div>
    <div class="values">
      <div class="value value--y" data-reveal>
        <svg class="v-ico" viewBox="0 0 64 64" aria-hidden="true"><path d="M32 4c1.6 15 13 26.4 28 28-15 1.6-26.4 13-28 28-1.6-15-13-26.4-28-28C19 30.4 30.4 19 32 4Z" fill="#0d0d0d"/></svg>
        <div><h3 class="display">Fresh thinking</h3><p>We bring new ideas and practical solutions to every project.</p></div>
      </div>
      <div class="value value--v" data-reveal>
        <svg class="v-ico" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="26" fill="none" stroke="#fff" stroke-width="6"/><circle cx="32" cy="32" r="10" fill="#fff"/></svg>
        <div><h3 class="display">Clear communication</h3><p>No confusion or unnecessary jargon. You&rsquo;ll always know what&rsquo;s happening and why.</p></div>
      </div>
      <div class="value value--t" data-reveal>
        <svg class="v-ico" viewBox="0 0 64 64" aria-hidden="true"><path d="M6 50 24 30l12 10 22-26" fill="none" stroke="#0d0d0d" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 14h14v14" fill="none" stroke="#0d0d0d" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <div><h3 class="display">Real results</h3><p>We focus on work that helps your business move forward.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight" aria-labelledby="spec-title">
  <div class="wrap split">
    <div>
      <span class="eyebrow" data-reveal><span class="num">03</span><span class="bar"></span>Our team</span>
      <h2 class="display h-lg" id="spec-title" data-reveal>Everything you need, <span class="serif text-yellow">one</span> team.</h2>
      <p class="lead split-lead" data-reveal>Marketing, design, development and strategy, all working together to help your business grow.</p>
    </div>
    <div class="chip-cloud" data-reveal>
      {"".join(f'<span class="tag">{s}</span>' for s in SPECIAL)}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="how-title">
  <div class="wrap">
    <div class="sec-head">
      <div>
        <span class="eyebrow" data-reveal><span class="num">04</span><span class="bar"></span>What changes</span>
        <h2 class="display h-xl" id="how-title" data-reveal>See the difference<br>in your <span class="nowrap"><span class="highlight">business</span>.</span></h2>
      </div>
    </div>
    <div class="rows">
{rows(ROWS_ABOUT)}
    </div>
  </div>
</section>

{clients_section("05")}

{cta('Let&rsquo;s get you more <span class="serif">customers</span>.', "Have a project in mind or looking to grow your business? We&rsquo;d love to hear from you.")}
</main>
''' + footer()
write("about/index.html", about)

# ---------------------------------------------------------------- CONTACT
SERV_CHOICES = ["SEO", "Google Ads", "Meta Ads", "Social Media", "Website", "Web App", "E-commerce", "Branding", "Not sure yet"]
choices = "".join(f'<label class="choice"><input type="checkbox" name="services" value="{s}"><span>{s}</span></label>' for s in SERV_CHOICES)

CONTACT_T = "Contact 99 Concepts | Book a Free Call | Vadodara, Gujarat"
CONTACT_D = f"Tell us about your business and goals. Call {PHONE_DISPLAY}, email {EMAIL} or visit us in Alkapuri, Vadodara. We reply within one business day."
contact = head(CONTACT_T, CONTACT_D, "/contact/", page_graph("/contact/", CONTACT_T, CONTACT_D, ptype="ContactPage", crumb="Contact")) + header("contact") + f'''<main id="main">
<section class="page-hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><span aria-current="page">Contact</span></nav>
    <div class="contact-grid">
      <div>
        <h1 class="display h-xxl" data-reveal>Let&rsquo;s get you <span class="serif text-yellow">growing</span>.</h1>
        <p class="lead" data-reveal>Have a project in mind? Tell us a little about your business and what you want to achieve. We&rsquo;ll get back to you within one business day.</p>
        <div class="contact-cards" data-reveal>
          <a class="c-card" href="mailto:{EMAIL}"><span class="c-ico">{I['mail']}</span><span><small>Email Us</small><strong>{EMAIL}</strong></span></a>
          <a class="c-card" href="tel:{PHONE_TEL}"><span class="c-ico">{I['phone']}</span><span><small>Call Us</small><strong>{PHONE_DISPLAY}</strong></span></a>
          <a class="c-card" href="{WA}" target="_blank" rel="noopener noreferrer"><span class="c-ico">{I['whatsapp']}</span><span><small>WhatsApp</small><strong>Chat with our team</strong></span></a>
          <a class="c-card" href="{MAPS}" target="_blank" rel="noopener noreferrer"><span class="c-ico">{I['pin']}</span><span><small>Visit Us</small><strong>Alkapuri, Vadodara, Gujarat</strong></span></a>
        </div>
        <div class="socials" data-reveal>
          {ext(FB, "99 Concepts on Facebook (opens in a new tab)", I['facebook'])}
          {ext(IG, "99 Concepts on Instagram (opens in a new tab)", I['instagram'])}
        </div>
      </div>

      <div class="form-card" data-reveal>
        <h2 class="display">Tell us about your goals.</h2>
        <p>Let&rsquo;s start with a few details. Fields marked <span class="text-yellow">*</span> are required.</p>
        <!-- To post to a form backend instead of opening the visitor's email app,
             set data-endpoint="https://..." and add that origin to the CSP connect-src. -->
        <form class="form" id="contact-form" data-mailto="{EMAIL}" novalidate autocomplete="on">
          <div class="form-row">
            <div class="field">
              <label for="f-first">First Name <span class="req">*</span></label>
              <input id="f-first" name="firstName" type="text" autocomplete="given-name" maxlength="60" required aria-describedby="e-first">
              <span class="err" id="e-first" data-err="firstName" aria-live="polite"></span>
            </div>
            <div class="field">
              <label for="f-last">Last Name <span class="req">*</span></label>
              <input id="f-last" name="lastName" type="text" autocomplete="family-name" maxlength="60" required aria-describedby="e-last">
              <span class="err" id="e-last" data-err="lastName" aria-live="polite"></span>
            </div>
          </div>
          <div class="form-row">
            <div class="field">
              <label for="f-email">Email <span class="req">*</span></label>
              <input id="f-email" name="email" type="email" autocomplete="email" maxlength="120" required aria-describedby="e-email">
              <span class="err" id="e-email" data-err="email" aria-live="polite"></span>
            </div>
            <div class="field">
              <label for="f-phone">Phone</label>
              <input id="f-phone" name="phone" type="tel" autocomplete="tel" maxlength="20" inputmode="tel" aria-describedby="e-phone">
              <span class="err" id="e-phone" data-err="phone" aria-live="polite"></span>
            </div>
          </div>
          <fieldset class="field">
            <legend>What can we help with?</legend>
            <div class="choice-row">{choices}</div>
          </fieldset>
          <div class="field">
            <label for="f-msg">Message</label>
            <textarea id="f-msg" name="message" maxlength="2000" placeholder="Tell us a little about your business and what you&rsquo;re looking for."></textarea>
          </div>
          <div class="hp" aria-hidden="true">
            <label for="f-hp">Leave this field empty</label>
            <input id="f-hp" name="company_website" type="text" tabindex="-1" autocomplete="off">
          </div>
          <div class="form-status" role="status" aria-live="polite"></div>
          <div>
            <button class="btn btn--primary" type="submit">Send Message<span class="ico">{ARROW}</span></button>
          </div>
          <p class="form-note">We&rsquo;ll only use your details to respond to your enquiry. No spam.</p>
        </form>
      </div>
    </div>
  </div>
</section>
</main>
''' + footer()
write("contact/index.html", contact)

# ---------------------------------------------------------------- 404
nf = head("Page not found | 99 Concepts", "The page you are looking for could not be found.", "/404.html", robots="noindex, follow").replace(f'<link rel="canonical" href="{SITE}/404.html">\n', '') + header("") + f'''<main id="main" class="nf">
  <div>
    <p class="display h-xxl">404</p>
    <h1 class="display h-md">This concept doesn&rsquo;t exist <span class="serif text-yellow">(yet)</span></h1>
    <p>The page you&rsquo;re looking for has moved or never existed. Let&rsquo;s get you back on track.</p>
    <a class="btn btn--primary" href="/">Back to Home<span class="ico">{ARROW}</span></a>
  </div>
</main>
''' + footer()
write("404.html", nf)
# ---------------------------------------------------------------- OLD WORDPRESS URLS
# GitHub Pages cannot send 301s; an instant meta refresh plus a canonical is treated by Google as a permanent redirect.
REDIRECTS = {"what-we-do": ("/services/", "Services"), "about-us": ("/about/", "About"), "case-studies": ("/#clients", "Our work")}
for old, (to, label) in REDIRECTS.items():
    rel = "../" + to.lstrip("/")
    canon = SITE + to.split("#")[0]
    write(f"{old}/index.html", f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<title>{label} | 99 Concepts</title>
<link rel="canonical" href="{canon}">
<meta http-equiv="refresh" content="0; url={rel}">
</head>
<body>
<p>This page has moved. <a href="{rel}">Go to {label}</a>.</p>
</body>
</html>
''')

# ---------------------------------------------------------------- SITEMAP / ROBOTS / LLMS
import datetime
TODAY = datetime.date.today().isoformat()
write("sitemap.xml", '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
''' + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in ["/", "/services/", "/about/", "/contact/"]) + "</urlset>\n")

write("robots.txt", f'''# 99 Concepts: everything is open to search engines and AI answer engines.
User-agent: *
Allow: /

Sitemap: {SITE}/sitemap.xml
''')

def md_services():
    return "\n".join(f"- **{plain(name)}**: " + ", ".join(plain(o[1]) for o in offers) for a, n, name, h, lead, offers in DISC)
write("llms.txt", f'''# 99 Concepts

> 99 Concepts is a creative agency in Alkapuri, Vadodara, Gujarat, India. It helps businesses grow online with branding, websites and web apps, and digital marketing (SEO, local SEO, Google Ads, Meta Ads and social media).

## Service area
Based in Alkapuri, Vadodara, Gujarat, India. Meetings in person at the Vadodara office, or by phone and WhatsApp.

## Contact
- Phone: {PHONE_DISPLAY}
- Email: {EMAIL}
- WhatsApp: {WA}
- Location: Alkapuri, Vadodara, Gujarat, India
- Response time: within one business day

## Services
{md_services()}

## How we work
{chr(10).join(f"{i+1}. **{t}**: {plain(p)}" for i, (n, t, p) in enumerate(STEPS_HOME))}

## Pages
- [Home]({SITE}/): overview, services, how we work, clients, FAQ
- [Services]({SITE}/services/): every service in detail, with FAQ
- [About]({SITE}/about/): who we are and what we value
- [Contact]({SITE}/contact/): enquiry form, phone, email, WhatsApp and location

## Frequently asked questions
{chr(10).join(f"### {plain(q)}{chr(10)}{plain(a)}{chr(10)}" for q, a in FAQ_HOME + FAQ_SERVICES)}
''')
# ---------------------------------------------------------------- CLOUDFLARE PAGES
# www.99concepts.in is served by Cloudflare Pages, which reads these two files.
write("_redirects", """# Old WordPress addresses -> new pages (permanent)
/what-we-do /services/ 301
/what-we-do/ /services/ 301
/about-us /about/ 301
/about-us/ /about/ 301
/case-studies /#clients 301
/case-studies/ /#clients 301
""")
write("_headers", f"""/*
  Content-Security-Policy: {CSP}; frame-ancestors 'none'
  Strict-Transport-Security: max-age=31536000
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
  Cross-Origin-Opener-Policy: same-origin

# CSS and JS are linked with a ?v= content hash, so they can be cached for a long time
/assets/css/*
  Cache-Control: public, max-age=31536000, immutable
/assets/js/*
  Cache-Control: public, max-age=31536000, immutable
/assets/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/assets/img/*
  Cache-Control: public, max-age=2592000
""")
print("built")
