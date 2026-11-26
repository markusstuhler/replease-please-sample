# Hands-on Release Please demo

When does a commit become a release? In this demo, you add a feature to a
Python CLI. Release Please proposes a version, and your team decides when to
publish it by merging the release pull request.

**Start here:** [Meeting walkthrough](./DEMO.md) (about 20 minutes, from `v1.0.0` to the first breaking change in `v2.0.0`).

```powershell
python hello.py            # Hello, World!
python hello.py --version  # 0.0.0 before the first release
```

The app needs only Python 3. The [workflow](./.github/workflows/release-please.yml)
runs on pushes to `main`. With the [`simple` strategy](./release-please-config.json),
the release PR updates [the CLI version](./version.txt) and the
[release manifest](./.release-please-manifest.json) and generates the changelog.
Merging that PR creates the Git tag and GitHub release. Nothing is published to PyPI.
