# strategizze.digital

Site portfolio bilingue FR/EN de Nils Cleworth. Un seul fichier `index.html` + dossier `assets/`.

## Publier une modification
1. Modifier `index.html` (textes : uniquement via le dictionnaire I18N FR/EN) ou ajouter un fichier dans `assets/`.
2. Commit + push sur `main`.
3. GitHub Actions (« Publier le site ») vérifie les assets puis publie sur GitHub Pages (~1 min).
   Si un asset référencé manque, la publication est bloquée.

## Fichiers publiés
`index.html`, `assets/`, et s'ils existent à la racine : `CNAME`, `og-image.jpg`, `robots.txt`, `sitemap.xml`, `favicon.ico`.
Le reste (README, scripts, .github) n'est pas publié.

## Revenir à une version précédente
Onglet Actions → choisir un ancien run réussi → « Re-run all jobs », ou `git revert` du commit fautif.
