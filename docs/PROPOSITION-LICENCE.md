> **Licence tranchée — voir [`../LICENSE`](../LICENSE) et [`../LICENSE-CONTENTS.md`](../LICENSE-CONTENTS.md) à la racine de ce dépôt.**
> Décision de Fred : code sous PolyForm Noncommercial 1.0.0, contenus sous CC BY-NC-SA 4.0, © 2026-2027 Frédéric LALANNE ; tout usage commercial est interdit sans autorisation écrite préalable de Frédéric LALANNE. Permission additionnelle : l'usage métier interne au sein d'Enedis est autorisé pour les seuls éléments originaux de Frédéric LALANNE ; la vente, la prestation pour un tiers, l'exploitation commerciale et la diffusion hors Enedis sont exclues. Les propositions et mentions contraires ci-dessous (absence de licence, options MIT / EUPL-1.2 / GPL, licence « à choisir / à valider ») sont **périmées et ne font pas foi** ; ce document est conservé pour trace. Non-rétroactivité : voir la section « Licence » du [`README.md`](../README.md).

---

# Proposition de licence — à valider par Fred (aucune licence imposée)

> État au 2027-01-02 : le dépôt public ne contient **pas de licence
> couvrant le code propre de Cap EAP**. Le dossier `licences/` ne couvre
> que les composants tiers embarqués (PDF.js, Tesseract). Sans licence,
> le droit d'auteur s'applique par défaut : le code est visible mais
> sa réutilisation par des tiers n'est pas autorisée.
> **Ce document propose, il ne tranche pas.** Aucun fichier `LICENSE`
> définitif n'est ajouté tant que Fred n'a pas choisi.

## Point de vigilance préalable

Avant tout choix, vérifier qui détient les droits sur ce code
(développeur interne, outil métier) et si une diffusion sous licence
libre est compatible avec le cadre employeur. Ce point conditionne
toutes les options ci-dessous.

## Options comparées

| Option | Réutilisation par des tiers | Modifications | Points d'attention |
| --- | --- | --- | --- |
| **MIT** | Libre, y compris commerciale | Peuvent rester fermées | Simple et lisible ; aucune obligation de reverser les améliorations |
| **Apache-2.0** | Libre, y compris commerciale | Peuvent rester fermées | Comme MIT, plus clause brevets et mentions NOTICE ; cohérente avec les licences des composants tiers embarqués |
| **GPL-3.0** | Libre | Toute redistribution doit rester sous GPL (copyleft) | Protège contre la fermeture, mais peut freiner une reprise interne/entreprise |
| **EUPL-1.2** | Libre | Copyleft, pensée pour le secteur public européen | Adaptée aux administrations ; moins connue des développeurs |
| **Aucune licence (statu quo)** | Non autorisée malgré la visibilité publique | — | À assumer explicitement dans le README si c'est le choix, pour éviter toute ambiguïté |
| **Licence restrictive « usage interne »** | Limitée au périmètre écrit | Selon rédaction | Nécessite une rédaction soignée ; pas de modèle standard |

## Recommandation à arbitrer

Si l'objectif est la diffusion et la reprise par d'autres équipes :
**Apache-2.0** (cohérence avec les composants tiers) ou **MIT**
(simplicité). Si l'objectif est d'empêcher toute fermeture :
**GPL-3.0** ou **EUPL-1.2**. Si le cadre employeur ne permet pas
une licence libre : statu quo assumé et écrit noir sur blanc.

## Décision attendue de Fred

1. Choix de l'option ci-dessus (ou autre).
2. Titulaire à mentionner dans l'en-tête de licence.
3. Ensuite seulement : ajout du fichier `LICENSE` et mention README,
   dans une PR séparée validée.
