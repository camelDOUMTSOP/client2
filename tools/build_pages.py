#!/usr/bin/env python3
"""Génère les pages HTML statiques de site/ (en-tête et pied de page communs)."""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "site"

NAV = [
    ("index.html", "Accueil"),
    ("formation.html", "Formation"),
    ("services.html", "Services"),
    ("vente.html", "Vente"),
    ("a-propos.html", "À propos"),
]

WARN_ICON = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0Z"/><path d="M12 9v4"/><path d="M12 17h.01"/></svg>'
WA_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.7.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>'


def header(current):
    items = "\n".join(
        f'          <li><a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a></li>'
        for href, label in NAV
    )
    cta_current = ' aria-current="page"' if current == "contact.html" else ""
    return f'''  <a class="skip" href="#contenu">Aller au contenu</a>
  <div class="mockbar" role="note">Maquette de proposition : les éléments encadrés en rouge sont à confirmer par le client.</div>
  <header class="site-header">
    <div class="ribbon" aria-hidden="true"></div>
    <nav class="nav wrap" aria-label="Navigation principale">
      <a class="brand" href="index.html">
        <img src="assets/logo.png" alt="" width="44" height="44">
        <span>ALPHA STARTUP<br>ACADEMY<small>Pala · Tchad</small></span>
      </a>
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="menu">
        <span class="bars" aria-hidden="true"></span> Menu
      </button>
      <div class="menu-panel" id="menu">
        <ul class="menu">
{items}
        </ul>
        <a class="btn btn--primary" href="contact.html"{cta_current}>Contact</a>
      </div>
    </nav>
  </header>
'''


FOOTER = f'''  <footer class="site-footer on-dark">
    <div class="wrap">
      <div class="footer-grid">
        <div>
          <h2>ALPHA STARTUP ACADEMY</h2>
          <p>Centre de formation entrepreneuriale et digitale à Pala, Tchad.<br>Former les compétences. Développer les ambitions. Accélérer les résultats.</p>
        </div>
        <div>
          <h2>Pages</h2>
          <ul>
            <li><a href="formation.html">Formation 90 jours</a></li>
            <li><a href="services.html">Services</a></li>
            <li><a href="vente.html">Produits numériques</a></li>
            <li><a href="a-propos.html">À propos</a></li>
          </ul>
        </div>
        <div>
          <h2>Contact</h2>
          <ul>
            <li><span data-c="contact.adresse">Pala, Tchad</span></li>
            <li><span class="tbc" data-c="contact.telephone">[Numéro de téléphone]</span></li>
            <li><span class="tbc" data-c="contact.email">[Adresse e-mail]</span></li>
            <li><a href="contact.html">Toutes les coordonnées</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-base">
        <span>© 2026 ALPHA STARTUP ACADEMY</span>
        <span>Maquette de proposition, version de travail</span>
      </div>
    </div>
  </footer>
  <script src="main.js" defer></script>
'''


def page(filename, title, description, body):
    html = f'''<!DOCTYPE html>
<html lang="fr" class="no-js is-mockup">
<head>
  <meta charset="utf-8">
  <script>document.documentElement.classList.remove("no-js")</script>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#0b1f4b">
  <link rel="icon" href="assets/logo.png">
  <link rel="preload" href="assets/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
{header(filename)}  <main id="contenu">
{body}
  </main>
{FOOTER}</body>
</html>
'''
    (OUT / filename).write_text(html, encoding="utf-8")


def wa_button(text, label="Écrire sur WhatsApp"):
    return (f'<a class="btn btn--whatsapp tbc" data-link="whatsapp" data-wa-text="{text}" '
            f'href="contact.html#coordonnees">{WA_ICON} {label}</a>')


CTA_BAND = '''    <section class="section">
      <div class="wrap">
        <div class="cta-band on-dark">
          <div>
            <h2>Une question sur la formation ou un service ?</h2>
            <p>Écrivez-nous ou passez au centre à Pala : nous vous orientons vers la bonne offre.</p>
          </div>
          <div class="btn-row">
            <a class="btn btn--primary" href="contact.html">Nous contacter</a>
          </div>
        </div>
      </div>
    </section>'''

