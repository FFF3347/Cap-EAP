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

© 2026-2027 Frédéric LALANNE, titulaire des droits sur les éléments originaux de ce dépôt.

- **Code** (code source et éléments logiciels originaux) : [PolyForm Noncommercial 1.0.0](LICENSE) — utilisation, modification et redistribution à des fins **non commerciales uniquement**, dans les conditions du texte officiel reproduit dans `LICENSE`.
- **Contenus** (textes, documentation, contenus éditoriaux et visuels originaux) : [CC BY-NC-SA 4.0](LICENSE-CONTENTS.md) — attribution, usage non commercial, partage des adaptations dans les mêmes conditions (ShareAlike), texte juridique complet reproduit dans `LICENSE-CONTENTS.md`.
- Dans les fichiers mixtes (HTML), le code relève de la première licence et les contenus de la seconde.
- **Permission additionnelle du titulaire : l'usage métier interne au sein d'Enedis est autorisé**, y compris l'utilisation, la copie interne, la modification et la redistribution interne dans le cadre des missions Enedis, pour les seuls éléments originaux de Frédéric LALANNE.
- Cette permission ne couvre ni la vente, ni la prestation pour un tiers, ni l'exploitation commerciale, ni la diffusion hors Enedis. **Tout autre usage commercial est interdit sans autorisation écrite préalable de Frédéric LALANNE.**
- **Non-rétroactivité** : cette licence vaudra pour les versions diffusées à compter de la fusion de la PR qui l'introduit ; elle ne prétend pas régir rétroactivement les copies antérieures.
- Les éléments de tiers, notamment PDF.js et Tesseract (OCR) embarqués (voir le dossier `licences/`), restent soumis à leurs licences et droits respectifs, inchangés ; ils ne sont pas couverts par les licences ci-dessus.
