#!/usr/bin/env python3
"""Génère les pages HTML statiques de site/ (en-tête et pied de page communs).

Usage : python3 tools/build_pages.py
Toutes les modifications de texte se font dans ce fichier : il réécrit les pages HTML.
"""
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "site"

# Coordonnées (relevées sur les flyers du client)
TEL1, TEL2 = "+235 61 81 71 97", "+235 62 60 77 00"
WA1, WA2 = "+235 93 65 49 02", "+235 60 12 85 88"
EMAIL = "alphastartupacademy235@gmail.com"
HORAIRES = "Du lundi au samedi, de 8 h à 16 h"


def digits(s):
    return "".join(c for c in s if c.isdigit())


def wa_url(text):
    from urllib.parse import quote
    return f"https://wa.me/{digits(WA1)}?text={quote(text)}"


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
  <header class="site-header">
    <div class="ribbon" aria-hidden="true"><span class="progress"></span></div>
    <nav class="nav wrap" aria-label="Navigation principale">
      <a class="brand" href="index.html">
        <img src="assets/logo.png" alt="" width="52" height="40">
        <span>ALPHA STARTUP ACADEMY<small>L'école des leaders africains</small></span>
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


FOOTER = f'''  <footer class="site-footer">
    <div class="wrap">
      <div class="footer-grid">
        <div class="footer-brand">
          <img src="assets/logo-complet.jpg" alt="Logo ALPHA STARTUP ACADEMY" width="120" height="116" loading="lazy">
          <p>Plateforme entrepreneuriale, éducative et digitale à Pala, Tchad.<br>Formation • Services • Solutions digitales</p>
        </div>
        <div>
          <h2>Pages</h2>
          <ul>
            <li><a href="formation.html">Formation 90 jours</a></li>
            <li><a href="services.html">Services</a></li>
            <li><a href="vente.html">Livres et produits numériques</a></li>
            <li><a href="a-propos.html">À propos</a></li>
            <li><a href="contact.html">Contact</a></li>
          </ul>
        </div>
        <div>
          <h2>Contact</h2>
          <ul>
            <li>Pala, République du Tchad</li>
            <li><a href="tel:+{digits(TEL1)}">{TEL1}</a> · <a href="tel:+{digits(TEL2)}">{TEL2}</a></li>
            <li>WhatsApp : <a href="{wa_url("Bonjour ALPHA STARTUP ACADEMY,")}" target="_blank" rel="noopener">{WA1}</a></li>
            <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li>{HORAIRES}</li>
          </ul>
        </div>
      </div>
      <p class="footer-motto">Apprendre • Lire • Penser positivement • S'habituer • Agir</p>
      <div class="footer-base">
        <span>© 2026 ALPHA STARTUP ACADEMY · Ensemble, construisons l'Afrique de demain !</span>
        <span>Maquette de démonstration : site non finalisé, reproduction interdite.</span>
      </div>
    </div>
  </footer>
  <div class="demo-badge" role="note"><span class="dot" aria-hidden="true"></span>Version de démonstration</div>
  <script src="main.js" defer></script>
'''


DEMO_LOCK = '''    <section class="demo-lock" aria-labelledby="demo-lock-titre">
      <div class="demo-lock-content" aria-hidden="true" inert>
{rest}
      </div>
      <div class="demo-lock-card">
        <span class="demo-lock-icon" aria-hidden="true"><svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg></span>
        <span class="eyebrow">Aperçu limité</span>
        <h2 id="demo-lock-titre">La suite de cette page est réservée à la <em class="hl">version finale</em></h2>
        <p>Cette démonstration présente la direction visuelle du site. Le contenu complet, les textes définitifs et les photos validées seront intégrés après accord sur le projet.</p>
        <a class="btn btn--primary" href="index.html">Revenir à l'accueil</a>
      </div>
    </section>
'''


