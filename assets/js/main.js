/* 99 Concepts — site interactions (no dependencies) */
(function () {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Header scroll state ---------- */
  var header = document.querySelector(".site-header");
  function onScroll() {
    if (header) header.classList.toggle("is-scrolled", window.scrollY > 24);
  }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  /* ---------- Theme toggle (light / dark) ---------- */
  var root = document.documentElement;
  var themeMeta = document.querySelector('meta[name="theme-color"]');
  function currentTheme() { return root.classList.contains("theme-dark") ? "dark" : "light"; }
  function applyTheme(t) {
    root.classList.remove("theme-light", "theme-dark");
    root.classList.add("theme-" + t);
    if (themeMeta) themeMeta.setAttribute("content", t === "dark" ? "#0a0a0b" : "#f7f7f3");
    document.querySelectorAll(".theme-toggle").forEach(function (b) {
      b.setAttribute("aria-pressed", String(t === "dark"));
      b.setAttribute("aria-label", t === "dark" ? "Switch to light theme" : "Switch to dark theme");
    });
  }
  applyTheme(currentTheme());
  window.requestAnimationFrame(function () { root.classList.add("theme-ready"); });
  document.querySelectorAll(".theme-toggle").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var next = currentTheme() === "dark" ? "light" : "dark";
      applyTheme(next);
      try { window.localStorage.setItem("99c-theme", next); } catch (e) { /* not persisted */ }
    });
  });

  /* ---------- Mobile menu ---------- */
  var toggle = document.querySelector(".menu-toggle");
  var menu = document.getElementById("mobile-menu");
  function setMenu(open) {
    if (!toggle || !menu) return;
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    menu.classList.toggle("is-open", open);
    menu.setAttribute("aria-hidden", String(!open));
    if (open) { menu.removeAttribute("inert"); } else { menu.setAttribute("inert", ""); }
    document.body.style.overflow = open ? "hidden" : "";
  }
  if (toggle && menu) {
    toggle.addEventListener("click", function () {
      setMenu(toggle.getAttribute("aria-expanded") !== "true");
    });
    menu.addEventListener("click", function (e) {
      if (e.target.closest("a")) setMenu(false);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setMenu(false);
        toggle.focus();
      }
    });
    window.addEventListener("resize", function () {
      if (window.innerWidth > 1100) setMenu(false);
    });
  }

  /* ---------- Reveal on scroll ---------- */
  var revealEls = document.querySelectorAll("[data-reveal], .fan");
  if ("IntersectionObserver" in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-in");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("is-in"); });
  }

  /* ---------- Scroll-lit statement (word by word) ---------- */
  var statement = document.querySelector("[data-statement]");
  if (statement) {
    // Wrap text nodes' words in spans, preserving inline elements.
    var words = [];
    (function wrap(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (child) {
        if (child.nodeType === 3) {
          var frag = document.createDocumentFragment();
          child.textContent.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
            var s = document.createElement("span");
            s.className = "w";
            s.textContent = part;
            words.push(s);
            frag.appendChild(s);
          });
          node.replaceChild(frag, child);
        } else if (child.nodeType === 1) {
          wrap(child);
        }
      });
    })(statement);

    if (reduceMotion) {
      statement.classList.add("static");
    } else {
      var ticking = false;
      var light = function () {
        var r = statement.getBoundingClientRect();
        var vh = window.innerHeight;
        // Starts lighting as the sentence enters and is fully lit by the time its last line
        // reaches 70% of the screen height, so it never looks half-finished.
        var progress = (vh * 0.92 - r.top) / (r.height + vh * 0.22);
        progress = Math.max(0, Math.min(1, progress));
        var count = Math.round(progress * words.length);
        for (var i = 0; i < words.length; i++) words[i].classList.toggle("on", i < count);
        ticking = false;
      };
      window.addEventListener("scroll", function () {
        if (!ticking) { window.requestAnimationFrame(light); ticking = true; }
      }, { passive: true });
      light();
    }
  }

  /* ---------- Touch screens: highlight the one card nearest the middle of the screen ---------- */
  // Hover effects never fire on phones, so in each group (rows, steps, service cards) the card
  // closest to the centre of the screen gets the hover look. Only one per group at a time.
  if (window.matchMedia("(hover: none)").matches) {
    var groups = [];
    document.querySelectorAll(".rows, .steps, .svc-grid, .offer-grid").forEach(function (g) {
      var items = g.querySelectorAll(":scope > .row, :scope > .step, :scope > .svc-card, :scope > .offer");
      if (items.length) groups.push(Array.prototype.slice.call(items));
    });
    var activeTick = false;
    var pickActive = function () {
      activeTick = false;
      var mid = window.innerHeight / 2, reach = window.innerHeight * 0.3;
      groups.forEach(function (items) {
        var best = null, bestDist = Infinity;
        items.forEach(function (el) {
          var r = el.getBoundingClientRect();
          var dist = (r.top <= mid && r.bottom >= mid) ? 0 : Math.min(Math.abs(r.top - mid), Math.abs(r.bottom - mid));
          if (dist < bestDist) { bestDist = dist; best = el; }
        });
        items.forEach(function (el) { el.classList.toggle("is-active", el === best && bestDist <= reach); });
      });
    };
    if (groups.length) {
      window.addEventListener("scroll", function () {
        if (!activeTick) { activeTick = true; window.requestAnimationFrame(pickActive); }
      }, { passive: true });
      window.addEventListener("resize", pickActive);
      pickActive();
    }
  }

  /* ---------- Stats count up once when they come into view ---------- */
  var counters = document.querySelectorAll("[data-count]");
  if (counters.length && "IntersectionObserver" in window && !reduceMotion) {
    var countIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        countIO.unobserve(entry.target);
        var el = entry.target, end = parseInt(el.getAttribute("data-count"), 10), start = null, dur = 1100;
        var step = function (ts) {
          if (start === null) start = ts;
          var k = Math.min(1, (ts - start) / dur);
          el.textContent = String(Math.round(end * (1 - Math.pow(1 - k, 3))));
          if (k < 1) window.requestAnimationFrame(step);
        };
        window.requestAnimationFrame(step);
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { countIO.observe(el); });
  }

  /* ---------- Services page: active section in sticky aside ---------- */
  var asideLinks = document.querySelectorAll(".svc-aside a[href^='#']");
  if (asideLinks.length && "IntersectionObserver" in window) {
    var map = {};
    asideLinks.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var so = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting && map[entry.target.id]) {
          asideLinks.forEach(function (a) { a.classList.remove("is-active"); });
          map[entry.target.id].classList.add("is-active");
        }
      });
    }, { rootMargin: "-40% 0px -55% 0px" });
    Object.keys(map).forEach(function (id) {
      var sec = document.getElementById(id);
      if (sec) so.observe(sec);
    });
  }

  /* ---------- Footer year ---------- */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });

  /* ---------- Contact form ---------- */
  var form = document.getElementById("contact-form");
  if (form) {
    var status = form.querySelector(".form-status");
    var EMAIL_RE = /^[^\s@<>()[\]\\,;:"]+@[^\s@<>()[\]\\,;:"]+\.[A-Za-z]{2,}$/;
    var startedAt = Date.now();

    var setError = function (field, msg) {
      var input = form.elements[field];
      var err = form.querySelector('[data-err="' + field + '"]');
      if (!input) return;
      input.setAttribute("aria-invalid", msg ? "true" : "false");
      if (err) err.textContent = msg || "";
    };

    var clean = function (v, max) {
      // Trim, strip control characters, cap length.
      return String(v || "").replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, "").trim().slice(0, max);
    };

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      status.className = "form-status";
      status.textContent = "";

      // Spam traps: honeypot filled, or submitted implausibly fast.
      if (form.elements.company_website.value || Date.now() - startedAt < 2500) {
        status.className = "form-status is-ok";
        status.textContent = "Thanks! We'll be in touch shortly.";
        form.reset();
        return;
      }

      var data = {
        firstName: clean(form.elements.firstName.value, 60),
        lastName: clean(form.elements.lastName.value, 60),
        email: clean(form.elements.email.value, 120),
        phone: clean(form.elements.phone.value, 20),
        message: clean(form.elements.message.value, 2000),
        services: Array.prototype.slice.call(form.querySelectorAll('input[name="services"]:checked'))
          .map(function (i) { return clean(i.value, 40); })
      };

      var ok = true;
      setError("firstName", data.firstName ? "" : "Please enter your first name.");
      setError("lastName", data.lastName ? "" : "Please enter your last name.");
      if (!data.firstName || !data.lastName) ok = false;
      if (!EMAIL_RE.test(data.email)) { setError("email", "Please enter a valid email address."); ok = false; }
      else setError("email", "");
      if (data.phone && !/^[+()\d\s-]{7,20}$/.test(data.phone)) { setError("phone", "Please enter a valid phone number."); ok = false; }
      else setError("phone", "");

      if (!ok) {
        var firstBad = form.querySelector('[aria-invalid="true"]');
        if (firstBad) firstBad.focus();
        return;
      }

      var endpoint = form.getAttribute("data-endpoint");
      var btn = form.querySelector('button[type="submit"]');

      if (endpoint && /^https:\/\//.test(endpoint)) {
        // Optional: POST JSON to a form backend (add its origin to CSP connect-src).
        btn.disabled = true;
        fetch(endpoint, {
          method: "POST",
          headers: { "Content-Type": "application/json", "Accept": "application/json" },
          body: JSON.stringify(data),
          credentials: "omit",
          referrerPolicy: "strict-origin-when-cross-origin"
        }).then(function (res) {
          if (!res.ok) throw new Error("Request failed");
          status.className = "form-status is-ok";
          status.textContent = "Thanks, " + data.firstName + "! Your message is in. We'll reply within one business day.";
          form.reset();
        }).catch(function () {
          status.className = "form-status is-err";
          status.textContent = "Something went wrong sending your message. Please email info@99concepts.in or call +91 98980 20939.";
        }).then(function () { btn.disabled = false; });
        return;
      }

      // Default: open the visitor's email app with a pre-filled message.
      var to = form.getAttribute("data-mailto") || "info@99concepts.in";
      var subject = "New project enquiry from " + data.firstName + " " + data.lastName;
      var body = [
        "Name: " + data.firstName + " " + data.lastName,
        "Email: " + data.email,
        data.phone ? "Phone: " + data.phone : "",
        data.services.length ? "Interested in: " + data.services.join(", ") : "",
        "",
        data.message
      ].filter(function (l, i) { return l !== "" || i === 4; }).join("\n");
      window.location.href = "mailto:" + encodeURIComponent(to).replace("%40", "@") +
        "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
      status.className = "form-status is-ok";
      status.textContent = "Your email app should open with your message ready to send. If it doesn't, write to info@99concepts.in.";
    });

    ["firstName", "lastName", "email", "phone"].forEach(function (f) {
      var el = form.elements[f];
      if (el) el.addEventListener("input", function () { if (el.getAttribute("aria-invalid") === "true") setError(f, ""); });
    });
  }
})();
