# Publish Checklist

Before pushing this kit to your GitHub account:

1. Replace publish placeholders in:
   - `plugins/manuscript-harness/.codex-plugin/plugin.json`
2. Decide the repository name and homepage URL.
3. Add a license file if you want public redistribution.
4. Optionally add screenshots or icons for the plugin interface.
5. Test `scripts/init_project.py` with your preferred config.
6. Add one or two real journal profiles beyond `ijs.yaml` if desired.
7. If you want a packaged release, create a Git repo inside this folder and push it as a standalone repository.

Recommended next commands after confirmation:

```bash
cd codex/github_packages/manuscript-harness-kit
git init
git add .
git commit -m "Initial manuscript harness kit"
git remote add origin <your-github-repo-url>
git push -u origin main
```