def page(filename, title, description, body):
    html = f'''<!DOCTYPE html>
<html lang="fr" class="no-js">
<head>
  <meta charset="utf-8">
  <script>document.documentElement.classList.remove("no-js");if(!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("anim")</script>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#0a1f44">
  <meta name="robots" content="noindex, nofollow">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="assets/photos/salle-formation.jpg">
  <link rel="icon" href="assets/favicon.png">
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
    if "<!--DEMO-LOCK-->" in html:
        before, after = html.split("<!--DEMO-LOCK-->")
        rest, tail = after.split("  </main>", 1)
        html = before + DEMO_LOCK.replace("{rest}", rest) + "  </main>" + tail
    (OUT / filename).write_text(html, encoding="utf-8")


def wa_button(text, label="Écrire sur WhatsApp"):
    return (f'<a class="btn btn--whatsapp" href="{wa_url(text)}" target="_blank" rel="noopener">'
            f'{WA_ICON} {label}</a>')


def img(src, alt, w, h, lazy=True, extra=""):
    lz = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img src="{src}" alt="{alt}" width="{w}" height="{h}"{lz}{extra}>'


def page_head(eyebrow, h1, text, photo, alt, w, h):
    return f'''    <section class="page-head on-dark">
      <div class="wrap page-head-grid">
        <div>
          <span class="eyebrow">{eyebrow}</span>
          <h1>{h1}</h1>
          <p>{text}</p>
        </div>
        <div class="page-head-media">{img(photo, alt, w, h, lazy=False)}</div>
      </div>
    </section>'''


CTA_BAND = f'''    <section class="section">
      <div class="wrap">
        <div class="cta-band on-dark">
          <div>
            <h2>Votre avenir professionnel mérite plus qu'une <em class="hl">simple information.</em></h2>
            <p>Il mérite une stratégie, des compétences et un accompagnement de qualité.</p>
          </div>
          <div class="btn-row">
            <a class="btn btn--primary" href="contact.html">Nous contacter</a>
            {wa_button("Bonjour ALPHA STARTUP ACADEMY, je souhaite des informations.", "WhatsApp")}
          </div>
        </div>
      </div>
    </section>'''

WHY = [
    ("Approche pratique et orientée résultats", "Des exercices concrets, appliqués à votre projet ou à votre activité."),
    ("Vision entrepreneuriale adaptée aux réalités africaines", "Des contenus pensés pour le marché tchadien et africain."),
    ("Compétences modernes et applicables immédiatement", "Intelligence artificielle, marketing digital, création de contenu, bureautique."),
    ("Solutions digitales, créatives et innovantes", "Formation, design et produits numériques réunis au même endroit."),
    ("Accompagnement humain, professionnel et transformationnel", "Un suivi personnalisé pendant et après la formation."),
]


def why_list(grid=True):
    items = "\n".join(
        f'          <li><span class="num">{i:02d}</span><strong>{t}</strong><p>{d}</p></li>'
        for i, (t, d) in enumerate(WHY, 1)
    )
    return f'<ol class="reasons{" reasons--grid" if grid else ""}">\n{items}\n        </ol>'


FOUNDER = f'''    <section class="section">
      <div class="wrap founder">
        <div class="founder-photo">{img("assets/photos/fondateur.jpg", "Portrait de Ndormadji M. Franklin, responsable du centre", 1080, 1080)}</div>
        <div>
          <span class="eyebrow">Le fondateur</span>
          <h2>Ndormadji M. <em class="hl">Franklin</em></h2>
          <p class="role">Responsable du centre · Formateur en informatique bureautique · Auteur</p>
          <p>Entrepreneur et créateur digital, il a fondé ALPHA STARTUP ACADEMY pour transmettre aux jeunes et aux porteurs de projet de Pala les compétences qui permettent de lancer et de faire grandir une activité. Il est aussi l'auteur de plusieurs ouvrages, disponibles dans notre boutique.</p>
          <div class="btn-row">
            <a class="btn btn--ghost" href="vente.html">Voir ses livres</a>
          </div>
        </div>
      </div>
    </section>'''

# ------------------------------------------------------------------ ACCUEIL
page("index.html",
     "ALPHA STARTUP ACADEMY | L'école des leaders africains, Pala (Tchad)",
     "Formation entrepreneuriale et digitale à Pala (Tchad) : programme de 90 jours, services de design et bureautique, livres et produits numériques.",
     f'''    <section class="hero">
      <div class="wrap">
        <div class="hero-panel on-dark">
          {img("assets/photos/salle-formation.jpg", "Salle de formation ALPHA STARTUP ACADEMY aux couleurs du logo", 1024, 558, lazy=False)}
          <div class="hero-content">
            <span class="pill"><span class="dot" aria-hidden="true"></span>L'école des leaders africains · Pala, Tchad</span>
            <h1 class="slogan"><span>Former les compétences.</span><span>Développer les ambitions.</span><span>Accélérer les résultats.</span></h1>
            <p class="hero-sub">Formation • Services • Solutions digitales</p>
            <div class="btn-row">
              <a class="btn btn--primary" href="contact.html">Contact</a>
              <a class="btn btn--ghost" href="formation.html">Voir le programme 90 jours</a>
            </div>
          </div>
        </div>
        <ul class="facts" aria-label="En bref">
          <li><strong><span data-count="90">90</span> jours</strong><span>Programme en 3 étapes</span></li>
          <li><strong><span data-count="8">8</span> domaines</strong><span>d'expertise enseignés</span></li>
          <li><strong><span data-count="5000">5 000</span> FCFA</strong><span>pour l'inscription</span></li>
          <li><strong>Lun – sam</strong><span>de 8 h à 16 h, à Pala</span></li>
        </ul>
      </div>
    </section>

    <section class="section">
      <div class="wrap intro">
        {img("assets/logo-complet.jpg", "Logo ALPHA STARTUP ACADEMY, l'école des leaders africains", 640, 618, extra=' class="intro-logo"')}
        <div>
          <span class="eyebrow">Qui sommes-nous</span>
          <h2>Une plateforme <em class="hl">entrepreneuriale, éducative et digitale</em></h2>
          <p class="lead">ALPHA STARTUP ACADEMY est spécialisée dans la formation professionnelle, les services créatifs et numériques, et la vente de solutions de connaissance.</p>
          <p>Notre mission : aider les particuliers, entrepreneurs, startups, professionnels et entreprises à développer les compétences, les outils et les ressources nécessaires pour réussir dans l'économie moderne.</p>
          <p class="motto">Apprenez. Créez. Développez. Monétisez.</p>
        </div>
      </div>
    </section>

    <section class="section section--tint">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">Nos domaines d'activités</span>
          <h2>Trois pôles pour <em class="hl">avancer</em></h2>
          <p class="lead">Se former, confier la création de vos supports ou accéder à des ressources pour continuer à progresser.</p>
        </div>
        <div class="paths">
          <a class="path" href="formation.html">
            <div class="path-media">{img("assets/photos/remise-attestations.jpg", "Remise d'attestations à deux apprenants au centre", 1080, 1080)}</div>
            <div class="path-body">
              <span class="badge badge--red">Formation</span>
              <h3>Développez des compétences utiles, modernes et rentables</h3>
              <p>Le programme de 90 jours : business, intelligences artificielles et compétences digitales.</p>
              <span class="go">Découvrir le programme →</span>
            </div>
          </a>
          <a class="path" href="services.html">
            <div class="path-media">{img("assets/photos/digital-ordinateur.jpg", "Membre de l'équipe travaillant sur un ordinateur portable", 983, 1080)}</div>
            <div class="path-body">
              <span class="badge badge--blue">Services</span>
              <h3>Donnez une image professionnelle à votre marque</h3>
              <p>Logos, flyers, affiches, cartes de visite, branding, secrétariat bureautique et pages Facebook.</p>
              <span class="go">Voir les services →</span>
            </div>
          </a>
          <a class="path" href="vente.html">
            <div class="path-media">{img("assets/books/stop-au-gaspillage-mockup.jpg", "Le livre Stop au gaspillage de Franklin Ndormadji", 720, 1080, extra=' style="object-position:center 35%"')}</div>
            <div class="path-body">
              <span class="badge badge--green">Vente</span>
              <h3>Accédez à des ressources conçues pour votre croissance</h3>
              <p>E-books, guides, formations en ligne et outils professionnels.</p>
              <span class="go">Parcourir la boutique →</span>
            </div>
          </a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap feature">
        <div class="feature-media">{img("assets/photos/evenement.jpg", "Le fondateur entouré de deux partenaires lors d'un événement", 961, 1080, extra=' style="object-position:center 12%"')}</div>
        <div class="feature-card">
          <span class="eyebrow">Le programme phare</span>
          <h2><em class="hl">90 jours</em>, trois étapes</h2>
          <ol class="steps">
            <li><span class="n">01</span><div><strong>Mentalité &amp; Business</strong><span>Mentalité de réussite, discipline, modèle économique.</span></div></li>
            <li><span class="n">02</span><div><strong>Maîtriser les intelligences artificielles</strong><span>ChatGPT pour le business, contenus, automatisation.</span></div></li>
            <li><span class="n">03</span><div><strong>Digital skills &amp; monétisation</strong><span>Canva, montage vidéo, réseaux sociaux, offre de services.</span></div></li>
          </ol>
          <div class="btn-row">
            <a class="btn btn--primary" href="formation.html#tarif">Voir le tarif et s'inscrire</a>
          </div>
        </div>
      </div>
    </section>

    <section class="section section--navy">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">Nos engagements</span>
          <h2>Pourquoi choisir <em class="hl">ALPHA STARTUP ACADEMY</em> ?</h2>
        </div>
        {why_list()}
      </div>
    </section>

