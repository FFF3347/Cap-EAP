# Cap EAP

Outil local de préparation de l'EAP (Entretien Annuel de Performance),
version **v32** du 31/12/2026.

Dépôt public : https://github.com/FFF3347/Cap-EAP

**Page d’accueil publique : https://fff3347.github.io/Cap-EAP/accueil.html**
(racine https://fff3347.github.io/Cap-EAP/ = même accueil via `index.html`),
avec bouton « Lancer Cap EAP » vers `cap-eap.html`.

- **Sans IA, hors ligne, souverain** : moteur algorithmique local,
  aucun appel réseau, aucune clé API. C'est le mode principal recommandé.
- **Copilot365 en option** : prompt prêt à copier-coller manuellement,
  utile surtout sur gros dossier. Sur dossier maigre, le sans IA suffit.
- **Vision unique** par rapport : Salarié (vécu, demandes, projet)
  OU Manager (évaluation, décisions, vigilance).

## Accueil

`accueil.html` (et `index.html`) est la page d’accueil autonome : présentation illustrée, bouton de lancement vers `cap-eap.html`, lien dépôt. L’onglet **Accueil** de l’outil présente aussi Cap EAP et le lien public.

## Utilisation

1. Ouvrir `accueil.html` puis **Lancer Cap EAP**, ou directement `cap-eap.html` (double-clic, aucun serveur).
2. Onglet **Mes documents** : déposer les pièces EAP (PDF, DOCX, XLSX, TXT),
   glisser-déposer ou bouton d'ajout. Extraction locale, OCR français
   si document scanné, avec popup de progression.
3. Choisir vision et moteur, générer le rapport.
4. Exporter en PDF, Word ou HTML autonome ; brouillon MyHR éditable.

## Ce que fait la v32

- Page d’accueil publique autonome `accueil.html` / `index.html`, inspirée de la Moulinette Retraite IEG : à quoi ça sert, fonctionnalités illustrées, 3 étapes, schéma, confidentialité, FAQ, lancement direct.

- Consolidation C01 et PIF avant rédaction, étape visible dans le log
  (pièces, éléments dédoublonnés, période couverte, conflits).
- Rapport cité pièce par pièce, faits récents (3 dernières années)
  pour les rubriques courantes, historique long en résumé.
- Mode dossier maigre automatique (ex. EA réalisé + EA vierge) :
  rapport court, bilan, brouillon prêt à copier, questions au manager,
  pièces manquantes ciblées.
- Risque retraite/transmission seulement si départ explicite cité,
  avec mini-frise Temporal Nexus.
- Objectifs SMART en pyramide (socle : sécurité du salarié),
  dictionnaire métier APA conditionnel au métier détecté dans les pièces,
  compétences 10 métier + 10 transverses avec correspondance des niveaux.
- Aucune notion de source externe dans le rapport : citations des pièces
  du dossier seulement.
- Questions du formulaire EAP séparées des réponses du salarié.

## Confidentialité

Tout reste sur le poste : aucun envoi, aucun compte, aucune clé.
Les documents déposés ne quittent pas le navigateur.

## Fichiers

- `accueil.html` / `index.html` — page d’accueil publique autonome.
- `cap-eap.html` — l'outil complet, autonome.
- `cap-eap.zip` — le même fichier compressé.
- `MODOP.md` — mode opératoire détaillé.
- `flyer-cap-eap.html` — flyer A4 imprimable.
- `modop-cap-eap.html` — mode opératoire illustré.
- `bandeau-cap-eap.svg` / `bandeau-cap-eap.html` — bandeau de communication 1800×480.
- `cap-eap-kit-comm.zip` — kit communication complet.

## Licence

© 2026-2027 Frédéric LALANNE.

- **Code source** : [PolyForm Noncommercial License 1.0.0](LICENSE) —
  usage, copie, modification et distribution autorisés à des fins
  **non commerciales uniquement**.
- **Contenus** (documentation, modes opératoires, flyers, visuels et
  textes) : [Creative Commons BY-NC-SA 4.0](LICENSE-CONTENTS.md) —
  attribution, pas d'utilisation commerciale, partage dans les mêmes
  conditions.

Tout usage commercial du code ou des contenus est interdit sans
autorisation écrite préalable de Frédéric LALANNE.

Les composants tiers embarqués, notamment PDF.js et Tesseract (OCR), restent régis par leurs licences propres, inchangées (voir le dossier `licences/`).
