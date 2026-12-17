# ALPHA STARTUP ACADEMY — site vitrine (maquette)

Maquette du site d'ALPHA STARTUP ACADEMY, « l'école des leaders africains », plateforme entrepreneuriale, éducative et digitale à Pala (Tchad).
Site statique en HTML, CSS et un peu de JavaScript, sans framework ni serveur. Il est prêt pour Cloudflare Pages.

```
site/                      ← dossier publié
  index.html               Accueil
  formation.html           Programme 90 jours, 8 domaines, tarif
  services.html            Design, secrétariat bureautique, pages Facebook
  vente.html               Livres et produits numériques
  a-propos.html            Mission, vision, piliers, fondateur, galerie
  contact.html             Téléphones, WhatsApp, e-mail, horaires, inscription
  404.html
  styles.css               Styles communs (couleurs en variables CSS)
  main.js                  Menu mobile + marqueurs « à confirmer »
  content.json             Valeurs à confirmer (et état de validation)
  assets/logo.png          Emblème du logo (en-tête)
  assets/logo-complet.jpg  Logo complet avec « L'école des leaders africains »
  assets/photos/           Photos fournies par le client
  assets/books/            Couvertures des livres
  assets/realisations/     Supports graphiques (portfolio Services)
  assets/fonts/            Police Manrope (auto-hébergée, licence OFL)
tools/build_pages.py       Génère les 7 pages HTML : tous les textes sont ici
screenshots/               Captures bureau (1280 px) et mobile (375 px)
```

## En ligne

https://alpha-startup-academy.pages.dev

Le projet Cloudflare Pages « alpha-startup-academy » est relié à ce dépôt GitHub (branche `claude/busy-cannon-8i5sby`, dossier publié `site`) : le déploiement automatique au `git push` ne se déclenche pas pour l'instant (accès GitHub de Cloudflare à vérifier) : lancer un déploiement depuis le tableau de bord Cloudflare (Deployments › Create deployment) ou via l'API après chaque push.

## Statut « démonstration »

Le site en ligne est une maquette de présentation, pas un site livré :

- un badge « Version de démonstration » reste affiché en bas à gauche de chaque page ;
- le pied de page indique « Maquette de démonstration : site non finalisé, reproduction interdite » ;
- les pages portent `noindex, nofollow` et `robots.txt` bloque tous les robots : le site n'apparaît pas sur Google ;
- l'accueil et le contact sont complets, mais les pages Formation, Services, Vente et À propos ne montrent que leur début : la suite est floutée sous une carte « Aperçu limité » (marqueur `<!--DEMO-LOCK-->` dans `tools/build_pages.py`).

À la livraison, retirer ces éléments dans `tools/build_pages.py` (badge, mention du pied de page, balise robots, marqueurs `<!--DEMO-LOCK-->`) et vider `site/robots.txt`.

## Animations

- Entrée du bandeau d'accueil et des titres de page.
- Apparition progressive des sections au défilement, en cascade (IntersectionObserver, `site/main.js`).
- Dévoilement des photos, compteurs animés (90 jours, 8 domaines, 5 000 FCFA).
- Barre de progression de lecture en haut, ombre de l'en-tête au défilement, léger soulèvement des cartes au survol.
- Tout est désactivé si le visiteur a demandé « réduire les animations » ; sans JavaScript, le contenu reste visible.

## Voir le site en local

```bash
cd site
python3 -m http.server 8000
# puis ouvrir http://localhost:8000
```

## Modifier le contenu

### Textes, coordonnées, livres

Tous les textes sont dans `tools/build_pages.py`. Les coordonnées sont regroupées en haut du fichier (`TEL1`, `WA1`, `EMAIL`, `HORAIRES`…). Après une modification, régénérez les pages :

```bash
python3 tools/build_pages.py
```

⚠ Le script réécrit les pages HTML : ne modifiez pas les fichiers `.html` à la main, vos changements seraient perdus.

### Marqueurs « à confirmer » : `site/content.json`

Le mode maquette est désactivé (`"maquette": false`) et toutes les valeurs sont validées. Pour signaler de nouveau une valeur à vérifier, ajoutez la classe `tbc` à l'élément dans `tools/build_pages.py`, passez `"maquette": true`, puis régénérez les pages.
- Pour tester sans modifier le fichier, ajoutez `?maquette=0` (masquer) ou `?maquette=1` (afficher) à la fin de l'URL.

### Photos

Déposez les fichiers dans `site/assets/photos/` (JPEG, 1600 px maximum, moins de 300 Ko), puis référencez-les dans `tools/build_pages.py`.

### Couleurs

Les couleurs sont relevées sur le logo et les flyers, et déclarées en haut de `site/styles.css`. Chacune a un rôle :

| Variable | Couleur | Rôle |
|---|---|---|
| `--navy-900` | bleu nuit des flyers | couleur dominante : bandeaux, titres |
| `--gold-500` | or des étoiles du logo | bouton d'action principal uniquement |
| `--brand-red`, `--brand-blue`, `--brand-green` | « C » et flèches du logo | accents : filet, numéros, étapes du programme |
| `--wa-green` | vert foncé | boutons WhatsApp uniquement |
| `--alert` | rouge | marqueurs « à confirmer » et avertissement trading uniquement |

## Déployer sur Cloudflare Pages

1. Poussez ce dépôt sur GitHub.
2. Dans Cloudflare, ouvrez **Workers & Pages → Créer → Pages → Connecter à Git**, puis choisissez le dépôt.
3. Réglages de build :
   - **Framework preset** : None
   - **Build command** : *(laisser vide)*
   - **Build output directory** : `site`
4. Cliquez sur **Enregistrer et déployer**. Chaque `git push` redéploie automatiquement le site.

## Vérifications effectuées

- Rendu vérifié à 375, 768 et 1280 px, sans défilement horizontal.
- Menu mobile testé sur les 6 pages.
- Aucun lien interne cassé, aucune image manquante, aucune erreur dans la console.
- Lighthouse (avec les animations) : performance 98 à 100, accessibilité et bonnes pratiques à 100, CLS 0. Le SEO est à 66 uniquement à cause du blocage volontaire des moteurs de recherche (mode démonstration) ; il remonte à 100 une fois ce blocage retiré.

---

## Autre projet du dépôt : DIGITAL GLASS

Le dossier `digital-glass/` contient une maquette indépendante (HTML/CSS/JS sans build) pour DIGITAL GLASS. Voir `digital-glass/README.md`. Captures : `screenshots/digital-glass/`.