{FOUNDER}

{CTA_BAND}''')

# ------------------------------------------------------------------ FORMATION
DOMAINES = [
    ("Entrepreneuriat &amp; Finance", "Création et structuration de projets, modèles économiques, gestion financière et autonomie financière."),
    ("Développement personnel &amp; Leadership", "Confiance en soi, discipline, productivité, communication et leadership."),
    ("Intelligence artificielle", "Utilisation intelligente de l'IA, productivité assistée, automatisation et outils modernes."),
    ("Création digitale", "Création de contenus et de visuels pour le web et les réseaux sociaux."),
    ("Marketing digital", "Branding, réseaux sociaux, publicité digitale, copywriting et acquisition de clients."),
    ("E-commerce", "Vente en ligne, stratégies commerciales digitales et produits numériques."),
    ("Trading &amp; Crypto-monnaies", "Introduction pédagogique aux marchés financiers et aux crypto-actifs. Voir l'avertissement ci-dessous."),
    ("Services informatiques", "Microsoft Office, bureautique professionnelle, rédaction administrative et gestion documentaire."),
]
dom_items = "\n".join(
    f'          <li><span class="idx">{i:02d}</span><strong>{t}</strong><p>{d}</p></li>'
    for i, (t, d) in enumerate(DOMAINES, 1)
)

MONTHS = [
    ("Mois 1", "J1 → J30", "Mentalité &amp; Business",
     ["Mentalité de réussite", "Discipline personnelle", "Modèle économique simple, adapté au Tchad",
      "Intelligence financière", "Trouver ses premières sources de revenus au Tchad"]),
    ("Mois 2", "J31 → J60", "Maîtriser les intelligences artificielles et les outils du futur",
     ["ChatGPT pour le business", "Création rapide de contenus", "Automatisation marketing",
      "L'IA pour apprendre plus vite"]),
    ("Mois 3", "J61 → J90", "Digital skills &amp; monétisation",
     ["Canva et branding", "Montage vidéo", "Freelancing international",
      "Stratégie réseaux sociaux", "Création d'une offre de services"]),
]
months_html = "\n".join(
    f'''          <article class="month">
            <div class="month-head">
              <span class="days">{d}</span>
              <span class="label">{m}</span>
              <h3>{t}</h3>
            </div>
            <ul>
{chr(10).join(f"              <li>{x}</li>" for x in items)}
            </ul>
          </article>'''
    for m, d, t, items in MONTHS
)

page("formation.html",
     "Formation 90 jours | ALPHA STARTUP ACADEMY",
     "Programme de 90 jours à Pala : mentalité et business, intelligences artificielles, compétences digitales et monétisation. Inscription 5 000 FCFA.",
     f'''{page_head("Formation", "Développez des compétences <em class='hl'>utiles, modernes et rentables</em>",
               "Des formations pratiques, accessibles et adaptées aux réalités du marché actuel, avec un programme phare de 90 jours.",
               "assets/photos/remise-attestations.jpg", "Remise d'attestations de formation au centre", 1080, 1080)}

    <section class="section" aria-labelledby="prog">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">Programme de 90 jours</span>
          <h2 id="prog">Un parcours en <em class="hl">trois étapes</em></h2>
          <p class="lead">Un parcours conçu pour poser les bases de l'entrepreneuriat, maîtriser les outils d'intelligence artificielle, puis mettre ces compétences au service d'une activité.</p>
        </div>
        <div class="timeline">
{months_html}
        </div>
        <div class="bonus">
          <strong>BONUS</strong>
          <p>Guides pratiques et accompagnement personnalisé de tous les étudiants d'ALPHA STARTUP ACADEMY.</p>
        </div>
      </div>
    </section>

