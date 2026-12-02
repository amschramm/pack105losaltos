from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
site = root / "dist"
for name in ("index.html", "style.css", "app.js"):
    assert (site / name).is_file(), f"Missing site file: {name}"
source = (site / "app.js").read_text()
assets = re.findall(r'assets/([^"\s<>]+\.webp)', source)
# Activity images are selected dynamically by the artwork map.
assets += [f"{name}.webp" for name in re.findall(r"\['([^']+)',", source.split("const illustrations=", 1)[1].split(";", 1)[0])]
assets = [asset for asset in assets if "${" not in asset]
for asset in assets:
    assert (site / "assets" / asset).is_file(), f"Missing asset: {asset}"
for path in [*site.glob("*.html"), *site.glob("*.js")]:
    assert "docs.google.com/spreadsheets/" not in path.read_text(), f"Private spreadsheet link in {path.name}"
print(f"Site files and {len(set(assets))} image references checked.")
