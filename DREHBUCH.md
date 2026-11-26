# Vom Feature zum GitHub Release (15 Minuten)

## Vor dem Meeting: Bühne vorbereiten

- Ein frisches GitHub-Demorepo mit `main` als Standardbranch verwenden. Git, Python 3
  und Schreib-/Mergezugriff bereithalten. Die Befehle laufen im Repo-Stamm in PowerShell.
- Unter **Settings → Actions → General** GitHub Actions und die Action
  `googleapis/release-please-action` zulassen. Unter **Workflow permissions**
  die Option **Allow GitHub Actions to create and approve pull requests** aktivieren.
  Die Schreibrechte stehen im Workflow; ein persönlicher Token ist nicht nötig.
- Falls das Sample noch nicht auf GitHub liegt: `git remote -v` prüfen, dann die
  Ausgangsdateien **ohne Feature-Commit** auf `main` bringen:

  ```powershell
  git add .github .gitignore .release-please-manifest.json release-please-config.json version.txt hello.py README.md DREHBUCH.md
  git commit -m "chore: Demo vorbereiten"
  git push -u origin main
  ```

- **Probe:** Unter **Actions → Release Please** muss der Lauf erfolgreich sein.
  Nach diesem `chore:` allein gibt es noch keinen Release-PR. Im Browser die Tabs
  **Actions**, **Pull requests** und **Releases** öffnen.

## 1 · Ausgangslage zeigen (2 Min.)

```powershell
python hello.py
python hello.py --version
```

**Erwartung:** `Hello, World!` und `0.0.0`. Das ist der unveröffentlichte Startstand,
kein Release-Tag. **Ansage:** „Wir ergänzen jetzt einen Namen. Weder die Version
noch das Changelog fassen wir an.“

## 2 · Ein Feature liefern (4 Min.)

```powershell
git switch -c demo/begruessung
```

In [hello.py](./hello.py) die beiden Zeilen `parser.parse_args()` und
`print("Hello, World!")` durch diese drei ersetzen (innerhalb von `main`):

```python
    parser.add_argument("--name", default="World")
    args = parser.parse_args()
    print(f"Hello, {args.name}!")
```

```powershell
python hello.py               # Hello, World!
python hello.py --name Team   # Hello, Team!
git add hello.py
git commit -m "feat: Begruessung mit Namen ermoeglichen"
git push -u origin demo/begruessung
```

Einen Feature-PR gegen `main` öffnen. **Squash and merge** wählen und im Dialog
`feat: Begruessung mit Namen ermoeglichen` als Commit-Titel beibehalten.
Entscheidend ist die Nachricht, die auf `main` landet, nicht der Branchname.

## 3 · Den Vorschlag lesen, noch nicht mergen (4 Min.)

Nach dem grünen Actions-Lauf den **neuen, vom Bot geöffneten Release-PR** zeigen.
Unter **Files changed** gemeinsam drei Dinge suchen:

| Datei | Was ist neu? |
| --- | --- |
| `CHANGELOG.md` | Das Feature steht in den Release Notes. |
| `version.txt` | Die CLI erhält den vorgeschlagenen Stand `1.0.0`. |
| `.release-please-manifest.json` | Release Please merkt sich `1.0.0` für das Root-Paket. |

**Frage ans Team:** „Ist `v1.0.0` schon veröffentlicht?“ Im Tab **Releases**
zeigen: noch nicht. `1.0.0` ist als erste Version konfiguriert. Erst danach gelten
die normalen Sprünge: `fix:` → Patch, `feat:` → Minor, `feat!:` → Major.

## 4 · Veröffentlichen und nachweisen (3 Min.)

Den **Release-PR** unverändert mergen, dann den nächsten Lauf von **Release Please**
abwarten. Unter **Releases** das Release `v1.0.0` mit seinen Notes öffnen.
Lokal denselben Stand prüfen:

```powershell
git switch main
git pull --ff-only
git fetch --tags
git tag --points-at HEAD       # v1.0.0 (direkt nach dem Release-Merge)
python hello.py --version     # 1.0.0
python hello.py --name Team   # Hello, Team!
```

**Schlusssatz:** „Das Feature löst den Vorschlag aus; der Merge des Release-PRs
ist unsere Freigabe. Tag, Changelog und App-Version gehören jetzt zum selben Stand.“

## Falls die Demo stockt

- **Kein Lauf:** Liegt der Commit auf `main`, und sind Actions aktiviert?
- **Grüner Lauf ohne PR:** Den tatsächlichen Squash-Commit auf `main` prüfen.
  Fehlt `feat:`, das nicht veröffentlichte Feature mit einem weiteren gültigen
  Feature-Commit ergänzen; keine Historie umschreiben.
- **403 beim Anlegen des PRs:** Die PR-Freigabe aus der Vorbereitung und mögliche
  Organisationsregeln prüfen. Danach den fehlgeschlagenen Job erneut ausführen.
- **Für eine zweite Vorführung:** Die Ausgangsdateien vom `chore:`-Commit in ein
  neues, leeres Demorepo übernehmen (ohne `.git`, Tags oder Changelog). Keine
  vorhandenen Releases löschen und `main` nicht zurücksetzen.
