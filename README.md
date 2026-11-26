# Release Please zum Mitmachen

Wann wird aus einem Commit ein Release? In dieser Demo liefert eine kleine Python-CLI
das Feature, GitHub Actions macht den Versionsvorschlag, und das Team entscheidet
per Merge, wann veröffentlicht wird.

**Loslegen:** [Drehbuch für das Meeting](./DREHBUCH.md) · ca. 15 Minuten.

```powershell
python hello.py            # Hello, World!
python hello.py --version  # 0.0.0 vor dem ersten Release
```

Python 3 genügt; die App braucht keine zusätzlichen Pakete. Die
[Action](./.github/workflows/release-please.yml) läuft bei Pushes auf `main`.
Die [Konfiguration](./release-please-config.json) verwendet die Strategie `simple`:
Der Release-PR aktualisiert die von der CLI gelesene [version.txt](./version.txt)
und den [Versionsstand im Manifest](./.release-please-manifest.json) und erzeugt das
Changelog. Beim Merge erstellt Release Please den Git-Tag und das GitHub Release.
Es wird nichts auf PyPI veröffentlicht.
