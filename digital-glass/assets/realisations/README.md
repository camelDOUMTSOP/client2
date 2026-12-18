# Images de réalisations

Photos des pièces produites par DIGITAL GLASS et simulations de projets.

Déjà en place (logos du client final retirés) :
- `signaletique-atelier-epi-600.webp` / `-1200.webp` : plaque « Atelier », pictogrammes EPI ;
- `signaletique-serie-plaques-600.webp` / `-1200.webp` : série de plaques de signalétique intérieure.

## Quoi déposer

- Photos de pièces **réellement produites** (étiquette « Réel » / « Réalisation » sur le site).
- Rendus ou montages de projets (étiquette « Simulation »).
- Une photo **avant / après** du même panneau (verre nu, puis verre imprimé), cadrées à l'identique, pour le comparateur de l'accueil.
- Pas de personnes identifiables sans leur accord écrit, ni de logo ou de nom d'un client sans son accord.

## Format conseillé

- WebP (ou JPEG en qualité 80), 1600 px de large au maximum, moins de 300 Ko par image.
- Format 4:3 pour la galerie, 5:4 pour le visuel d'accueil, 16:9 pour l'avant/après.
- Nom de fichier : `categorie-sujet.webp` en minuscules sans accents, par exemple `decoration-credence-cuisine.webp`.
  Catégories : `signaletique`, `decoration`, `cadeaux`, `evenements`.

## Remplacer un visuel de simulation

Dans la page HTML, remplacer tout le bloc `<div class="visuel verre" …>…</div>` de la simulation par :

```html
<div class="visuel visuel--photo"><span class="etiquette etiquette--reel">Réel</span><img src="assets/realisations/decoration-credence-cuisine-1200.webp" srcset="assets/realisations/decoration-credence-cuisine-600.webp 600w, assets/realisations/decoration-credence-cuisine-1200.webp 1200w" sizes="(min-width: 1024px) 24rem, (min-width: 480px) 50vw, 100vw" width="1200" height="900" alt="Crédence de cuisine imprimée d'un motif …" loading="lazy" decoding="async"></div>
```

(Dans la galerie de `realisations.html`, utiliser `<span class="visuel visuel--photo">` au lieu de `<div>`, car le visuel est dans un bouton.) Prévoir deux tailles : 600 et 1200 px de large.

Étiquette : « Réel » dans la galerie, « Réalisation » sur l'accueil ; `<span class="etiquette">Simulation</span>` pour un rendu.
