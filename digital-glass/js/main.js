/* DIGITAL GLASS — scripts de la maquette (JavaScript vanilla, chargé en defer).
   Le contenu reste lisible sans JavaScript. */
(function () {
  "use strict";

  var doc = document.documentElement;
  doc.classList.remove("no-js");
  doc.classList.add("js");

  /* ---------- Bandeau de maquette ----------
     Piloté par la variable CSS --maquette (css/styles.css). À 0, le bandeau
     est aussi retiré pour les lecteurs d'écran. */
  var bandeau = document.querySelector(".bandeau-maquette");
  if (bandeau) {
    var maquette = getComputedStyle(doc).getPropertyValue("--maquette").trim();
    if (maquette === "0") bandeau.hidden = true;
  }

  /* ---------- Menu mobile ---------- */
  var menuBouton = document.querySelector(".menu-bouton");
  var nav = document.getElementById("navigation");
  if (menuBouton && nav) {
    var fermerMenu = function (rendreFocus) {
      menuBouton.setAttribute("aria-expanded", "false");
      nav.setAttribute("data-ouvert", "false");
      if (rendreFocus) menuBouton.focus();
    };
    nav.setAttribute("data-ouvert", "false");
    menuBouton.addEventListener("click", function () {
      var ouvert = menuBouton.getAttribute("aria-expanded") === "true";
      menuBouton.setAttribute("aria-expanded", String(!ouvert));
      nav.setAttribute("data-ouvert", String(!ouvert));
      if (!ouvert) {
        var premier = nav.querySelector("a");
        if (premier) premier.focus();
      }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menuBouton.getAttribute("aria-expanded") === "true") fermerMenu(true);
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) fermerMenu(false);
    });
    document.addEventListener("click", function (e) {
      if (menuBouton.getAttribute("aria-expanded") === "true" && !e.target.closest(".entete")) fermerMenu(false);
    });
  }

  /* ---------- Apparition des blocs au défilement ---------- */
  var mouvementReduit = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if ("IntersectionObserver" in window && !mouvementReduit) {
    var cibles = document.querySelectorAll(
      ".entete-section, .porte, .grille > *, .etapes > li, .galerie > li, .avant-apres-duo > figure, .duo__titre, .prestation, .conseils > li, .faq, .contact-grille > *, .appel"
    );
    var observateur = new IntersectionObserver(function (entrees) {
      entrees.forEach(function (entree) {
        if (!entree.isIntersecting) return;
        var el = entree.target;
        el.classList.add("est-visible");
        observateur.unobserve(el);
        // Une fois apparu, l'élément retrouve ses transitions normales (survol)
        setTimeout(function () { el.classList.remove("reveal", "est-visible"); el.style.removeProperty("--delai"); }, 1400);
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.12 });
    cibles.forEach(function (el) {
      var freres = el.parentElement ? Array.prototype.indexOf.call(el.parentElement.children, el) : 0;
      el.style.setProperty("--delai", Math.min(freres, 5) * 0.08 + "s");
      el.classList.add("reveal");
      observateur.observe(el);
    });
  }

  /* ---------- Galerie filtrable ---------- */
  var filtres = document.querySelectorAll(".filtre");
  var items = document.querySelectorAll(".galerie__item");
  var statut = document.getElementById("galerie-statut");
  filtres.forEach(function (bouton) {
    bouton.addEventListener("click", function () {
      var cat = bouton.getAttribute("data-filtre");
      filtres.forEach(function (b) { b.setAttribute("aria-pressed", String(b === bouton)); });
      var n = 0;
      items.forEach(function (item) {
        var visible = cat === "toutes" || item.getAttribute("data-categorie") === cat;
        item.hidden = !visible;
        if (visible) n++;
      });
      if (statut) statut.textContent = n + " visuel" + (n > 1 ? "s" : "") + " affiché" + (n > 1 ? "s" : "") + ".";
    });
  });

  /* ---------- Lightbox (élément <dialog>) ---------- */
  var lightbox = document.getElementById("lightbox");
  if (lightbox && typeof lightbox.showModal === "function") {
    var cible = lightbox.querySelector(".lightbox__visuel");
    var legende = lightbox.querySelector(".lightbox__legende");
    var ouvreurs = Array.prototype.slice.call(document.querySelectorAll(".galerie__ouvrir"));
    var courant = 0;
    var dernierOuvreur = null;

    var visibles = function () {
      return ouvreurs.filter(function (b) { return !b.closest(".galerie__item").hidden; });
    };
    var afficher = function (bouton) {
      var figure = bouton.closest("figure");
      cible.innerHTML = "";
      var copie = figure.querySelector(".visuel").cloneNode(true);
      var img = copie.querySelector("img");
      if (img) { img.sizes = "(min-width: 1024px) 58rem, 100vw"; img.loading = "eager"; }
      cible.appendChild(copie);
      legende.innerHTML = figure.querySelector("figcaption").innerHTML;
      dernierOuvreur = bouton;
    };
    var deplacer = function (pas) {
      var liste = visibles();
      if (!liste.length) return;
      courant = (liste.indexOf(dernierOuvreur) + pas + liste.length) % liste.length;
      afficher(liste[courant]);
    };

    ouvreurs.forEach(function (bouton) {
      bouton.addEventListener("click", function () {
        afficher(bouton);
        lightbox.showModal();
        lightbox.querySelector(".lightbox__fermer").focus();
      });
    });
    lightbox.querySelector(".lightbox__fermer").addEventListener("click", function () { lightbox.close(); });
    lightbox.querySelector(".lightbox__precedent").addEventListener("click", function () { deplacer(-1); });
    lightbox.querySelector(".lightbox__suivant").addEventListener("click", function () { deplacer(1); });
    lightbox.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { e.preventDefault(); deplacer(-1); }
      if (e.key === "ArrowRight") { e.preventDefault(); deplacer(1); }
    });
    lightbox.addEventListener("click", function (e) { if (e.target === lightbox) lightbox.close(); });
    lightbox.addEventListener("close", function () { if (dernierOuvreur) dernierOuvreur.focus(); });
  }

  /* ---------- Formulaire de contact (démonstration, non connecté) ---------- */
  var form = document.getElementById("form-devis");
  if (form) {
    var type = document.getElementById("type");
    var demande = new URLSearchParams(window.location.search).get("demande");
    if (type && demande) {
      var option = type.querySelector('option[value="' + demande.replace(/[^a-z-]/g, "") + '"]');
      if (option) type.value = option.value;
    }
    var confirmation = document.getElementById("confirmation");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      confirmation.innerHTML = "<p><strong>Message de démonstration :</strong> votre demande serait envoyée à DIGITAL GLASS. " +
        "Ce formulaire n'est pas encore connecté, aucune donnée n'a été transmise.</p>";
      confirmation.focus();
      form.reset();
    });
  }
})();
