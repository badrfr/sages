# Statistiques de fréquentation du SAGES

## Activation (compte requis)

1. Créer un compte GoatCounter sur https://www.goatcounter.com/ et choisir un identifiant de site.
2. Dans `_config.yml`, renseigner `analytics.goatcounter_url` avec l'URL de collecte fournie, par exemple `https://IDENTIFIANT.goatcounter.com/count` (remplacer IDENTIFIANT).
3. Vérifier le succès du déploiement GitHub Pages et ouvrir le tableau de bord `https://IDENTIFIANT.goatcounter.com/`.
4. Effectuer un test de visite et un clic d'adhésion pour vérifier les événements. Aucune mesure n'est envoyée tant que l'URL reste vide.

## Indicateurs

- Visites/pages : collecte standard GoatCounter.
- `events/adhesion-helloasso-click` : clic sortant vers HelloAsso ; **pas** une adhésion ou un paiement confirmé.
- `events/document-pdf-click` : clic vers un document PDF.
- `events/recherche-interne` : soumission de recherche via les formulaires du site.
- `events/recherche-interne-page` : arrivée sur une page de résultats avec paramètre `q` ; ne contient **pas** les mots recherchés.
- `events/newsletter-archives-click` : clic sur un lien de la page newsletter vers son ancre archives, lorsqu'un tel lien existe.

## Vie privée et limites

Aucun mot-clé recherché, email, nom ou montant d'adhésion n'est envoyé dans les événements personnalisés. Ne pas ajouter de paramètres personnels aux événements. Les données de consultation standard et les réglages de conservation sont régis par le service GoatCounter choisi. Vérifier les obligations de transparence et les conditions RGPD avant activation, puis mettre à jour la notice de confidentialité. Le suivi des clics ne prouve pas une inscription ni un paiement. Les événements ne couvrent que les pages construites avec le layout Jekyll commun et les interactions prévues.