<!--DEMO-LOCK-->
    <section class="section section--tint" aria-labelledby="dom">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">Ce que vous apprenez</span>
          <h2 id="dom">Nos <em class="hl">8 domaines</em> d'expertise</h2>
        </div>
        <ul class="domains">
{dom_items}
        </ul>
        <p class="coaching">Nous intervenons également dans le coaching et accompagnons nos étudiants dans leur développement personnel et financier.</p>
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
          <h2 id="tarif-titre">Frais de <em class="hl">formation</em></h2>
          <p>Une inscription unique, puis une mensualité pour chacun des trois mois du programme.</p>
          <ul class="checklist">
            <li>Formation en présentiel au centre, à Pala</li>
            <li>{HORAIRES}</li>
            <li>Guides pratiques et accompagnement personnalisé inclus</li>
            <li>Attestation remise à la fin du programme</li>
          </ul>
        </div>
        <div class="price-table">
          <dl>
            <div class="price-row"><dt>Inscription</dt><dd data-c="tarif.inscription">5 000 FCFA</dd></div>
            <div class="price-row"><dt>Mensualité (× 3 mois)</dt><dd data-c="tarif.mensualite">25 000 FCFA</dd></div>
            <div class="price-row price-row--total"><dt>Total du cycle de 3 mois</dt><dd data-c="tarif.total">80 000 FCFA</dd></div>
          </dl>
          <a class="btn btn--primary" href="{wa_url("Bonjour, je souhaite réserver ma place pour le programme de 90 jours.")}" target="_blank" rel="noopener">Réserver ma place</a>
          <p class="fine">Réservation par WhatsApp au {WA1} ou par téléphone au {TEL1}. Dates de la prochaine session communiquées à l'inscription.</p>
        </div>
      </div>
    </section>

