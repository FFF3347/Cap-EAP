# Cap EAP

Prototype d'aide à la préparation de l'EAP (entretien annuel), reçu de
Frédéric De Pau le 29 décembre 2026 et déposé par Fred.
**Dépôt privé. Aucune diffusion sans validation de Fred.**

## Contenu

- `cap-eap.html` — prototype autonome en fichier unique (5,8 Mo),
  bibliothèques PDF et OCR **intégrées** (français uniquement) :
  aucun réseau nécessaire, même au premier usage, y compris en `file://`.
- `source/cap-eap-modele.html` — modèle source éditable du prototype
  (même code, bibliothèques remplacées par des marqueurs) ; ne pas
  diffuser tel quel, voir `docs/REGENERATION.md`.
- `tools/reconstruire.py` — extraction / reconstruction du fichier
  intégré, sans réseau.
- `docs/INTEGRATION.md` — bibliothèques embarquées, montage, tests, limites.
- `docs/REGENERATION.md` — comment régénérer `cap-eap.html`.
- `licences/` — licences des bibliothèques embarquées.
- `modop-cap-eap.md`, `flyer-cap-eap.html`, `logo-cap-eap.svg` —
  mode opératoire, flyer, logo (versions en place ; kit de communication
  en préparation, à déposer après validation de Fred).

## Principe

Socle local sans IA, instantané et hors ligne, plus option Copilot365
en copier-coller. Aucune clé, aucun quota. Vision unique salarié OU
manager. Rapport cité pièce par pièce, 17 chapitres, 16 graphes, fiche
A4 Repères et tableau de bord NR/RPC, simulation jury grille /25,
Vision 360 passeport carrière.

Résultats mesurés sur dossier réel (34 pièces) : sans IA 19 180 mots,
477 citations, 10 « à confirmer » ; Copilot plus fluide mais 59
« à confirmer ». Le socle local est le produit, Copilot le bonus rédaction.

## Données

Extraction locale des documents déposés, aucun envoi externe dans le
socle local. Ne déposer aucun dossier réel dans ce dépôt.
