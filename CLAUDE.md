# Règles du projet

- Langue : français pour le contenu, les messages et la documentation.
- Avant tout travail de design, s'appuyer sur les meilleurs sites existants du domaine (recherche et captures de références), et utiliser les skills de design installés (refero-design, frontend-design). Expliquer quelles références ont guidé quelles décisions.
- Les textes du site sont dans `tools/build_pages.py` ; les pages HTML de `site/` sont générées par ce script. Ne pas éditer les `.html` à la main.
- Les valeurs non validées par le client vont dans `site/content.json` avec `"confirme": false` et restent visibles en mode maquette.
- Ne pas inclure : la couverture du magazine « Africa Business », les citations attribuées, les témoignages, les chiffres de revenus, ni la promesse « zéro compétence à entrepreneur ». Le module trading / crypto-monnaies est présenté comme une introduction pédagogique, avec un avertissement sur les risques.
- Avant de livrer : vérifier à 375, 768 et 1280 px, les liens, les images, le menu, et Lighthouse (objectif 90 ou plus), puis régénérer les captures de `screenshots/`.
