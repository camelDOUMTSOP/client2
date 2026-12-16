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