{CTA_BAND}''')

# ------------------------------------------------------------------ SERVICES
page("services.html",
     "Services | ALPHA STARTUP ACADEMY",
     "Création de logos, flyers, affiches, bannières, cartes de visite, branding, secrétariat bureautique et pages Facebook professionnelles à Pala.",
     f'''{page_head("Services", "Donnez une image <em class='hl'>professionnelle</em> à votre marque",
               "Votre image influence votre crédibilité. Nous accompagnons entrepreneurs, entreprises, projets et organisations dans la création d'une identité visuelle moderne et professionnelle.",
               "assets/photos/digital-ordinateur.jpg", "Membre de l'équipe travaillant sur un ordinateur portable", 983, 1080)}

    <section class="section">
      <div class="wrap">
        <article class="service">
          <div>
            <span class="tag">01 · Design &amp; communication visuelle</span>
            <h2><em class="hl">Identité visuelle</em> et supports</h2>
            <p>Nous concevons des visuels qui ne se limitent pas à être beaux : des supports pensés pour renforcer votre image, attirer l'attention et valoriser votre activité.</p>
            <ul class="chips">
              <li>Logos professionnels</li><li>Flyers &amp; visuels publicitaires</li><li>Bannières &amp; couvertures réseaux sociaux</li>
              <li>Affiches publicitaires</li><li>Cartes de visite</li><li>Branding &amp; identité visuelle</li>
              <li>Design marketing</li><li>Supports promotionnels digitaux &amp; commerciaux</li>
            </ul>
          </div>
          <div>
            <div class="portfolio">
              <figure>{img("assets/realisations/presentation-institutionnelle.jpg", "Affiche de présentation institutionnelle ALPHA STARTUP ACADEMY", 720, 1080)}</figure>
              <figure>{img("assets/realisations/flyer-domaines.jpg", "Flyer des domaines d'expertise", 404, 972)}</figure>
              <figure>{img("assets/realisations/affiche-seance-etude.jpg", "Affiche d'une séance d'étude", 720, 1080)}</figure>
            </div>
          </div>
        </article>
      </div>
    </section>
