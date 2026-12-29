# Cap EAP — bibliothèques intégrées

`cap-eap.html` est un fichier unique de 5 813 733 octets, bibliothèques
PDF et OCR embarquées en base64 gzip, décompressées à la demande.
Aucun réseau au premier usage : vérifié en `file://` et en HTTP local,
zéro requête externe. Une CSP restrictive dans l'en-tête bloque tout
appel réseau (`default-src 'none'`, `connect-src blob: data:`).

Base applicative : prototype lot 1 nettoyé (accueil et réglages alignés
« sans IA + Copilot365 », code dormant Gemini/cascade et champs de clés
retirés, vision unique), textes CDN remplacés par la mention
« bibliothèques intégrées, aucun réseau requis ».

## Bibliothèques embarquées (français uniquement)

| Bloc dans le fichier | Bibliothèque | Version | Licence | Rôle |
|---|---|---|---|---|
| `asset-pdf` | PDF.js (pdfjs-dist) | 4.10.38 | Apache-2.0 | lecture PDF |
| `asset-pdfworker` | PDF.js worker | 4.10.38 | Apache-2.0 | worker PDF |
| `asset-tess` | Tesseract.js | 5.1.1 | Apache-2.0 | OCR (API) |
| `asset-tessworker` | tesseract.js-core + worker fusionnés | 5.1.1 | Apache-2.0 | moteur WASM LSTM non-SIMD |
| `asset-tessworkersimd` | idem, variante SIMD | 5.1.1 | Apache-2.0 | moteur WASM LSTM SIMD |
| `asset-fra` | @tesseract.js-data/fra | 1.0.0 (best_int) | MIT | données langue française seules |

Aucune autre langue OCR. Licences complètes dans `licences/` et
reprises en bas du fichier (section « Crédits et licences »), avec
mention de la modification du worker Tesseract (Apache-2.0 §4).

## Montage

- Assets en `<script type="text/plain">` base64 gzip, blob URL à la
  demande (`__assetUrl`, décompression `DecompressionStream('gzip')`).
- Worker Tesseract fusionné core + worker (SIMD et non-SIMD, choix par
  test `WebAssembly.validate`) : aucun `importScripts` imbriqué,
  fonctionne en `file://`.
- Données `fra` amorcées dans IndexedDB (`keyval-store`/`keyval`,
  clé `./fra.traineddata`), `cacheMethod: 'readOnly'`.
- Worker PDF.js en blob : en `file://`, repli « fake worker » fil
  principal (extraction vérifiée, plus lente sur gros PDF) ; en HTTP,
  worker normal.

## Tests (dossier fictif)

- PDF texte à police embarquée : 1 092 caractères extraits, sans OCR.
- PDF scanné fictif : OCR français, 98 caractères reconnus.
- Génération du rapport : 14 ancres de chapitres rendues.
- Zéro requête réseau externe dans les deux modes.

## Limites

- Polices PDF non embarquées (standard_fonts) et CMaps non inclus :
  certains PDF anciens peuvent extraire peu de texte puis basculer en OCR.
- Mises à jour des bibliothèques = régénérer le fichier
  (`docs/REGENERATION.md`).
- Poste Windows Edge/Chrome récent recommandé (WASM, DecompressionStream).