# ------------------------------------------------------------------ ACCUEIL
page("index.html",
     "ALPHA STARTUP ACADEMY | Formation entrepreneuriale et digitale à Pala",
     "Centre de formation entrepreneuriale et digitale à Pala (Tchad) : programme de 90 jours, services de design et bureautique, produits numériques.",
     f'''    <section class="hero on-dark">
      <div class="wrap hero-grid">
        <div>
          <div class="hero-logo">
            <img src="assets/logo.png" alt="Logo ALPHA STARTUP ACADEMY" width="72" height="72">
            <p>ALPHA STARTUP ACADEMY<span>Centre de formation entrepreneuriale et digitale · Pala, Tchad</span></p>
          </div>
          <h1 class="visually-hidden">ALPHA STARTUP ACADEMY, centre de formation entrepreneuriale et digitale à Pala</h1>
          <ul class="slogan" aria-label="Notre devise">
            <li>Former les compétences.</li>
            <li>Développer les ambitions.</li>
            <li>Accélérer les résultats.</li>
          </ul>
          <div class="btn-row">
            <a class="btn btn--primary" href="contact.html">Contact</a>
            <a class="btn btn--ghost" href="formation.html">Voir le programme 90 jours</a>
          </div>
        </div>
        <div class="photo-slot" role="img" aria-label="Emplacement photo : séance de formation au centre">
          <div><strong>Photo client à fournir</strong><span>Séance de formation au centre, apprenants au travail sur ordinateur (format 4:3).</span></div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <span class="eyebrow">Nos trois pôles</span>
        <h2>Par où commencer ?</h2>
        <p class="lead">Se former, confier un travail ou acheter un produit numérique : choisissez le pôle qui correspond à votre besoin.</p>
        <div class="paths">
          <a class="path" href="formation.html">
            <span class="num">01 · FORMATION</span>
            <h3>Programme entrepreneurial de 90 jours</h3>
            <p>Un parcours conçu pour acquérir les bases du business, des intelligences artificielles et des compétences digitales.</p>
            <span class="go">Découvrir le programme →</span>
          </a>
          <a class="path" href="services.html">
            <span class="num">02 · SERVICES</span>
            <h3>Design, bureautique et pages pro</h3>
            <p>Logos, flyers, cartes de visite, secrétariat bureautique et création de pages Facebook professionnelles.</p>
            <span class="go">Voir les services →</span>
          </a>
          <a class="path" href="vente.html">
            <span class="num">03 · VENTE</span>
            <h3>Produits numériques</h3>
            <p>E-books, formations en ligne, programmes digitaux et outils professionnels pour avancer à votre rythme.</p>
            <span class="go">Parcourir la boutique →</span>
          </a>
        </div>
      </div>
    </section>

    <section class="section section--tint">
      <div class="wrap two-col">
        <div>
          <span class="eyebrow">Le programme phare</span>
          <h2>90 jours, trois étapes</h2>
          <p>Le programme suit une progression simple : poser les bases de l'entrepreneuriat, apprendre à utiliser les intelligences artificielles, puis mettre ces compétences au service d'une activité.</p>
          <a class="btn btn--ghost" href="formation.html">Détail du programme</a>
        </div>
        <ol class="reasons" aria-label="Étapes du programme">
          <li><div><strong>Mois 1 · Mentalité &amp; Business</strong><p>Posture entrepreneuriale, idée, modèle économique.</p></div></li>
          <li><div><strong>Mois 2 · Intelligences artificielles</strong><p>Outils d'IA pour écrire, créer et s'organiser.</p></div></li>
          <li><div><strong>Mois 3 · Digital skills &amp; monétisation</strong><p>Présence en ligne, produits numériques, vente.</p></div></li>
        </ol>
      </div>
    </section>

{CTA_BAND}''')