<!--DEMO-LOCK-->
    <section class="section">
      <div class="wrap">
        <article class="service service--flip">
          <div>
            <span class="tag">02 · Bureautique</span>
            <h2>Secrétariat <em class="hl">bureautique</em></h2>
            <p>Saisie, mise en forme et impression de vos documents professionnels et administratifs, avec soin et dans les délais convenus.</p>
            <ul class="chips">
              <li>Microsoft Office</li><li>Rédaction administrative</li><li>CV et lettres</li><li>Gestion documentaire</li><li>Tableaux</li><li>Impression</li>
            </ul>
          </div>
          <div class="service-media">{img("assets/photos/bureau.jpg", "Bureau du centre ALPHA STARTUP ACADEMY", 944, 1080, extra=' style="object-position:center 40%"')}</div>
        </article>

        <article class="service">
          <div>
            <span class="tag">03 · Présence en ligne</span>
            <h2>Pages Facebook <em class="hl">professionnelles</em></h2>
            <p>Une page claire et complète pour présenter votre activité et être contacté facilement par vos clients.</p>
            <ul class="chips">
              <li>Création de la page</li><li>Photo de profil et couverture</li><li>Description et coordonnées</li><li>Premières publications</li>
            </ul>
            <div class="btn-row">
              {wa_button("Bonjour, je souhaite un devis pour un service.", "Demander un devis")}
              <a class="btn btn--ghost" href="contact.html">Autres moyens de contact</a>
            </div>
            <p class="fine">Tarifs sur devis, selon le support et la quantité.</p>
          </div>
          <div class="service-media">{img("assets/photos/portrait-jaune.jpg", "Membre de l'équipe ALPHA STARTUP ACADEMY", 856, 1080, extra=' style="object-position:center 25%"')}</div>
        </article>
      </div>
    </section>

{CTA_BAND}''')

# ------------------------------------------------------------------ VENTE
BOOKS = [
    ("assets/books/stop-au-gaspillage.jpg", 724, 1080, "Guide", "Stop au gaspillage",
     "Guide pour économiser efficacement et mieux gérer son argent.", "Franklin Ndormadji", ""),
    ("assets/books/codes-quantiques.jpg", 683, 1024, "Livre", "Les codes quantiques de la richesse",
     "Un livre sur l'état d'esprit et la relation à la richesse.", "Franklin Ndormadji", ""),
    ("assets/books/auto-education.jpg", 360, 520, "Livre", "La puissance de l'auto-éducation",
     "Démarche psycho-métaphysique pour un succès responsable.", "Franklin Ndormadji", "titre"),
    ("assets/books/cri-de-coeur.jpg", 720, 1080, "Recueil de poèmes", "Cri de cœur",
     "Recueil de poèmes.", "Ndormadji M. Franklin", ""),
]
books_html = "\n".join(
    f'''          <li class="product">
            <div class="cover">{img(src, f"Couverture du livre {t}", w, h)}</div>
            <span class="kind-label">{k}</span>
            <h3>{t}</h3>
            <p>{d}<br>{a}</p>
          </li>'''
    for src, w, h, k, t, d, a, flag in BOOKS
)
SOON = [("Formation en ligne", "Formations accessibles partout", ""), ("Programme digital", "Parcours d'apprentissage guidés", "alt"),
        ("Outils professionnels", "Ressources &amp; modèles professionnels", ""), ("Produit numérique", "Ressources téléchargeables", "alt")]
soon_html = "\n".join(
    f'''          <li class="product">
            <div class="cover cover--soon {c}" aria-hidden="true">
              <span class="kind">{k}</span>
              <span class="title">Bientôt</span>
              <span class="brandmark">ALPHA STARTUP ACADEMY</span>
            </div>
            <span class="kind-label">{k}</span>
            <h3>{t}</h3>
            <p>Bientôt disponible.</p>
          </li>'''
    for k, t, c in SOON
)
page("vente.html",
     "Livres et produits numériques | ALPHA STARTUP ACADEMY",
     "Livres de Franklin Ndormadji, e-books, guides, formations en ligne et outils professionnels proposés par ALPHA STARTUP ACADEMY.",
     f'''{page_head("Vente", "Accédez à des ressources conçues pour <em class='hl'>votre croissance</em>",
               "Parce que l'apprentissage doit rester accessible, nous développons et commercialisons des ressources éducatives, digitales et entrepreneuriales pour accompagner votre progression.",
               "assets/photos/bibliotheque.jpg", "Rayonnages de livres dans une bibliothèque", 1080, 1080)}

    <section class="section">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">La boutique</span>
          <h2>Livres de <em class="hl">Franklin Ndormadji</em></h2>
          <p class="lead">Des contenus conçus pour transmettre des connaissances applicables et des méthodes concrètes.</p>
        </div>
        <ul class="cats" aria-label="Catégories">
          <li>E-books pratiques &amp; guides</li><li>Formations en ligne</li><li>Programmes digitaux</li><li>Ressources &amp; outils professionnels</li><li>Produits numériques</li>
        </ul>
        <ul class="products">
{books_html}
        </ul>
      </div>
    </section>

