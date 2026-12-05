/* =========================================================
   TERRASTORY SETTINGS — edit only this block
   ---------------------------------------------------------
   email        : where enquiries go, e.g. "hello@terrastory.in"
   formEndpoint : optional. A Formspree link such as
                  "https://formspree.io/f/abcdwxyz". When set,
                  the enquiry form sends without opening email.
   whatsapp     : optional. Country code + number, digits only,
                  e.g. "919876543210"
   instagram    : optional. Full profile link
   linkedin     : optional. Full page link
   Leave a value as "" and its buttons stay hidden.
   ========================================================= */
const TERRASTORY = {
  email: "work.kavyagrawal@gmail.com",
  formEndpoint: "",
  whatsapp: "",
  instagram: "",
  linkedin: ""
};
/* ========================================================= */

(function () {
  "use strict";
  const C = TERRASTORY;
  const root = document.documentElement;
  root.classList.add("js");
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (s, el) => (el || document).querySelector(s);
  const $$ = (s, el) => Array.from((el || document).querySelectorAll(s));

  /* ---------- Contact links: show only what's set ---------- */
  $$("[data-requires]").forEach((el) => { if (!C[el.dataset.requires]) el.hidden = true; });
  $$("[data-email]").forEach((a) => { if (C.email) { a.href = "mailto:" + C.email; if (a.textContent.trim() === "—") a.textContent = C.email; } });
  $$("[data-instagram]").forEach((a) => { if (C.instagram) { a.href = C.instagram; a.target = "_blank"; } });
  $$("[data-linkedin]").forEach((a) => { if (C.linkedin) { a.href = C.linkedin; a.target = "_blank"; } });
  $$("[data-wa]").forEach((a) => {
    if (!C.whatsapp) return;
    a.href = "https://wa.me/" + C.whatsapp.replace(/\D/g, "") + "?text=" + encodeURIComponent(a.dataset.wa || "Hi Terrastory!");
    a.target = "_blank"; a.rel = "noopener";
  });

  /* ---------- Theme (night map) ---------- */
  const toggle = $(".theme-toggle");
  const systemDark = window.matchMedia("(prefers-color-scheme: dark)");
  const isDark = () => (root.dataset.theme ? root.dataset.theme === "dark" : systemDark.matches);
  const labelTheme = () => {
    if (!toggle) return;
    const dark = isDark();
    toggle.setAttribute("aria-label", dark ? "Switch to day map" : "Switch to night map");
    toggle.title = dark ? "Day map" : "Night map";
  };
  if (toggle) {
    toggle.addEventListener("click", () => {
      root.dataset.theme = isDark() ? "light" : "dark";
      try { localStorage.setItem("ts-theme", root.dataset.theme); } catch (e) {}
      labelTheme();
    });
    labelTheme();
  }

  /* ---------- Mobile menu ---------- */
  const menuBtn = $(".menu-toggle");
  const nav = $("#site-nav");
  if (menuBtn && nav) {
    const close = () => { nav.classList.remove("is-open"); menuBtn.setAttribute("aria-expanded", "false"); menuBtn.setAttribute("aria-label", "Open menu"); };
    menuBtn.addEventListener("click", () => {
      const open = !nav.classList.contains("is-open");
      nav.classList.toggle("is-open", open);
      menuBtn.setAttribute("aria-expanded", String(open));
      menuBtn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    });
    nav.addEventListener("click", (e) => { if (e.target.closest("a")) close(); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape" && nav.classList.contains("is-open")) { close(); menuBtn.focus(); } });
  }

  /* ---------- "Who it's for" dropdown ---------- */
  $$(".has-sub").forEach((li) => {
    const btn = $(".sub-toggle", li);
    const set = (open) => { li.classList.toggle("is-open", open); btn.setAttribute("aria-expanded", String(open)); };
    const desktop = window.matchMedia("(min-width: 960px) and (hover: hover)");
    let hoverOpenedAt = 0;
    btn.addEventListener("click", (e) => {
      e.stopPropagation();
      if (Date.now() - hoverOpenedAt < 500) return;
      set(!li.classList.contains("is-open"));
    });
    li.addEventListener("mouseenter", () => { if (desktop.matches && !li.classList.contains("is-open")) { hoverOpenedAt = Date.now(); set(true); } });
    let closeTimer;
    li.addEventListener("mouseleave", () => { if (desktop.matches) closeTimer = setTimeout(() => set(false), 220); });
    li.addEventListener("mouseenter", () => clearTimeout(closeTimer));
    document.addEventListener("click", (e) => { if (!li.contains(e.target)) set(false); });
    li.addEventListener("keydown", (e) => { if (e.key === "Escape") { set(false); btn.focus(); } });
    li.addEventListener("focusout", (e) => { if (desktop.matches && !li.contains(e.relatedTarget)) set(false); });
  });

  /* ---------- Header border on scroll ---------- */
  const header = $(".site-header");
  if (header) {
    const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 8);
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ---------- Hero coordinates type in ---------- */
  const coord = $("[data-type]");
  if (coord && !reduceMotion) {
    const text = coord.textContent.trim();
    coord.setAttribute("aria-label", text);
    coord.textContent = "";
    coord.classList.add("is-typing");
    let i = 0;
    const tick = () => {
      coord.textContent = text.slice(0, ++i);
      if (i < text.length) setTimeout(tick, 55 + Math.random() * 40);
      else setTimeout(() => coord.classList.remove("is-typing"), 1400);
    };
    setTimeout(tick, 450);
  }

  /* ---------- Layer stack reveal ---------- */
  const targets = $$(".layer-stack, .reveal");
  if ("IntersectionObserver" in window && !reduceMotion) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("is-in"); io.unobserve(en.target); } });
    }, { threshold: 0.25, rootMargin: "0px 0px -8% 0px" });
    targets.forEach((t) => io.observe(t));
  } else {
    targets.forEach((t) => t.classList.add("is-in"));
  }

  /* ---------- Service details: open the one in the link ---------- */
  const openFromHash = () => {
    const id = decodeURIComponent(location.hash.slice(1));
    if (!id) return;
    const el = document.getElementById(id);
    if (el && el.tagName === "DETAILS") {
      el.open = true;
      el.classList.add("is-target");
      setTimeout(() => el.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "start" }), 60);
    }
  };
  openFromHash();
  window.addEventListener("hashchange", openFromHash);

  /* ---------- Price filter on audience pages ---------- */
  const list = $("[data-filterable]");
  const priceChips = $$(".filter-bar [data-band]");
  if (list && priceChips.length) {
    const empty = list.parentElement.querySelector(".empty-note");
    priceChips.forEach((chip) => chip.addEventListener("click", () => {
      priceChips.forEach((c) => { c.classList.toggle("is-on", c === chip); c.setAttribute("aria-pressed", String(c === chip)); });
      const band = chip.dataset.band;
      let shown = 0;
      $$(".svc", list).forEach((s) => {
        let ok = true;
        if (band !== "all") {
          const [lo, hi] = band.split("-").map(Number);
          const p = Number(s.dataset.price);
          ok = p >= lo && p <= hi;
        }
        s.hidden = !ok;
        if (ok) shown++;
      });
      if (empty) empty.hidden = shown > 0;
    }));
  }

  /* ---------- All services: search + audience filter ---------- */
  const search = $("#cat-search");
  if (search) {
    const rows = $$(".cat-row");
    const groups = $$(".cat-group");
    const audChips = $$(".catalog-tools [data-aud]");
    const count = $(".cat-count");
    const empty = $(".empty-note");
    let aud = "all";
    const run = () => {
      const words = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
      let shown = 0;
      rows.forEach((r) => {
        const ok = (aud === "all" || r.dataset.aud === aud) && words.every((w) => r.dataset.text.includes(w));
        r.hidden = !ok;
        if (ok) shown++;
      });
      groups.forEach((g) => { g.hidden = !$$(".cat-row", g).some((r) => !r.hidden); });
      count.textContent = shown === rows.length ? rows.length + " map types" : shown + " of " + rows.length + " map types";
      empty.hidden = shown > 0;
    };
    audChips.forEach((chip) => chip.addEventListener("click", () => {
      aud = chip.dataset.aud;
      audChips.forEach((c) => { c.classList.toggle("is-on", c === chip); c.setAttribute("aria-pressed", String(c === chip)); });
      run();
    }));
    search.addEventListener("input", run);
    const q = new URLSearchParams(location.search).get("q");
    if (q) search.value = q;
    run();
  }

  /* ---------- Visitor type chooser ---------- */
  const dlg = $("#chooser");
  if (dlg) {
    const KEY = "ts-audience";
    const get = () => { try { return JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) { return null; } };
    const save = (v) => { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) {} };
    const open = () => { if (typeof dlg.showModal === "function") dlg.showModal(); else dlg.setAttribute("open", ""); };
    const close = () => { if (typeof dlg.close === "function") dlg.close(); else dlg.removeAttribute("open"); };

    // remember the audience page a visitor lands on
    const here = $("[data-audience-page]");
    if (here) save({ id: here.dataset.audiencePage, name: here.dataset.audienceName, page: location.pathname.split("/").pop() });

    const cur = get();
    const pill = $(".viewing");
    if (pill && cur && cur.name) { pill.hidden = false; $(".viewing-name", pill).textContent = cur.name; }
    const wb = $(".welcome-back");
    if (wb && cur && cur.page) { wb.hidden = false; const l = $(".welcome-link", wb); l.href = cur.page; l.textContent = cur.name; }

    $$("[data-pick]", dlg).forEach((a) => a.addEventListener("click", () => {
      const id = a.dataset.pick;
      if (id === "all" || id === "other") save({ id });
      else save({ id, name: $(".pick-name", a).textContent, page: a.getAttribute("href") });
    }));
    $$("[data-chooser-open]").forEach((b) => b.addEventListener("click", open));
    $$("[data-chooser-close]").forEach((b) => b.addEventListener("click", () => { if (!get()) save({ id: "skipped" }); close(); }));
    dlg.addEventListener("click", (e) => { if (e.target === dlg) { if (!get()) save({ id: "skipped" }); close(); } });
    dlg.addEventListener("cancel", () => { if (!get()) save({ id: "skipped" }); });

    // first visit to the home page: ask who they are
    const isHome = !!$("#who") && !!$(".hero");
    if (isHome && !cur && !/bot|crawl|spider|lighthouse/i.test(navigator.userAgent)) setTimeout(open, 350);
  }

  /* ---------- Enquiry form ---------- */
  const form = $("#enquiry");
  if (form) {
    const params = new URLSearchParams(location.search);
    const svcSel = $("#f-svc");
    const audSel = $("#f-aud");
    const svc = params.get("service");
    const forAud = params.get("for");
    if (svc && svcSel.querySelector('option[value="' + CSS.escape(svc) + '"]')) {
      svcSel.value = svc;
      audSel.value = svcSel.selectedOptions[0].dataset.aud || "";
    } else if (forAud) {
      audSel.value = forAud;
    }
    svcSel.addEventListener("change", () => {
      const o = svcSel.selectedOptions[0];
      if (o && o.dataset.aud) audSel.value = o.dataset.aud;
    });

    const err = $(".form-error", form);
    const done = $("#enquiry-done");
    const doneText = $("#done-text");
    const label = (sel) => (sel.value ? sel.selectedOptions[0].textContent : "");

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      err.hidden = true;
      const missing = $$("[required]", form).filter((f) => !f.value.trim());
      if (missing.length) {
        err.textContent = "Please fill in your name, how to reach you, and what the map is for.";
        err.hidden = false;
        missing[0].focus();
        return;
      }
      const d = new FormData(form);
      const lines = [
        "Name: " + d.get("name"),
        "Contact: " + d.get("contact"),
        "I am: " + (label(audSel) || "-"),
        "Service: " + (label(svcSel) || "Not sure / custom request"),
        "Place: " + (d.get("place") || "-"),
        "Needed by: " + (d.get("deadline") || "-"),
        "Budget: " + (d.get("budget") || "-"),
        "",
        String(d.get("details"))
      ];
      const subject = "Enquiry: " + (label(svcSel) || "Custom map request");

      const finish = (msg) => {
        form.hidden = true;
        done.hidden = false;
        doneText.textContent = msg;
        done.focus();
      };

      if (C.formEndpoint) {
        try {
          d.append("_subject", subject);
          const res = await fetch(C.formEndpoint, { method: "POST", body: d, headers: { Accept: "application/json" } });
          if (!res.ok) throw new Error();
          finish("Thank you. Your enquiry has been sent, and we'll reply within one working day.");
        } catch (x) {
          err.textContent = "Your enquiry couldn't be sent. Please check your connection and try again.";
          err.hidden = false;
        }
        return;
      }
      if (C.email) {
        location.href = "mailto:" + C.email + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines.join("\n"));
        finish("Your email app should now open with your enquiry filled in. Press send there, and we'll reply within one working day.");
        return;
      }
      err.textContent = "Online enquiries are opening shortly. Please check back soon.";
      err.hidden = false;
    });
  }
})();