# ------------------------------------------------------------------ FORMATION
DOMAINES = [
    ("Entrepreneuriat & mentalité business", "Passer de l'idée au projet : posture, organisation, modèle économique."),
    ("Intelligence artificielle appliquée", "Utiliser les assistants IA pour rédiger, analyser et gagner du temps."),
    ("Marketing digital & réseaux sociaux", "Construire une présence en ligne et communiquer auprès de sa clientèle."),
    ("Design graphique", "Réaliser des visuels simples et cohérents avec des outils accessibles."),
    ("Création de contenu", "Produire des textes, visuels et vidéos courtes pour ses réseaux."),
    ("E-commerce & vente en ligne", "Présenter une offre, recevoir des commandes, encaisser par paiement mobile."),
    ("Bureautique & outils professionnels", "Traitement de texte, tableur, présentations et outils collaboratifs."),
    ("Trading & crypto-monnaies (introduction)", "Comprendre les notions de base et les risques. Introduction pédagogique uniquement."),
]
dom_items = "\n".join(
    f'          <li><span class="idx">{i:02d}</span><strong>{t}</strong><p>{d}</p></li>'
    for i, (t, d) in enumerate(DOMAINES, 1)
)

MONTHS = [
    ("Mois 1", "J1", "J30", "Mentalité &amp; Business",
     ["Adopter une posture entrepreneuriale", "Identifier une idée ou une opportunité locale",
      "Construire un modèle économique simple", "S'organiser : objectifs, budget, temps",
      "Présenter son projet avec clarté"]),
    ("Mois 2", "J31", "J60", "Maîtriser les intelligences artificielles",
     ["Comprendre ce que font (et ne font pas) les IA", "Rédiger des consignes efficaces (prompts)",
      "Créer textes, visuels et supports avec l'IA", "Automatiser des tâches répétitives",
      "Utiliser l'IA de façon responsable"]),
    ("Mois 3", "J61", "J90", "Digital skills &amp; monétisation",
     ["Créer et animer une page professionnelle", "Concevoir ses supports de communication",
      "Créer un produit ou service numérique", "Vendre en ligne et encaisser par paiement mobile",
      "Bâtir son plan d'action pour la suite"]),
]
months_html = "\n".join(
    f'''          <article class="month">
            <div class="days"><span>{a}</span><span>→</span><span>{b}</span></div>
            <span class="label">{m}</span>
            <h3>{t}</h3>
            <ul>
{chr(10).join(f"              <li>{x}</li>" for x in items)}
            </ul>
          </article>'''
    for m, a, b, t, items in MONTHS
)

page("formation.html",
     "Formation 90 jours | ALPHA STARTUP ACADEMY",
     "Programme de 90 jours : mentalité et business, intelligences artificielles, compétences digitales et monétisation. Pala, Tchad.",
     f'''    <section class="page-head on-dark">
      <div class="wrap">
        <span class="eyebrow">Formation</span>
        <h1>Programme entrepreneurial de 90 jours</h1>
        <p>Un parcours conçu pour vous aider à structurer un projet, maîtriser les outils d'intelligence artificielle et développer des compétences digitales utiles à une activité.</p>
      </div>
    </section>

    <section class="section" aria-labelledby="prog">
      <div class="wrap">
        <span class="eyebrow">Le déroulé</span>
        <h2 id="prog">Trois mois, trois étapes</h2>
        <p class="lead">Chaque mois s'appuie sur le précédent, avec des exercices pratiques sur votre propre projet.</p>
        <div class="timeline">
{months_html}
        </div>
      </div>
    </section>

    <section class="section section--tint" aria-labelledby="dom">
      <div class="wrap tbc-block" data-flag="contenu.domaines">
        <span class="tbc-note">Liste à confirmer</span><br>
        <span class="eyebrow">Ce que vous travaillez</span>
        <h2 id="dom">8 domaines d'expertise</h2>
        <ul class="grid-list grid-list--4">
{dom_items}
        </ul>
        <div class="warning" role="note">
          {WARN_ICON}
          <p><strong>Avertissement sur le trading et les crypto-monnaies.</strong> Ce module est une introduction pédagogique : il ne constitue ni un conseil en investissement ni une promesse de gain. Ces marchés sont très volatils et peuvent entraîner la perte totale des sommes engagées. N'investissez jamais d'argent dont vous avez besoin.</p>
        </div>
      </div>
    </section>

    <section class="section" id="tarif" aria-labelledby="tarif-titre">
      <div class="wrap pricing">
        <div>
          <span class="eyebrow">Tarif</span>
          <h2 id="tarif-titre">Frais de formation</h2>
          <p>Les frais comprennent une inscription unique puis une mensualité pour chacun des trois mois du programme.</p>
          <p class="muted">Pour réserver votre place, contactez-nous : nous vous indiquerons les dates de la prochaine session et les modalités de paiement.</p>
        </div>
        <div class="price-table">
          <dl>
            <div class="price-row"><dt>Inscription</dt><dd data-c="tarif.inscription">5 000 FCFA</dd></div>
            <div class="price-row"><dt>Mensualité (× 3 mois)</dt><dd data-c="tarif.mensualite">25 000 FCFA</dd></div>
            <div class="price-row price-row--total"><dt>Total sur 3 mois</dt><dd class="tbc" data-c="tarif.total">70 000 ou 80 000 FCFA</dd></div>
          </dl>
          <a class="btn btn--primary" href="contact.html#inscription">S'inscrire à la prochaine session</a>
          <p class="fine">Dates des sessions et moyens de paiement communiqués à l'inscription.</p>
        </div>
      </div>
    </section>''')

