# .github

What all Parareal Systems projects share.

## Community files

GitHub shows these in every public project that has no file of its own: [CONTRIBUTING](CONTRIBUTING.md), [CODE_OF_CONDUCT](CODE_OF_CONDUCT.md), [SECURITY](SECURITY.md), the issue and pull request templates, and the sponsor button. [profile/README.md](profile/README.md) is the organization's page.

A licence, `CODEOWNERS` and `dependabot.yml` are not shared by GitHub: each project keeps its own.

## Pipelines

Workflows for projects to call. Each file starts with what it does and the permissions the calling job has to give.

| Workflow | What it does | Used by |
|---|---|---|
| [`node-site.yml`](.github/workflows/node-site.yml) | installs, checks and builds a Node project, and keeps its site | Parley, game-asset-engine, table-top-assistant; pulumi-github, for its tests only |
| [`pages-deploy.yml`](.github/workflows/pages-deploy.yml) | puts that site on GitHub Pages | Parley, game-asset-engine, table-top-assistant, parareal-systems.github.io |
| [`container-image.yml`](.github/workflows/container-image.yml) | builds, tests and pushes a Docker image | Parley, game-asset-engine, table-top-assistant |
| [`helm-lint-test.yml`](.github/workflows/helm-lint-test.yml) | lints changed charts and installs them in a test cluster | smarty-home |
| [`helm-release.yml`](.github/workflows/helm-release.yml) | publishes new chart versions | smarty-home |
| [`blender-extension.yml`](.github/workflows/blender-extension.yml) | builds and tests a Blender add-on, and publishes new versions as releases | Layfigure, LayfigureImport, LayfigureTutorials |

```yaml
jobs:
  build:
    uses: Parareal-Systems/.github/.github/workflows/node-site.yml@main
    with:
      commands: npm run build
      site: dist
  deploy:
    needs: build
    if: github.ref == 'refs/heads/main' && github.event_name != 'pull_request'
    permissions: { pages: write, id-token: write }
    uses: Parareal-Systems/.github/.github/workflows/pages-deploy.yml@main
```

`node-site.yml` also puts the organization's icon ([site-icon/](site-icon)) on every page of the site. A project that wants its own just links to it in its pages, with `<link rel="icon" ...>`.

**Changing one:** projects use `main`, so a merge here reaches all of them at once. Try it first: point a project's pull request at your branch (`@my-branch`), and put it back before merging. When an input changes its name or meaning, change the projects that use it too.

Triggers, concurrency and settings stay in each project.