<!--DEMO-LOCK-->
    <section class="section section--tint">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">Prochainement</span>
          <h2>Formations en ligne <em class="hl">et outils</em></h2>
        </div>
        <ul class="products">
{soon_html}
        </ul>
      </div>
    </section>

    <section class="section">
      <div class="wrap two-col">
        <div>
          <h2>Comment <em class="hl">commander</em> ?</h2>
          <p>Écrivez-nous en indiquant le livre ou le produit souhaité. Nous vous indiquons le prix, le moyen de paiement et le mode de livraison (version papier ou fichier numérique).</p>
        </div>
        <div class="btn-row" style="align-self:center">
          {wa_button("Bonjour, je souhaite commander un livre ou un produit numérique.", "Commander sur WhatsApp")}
          <a class="btn btn--ghost" href="contact.html">Autres moyens de contact</a>
        </div>
      </div>
    </section>''')

# ------------------------------------------------------------------ À PROPOS
PILLARS = [
    ("Formations pratiques", "Des programmes adaptés aux réalités du marché et aux besoins futurs."),
    ("Innovation digitale", "Nous intégrons les nouvelles technologies pour développer les compétences de demain."),
    ("Accompagnement personnalisé", "Un suivi humain et professionnel pour aider chaque talent à progresser."),
    ("Impact durable", "Nous contribuons à l'autonomie des jeunes et au développement de l'Afrique."),
    ("Partenariats stratégiques", "Un réseau pour créer des opportunités et des projets à fort impact."),
]
pillars_html = "\n".join(f"          <li><strong>{t}</strong><p>{d}</p></li>" for t, d in PILLARS)
GALLERY = [
    ("assets/photos/lancement-livre.jpg", 891, 1080, "Présentation du recueil « Cri de cœur »"),
    ("assets/photos/rencontre.jpg", 780, 1040, "Rencontre au centre"),
    ("assets/photos/remise-attestations.jpg", 1080, 1080, "Remise d'attestations"),
    ("assets/photos/bureau.jpg", 944, 1080, "Au bureau du centre"),
]
gallery_html = "\n".join(
    f'          <figure>{img(s, c, w, h)}<figcaption>{c}</figcaption></figure>' for s, w, h, c in GALLERY
)
page("a-propos.html",
     "À propos | ALPHA STARTUP ACADEMY",
     "Mission, vision et engagements d'ALPHA STARTUP ACADEMY, l'école des leaders africains à Pala (Tchad).",
     f'''{page_head("À propos", "L'école des <em class='hl'>leaders africains</em>",
               "Nous formons une nouvelle génération de leaders, d'entrepreneurs et d'innovateurs capables de transformer leurs idées en impact durable pour l'Afrique.",
               "assets/photos/salle-formation.jpg", "Salle de formation aux couleurs d'ALPHA STARTUP ACADEMY", 1024, 558)}

    <section class="section">
      <div class="wrap two-col">
        <div>
          <span class="eyebrow">Notre mission</span>
          <h2>Développer les compétences pour réussir dans <em class="hl">l'économie moderne</em></h2>
          <p>Aider les particuliers, entrepreneurs, startups, professionnels et entreprises à développer les compétences, les outils et les ressources nécessaires pour réussir dans l'économie moderne.</p>
          <p>Dans un monde où les opportunités évoluent rapidement, nous proposons des solutions concrètes, accessibles et orientées résultats pour permettre à chacun de se former, se professionnaliser, créer de la valeur et construire une activité durable.</p>
        </div>
        <div>
          <span class="eyebrow">Notre vision</span>
          <h2>Une génération d'Africains <em class="hl">mieux formés et plus autonomes</em></h2>
          <p>Construire une génération d'Africains mieux formés, plus compétents, plus autonomes et capables de transformer leurs idées, leurs talents et leurs ambitions en opportunités réelles.</p>
          <p>Notre objectif n'est pas seulement d'enseigner : nous formons des personnes capables de comprendre, d'appliquer, de monétiser et d'évoluer durablement.</p>
        </div>
      </div>
    </section>

