# ALPHA STARTUP ACADEMY — site vitrine (maquette)

Maquette de proposition du site d'ALPHA STARTUP ACADEMY, centre de formation entrepreneuriale et digitale à Pala (Tchad).
Site statique en HTML, CSS et un peu de JavaScript, sans framework ni serveur. Il est prêt pour Cloudflare Pages.

```
site/                 ← dossier publié
  index.html          Accueil
  formation.html      Programme 90 jours, 8 domaines, tarif
  services.html       Design, secrétariat bureautique, pages Facebook
  vente.html          Produits numériques (grille de livres)
  a-propos.html       Mission, vision, 5 raisons
  contact.html        Coordonnées, WhatsApp, e-mail
  404.html
  styles.css          Styles communs (couleurs en variables CSS)
  main.js             Menu mobile + lecture de content.json
  content.json        Valeurs « à confirmer » (tarif, contact…)
  assets/logo.png     ⚠ Logo provisoire : à remplacer par le logo fourni
  assets/photos/      Photos du client (vide pour l'instant)
  assets/fonts/       Police Manrope (auto-hébergée, licence OFL)
tools/build_pages.py  Régénère les 7 pages HTML (en-tête et pied communs)
screenshots/          Captures bureau (1280 px) et mobile (375 px)
```

## Voir le site en local

```bash
cd site
python3 -m http.server 8000
# puis ouvrir http://localhost:8000
```

Il faut un petit serveur pour que `content.json` soit lu. Si vous ouvrez les fichiers directement (`file://`), le site s'affiche quand même, avec les valeurs écrites par défaut dans le HTML.

## Modifier le contenu

### 1. Valeurs à confirmer : `site/content.json`

Chaque valeur a la forme `{ "valeur": "...", "confirme": false }`.

- Tant que `confirme` vaut `false`, la valeur est encadrée en rouge avec l'étiquette « à confirmer » (mode maquette).
- Passez `confirme` à `true` une fois la valeur validée par le client : le marqueur disparaît.
- Téléphone, WhatsApp et e-mail : dès que `confirme` vaut `true`, les boutons « Appeler », « WhatsApp » et « Envoyer un e-mail » deviennent de vrais liens (`tel:`, `https://wa.me/…`, `mailto:`).
  Pour WhatsApp, saisissez uniquement les chiffres, avec l'indicatif (ex. `235XXXXXXXX`).
- `"maquette": false` masque tous les marqueurs et le bandeau rouge. Pour tester sans modifier le fichier : `?maquette=0` (masquer) ou `?maquette=1` (afficher) à la fin de l'URL.

### 2. Textes

Les textes sont directement dans les fichiers HTML. Pour modifier le **menu** ou le **pied de page**, présents sur toutes les pages, éditez `tools/build_pages.py` puis lancez `python3 tools/build_pages.py`.
⚠ Ce script réécrit les 7 pages HTML : si vous l'utilisez, faites toutes vos modifications de texte dans le script, pas dans les fichiers HTML.

### 3. Logo et photos

- **Logo** : remplacez `site/assets/logo.png` par le logo officiel, de préférence carré, PNG à fond transparent, 512 × 512 px minimum. Le fichier actuel est un emplacement provisoire, pas le logo.
- **Photos** : déposez-les dans `site/assets/photos/`, puis, dans le HTML, remplacez le contenu d'un bloc `<div class="photo-slot" …>` par
  `<img src="assets/photos/ma-photo.jpg" alt="Description de la photo" width="1200" height="900" loading="lazy">`.
  Le format conseillé est 4:3, en JPEG ou WebP de moins de 300 Ko.
- **Couvertures de livres** (`vente.html`) : remplacez un bloc `<div class="cover …">` par une `<img>` au format 2:3.

### 4. Couleurs

Les couleurs sont déclarées en haut de `site/styles.css` (`--navy-800`, `--gold-500`, `--red-600`, `--green-600`). Ce sont des **valeurs approchées**, à ajuster avec un pipette sur le logo officiel dès réception. Chaque couleur a un rôle :

| Couleur | Rôle |
|---|---|
| Bleu marine | couleur dominante : titres, bandeaux, pied de page |
| Or | bouton d'action principal uniquement |
| Rouge | marqueurs « à confirmer » et avertissements uniquement |
| Vert | WhatsApp uniquement |

## Déployer sur Cloudflare Pages

1. Poussez ce dépôt sur GitHub.
2. Dans Cloudflare, ouvrez **Workers & Pages → Créer → Pages → Connecter à Git**, puis choisissez le dépôt.
3. Réglages de build :
   - **Framework preset** : None
   - **Build command** : *(laisser vide)*
   - **Build output directory** : `site`
4. Cliquez sur **Enregistrer et déployer**. Chaque nouveau `git push` redéploie automatiquement le site.

Cloudflare Pages sert automatiquement `404.html` pour les pages introuvables.

## Vérifications effectuées

- Rendu vérifié à 375, 768 et 1280 px, sans défilement horizontal.
- Menu mobile testé sur les 6 pages.
- Aucun lien cassé ni image manquante, aucune erreur dans la console.
- Lighthouse : 100 sur les 6 pages en mobile et en bureau (performance, accessibilité, bonnes pratiques, SEO).