# ------------------------------------------------------------------ SERVICES
page("services.html",
     "Services | ALPHA STARTUP ACADEMY",
     "Création de logos, flyers, bannières, cartes de visite, branding, secrétariat bureautique et pages Facebook professionnelles à Pala.",
     f'''    <section class="page-head on-dark">
      <div class="wrap">
        <span class="eyebrow">Services</span>
        <h1>Nous réalisons pour vous</h1>
        <p>En plus de la formation, l'équipe met ses compétences au service des entreprises, associations et porteurs de projet.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <article class="service">
          <div>
            <span class="tag">01 · Design graphique</span>
            <h2>Identité visuelle et supports</h2>
            <p>Des visuels cohérents pour être reconnu et inspirer confiance, sur papier comme en ligne.</p>
          </div>
          <div>
            <ul class="chips">
              <li>Logos</li><li>Flyers</li><li>Bannières</li><li>Cartes de visite</li><li>Branding</li><li>Supports digitaux</li>
            </ul>
            <div class="photo-slot photo-slot--light" role="img" aria-label="Emplacement photo : exemples de réalisations graphiques">
              <div><strong>Réalisations à fournir</strong><span>Exemples de logos, flyers ou cartes de visite réalisés pour des clients (avec leur accord).</span></div>
            </div>
          </div>
        </article>

        <article class="service">
          <div>
            <span class="tag">02 · Bureautique</span>
            <h2>Secrétariat bureautique</h2>
            <p>Saisie, mise en forme et impression de vos documents, avec soin et dans les délais convenus.</p>
          </div>
          <div>
            <ul class="chips">
              <li>Saisie de documents</li><li>Mise en page</li><li>CV et lettres</li><li>Tableaux</li><li>Impression</li>
            </ul>
            <p class="muted">La liste exacte des prestations et les tarifs sont communiqués sur demande.</p>
          </div>
        </article>

        <article class="service">
          <div>
            <span class="tag">03 · Présence en ligne</span>
            <h2>Pages Facebook professionnelles</h2>
            <p>Une page claire et complète pour présenter votre activité et être contacté facilement.</p>
          </div>
          <div>
            <ul class="chips">
              <li>Création de la page</li><li>Photo de profil et couverture</li><li>Description et coordonnées</li><li>Premières publications</li>
            </ul>
            <div class="btn-row">
              <a class="btn btn--primary" href="contact.html">Demander un devis</a>
              {wa_button("Bonjour, je souhaite un devis pour un service.")}
            </div>
          </div>
        </article>
      </div>
    </section>

{CTA_BAND}''')

