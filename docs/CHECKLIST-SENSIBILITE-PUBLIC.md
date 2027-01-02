> **Licence tranchée — voir [`../LICENSE`](../LICENSE) et [`../LICENSE-CONTENTS.md`](../LICENSE-CONTENTS.md) à la racine de ce dépôt.**
> Décision de Fred : code sous PolyForm Noncommercial 1.0.0, contenus sous CC BY-NC-SA 4.0, © 2026-2027 Frédéric LALANNE ; tout usage commercial est interdit sans autorisation écrite préalable de Frédéric LALANNE. Permission additionnelle : l'usage métier interne au sein d'Enedis est autorisé pour les seuls éléments originaux de Frédéric LALANNE ; la vente, la prestation pour un tiers, l'exploitation commerciale et la diffusion hors Enedis sont exclues. Les propositions et mentions contraires ci-dessous (absence de licence, options MIT / EUPL-1.2 / GPL, licence « à choisir / à valider ») sont **périmées et ne font pas foi** ; ce document est conservé pour trace. Non-rétroactivité : voir la section « Licence » du [`README.md`](../README.md).

---

# Checklist sensibilité — dépôt public Cap-EAP (audit 2027-01-02)

> PR brouillon P1/P3. Aucune suppression n'est effectuée ici :
> les retraits éventuels sont **proposés** et décidés par Fred.
> Diffusion/tests v32 en cours : ne rien casser.

## Constats vérifiés sur `main` (v32, 2026-12-31)

- [x] `README.md` et `MODOP.md` alignés : hors ligne, PDF/OCR embarqués.
- [ ] `modop-cap-eap.md` mentionnait encore un chargement CDN et des
      résultats chiffrés sur dossier réel → corrigé dans cette PR
      (embarqué, aucun chiffre de dossier).
- [ ] `PLAN-REPRISE.md` : document de pilotage interne public,
      contredit l'état v32 → avertissement ajouté en tête dans
      cette PR ; sort définitif à décider par Fred.
- [ ] Kit comm public (`cap-eap-kit-comm.zip`, `flyer-cap-eap.html`,
      bandeaux) présent avant validation explicite de diffusion →
      à valider ou retirer, décision Fred.
- [ ] Licence du code propre absente → voir
      `docs/PROPOSITION-LICENCE.md`, choix Fred.
- [ ] Doublons assumés ou non : `accueil.html` = `index.html`
      (même contenu), `cap-eap.zip` double `cap-eap.html` (~6 Mo) →
      proposition P3 : publier les binaires en *Releases* GitHub
      plutôt que dans l'arbre, sans rien supprimer avant décision.

## Règles à appliquer avant tout nouveau push public

- [ ] Aucun chiffre, extrait ou métrique issus d'un dossier réel.
- [ ] Aucun document de pilotage interne sans avertissement en tête.
- [ ] Aucun support de communication diffusé avant validation Fred.
- [ ] Vérifier les liens de téléchargement servis (accueil, zip)
      après chaque publication.
- [ ] Licences tierces (`licences/`) conservées et à jour.

## Suppressions proposées (décision Fred, rien n'est supprimé ici)

1. `PLAN-REPRISE.md` du dépôt public (ou déplacement hors dépôt).
2. Éventuellement `cap-eap-kit-comm.zip` si le kit n'est pas validé.
3. À terme, `cap-eap.zip` de l'arbre au profit d'une Release.
