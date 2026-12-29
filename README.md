<div align="center">

<img src="docs/assets/images/logo.svg" alt="MLVerse logo" width="72" height="72">

# MLVerse

**Explore. Learn. Implement.**

An open-source learning ecosystem for Artificial Intelligence and Machine Learning,
combining video lessons, practical implementations, notes, and learning resources.

[Website](https://shamiulriyad.github.io/MLVerse/) ·
[YouTube](https://www.youtube.com/@shamiulriyaddev) ·
[Repository](https://github.com/shamiulriyad/MLVerse)

</div>

---

## About

**MLVerse** is a central place to learn AI and ML through three connected formats:

- **Video lessons** on the [YouTube channel](https://www.youtube.com/@shamiulriyaddev)
- **Code and notebooks** in this repository
- **Notes and documentation** on the [MLVerse website](https://shamiulriyad.github.io/MLVerse/)

> **Status: publishing lessons.** The website, repository structure, and deployment
> pipeline are in place. The first lesson,
> [K-Means Clustering](https://shamiulriyad.github.io/MLVerse/machine-learning/k-means-clustering/),
> is live; more content is added progressively.

## Published lessons

| Module | Topic | Notes | Video | Code |
| ------ | ----- | ----- | ----- | ---- |
| 01 | K-Means Clustering: Theory and Intuition | [Website](https://shamiulriyad.github.io/MLVerse/machine-learning/k-means-clustering/) · [Quick reference](notes/machine-learning/k-means-clustering.md) | [Watch on YouTube](https://youtu.be/0EebDZBKfHk) | – |
| 02 | Modified K-Means: Farthest-Pair Initialization (K = 2), a proposed method | [Website](https://shamiulriyad.github.io/MLVerse/machine-learning/modified-k-means-clustering/) · [Quick reference](notes/machine-learning/modified-k-means-clustering.md) | [Watch on YouTube](https://youtu.be/YpzPiyNy3OA) | – |

## Features

- **Learning portal**: a documentation website built with
  [MkDocs](https://www.mkdocs.org/) and
  [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/), with a
  custom-designed homepage.
- **Light and dark mode**: a light-first design, with an optional dark mode toggle.
- **Full-text search** across all documentation pages.
- **Rich authoring**: admonitions, content tabs, syntax-highlighted code with copy
  buttons, math (MathJax), and Mermaid diagrams.
- **Organised repository**: dedicated folders for notebooks, code, notes, and resources.
- **Automatic deployment** to GitHub Pages with GitHub Actions on every push to `main`.

## Links

| Resource        | Link                                                                 |
| --------------- | -------------------------------------------------------------------- |
| Website         | <https://shamiulriyad.github.io/MLVerse/> (live once GitHub Pages is enabled) |
| YouTube channel | <https://www.youtube.com/@shamiulriyaddev>                           |
| Repository      | <https://github.com/shamiulriyad/MLVerse>                            |

## Repository structure

```text
MLVerse/
├── .github/
│   └── workflows/
│       └── deploy.yml          # Build & deploy the website to GitHub Pages
├── docs/                       # Website content (Markdown)
│   ├── index.md                # Homepage (rendered by overrides/home.html)
│   ├── getting-started.md
│   ├── roadmap.md
│   ├── resources.md
│   ├── python/index.md
│   ├── foundations/index.md
│   ├── machine-learning/
│   │   ├── index.md
│   │   ├── k-means-clustering.md
│   │   └── modified-k-means-clustering.md
│   ├── deep-learning/index.md
│   ├── projects/index.md
│   └── assets/
│       ├── images/             # Original SVG artwork (logo, favicon, hero
│       │                       # figure, section glyphs, empty-page state)
│       │                       # and the social preview card (SVG + PNG)
│       ├── javascripts/        # MathJax configuration, intro-video player
│       └── stylesheets/        # extra.css: "Lab Notebook" theme layer
├── overrides/                  # Material theme template overrides
│   ├── 404.html                # "Page not found" page
│   ├── home.html               # Custom homepage
│   ├── main.html               # Fonts and social preview meta tags
│   └── partials/footer.html    # Site footer and colophon
├── notebooks/                  # Jupyter notebooks
├── code/                       # Python source code and scripts
├── notes/                      # Supplementary learning notes (quick references)
├── resources/                  # Reference material and supporting files
├── mkdocs.yml                  # Website configuration
├── requirements.txt            # Python dependencies for the website
├── LICENSE
└── README.md
```

## Local development

### Prerequisites

- [Python](https://www.python.org/downloads/) 3.11 or newer (required by Material for MkDocs 9.8)
- [Git](https://git-scm.com/downloads)

### 1. Clone the repository

```bash
git clone https://github.com/shamiulriyad/MLVerse.git
cd MLVerse
```

### 2. Create and activate a virtual environment

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> If PowerShell blocks the activation script, run
> `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned` once, then try again.

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install the requirements

```bash
pip install -r requirements.txt
```

### 4. Run the website locally

```bash
mkdocs serve
```

### 5. Open the local preview

Open <http://127.0.0.1:8000/MLVerse/> in your browser. MkDocs serves the site
under the same `/MLVerse/` path it uses on GitHub Pages. The page reloads
automatically when you save a file.

### 6. Build the website

```bash
mkdocs build --strict
```

The static site is written to `site/` (ignored by Git). `--strict` turns
warnings, such as broken links, into errors, which is the same check CI runs.

### 7. Push changes to GitHub

```bash
git add .
git commit -m "Describe your change"
git push origin main
```

Pushing to `main` triggers the deployment workflow, which rebuilds and publishes
the website automatically.

## Deployment

The website is deployed by [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml)
using GitHub Pages' **GitHub Actions** source. The workflow uploads the built
site as a Pages artifact; it never commits or pushes, so there is no `gh-pages`
branch and no bot commits in the repository.

| Event                         | What happens                                        |
| ----------------------------- | --------------------------------------------------- |
| Push to `main`                | Strict build, then deploy to GitHub Pages           |
| Pull request to `main`        | Strict build only (no deployment)                   |
| Manual run (Actions tab)      | Strict build, then deploy                           |

### One-time GitHub Pages setup

1. Go to **Settings → Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. Push to `main` (or run the **Deploy documentation** workflow from the
   **Actions** tab) and wait for it to finish.
4. The site is available at <https://shamiulriyad.github.io/MLVerse/>.

## Authorship

MLVerse is a solo project, created and maintained by Riyad. There are no other
contributors or collaborators, and outside pull requests are not accepted. If
you spot a problem, you can [open an issue](https://github.com/shamiulriyad/MLVerse/issues).

## License

MLVerse is released under the [MIT License](LICENSE).