<!--DEMO-LOCK-->
    <section class="section section--tint">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">Nos piliers</span>
          <h2>Ce qui <em class="hl">guide</em> notre action</h2>
        </div>
        <ul class="pillars">
{pillars_html}
        </ul>
      </div>
    </section>

    <section class="section section--navy">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">Nos engagements</span>
          <h2>Pourquoi choisir <em class="hl">ALPHA STARTUP ACADEMY</em> ?</h2>
        </div>
        {why_list()}
      </div>
    </section>

{FOUNDER}

    <section class="section section--tint">
      <div class="wrap">
        <div class="section-head">
          <span class="eyebrow">En images</span>
          <h2>La vie <em class="hl">du centre</em></h2>
        </div>
        <div class="gallery">
{gallery_html}
        </div>
      </div>
    </section>

{CTA_BAND}''')

# ------------------------------------------------------------------ CONTACT
page("contact.html",
     "Contact | ALPHA STARTUP ACADEMY",
     f"Contacter ALPHA STARTUP ACADEMY à Pala (Tchad) : {TEL1}, WhatsApp {WA1}, {EMAIL}.",
     f'''{page_head("Contact", "Parlons de <em class='hl'>votre projet</em>",
               "Inscription, devis ou commande : appelez-nous, écrivez-nous sur WhatsApp ou passez au centre à Pala.",
               "assets/photos/bureau.jpg", "Bureau du centre ALPHA STARTUP ACADEMY", 944, 1080)}

    <section class="section" id="coordonnees">
      <div class="wrap two-col">
        <div>
          <h2>Coordonnées</h2>
          <ul class="contact-list">
            <li><span class="k">Téléphone</span><span class="v"><a href="tel:+{digits(TEL1)}">{TEL1}</a><br><a href="tel:+{digits(TEL2)}">{TEL2}</a></span></li>
            <li><span class="k">WhatsApp</span><span class="v"><a href="{wa_url("Bonjour ALPHA STARTUP ACADEMY,")}" target="_blank" rel="noopener">{WA1}</a><br><a href="https://wa.me/{digits(WA2)}" target="_blank" rel="noopener">{WA2}</a></span></li>
            <li><span class="k">E-mail</span><span class="v"><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
            <li><span class="k">Adresse</span><span class="v">Pala, République du Tchad<br>Mairie de Pala</span></li>
            <li><span class="k">Horaires</span><span class="v">{HORAIRES}</span></li>
          </ul>
          <div class="btn-row">
            {wa_button("Bonjour ALPHA STARTUP ACADEMY, je souhaite des informations.")}
            <a class="btn btn--ghost" href="tel:+{digits(TEL1)}">Appeler</a>
            <a class="btn btn--ghost" href="mailto:{EMAIL}?subject=Demande%20d%27information">Envoyer un e-mail</a>
          </div>
        </div>
        <div class="contact-card" id="inscription">
          <h2>S'inscrire à la <em class="hl">formation</em></h2>
          <p>Pour réserver votre place dans le programme de 90 jours, envoyez-nous :</p>
          <ul class="checklist">
            <li>votre nom et prénom ;</li>
            <li>votre numéro de téléphone ;</li>
            <li>votre projet ou ce que vous souhaitez apprendre.</li>
          </ul>
          <p>Nous vous indiquerons la date de la prochaine session et les modalités de paiement de l'inscription (5 000 FCFA).</p>
          <div class="btn-row">
            {wa_button("Bonjour, je souhaite m'inscrire au programme de 90 jours. Nom : ... Projet : ...", "S'inscrire par WhatsApp")}
            <a class="btn btn--ghost" href="mailto:{EMAIL}?subject=Inscription%20au%20programme%2090%20jours">Par e-mail</a>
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
