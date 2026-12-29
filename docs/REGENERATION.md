# Cap EAP — régénérer `cap-eap.html`

Il n'existait pas de script de build livré avec le prototype intégré.
`tools/reconstruire.py` (sans réseau, Python 3 standard) couvre
l'extraction et la reconstruction ; aller-retour vérifié le
2026-12-29 : fichier reconstruit identique à l'octet près
(SHA-256 `eedf5f2d9b72bffb8738c234fbbd7f7a03e6a976cbc4b0075f5085d801c2583e`,
5 813 733 octets).

## Pièces

- `source/cap-eap-modele.html` (181 536 octets) : le prototype complet
  (code, CSP, chargeur `__assetUrl`/`__seedFra`, crédits/licences),
  les 6 blocs `<script type="text/plain" id="asset-…">` contenant un
  marqueur `[BASE64-GZIP:asset-…]` au lieu du payload. C'est ce modèle
  qu'on édite pour faire évoluer l'application.
- 6 assets `.gz`, récupérables à tout moment depuis le fichier livré :

      python3 tools/reconstruire.py extraire cap-eap.html assets/

  | Asset | Contenu | .gz (octets) | Décompressé (octets) |
  |---|---|---:|---:|
  | `asset-pdf.gz` | pdfjs-dist 4.10.38 `build/pdf.min.mjs` | 98 752 | 352 645 |
  | `asset-pdfworker.gz` | pdfjs-dist 4.10.38 `build/pdf.worker.min.mjs` | 402 193 | 1 375 838 |
  | `asset-tess.gz` | tesseract.js 5.1.1 `dist/tesseract.esm.min.js` | 10 632 | 67 175 |
  | `asset-tessworker.gz` | worker Tesseract fusionné au core WASM non-SIMD | 1 502 257 | 4 062 004 |
  | `asset-tessworkersimd.gz` | idem variante SIMD | 1 503 022 | 4 062 384 |
  | `asset-fra.gz` | @tesseract.js-data/fra 1.0.0 best_int (`fra.traineddata` gzippé) | 707 406 | 1 248 107 |

## Reconstruction (à l'identique ou après édition du modèle)

    python3 tools/reconstruire.py extraire cap-eap.html assets/
    # éditer source/cap-eap-modele.html si besoin
    python3 tools/reconstruire.py reconstruire source/cap-eap-modele.html assets/ cap-eap.html

Le script refuse de produire un fichier si un asset manque ou si un
marqueur subsiste.

## Mettre à jour une bibliothèque

1. Récupérer la nouvelle version du paquet (pdfjs-dist, tesseract.js,
   tesseract.js-core, @tesseract.js-data/fra) — seul moment réseau,
   hors du fichier livré.
2. `gzip -9 -c <fichier> > assets/asset-<nom>.gz` pour chaque bloc
   concerné, mettre à jour versions et licences (`licences/`,
   section crédits du modèle, `docs/INTEGRATION.md`).
3. Reconstruire (ci-dessus), puis retester : PDF texte, PDF scanné
   (OCR français), génération du rapport, zéro requête réseau en
   `file://` et en HTTP local.

## Point incertain — fusion du worker Tesseract

Les blocs `asset-tessworker` / `asset-tessworkersimd` ne sont pas les
fichiers amont bruts : le worker de tesseract.js y est fusionné avec
le core WASM (SIMD / non-SIMD) pour supprimer tout `importScripts`
imbriqué, condition du fonctionnement en `file://`. La recette exacte
de cette fusion n'a pas été livrée avec le prototype. Conséquences :

- Tant qu'on réutilise les `.gz` extraits, la reconstruction est exacte
  et sans risque.
- Monter de version tesseract.js / tesseract.js-core exige de refaire
  et revalider cette fusion (ou de récupérer la recette auprès de
  l'auteur du prototype) ; ne pas substituer le worker amont brut.
- PDF.js et les données `fra`, eux, se remplacent fichier pour fichier.
