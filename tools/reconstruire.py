#!/usr/bin/env python3
"""Cap EAP — extraction / reconstruction du fichier unique intégré.

Aucun réseau. Deux usages :

1) Extraire les 6 bibliothèques embarquées d'un cap-eap.html existant
   (fichiers .gz tels quels, réutilisables à l'identique) :
       python3 tools/reconstruire.py extraire cap-eap.html assets/

2) Reconstruire cap-eap.html depuis le modèle source et un dossier
   d'assets .gz (un fichier par bloc, nommé asset-<nom>.gz) :
       python3 tools/reconstruire.py reconstruire source/cap-eap-modele.html assets/ cap-eap.html

Pour mettre à jour une bibliothèque : remplacer le .gz correspondant
par `gzip -9 -c nouveau-fichier > assets/asset-<nom>.gz`, reconstruire,
puis retester (voir docs/REGENERATION.md). Le worker Tesseract est
fusionné avec le core WASM : ne pas le remplacer par le worker amont
brut sans refaire la fusion (voir docs/REGENERATION.md, point incertain).
"""
import base64
import pathlib
import re
import sys

ASSETS = ["asset-pdf", "asset-pdfworker", "asset-tess",
          "asset-tessworker", "asset-fra", "asset-tessworkersimd"]
BLOC = re.compile(r'(<script type="text/plain" id="(asset-[^"]+)">)(.*?)(</script>)', re.S)


def extraire(html_path: str, out_dir: str) -> None:
    texte = pathlib.Path(html_path).read_text(encoding="utf-8")
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    trouves = []
    for _ouvre, nom, payload, _ferme in BLOC.findall(texte):
        gz = base64.b64decode(payload.strip())
        (out / f"{nom}.gz").write_bytes(gz)
        trouves.append(nom)
        print(f"{nom}.gz : {len(gz)} octets")
    manquants = [a for a in ASSETS if a not in trouves]
    if manquants:
        sys.exit(f"Blocs absents du fichier : {manquants}")


def reconstruire(modele_path: str, assets_dir: str, out_path: str) -> None:
    texte = pathlib.Path(modele_path).read_text(encoding="utf-8")
    assets = pathlib.Path(assets_dir)

    def rempl(m: re.Match) -> str:
        nom = m.group(2)
        gz_path = assets / f"{nom}.gz"
        if not gz_path.exists():
            sys.exit(f"Asset manquant : {gz_path}")
        b64 = base64.b64encode(gz_path.read_bytes()).decode("ascii")
        return m.group(1) + b64 + m.group(4)

    resultat, n = BLOC.subn(rempl, texte)
    if n != len(ASSETS):
        sys.exit(f"{n} blocs remplacés, {len(ASSETS)} attendus")
    if "[BASE64-GZIP:" in resultat:
        sys.exit("Marqueur non remplacé dans le résultat")
    pathlib.Path(out_path).write_text(resultat, encoding="utf-8")
    print(f"{out_path} : {len(resultat.encode('utf-8'))} octets, {n} assets intégrés")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "extraire":
        extraire(sys.argv[2], sys.argv[3])
    elif len(sys.argv) == 5 and sys.argv[1] == "reconstruire":
        reconstruire(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        sys.exit(__doc__)
