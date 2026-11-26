# From first release to first breaking change (about 20 minutes)

## Before the meeting

- Use a demo repository with `main` as its default branch. You'll need Git,
  Python 3, and permission to push and merge. Run the PowerShell commands from
  the repository root.
- Under **Settings → Actions → General**, allow GitHub Actions and
  `googleapis/release-please-action`. Under **Workflow permissions**, enable
  **Allow GitHub Actions to create and approve pull requests**. The workflow
  requests the write permissions it needs; no personal access token is required.
- This repository already has a starting commit. **Only if you're setting up a
  fresh repository**, check `git remote -v` and push the starting files to `main`
  without a feature commit:

  ```powershell
  git add .github .gitignore .release-please-manifest.json release-please-config.json version.txt hello.py README.md DEMO.md
  git commit -m "chore: prepare release demo"
  git push -u origin main
  ```

- **Rehearsal check:** Look for a successful run under **Actions → Release Please**.
  A `chore:` commit alone should not open a release PR. Open **Actions**,
  **Pull requests**, and **Releases** in separate browser tabs.

## 1. Show the starting point (2 minutes)

```powershell
python hello.py
python hello.py --version
```

**Expect:** `Hello, World!` and `0.0.0`. This is the working version, not a
published release. **Say:** “Let's greet someone by name without touching the
version or the changelog.”

## 2. Ship a feature (4 minutes)

```powershell
git switch -c demo/greeting
```

In [hello.py](./hello.py), replace `parser.parse_args()` and
`print("Hello, World!")` inside `main` with:

```python
    parser.add_argument("--name", default="World")
    args = parser.parse_args()
    print(f"Hello, {args.name}!")
```

```powershell
python hello.py               # Hello, World!
python hello.py --name Team   # Hello, Team!
git add hello.py
git commit -m "feat: greet people by name"
git push -u origin demo/greeting
```

Open a feature PR against `main`. Choose **Squash and merge** and keep
`feat: greet people by name` as the commit title. Release Please reads the
commit message that lands on `main`, not the branch name.

## 3. Inspect the proposal before merging (4 minutes)

Once the workflow succeeds, open the **release PR created by the bot**.
Under **Files changed**, ask the team to find these three changes:

| File | What changed? |
| --- | --- |
| `CHANGELOG.md` | The greeting feature appears in the release notes. |
| `version.txt` | The CLI's proposed version is `1.0.0`. |
| `.release-please-manifest.json` | Release Please records `1.0.0` for the root package. |

**Ask:** “Can anyone download `v1.0.0` yet?” Switch to **Releases** to show
that it hasn't been published. The first version is configured as `1.0.0`.
After that, `fix:` means a patch bump, `feat:` a minor bump, and `feat!:` a major bump.

## 4. Publish and verify (3 minutes)

Merge the **release PR** without editing it. Wait for the next **Release Please**
run, then open `v1.0.0` under **Releases** and show its notes. Verify it locally:

```powershell
git switch main
git pull --ff-only
git fetch --tags
git tag --points-at HEAD      # v1.0.0 immediately after the release merge
python hello.py --version     # 1.0.0
python hello.py --name Team   # Hello, Team!
```

## 5. Introduce a breaking change: v1.0.0 to v2.0.0 (5 minutes)

Start from the updated `main` in step 4. **Ask:** “What happens to scripts that
call `hello.py --name Team` if we make the name a positional argument instead?”

```powershell
git switch -c demo/positional-name
```

In [hello.py](./hello.py), replace `parser.add_argument("--name", default="World")`
with `parser.add_argument("name", nargs="?", default="World")`. Leave the version
files alone. Try both interfaces before committing:

```powershell
python hello.py              # Hello, World! (still works)
python hello.py Team         # Hello, Team! (new syntax)
python hello.py --name Team  # Expected error: unrecognized arguments: --name
$LASTEXITCODE                # 2: the v1 invocation no longer works
```

```powershell
git add hello.py
git commit -m "feat!: accept the name as a positional argument" -m "BREAKING CHANGE: Use 'hello.py Team' instead of 'hello.py --name Team'."
git push -u origin demo/positional-name
```

Open a PR against `main`. When you **Squash and merge**, keep the `feat!:` title
and the `BREAKING CHANGE:` paragraph in the squash commit. Open the next
**release PR**: check that it proposes **2.0.0**, not `1.1.0`, and find the
migration instruction in the changelog. **Pause here before publishing.**

Merge the release PR, wait for the workflow, and open `v2.0.0` under **Releases**.
The earlier `v1.0.0` is still available. Verify the new release locally:

```powershell
git switch main
git pull --ff-only
git fetch --tags
git tag --points-at HEAD     # v2.0.0 immediately after the release merge
python hello.py --version    # 2.0.0
python hello.py Team         # Hello, Team!
```

**Wrap up:** “The old command stopped working. We told Release Please that in
the commit, and it proposed a major version with instructions for users.”

## If the demo stalls

- **No workflow run:** Check that the commit reached `main` and Actions is enabled.
- **Successful run, no PR:** Inspect the squash commit on `main`. If it lost
  the `feat:` prefix, make a small follow-up feature change with a valid `feat:`
  message rather than rewriting history.
- **403 when creating the PR:** Check the PR permission from the setup step
  and any organization restrictions, then rerun the failed job.
- **Running the demo again:** Copy the starting files from before the first
  feature into a fresh repository, without `.git`, tags, or a generated
  changelog. Leave existing releases and `main` intact.
