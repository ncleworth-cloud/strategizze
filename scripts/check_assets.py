"""Bloque la publication si index.html référence un asset absent.
Signale aussi les fichiers orphelins de assets/ (sans bloquer)."""
import re, sys, pathlib
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
html = (root / "index.html").read_text(encoding="utf-8")
refs = set(re.findall(r'assets/[\w\-./]+\.(?:png|jpe?g|svg|webp|gif|ico|pdf)', html))
missing = sorted(r for r in refs if not (root / r).exists())
files = {f"assets/{p.name}" for p in (root / "assets").iterdir() if p.is_file()}
orphans = sorted(files - refs)
for o in orphans: print(f"::warning::Asset non référencé : {o}")
if missing:
    for m in missing: print(f"::error::Asset manquant : {m}")
    sys.exit(1)
print(f"OK — {len(refs)} assets référencés, tous présents.")
