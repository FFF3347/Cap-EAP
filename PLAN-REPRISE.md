> **Licence tranchée — voir [`LICENSE`](LICENSE) et [`LICENSE-CONTENTS.md`](LICENSE-CONTENTS.md) à la racine de ce dépôt.**
> Décision de Fred : code sous PolyForm Noncommercial 1.0.0, contenus sous CC BY-NC-SA 4.0, © 2026-2027 Frédéric LALANNE ; tout usage commercial est interdit sans autorisation écrite préalable de Frédéric LALANNE. Permission additionnelle : l'usage métier interne au sein d'Enedis est autorisé pour les seuls éléments originaux de Frédéric LALANNE ; la vente, la prestation pour un tiers, l'exploitation commerciale et la diffusion hors Enedis sont exclues. Les propositions et mentions contraires ci-dessous (absence de licence, options MIT / EUPL-1.2 / GPL, licence « à choisir / à valider ») sont **périmées et ne font pas foi** ; ce document est conservé pour trace. Non-rétroactivité : voir la section « Licence » du [`README.md`](README.md).

---

# ⚠️ Document interne historique — à ne pas prendre pour l'état actuel

> **Avertissement ajouté le 2027-01-02 (audit P1/P3, PR brouillon).**
> Ce plan de reprise est un document de pilotage interne, conservé pour
> traçabilité. Il **contredit l'état public actuel** : Cap EAP v32 est
> publié en public et en diffusion/tests, avec PDF/OCR embarqués et
> aucun chargement réseau. Ne pas diffuser ce plan comme documentation
> produit, ne pas en citer les éléments de pilotage ni les métriques.
> Références à jour : `README.md` et `MODOP.md`.
> Décision en attente de Fred : conserver ici avec cet avertissement,
> déplacer hors du dépôt public, ou supprimer (aucune suppression
> n'est faite dans cette PR).

---

# Cap EAP — plan de reprise (Fred pilote, 29/12/2026)

Dépôt privé tant que Fred n'a pas validé un passage public.
Aucune diffusion collègues sans validation des documents par Fred.

## État des lieux

- Socle local sans IA : extraction locale des pièces, relevé de faits cités
  pièce et ligne, rapport 17 chapitres, 16 graphes, fiche A4 Repères et
  tableau de bord NR/RPC, Temporal Nexus, SMART PIH 2030, simulation jury
  grille /25, Vision 360 passeport carrière, recherche par mot-clé.
- Copilot365 en option, copier-coller, prompt sous 128 000 caractères.
- Mesuré sur dossier réel (34 pièces, par Frédéric) : sans IA 19 180 mots,
  477 citations, 10 « à confirmer », instantané ; Copilot plus fluide mais
  59 « à confirmer ». Le socle local est le produit, Copilot le bonus.
- Écarts prototype contre annonce : accueil « Gemini avec ta clé », double
  vision, code dormant Gemini + cascade Groq/NVIDIA/OpenRouter/Cloudflare
  avec champs de clés cachés, hors-ligne surestimé (PDF.js et OCR via CDN
  au premier usage), vocabulaire interne Enedis assumé, licence absente.
- Bug latent : un ancien réglage moteur « gemini » en mémoire navigateur
  plantait l'initialisation (option inexistante).
- Flyer et modop nettoyés le 29/12 : alignés sans IA + Copilot365,
  vision unique, CDN dit honnêtement.

## Lots priorisés

1. **Alignement prototype + purge du code dormant** — préparé dans
   `Cap-EAP-lot1/` : accueil et réglages alignés, champs de clés et appels
   Gemini/cascade retirés, moteur par défaut local, vision unique,
   mention CDN honnête. On verra : un prototype qui dit exactement ce
   qu'il fait, aucune clé nulle part, syntaxe vérifiée.
2. **Tests sur dossier fictif** — jeu de pièces inventées (C01, entretien,
   CERNE, RPC), génération locale complète, citations vérifiées ligne à
   ligne, exports PDF/Word/HTML, prompt Copilot sous la limite. On verra :
   un rapport de test reproductible, sans dossier réel.
3. **Intégration dépôt privé + Espace ENEDIS** — lot 1 déposé dans le
   dépôt privé Cap-EAP, carte ajoutée à l'Espace ENEDIS, flyer/modop
   nettoyés inclus. On verra : le projet suivi comme les autres outils.
4. **Espace commun avec Frédéric** — son espace Cap EAP en lecture/écriture,
   retour sur le lot 1, répartition : Fred pilote produit et diffusion,
   Frédéric challenge métier. On verra : un cadre écrit, pas d'ambiguïté.
5. **Challenge collègues** — après validation flyer/modop par Fred,
   test par quelques collègues sur leurs dossiers, retours consignés.
   On verra : les écarts réels d'usage avant toute diffusion large.
6. **Passage public éventuel** — seulement sur décision de Fred :
   licence à choisir, vocabulaire interne assumé ou neutralisé,
   relecture sensibilité complète. On verra : une checklist signée.

## Recommandation

Lot 1 en premier : tant que le prototype contredit l'annonce, tout test
collègue ou dépôt public hérite du malentendu « clé Gemini ». Le lot est
préparé et relu ; il ne manque que l'accord de Fred pour l'appliquer au
dépôt privé.

## Retouches de relecture intégrées au lot 1

- En-tête et code mort double vision retirés partout, README aligné
  (plus de « hors ligne » ni de vigilance périmée).
- Bug préexistant corrigé : `modeSynthese` non déclaré plantait les
  boutons de mode en module strict.
- « Tout effacer » purge aussi les anciennes clés API stockées par
  l'ancienne version.
- À ajouter au lot 2 : ancien réglage moteur, CDN coupé ou proxy
  d'entreprise, navigateurs du poste, épinglage Tesseract et licences
  PDF.js/Tesseract, avertissement poste partagé (cache navigateur).
- Ordre à arbitrer par Fred : retour de Frédéric avant ou après
  l'ajout à l'Espace ENEDIS.
