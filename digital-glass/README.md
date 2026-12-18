# DIGITAL GLASS — maquette de site vitrine

Maquette de présentation pour DIGITAL GLASS (Côte d'Ivoire) : impression céramique et personnalisation du verre plat.
Site statique en HTML, CSS et JavaScript vanilla : aucun framework, aucune étape de build, aucune dépendance npm.

```
index.html               Accueil
services.html            Prestations, entretien, FAQ
realisations.html        Galerie filtrable + lightbox
contact.html             Formulaire de démonstration, WhatsApp, coordonnées, mentions légales
css/styles.css           Styles (palette et bandeau de maquette en variables CSS en tête de fichier)
js/main.js               Menu mobile, avant/après, filtres, lightbox, formulaire (chargé en defer)
assets/logo.png          Logo fourni (monogramme DG + « Digital Glass »), utilisé tel quel
assets/favicon.png       Icône d'onglet (monogramme du logo) ; apple-touch-icon.png pour iOS
assets/fonts/            Police Outfit auto-hébergée (licence SIL OFL, voir OFL.txt)
assets/realisations/     Photos de réalisations en WebP (600 et 1200 px), voir son README
_headers                 X-Robots-Tag: noindex, nofollow (Cloudflare Pages)
robots.txt               Disallow: /
```

## Voir en local

```bash
cd digital-glass
python3 -m http.server 8000
# ouvrir http://localhost:8000
```

## Réglages rapides

- **Bandeau « Maquette de présentation »** : dans `css/styles.css`, passer `--maquette: 1;` à `--maquette: 0;`. Le bandeau disparaît sur toutes les pages (et pour les lecteurs d'écran), l'en-tête remonte en haut.
- **Palette** extraite du logo (médiane des pixels de chaque teinte), en variables en tête de `css/styles.css` : bleu marine `#011B44` (boutons, sections fortes, 16,6:1 sur blanc), argent `#BDBEC2` (bordures, séparateurs), or `#CBA240` (filets et survols uniquement), fond `#FFFFFF`, texte `#1A1F2B`.
- **Logo** : `assets/logo.png`, recadré et réduit à partir du fichier fourni (1600 × 1600 px), sans autre retouche. Le nom du logo est en capitales à empattements ; le site utilise une sans-serif géométrique (Outfit) comme demandé.
- **Visuels** : voir `assets/realisations/README.md`. Le visuel d'accueil (hero) ne doit pas recevoir `loading="lazy"` (il est affiché immédiatement) ; toutes les autres images, oui.
- **Étiquettes** : `<span class="etiquette">Simulation</span>` ou `<span class="etiquette etiquette--reel">Réel</span>` (« Réalisation » sur l'accueil).
- **Formulaire** : non connecté. Pour l'activer, renseigner `action` dans `contact.html` (service de formulaires ou Cloudflare Pages Functions) et retirer le `preventDefault` dans `js/main.js`.

## Déploiement sur Cloudflare Pages

### Option A : import direct du dossier (le plus rapide)

1. Tableau de bord Cloudflare › **Workers & Pages** › **Create** › onglet **Pages** › **Upload assets** (« Direct Upload »).
2. Nommer le projet (par exemple `digital-glass-maquette`), puis déposer le **contenu** du dossier `digital-glass/` (le dossier qui contient `index.html`).
3. **Deploy site**. L'adresse est du type `https://digital-glass-maquette.pages.dev`.

En ligne de commande, équivalent : `npx wrangler pages deploy digital-glass --project-name digital-glass-maquette`.

### Option B : connexion au dépôt Git

1. **Workers & Pages** › **Create** › **Pages** › **Connect to Git**, choisir le dépôt et la branche.
2. Framework preset : **None**. Build command : *vide*. Build output directory : `digital-glass`.
3. **Save and Deploy**. Chaque `git push` sur la branche redéploie le site.

### Restreindre l'accès au client (Cloudflare Access)

1. Projet Pages › **Settings** › **General** › **Access policy** › **Enable** (active Cloudflare Access sur les aperçus ; pour protéger aussi l'adresse principale `*.pages.dev`, créer l'application ci-dessous).
2. **Zero Trust** › **Access** › **Applications** › **Add an application** › **Self-hosted**. Domaine : `digital-glass-maquette.pages.dev` (et `*.digital-glass-maquette.pages.dev` pour les aperçus).
3. Politique : action **Allow**, règle **Emails** avec l'adresse du client (et la vôtre). Méthode de connexion : **One-time PIN** (code envoyé par e-mail, aucun compte requis).
4. Le client reçoit le lien, saisit son e-mail, puis le code reçu. Toute autre personne est bloquée.

Le site reste en plus non indexé : `_headers` (X-Robots-Tag) et `robots.txt`.

Note : `README.md` et `assets/realisations/README.md` sont aussi publiés tels quels. Sans conséquence derrière Cloudflare Access ; sinon, les retirer du dossier déployé.

## Photos reçues du client

| Photo | Utilisation |
|---|---|
| Logo DG | `assets/logo.png`, `favicon.png`, `apple-touch-icon.png` |
| Plaque « Atelier » (pictogrammes EPI) | Hero de l'accueil, aperçu accueil, galerie (Signalétique, « Réel »). Logos TAV / groupe retirés par retouche (inpainting) |
| Série de plaques sur table à rouleaux | Aperçu accueil, Services › Solutions verrières, galerie (Signalétique, « Réel »). 12 logos retirés, photo recadrée |
| Plaque « Atelier » (2e prise), série vue de dessus, série vue en biais | Non utilisées : doublons des précédentes |
| Portraits et photos de mariage (4 photos, dont une plaque commémorative nominative) | **Non utilisées** : personnes identifiables. À publier seulement avec l'accord écrit des personnes ; elles iraient dans Cadeaux / Événements |
| Panneau anniversaire d'une marque de boisson (photo et rendu) | **Non utilisées** : logo et nom d'une marque tierce |
| Plaque d'un concours de beauté avec logo d'une loterie (rendu) | **Non utilisée** : logos et noms de tiers |

Les fichiers d'origine ne sont pas dans le dépôt ; seuls les dérivés retouchés sont publiés.

## Placeholders à remplacer

Tous les placeholders sont surlignés en jaune sur le site (classe `ph`). Ils sont tous voulus : aucune donnée n'a été inventée.

| Placeholder | Emplacement |
|---|---|
| `[TÉLÉPHONE]` | Pied de page (4 pages), `contact.html` (Nous joindre), JSON-LD de `index.html` |
| `[E-MAIL]` | Pied de page (4 pages), `contact.html`, JSON-LD |
| `[ADRESSE]`, `[VILLE]` | Pied de page (4 pages), `contact.html`, JSON-LD |
| `[HORAIRES]` | Pied de page (4 pages), `contact.html`, JSON-LD (`openingHours`, format `Mo-Fr 08:00-17:00`) |
| `[NUMÉRO]` (WhatsApp) | Lien `https://wa.me/%5BNUM%C3%89RO%5D` : bouton flottant (4 pages) et bouton de `contact.html`. Remplacer `%5BNUM%C3%89RO%5D` (forme encodée de `[NUMÉRO]`, nécessaire pour un HTML valide) par le numéro au format international sans `+` ni espaces, par exemple `225XXXXXXXXXX` |
| `[LIEN FACEBOOK]`, `[LIEN INSTAGRAM]`, `[LIEN LINKEDIN]` | Pied de page (4 pages) : remplacer la ligne par un lien `<a href="…">` ; JSON-LD (`sameAs`) |
| `[URL DU SITE]` | JSON-LD de `index.html` (`url`, `logo`, `image`) |
| `[DÉLAI À CONFIRMER]` | `index.html` (processus : devis et fabrication), `services.html` (fiche impression céramique, FAQ délais), `contact.html` (introduction) |
| `[À CONFIRMER]` | `index.html` (valeurs des 3 techniques, techniques proposées au lancement) ; `services.html` (usage extérieur, verre feuilleté/trempé, FAQ extérieur, quantité minimale, pose) ; `contact.html` (hébergeur) |
| `[FORMATS À CONFIRMER]`, `[ÉPAISSEURS À CONFIRMER]` | `services.html` (fiches impression céramique et photo, FAQ formats) |
| `[FORMAT MAX À CONFIRMER]`, `[FORMAT MIN À CONFIRMER]` | `services.html` (FAQ formats) |
| `[FORMATS DE FICHIERS À CONFIRMER]`, `[RÉSOLUTION À CONFIRMER]` | `services.html` (FAQ fichiers) |
| `[FINITIONS À CONFIRMER]`, `[TARIF À CONFIRMER]` | `services.html` (fiche photo sur verre) |
| `[OFFRE À CONFIRMER]` | `services.html` (création graphique, décoration sur mesure) |
| `[ZONES DE LIVRAISON À CONFIRMER]` | `services.html` (FAQ livraison) |
| `[CONSIGNE À CONFIRMER]` | `services.html` (entretien) ; tous les conseils d'entretien sont à valider |
| `[TÉMOIGNAGE CLIENT]`, `[NOM DU CLIENT]`, `[ACTIVITÉ]` | `index.html` (3 cartes « Témoignage à recueillir ») |
| `[VISUEL À FOURNIR]` | `index.html` (4 aperçus sur 6), `services.html` (3 visuels sur 4), `realisations.html` (10 visuels sur 12) ; l'avant/après de l'accueil reste une simulation |
| `[PLAN D'ACCÈS À FOURNIR]` | `contact.html` |
| `[FORME JURIDIQUE]`, `[ADRESSE DU SIÈGE]`, `[NUMÉRO RCCM]`, `[NCC]`, `[NOM DU RESPONSABLE]` | `contact.html` (mentions légales) |

Recherche rapide de ce qui reste : `grep -o '\[[^]]*\]' *.html | sort | uniq -c`.

## Vérifications effectuées

- Rendu à 375, 480, 768 et 1280 px : pas de débordement horizontal (captures dans `screenshots/digital-glass/` à la racine du dépôt).
- Liens internes et ancres : tous valides.
- Validateur HTML/CSS du W3C (Nu Html Checker) : 0 erreur, 0 avertissement.
- Lighthouse (mobile et bureau, 4 pages) : Performance 100, Accessibilité 100, Bonnes pratiques 100. SEO 66 uniquement à cause du `noindex` voulu.
- Clavier : menu (Échap referme et rend le focus), curseur avant/après (flèches), filtres, lightbox (flèches, Échap, retour du focus), FAQ (`<details>`), formulaire.
