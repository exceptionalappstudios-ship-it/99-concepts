# Shared fragments for the 99 Concepts static site generator.
ARROW = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW_R = '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h12M9 3l5 5-5 5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
STAR = '<svg class="star" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 0c.6 6.3 5.7 11.4 12 12-6.3.6-11.4 5.7-12 12-.6-6.3-5.7-11.4-12-12C6.3 11.4 11.4 6.3 12 0Z"/></svg>'
CURSOR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M3 2l18 8-8 2.5L10.5 21z"/></svg>'

I = {
 'megaphone': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M3 10v4a1 1 0 0 0 1 1h2l5 4V5L6 9H4a1 1 0 0 0-1 1Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M15 9a4 4 0 0 1 0 6M18 6a8 8 0 0 1 0 12" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
 'monitor': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="2.5" y="4" width="19" height="13" rx="2" stroke="currentColor" stroke-width="1.8"/><path d="M8 21h8M12 17v4M6 8h5M6 11h8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
 'pen': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="m12 19 7-7 3 3-7 7-3-3Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="m18 13-1.5-7.5L2 2l3.5 14.5L13 18l5-5ZM2 2l7.6 7.6" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><circle cx="11" cy="11" r="2" stroke="currentColor" stroke-width="1.8"/></svg>',
 'search': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="11" cy="11" r="7" stroke="currentColor" stroke-width="1.8"/><path d="m20 20-4-4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 22s7-6.3 7-12a7 7 0 1 0-14 0c0 5.7 7 12 7 12Z" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="10" r="2.5" stroke="currentColor" stroke-width="1.8"/></svg>',
 'target': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="5" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="1.5" fill="currentColor"/></svg>',
 'heart': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
 'cart': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M3 4h2l2.4 11h10.2L20 8H6.2" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="9" cy="19.5" r="1.5" fill="currentColor"/><circle cx="17" cy="19.5" r="1.5" fill="currentColor"/></svg>',
 'code': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="m8 7-5 5 5 5M16 7l5 5-5 5M14 4l-4 16" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 'layout': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2.5" stroke="currentColor" stroke-width="1.8"/><path d="M3 9h18M9 21V9" stroke="currentColor" stroke-width="1.8"/></svg>',
 'spark': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
 'shapes': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="7.5" cy="7.5" r="4.5" stroke="currentColor" stroke-width="1.8"/><path d="M14 14h7v7h-7zM17 3l4 7h-8z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
 'image': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2.5" stroke="currentColor" stroke-width="1.8"/><circle cx="9" cy="10" r="2" stroke="currentColor" stroke-width="1.8"/><path d="m21 16-5-5-9 9" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
 'grid': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1.5" stroke="currentColor" stroke-width="1.8"/><rect x="14" y="3" width="7" height="7" rx="1.5" stroke="currentColor" stroke-width="1.8"/><rect x="3" y="14" width="7" height="7" rx="1.5" stroke="currentColor" stroke-width="1.8"/><rect x="14" y="14" width="7" height="7" rx="1.5" stroke="currentColor" stroke-width="1.8"/></svg>',
 'doc': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M6 2h8l5 5v15H6z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M14 2v5h5M9 13h7M9 17h5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
 'funnel': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M3 4h18l-7 8v6l-4 2v-8z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
 'chart': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M3 3v18h18" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path d="m7 15 4-4 3 3 6-7" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 'bolt': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M13 2 4 14h7l-1 8 9-12h-7z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
 'cog': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="3" stroke="currentColor" stroke-width="1.8"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
 'brain': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M9 3a3 3 0 0 0-3 3 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 0 0 3 3 3 3 0 0 0 3-3V6a3 3 0 0 0-3-3ZM15 3a3 3 0 0 1 3 3 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 0 1-3 3 3 3 0 0 1-3-3" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
 'mail': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="2.5" y="4.5" width="19" height="15" rx="2.5" stroke="currentColor" stroke-width="1.8"/><path d="m3 6 9 7 9-7" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
 'phone': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
 'whatsapp': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.1 5.1 0 0 0 1.1 2.7 11.7 11.7 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3Z"/></svg>',
 'facebook': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.5H16l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4a21 21 0 0 0-2.3-.1c-2.3 0-3.8 1.4-3.8 3.9v2.3H8v3h2.5V21Z"/></svg>',
 'instagram': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.8"/><circle cx="17.5" cy="6.5" r="1.2" fill="currentColor"/></svg>',
 'devices': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="2" y="4" width="14" height="10" rx="1.8" stroke="currentColor" stroke-width="1.8"/><path d="M5 18h8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><rect x="16" y="8" width="6" height="12" rx="1.5" stroke="currentColor" stroke-width="1.8"/></svg>',
 'app': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3" stroke="currentColor" stroke-width="1.8"/><path d="M3 8h18M8 12h8M8 16h5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><circle cx="6" cy="5.5" r=".8" fill="currentColor"/></svg>',
 'eye': '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="3" stroke="currentColor" stroke-width="1.8"/></svg>',
}