# ------------------------------------------------------------------ VENTE
PRODUCTS = [
    ("E-book", "Titre de l'e-book à venir", "Guide pratique au format PDF.", "cover"),
    ("E-book", "Titre de l'e-book à venir", "Guide pratique au format PDF.", "cover cover--alt"),
    ("Formation en ligne", "Titre de la formation à venir", "Vidéos à suivre à votre rythme.", "cover cover--gold"),
    ("Programme digital", "Titre du programme à venir", "Parcours guidé en plusieurs étapes.", "cover"),
    ("Outil professionnel", "Titre de l'outil à venir", "Modèles et documents prêts à l'emploi.", "cover cover--alt"),
    ("Produit numérique", "Titre du produit à venir", "Ressource téléchargeable.", "cover cover--gold"),
    ("E-book", "Emplacement libre", "Ajoutez la couverture d'un livre.", "cover cover--light"),
    ("E-book", "Emplacement libre", "Ajoutez la couverture d'un livre.", "cover cover--light"),
]
prod_html = "\n".join(
    f'''          <li class="product">
            <div class="{cls}" role="img" aria-label="Couverture à fournir : {kind}">
              <span class="kind">{kind}</span>
              <span class="title">{title}</span>
              <span class="brandmark">ALPHA STARTUP ACADEMY</span>
            </div>
            <h3>{title}</h3>
            <p>{desc}</p>
            <span class="price">Prix à confirmer</span>
          </li>'''
    for kind, title, desc, cls in PRODUCTS
)
page("vente.html",
     "Produits numériques | ALPHA STARTUP ACADEMY",
     "E-books, formations en ligne, programmes digitaux, outils professionnels et produits numériques proposés par ALPHA STARTUP ACADEMY.",
     f'''    <section class="page-head on-dark">
      <div class="wrap">
        <span class="eyebrow">Vente</span>
        <h1>Produits numériques</h1>
        <p>Des ressources pour continuer à apprendre et à travailler à votre rythme, après la formation ou en complément.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap tbc-block" data-flag="contenu.prix_produits">
        <span class="tbc-note">Titres, couvertures et prix à fournir</span>
        <h2 class="visually-hidden">Catalogue</h2>
        <ul class="cats" aria-label="Catégories">
          <li>E-books</li><li>Formations en ligne</li><li>Programmes digitaux</li><li>Outils professionnels</li><li>Produits numériques</li>
        </ul>
        <ul class="products">
{prod_html}
        </ul>
      </div>
    </section>

    <section class="section section--tint">
      <div class="wrap two-col">
        <div>
          <h2>Comment commander ?</h2>
          <p>Contactez-nous en indiquant le produit souhaité. Nous vous confirmons le prix, le moyen de paiement et la façon dont vous recevez le fichier.</p>
        </div>
        <div class="btn-row" style="align-self:center">
          <a class="btn btn--primary" href="contact.html">Commander un produit</a>
          {wa_button("Bonjour, je souhaite commander un produit numérique.")}
        </div>
      </div>
    </section>''')

# ------------------------------------------------------------------ À PROPOS
REASONS = [
    ("Un parcours structuré", "Un programme de 90 jours organisé en trois étapes claires, du projet à la mise en pratique."),
    ("De la pratique avant tout", "Des exercices appliqués à votre propre idée ou activité, pas seulement de la théorie."),
    ("Des outils actuels", "Intelligences artificielles, réseaux sociaux, design et bureautique : les outils utilisés aujourd'hui."),
    ("Un accompagnement de proximité", "Un centre à Pala, des formateurs disponibles et des groupes à taille humaine."),
    ("Formation, services et produits au même endroit", "Apprendre, faire réaliser un travail ou acheter une ressource, sans changer d'interlocuteur."),
]
reasons_html = "\n".join(f"          <li><div><strong>{t}</strong><p>{d}</p></div></li>" for t, d in REASONS)
page("a-propos.html",
     "À propos | ALPHA STARTUP ACADEMY",
     "Mission et vision d'ALPHA STARTUP ACADEMY, centre de formation entrepreneuriale et digitale à Pala (Tchad).",
     f'''    <section class="page-head on-dark">
      <div class="wrap">
        <span class="eyebrow">À propos</span>
        <h1>Un centre pour entreprendre à l'ère du digital</h1>
        <p>ALPHA STARTUP ACADEMY est un centre de formation entrepreneuriale et digitale basé à Pala, au Tchad.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap two-col">
        <div>
          <span class="eyebrow">Mission</span>
          <h2>Rendre les compétences utiles accessibles</h2>
          <p>Notre mission est de transmettre aux jeunes, aux porteurs de projet et aux professionnels des compétences concrètes en entrepreneuriat, en intelligence artificielle et en outils digitaux, pour qu'ils puissent lancer ou développer une activité.</p>
          <span class="eyebrow" style="margin-top:var(--s-5)">Vision</span>
          <h2>Une génération d'entrepreneurs équipés</h2>
          <p>Nous voulons contribuer à faire de Pala et de sa région un lieu où l'on crée des activités, en s'appuyant sur les outils numériques d'aujourd'hui.</p>
        </div>
        <div class="photo-slot" role="img" aria-label="Emplacement photo : l'équipe ou les locaux du centre">
          <div><strong>Photo client à fournir</strong><span>L'équipe de formateurs ou la façade du centre à Pala (format 4:3).</span></div>
        </div>
      </div>
    </section>

    <section class="section section--tint" aria-labelledby="pourquoi">
      <div class="wrap">
        <span class="eyebrow">Nos engagements</span>
        <h2 id="pourquoi">Pourquoi choisir ALPHA STARTUP ACADEMY</h2>
        <ol class="reasons">
{reasons_html}
        </ol>
      </div>
    </section>

{CTA_BAND}''')

