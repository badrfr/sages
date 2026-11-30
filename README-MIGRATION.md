# Site SAGES — migration progressive

## Principe
Les pages HTML historiques du dépôt restent intactes dans leurs fichiers source.
Le script `scripts/prepare_jekyll.py` produit une copie de travail
`.jekyll-src/` et remplace les blocs répétés de navigation/en-tête/pied
de page par les includes Jekyll. Les chemins et ancres des pages sont conservés.
Les nouveaux articles sont des fichiers Markdown dans `_posts/`.

## Publication
La GitHub Action `.github/workflows/pages.yml` prépare les sources, compile
Jekyll 4, génère l'index Pagefind puis déploie sur GitHub Pages.
Vérifier que la source de GitHub Pages est « GitHub Actions ».
Les liens historiques sont vérifiés par `scripts/check_site.py`.

## Administration
L'interface Decap CMS est accessible sous `/sages/admin/`, **mais elle ne
permet pas encore de se connecter** : il faut héberger un proxy OAuth GitHub,
ajouter son URL dans `admin/config.yml` (base_url, auth_endpoint), configurer
l'application OAuth et limiter les droits des rédacteurs. Ne jamais placer
de secret client OAuth dans le dépôt. Une fois la connexion fonctionnelle,
les collections Actualités et Pages éditoriales sont éditables.
Les 159 pages HTML historiques ne sont pas toutes éditables directement
dans Decap : leur contenu est conservé et reste modifiable dans Git.

## Recherche
Pagefind est généré après Jekyll, indexe le HTML publié et fournit la recherche
sur `/sages/rechercher.html`. Le résultat dépend de la réussite du workflow.

## Développement local
```bash
python3 scripts/prepare_jekyll.py
bundle install
bundle exec jekyll build --source .jekyll-src --destination _site --config .jekyll-src/_config.yml
npx pagefind@1.4.0 --site _site
python3 scripts/check_site.py _site
```

## Points à valider
- Build GitHub Actions et publication finale.
- Authentification externe Decap CMS.
- Contrôle visuel mobile et audit d'accessibilité.
- Liens vers PDF et ressources historiques.