PHONE_DISPLAY = "+91 98980 20939"
PHONE_TEL = "+919898020939"
WA = "https://wa.me/919898020939"
EMAIL = "info@99concepts.in"
FB = "https://www.facebook.com/99concepts.in"
IG = "https://www.instagram.com/99concepts.in/"
SITE = "https://www.99concepts.in"

# Cloudflare Web Analytics (enabled on the Cloudflare Pages project) is the only third party allowed.
CSP = ("default-src 'self'; script-src 'self' https://static.cloudflareinsights.com; style-src 'self'; font-src 'self'; "
       "img-src 'self' data:; connect-src 'self' https://cloudflareinsights.com; form-action 'self'; base-uri 'self'; "
       "object-src 'none'; manifest-src 'self'; "
       "upgrade-insecure-requests")

def ext(href, label, inner, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{href}" target="_blank" rel="noopener noreferrer" aria-label="{label}">{inner}</a>'

import html as _html, re as _re, json as _json_ld

ORG_ID = SITE + "/#organization"
WEB_ID = SITE + "/#website"
OG_IMG = SITE + "/assets/img/og-image.jpg"

def plain(s):
    """HTML fragment -> plain text for meta tags and JSON-LD."""
    return _re.sub(r"\s+", " ", _html.unescape(_re.sub(r"<[^>]+>", "", s))).strip()

# Vadodara is the primary market; entity links help search and AI engines resolve the place unambiguously.
AREA_SERVED = [
    {"@type": "City", "name": "Vadodara", "sameAs": "https://en.wikipedia.org/wiki/Vadodara"},
    {"@type": "State", "name": "Gujarat", "sameAs": "https://en.wikipedia.org/wiki/Gujarat"},
    {"@type": "Country", "name": "India"},
]
MAPS = "https://www.google.com/maps/search/?api=1&query=99+Concepts+Alkapuri+Vadodara"

def org_node():
    return {
        "@type": "ProfessionalService",
        "@id": ORG_ID,
        "name": "99 Concepts",
        "alternateName": "99concepts",
        "slogan": "The Branding Solution Hub",
        "description": "Branding and digital marketing agency in Alkapuri, Vadodara, Gujarat. Websites and web apps, SEO and local SEO, Google Ads, Meta Ads, social media marketing and branding for businesses in Vadodara.",
        "url": SITE + "/",
        "logo": {"@type": "ImageObject", "url": SITE + "/assets/img/icon-512.png", "width": 512, "height": 512},
        "image": OG_IMG,
        "email": EMAIL,
        "telephone": PHONE_TEL,
        "address": {"@type": "PostalAddress", "streetAddress": "Alkapuri", "addressLocality": "Vadodara",
                    "addressRegion": "Gujarat", "addressCountry": "IN"},
        "areaServed": AREA_SERVED,
        "hasMap": MAPS,
        "knowsAbout": ["Branding", "Brand identity", "Logo design", "Website design", "Web development", "Web applications",
                       "E-commerce websites", "Search engine optimisation", "Local SEO", "Google Business Profile",
                       "Google Ads", "Meta Ads", "Social media marketing", "Marketing strategy"],
        "contactPoint": [{"@type": "ContactPoint", "contactType": "sales", "telephone": PHONE_TEL, "email": EMAIL, "areaServed": "IN"}],
        "sameAs": [FB, IG],
    }

def website_node():
    return {"@type": "WebSite", "@id": WEB_ID, "url": SITE + "/", "name": "99 Concepts",
            "inLanguage": "en-IN", "publisher": {"@id": ORG_ID}}

def page_graph(path, title, desc, ptype="WebPage", crumb=None, faq=None, extra=None):
    url = SITE + path
    page = {"@type": ptype if not faq else [ptype, "FAQPage"], "@id": url + "#webpage", "url": url,
            "name": plain(title), "description": plain(desc), "inLanguage": "en-IN",
            "isPartOf": {"@id": WEB_ID}, "about": {"@id": ORG_ID},
            "primaryImageOfPage": {"@type": "ImageObject", "url": OG_IMG, "width": 1200, "height": 630}}
    graph = [org_node(), website_node(), page]
    if crumb:
        page["breadcrumb"] = {"@id": url + "#breadcrumb"}
        graph.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]})
    if faq:
        page["mainEntity"] = [{"@type": "Question", "name": plain(q),
                               "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faq]
    graph += extra or []
    data = _json_ld.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    return '\n<script type="application/ld+json">\n' + data.replace("</", "<\\/") + '\n</script>'

def head(title, desc, path, extra="", robots="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1"):
    url = SITE + path
    t, d = plain(title), plain(desc)
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#f7f7f3">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_IN">
<meta name="geo.region" content="IN-GJ">
<meta name="geo.placename" content="Vadodara">
<meta property="og:site_name" content="99 Concepts">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{OG_IMG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="99 Concepts: we build brands that grow online">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{OG_IMG}">
<link rel="icon" href="/assets/img/favicon-64.png" type="image/png" sizes="64x64">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/anton-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/instrument-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/instrument-serif-italic-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/style.css">
<script src="/assets/js/boot.js"></script>
<script src="/assets/js/main.js" defer></script>{extra}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
'''

def logo_inner(lazy=False):
    """The original painted head plus "99 Concepts" set as live text (crisp, follows light/dark theme)."""
    ld = ' loading="lazy" decoding="async"' if lazy else ''
    return (f'<img class="logo-head" src="/assets/img/99-concepts-head.webp" alt="" width="154" height="230"{ld}>'
            '<span class="logo-type" aria-hidden="true"><span class="logo-name"><b>99</b>Concepts</span>'
            '<span class="logo-tag">The Branding Solution Hub</span></span>')

NAV = [("Home", "/", "index"), ("Services", "/services/", "services"), ("About", "/about/", "about"), ("Contact", "/contact/", "contact")]

def header(active):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{n}</a>' for n, h, k in NAV)
    mlinks = "".join(f'<a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{n}<small>0{i+1}</small></a>' for i, (n, h, k) in enumerate(NAV))
    return f'''<header class="site-header">
  <div class="wrap">
    <a class="logo" href="/" aria-label="99 Concepts, The Branding Solution Hub: home">{logo_inner()}</a>
    <nav class="nav" aria-label="Primary">{links}</nav>
    <div class="header-cta">
      <a class="tel" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
      <button class="theme-toggle" type="button" aria-pressed="false" aria-label="Switch to dark theme"><svg class="i-moon" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg><svg class="i-sun" viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.8"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button>
      <a class="btn btn--light btn--sm" href="/contact/">Book a Free Call<span class="ico">{ARROW}</span></a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu"><span></span><span></span></button>
    </div>
  </div>
</header>
<div class="mobile-menu" id="mobile-menu" aria-hidden="true" inert>
  <nav aria-label="Mobile">{mlinks}</nav>
  <div class="mm-foot">
    <a class="btn btn--primary" href="/contact/">Book a Free Call<span class="ico">{ARROW}</span></a>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
    <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
  </div>
</div>
'''

def cta(heading, text, button="Book a Free Call"):
    ring_text = "START A PROJECT &#8226; LET&#8217;S GROW TOGETHER &#8226; "
    return f'''<section class="section section--tight" aria-labelledby="cta-title">
  <div class="cta" data-reveal>
    <div class="cta-grid">
      <h2 class="display" id="cta-title">{heading}</h2>
      <div>
        <div class="badge-spin" aria-hidden="true">
      <svg class="ring" viewBox="0 0 200 200"><defs><path id="circ" d="M100,100 m-78,0 a78,78 0 1,1 156,0 a78,78 0 1,1 -156,0"/></defs><text font-family="Instrument Sans, sans-serif" font-size="17" font-weight="600" letter-spacing="3.2" fill="#0d0d0d"><textPath href="#circ">{ring_text}</textPath></text></svg>
          <span class="center">{ARROW}</span>
        </div>
        <p>{text}</p>
        <div class="cta-actions">
          <a class="btn btn--dark" href="/contact/">{button}<span class="ico">{ARROW}</span></a>
          {ext(WA, "Chat with 99 Concepts on WhatsApp (opens in a new tab)", "WhatsApp Us", "btn btn--ghost")}
        </div>
      </div>
    </div>
  </div>
</section>
'''

def footer():
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-about">
        <h2 class="foot-h">99 Concepts</h2>
        <p>Helping businesses grow online. An AI-powered creative agency based in Vadodara, Gujarat.</p>
        <div class="socials">
          {ext(FB, "99 Concepts on Facebook (opens in a new tab)", I['facebook'])}
          {ext(IG, "99 Concepts on Instagram (opens in a new tab)", I['instagram'])}
          {ext(WA, "99 Concepts on WhatsApp (opens in a new tab)", I['whatsapp'])}
        </div>
      </div>
      <div>
        <h2 class="foot-h">Services</h2>
        <ul>
          <li><a href="/services/#digital-marketing">Digital Marketing</a></li>
          <li><a href="/services/#web">Websites &amp; Web Apps</a></li>
          <li><a href="/services/#branding">Branding &amp; Creative</a></li>
          <li><a href="/services/#digital-marketing">SEO &amp; Local SEO</a></li>
          <li><a href="/services/#digital-marketing">Google &amp; Meta Ads</a></li>
        </ul>
      </div>
      <div>
        <h2 class="foot-h">Company</h2>
        <ul>
          <li><a href="/">Home</a></li>
          <li><a href="/services/">Services</a></li>
          <li><a href="/about/">About Us</a></li>
          <li><a href="/contact/">Contact</a></li>
        </ul>
      </div>
      <div>
        <h2 class="foot-h">Let&rsquo;s Talk</h2>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
          <li><span class="text-muted">Alkapuri, Vadodara,<br>Gujarat, India</span></li>
        </ul>
      </div>
    </div>
  </div>
  <div class="foot-logo"><a class="logo" href="/" aria-label="99 Concepts: back to home">{logo_inner(lazy=True)}</a></div>
  <div class="foot-bottom wrap">
    <span>&copy; <span data-year>2026</span> 99 Concepts. All rights reserved.</span>
  </div>
</footer>
</body>
</html>
'''

def ribbon(words, cls, reverse=False, speed=None):
    items = "".join(f"<span>{w}</span>{STAR}" for w in words)
    track = f'<div class="marquee-track">{items}</div>'
    r = " marquee--reverse" if reverse else ""
    return f'<div class="ribbon {cls}"><div class="marquee{r}">{track}<div class="marquee-track" aria-hidden="true">{items}</div></div></div>'


import json as _json, os as _os
_B = _json.load(open(_os.path.join(_os.path.dirname(__file__), "brands.json")))
BRAND_CLASS = {"google": "b-google", "googleads": "b-gads", "googlemaps": "b-gmaps", "googlesearchconsole": "b-gsc",
               "googleanalytics": "b-ga", "meta": "b-meta", "facebook": "b-fb", "instagram": "b-ig", "youtube": "b-yt"}
def brand(n):
    b = _B[n]
    return f'<svg class="brand {BRAND_CLASS[n]}" viewBox="0 0 24 24" role="img" aria-label="{b["title"]}"><path fill="currentColor" d="{b["d"]}"/></svg>'
def brands(names, label=""):
    lab = f'<span class="brands-label">{label}</span>' if label else ""
    return f'<div class="brands">{lab}{"".join(brand(n) for n in names)}</div>'
def brand_chips(items):
    return '<div class="brand-chips">' + "".join(f'<span class="brand-chip">{brand(n)}{txt}</span>' for n, txt in items) + '</div>'
