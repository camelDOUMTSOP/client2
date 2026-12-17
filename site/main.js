/* ALPHA STARTUP ACADEMY — menu mobile + valeurs de content.json */
(function () {
  var root = document.documentElement;
  root.classList.remove("no-js");

  /* ----- Menu mobile ----- */
  var toggle = document.querySelector(".nav-toggle");
  var panel = document.getElementById("menu");
  if (toggle && panel) {
    var setOpen = function (open) {
      toggle.setAttribute("aria-expanded", String(open));
      panel.classList.toggle("is-open", open);
    };
    toggle.addEventListener("click", function () {
      setOpen(toggle.getAttribute("aria-expanded") !== "true");
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && panel.classList.contains("is-open")) { setOpen(false); toggle.focus(); }
    });
    window.matchMedia("(min-width: 60rem)").addEventListener("change", function () { setOpen(false); });
  }

  /* ----- Mode maquette forcé par l'URL : ?maquette=0 ou ?maquette=1 ----- */
  var param = new URLSearchParams(location.search).get("maquette");
  if (param === "0") root.classList.remove("is-mockup");

  /* ----- Contenu à confirmer ----- */
  function get(obj, path) {
    return path.split(".").reduce(function (o, k) { return o && o[k]; }, obj);
  }

  fetch("content.json", { cache: "no-cache" })
    .then(function (r) { return r.ok ? r.json() : Promise.reject(r.status); })
    .then(function (data) {
      if (data.maquette === false && param !== "1") root.classList.remove("is-mockup");
      if (param === "1") root.classList.add("is-mockup");

      document.querySelectorAll("[data-c]").forEach(function (el) {
        var item = get(data, el.getAttribute("data-c"));
        if (!item) return;
        if (item.valeur) el.textContent = item.valeur;
        el.classList.toggle("tbc", !item.confirme);
      });

      document.querySelectorAll("[data-flag]").forEach(function (el) {
        var item = get(data, el.getAttribute("data-flag"));
        if (item && item.confirme) {
          el.classList.remove("tbc-block");
          el.querySelectorAll(".tbc-note").forEach(function (n) { n.remove(); });
        }
      });

      document.querySelectorAll("[data-flag-text]").forEach(function (el) {
        var item = get(data, el.getAttribute("data-flag-text"));
        if (item) el.classList.toggle("tbc", !item.confirme);
      });

      var c = data.contact || {};
      var digits = function (s) { return String(s || "").replace(/\D/g, ""); };
      document.querySelectorAll("[data-link]").forEach(function (a) {
        var kind = a.getAttribute("data-link");
        var href = null;
        if (kind === "tel" && c.telephone && c.telephone.confirme) {
          href = "tel:+" + digits(c.telephone.valeur);
        } else if (kind === "whatsapp" && c.whatsapp && c.whatsapp.confirme && digits(c.whatsapp.valeur)) {
          var msg = a.getAttribute("data-wa-text") || "Bonjour ALPHA STARTUP ACADEMY,";
          href = "https://wa.me/" + digits(c.whatsapp.valeur) + "?text=" + encodeURIComponent(msg);
          a.target = "_blank"; a.rel = "noopener";
        } else if (kind === "mailto" && c.email && c.email.confirme) {
          var subject = a.getAttribute("data-subject") || "Demande d'information";
          href = "mailto:" + c.email.valeur + "?subject=" + encodeURIComponent(subject);
        }
        if (href) {
          a.href = href;
          a.classList.remove("tbc");
        }
      });
    })
    .catch(function () { /* hors ligne ou ouverture en file:// : les valeurs par défaut du HTML restent affichées */ });
})();

/* ALPHA STARTUP ACADEMY — effets au défilement */
(function () {
  var root = document.documentElement;
  var header = document.querySelector(".site-header");
  var bar = document.querySelector(".ribbon .progress");

  /* En-tête et barre de progression */
  var ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(function () {
      var y = window.scrollY;
      if (header) header.classList.toggle("is-scrolled", y > 8);
      if (bar) {
        var max = document.documentElement.scrollHeight - innerHeight;
        bar.style.transform = "scaleX(" + (max > 0 ? Math.min(y / max, 1) : 0) + ")";
      }
      ticking = false;
    });
  }
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  if (!root.classList.contains("anim") || !("IntersectionObserver" in window)) return;

  /* Apparition progressive des blocs */
  var groups = [
    ".section-head", ".intro > *", ".paths > *", ".feature-card", ".timeline > *", ".bonus",
    ".domains > li", ".coaching", ".warning", ".reasons > li", ".pillars > li", ".products > li",
    ".cats", ".gallery > figure", ".service > *", ".founder > *", ".cta-band", ".pricing > *",
    ".two-col > *", ".facts > li", ".portfolio > figure"
  ];
  var imgs = [".feature-media", ".service-media", ".founder-photo"];
  var targets = [];
  groups.forEach(function (sel) {
    document.querySelectorAll(sel).forEach(function (el) {
      if (el.closest(".hero-content")) return;
      var i = Array.prototype.indexOf.call(el.parentNode.children, el);
      el.style.setProperty("--i", Math.min(i, 6));
      el.classList.add("reveal");
      targets.push(el);
    });
  });
  imgs.forEach(function (sel) {
    document.querySelectorAll(sel).forEach(function (el) { el.classList.add("reveal-img"); });
  });

  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add("is-in");
      io.unobserve(e.target);
    });
  }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });
  targets.forEach(function (el) { io.observe(el); });
  document.querySelectorAll(".reveal-img").forEach(function (el) { if (!el.classList.contains("reveal")) io.observe(el); });

  /* Compteurs (90 jours, 8 domaines, 5 000 FCFA) */
  var fmt = function (n) { return n.toLocaleString("fr-FR"); };
  var cio = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      cio.unobserve(e.target);
      var el = e.target, end = +el.getAttribute("data-count"), t0 = null, dur = 1200;
      function step(t) {
        if (!t0) t0 = t;
        var p = Math.min((t - t0) / dur, 1), eased = 1 - Math.pow(1 - p, 3);
        el.textContent = fmt(Math.round(end * eased));
        if (p < 1) requestAnimationFrame(step); else el.textContent = fmt(end);
      }
      el.textContent = "0";
      requestAnimationFrame(step);
    });
  }, { threshold: 0.6 });
  document.querySelectorAll("[data-count]").forEach(function (el) { cio.observe(el); });
})();
