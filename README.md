# 99 Concepts — Website Redesign

A ground-up redesign of [99concepts.in](https://www.99concepts.in/): dark canvas, signal-yellow accent,
condensed display type, and bold motion inspired by modern agency sites.

Plain static HTML/CSS/JS. No framework, no build step, no dependencies. Upload the folder to any web host.

## Pages

| URL | File | Contents |
| --- | --- | --- |
| `/` | `index.html` | Hero with fanned service cards, marquee ribbons, who we are, services, why work with us, benefits, process, clients, CTA |
| `/services/` | `services/index.html` | All 17 services grouped into Digital Marketing, Websites & Web Apps, and Branding, with a sticky section nav |
| `/about/` | `about/index.html` | Story, values (fresh thinking, clear communication, real results), team, results, clients |
| `/contact/` | `contact/index.html` | Contact cards (email, phone, WhatsApp, address) and a validated enquiry form |
| `404` | `404.html` | Branded not-found page |

## Design system

- **Themes:** light (default) and dark. Visitors switch with the sun/moon button in the header, and their choice is remembered.
  `assets/js/boot.js` applies the saved theme before the page draws, so there's no flash. To make dark the default, change
  `var theme = "light"` to `"dark"` in that file.
- **Colours (dark):** `#0a0a0b` background, `#ffd60a` yellow accent, plus violet, pink, teal and blue for service colour-coding. All colours are CSS variables at the top of `assets/css/style.css`; the light theme overrides them under `html.theme-light`. On light backgrounds, yellow accent words get a yellow highlighter stroke instead of yellow text, so they stay readable.
- **Type:** Anton (display), Instrument Sans (body), Instrument Serif italic (accent words), loaded from Google Fonts.
- **Motion:** scroll reveals, a word-by-word lit statement, marquees, hover lifts. All motion is disabled for visitors with *reduce motion* turned on.

## Deploying

1. Upload everything in this folder to the site's web root (`public_html` on Hostinger or cPanel).
2. `.htaccess` adds HTTPS/www redirects, security headers, caching, compression, the 404 page,
   and 301 redirects from the old WordPress URLs (`/what-we-do/` and `/about-us/`).
3. Links are relative, so the site works at a domain root or in a subfolder. Preview it locally with
   `python3 -m http.server 8000`, then open http://localhost:8000.

### GitHub Pages

The site works as a GitHub Pages project site at `https://exceptionalappstudios-ship-it.github.io/99-concepts/`.
In the repo, open **Settings → Pages**. Under **Build and deployment**, choose **Deploy from a branch**, then
pick the branch this site lives on and the `/ (root)` folder. `.nojekyll` makes Pages serve the files as they are.
`404.html` uses absolute `/99-concepts/` paths. If the site moves to its own domain, change them to `/`.

## Contact form

By default, **Send message** validates the form and opens the visitor's email app with the enquiry pre-filled to
`info@99concepts.in`. This works with no backend. To have messages arrive directly instead:

1. Create an endpoint with a form service (Formspree, Basin, or a Hostinger PHP mailer).
2. Add `data-endpoint="https://your-endpoint"` to `<form id="contact-form">` in `contact/index.html`.
3. Add that origin to `connect-src` in the Content-Security-Policy, both in the `<meta>` tag of each page and in `.htaccess`.

## Content to add before launch

The current site has no case studies, testimonials, team photos or verified stats, so none were invented.
Sections are ready to add them when real material is available:
- Case studies or portfolio (project images, client, result). Until then, the hero's "Explore Our Work" button scrolls to the client logos on the home page
- Client testimonials with names
- Team photos and names (the current About page uses stock placeholders)
- Real numbers (projects delivered, years in business) for the stats row