# ------------------------------------------------------------------ CONTACT
page("contact.html",
     "Contact | ALPHA STARTUP ACADEMY",
     "Contacter ALPHA STARTUP ACADEMY à Pala (Tchad) par téléphone, WhatsApp ou e-mail.",
     f'''    <section class="page-head on-dark">
      <div class="wrap">
        <span class="eyebrow">Contact</span>
        <h1>Parlons de votre projet</h1>
        <p>Inscription, devis ou commande : contactez-nous directement, nous répondons dans les meilleurs délais.</p>
      </div>
    </section>

    <section class="section" id="coordonnees">
      <div class="wrap two-col">
        <div>
          <h2>Coordonnées</h2>
          <ul class="contact-list">
            <li><span class="k">Téléphone</span><span class="v tbc" data-c="contact.telephone">[Numéro de téléphone]</span></li>
            <li><span class="k">E-mail</span><span class="v tbc" data-c="contact.email">[Adresse e-mail]</span></li>
            <li><span class="k">Ville</span><span class="v" data-c="contact.adresse">Pala, Tchad</span></li>
            <li><span class="k">Adresse</span><span class="v tbc" data-c="contact.adresse_precise">[Quartier et point de repère]</span></li>
            <li><span class="k">Horaires</span><span class="v tbc" data-c="contact.horaires">[Horaires d'ouverture]</span></li>
          </ul>
          <div class="btn-row">
            {wa_button("Bonjour ALPHA STARTUP ACADEMY, je souhaite des informations.")}
            <a class="btn btn--ghost tbc" data-link="tel" href="#coordonnees">Appeler</a>
            <a class="btn btn--ghost tbc" data-link="mailto" data-subject="Demande d'information" href="#coordonnees">Envoyer un e-mail</a>
          </div>
        </div>
        <div id="inscription">
          <h2>S'inscrire à la formation</h2>
          <p>Pour réserver votre place dans le programme de 90 jours, envoyez-nous un message avec :</p>
          <ul>
            <li>votre nom et prénom ;</li>
            <li>votre numéro de téléphone ;</li>
            <li>votre projet ou ce que vous souhaitez apprendre.</li>
          </ul>
          <p>Nous vous indiquerons la date de la prochaine session et les modalités de paiement de l'inscription (<span data-c="tarif.inscription">5 000 FCFA</span>).</p>
          <div class="btn-row">
            {wa_button("Bonjour, je souhaite m'inscrire au programme de 90 jours. Nom : ... Projet : ...", "S'inscrire par WhatsApp")}
            <a class="btn btn--ghost tbc" data-link="mailto" data-subject="Inscription au programme 90 jours" href="#coordonnees">S'inscrire par e-mail</a>
          </div>
        </div>
      </div>
    </section>''')

# ------------------------------------------------------------------ 404
page("404.html", "Page introuvable | ALPHA STARTUP ACADEMY", "Cette page n'existe pas.",
     '''    <section class="section">
      <div class="wrap">
        <h1>Page introuvable</h1>
        <p class="lead">La page demandée n'existe pas ou a été déplacée.</p>
        <a class="btn btn--primary" href="index.html">Retour à l'accueil</a>
      </div>
    </section>''')

print("ok")
