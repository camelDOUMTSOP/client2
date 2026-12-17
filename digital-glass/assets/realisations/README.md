# Images de réalisations

Dossier vide pour l'instant. Y déposer les photos des pièces produites par DIGITAL GLASS et les simulations de projets.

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

Dans la page HTML, remplacer le bloc `<span class="visuel__motif …"></span><span class="visuel__note">[VISUEL À FOURNIR]</span>` par :

```html
<img src="assets/realisations/decoration-credence-cuisine.webp" alt="Crédence de cuisine imprimée d'un motif …" width="800" height="600" loading="lazy" decoding="async">
```

puis adapter l'`aria-label` du bloc parent (ou retirer `role="img"` et `aria-label`, l'attribut `alt` suffit) et l'étiquette : `<span class="etiquette etiquette--reel">Réel</span>` pour une pièce produite.
