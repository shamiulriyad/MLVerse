# Contributing to MLVerse

Thank you for your interest in improving MLVerse. This guide explains how to
propose changes and how to preview them locally.

## Ways to contribute

- **Report issues**: broken links, typos, layout or accessibility problems.
  [Open an issue](https://github.com/shamiulriyad/MLVerse/issues).
- **Improve documentation**: clarify wording, fix formatting, improve structure.
- **Improve the website**: styling (`docs/assets/stylesheets/extra.css`),
  templates (`overrides/`), and configuration (`mkdocs.yml`).
- **Suggest ideas**: open an issue to discuss before starting larger changes.

> **About learning content:** topics, lessons, and notebooks follow a roadmap
> maintained by the project owner. Please open an issue to discuss before
> submitting new learning material.

## Workflow

1. **Fork** the repository and clone your fork:

   ```bash
   git clone https://github.com/<your-username>/MLVerse.git
   cd MLVerse
   ```

2. **Create a branch** with a descriptive name:

   ```bash
   git checkout -b docs/fix-typo-in-roadmap
   ```

3. **Set up the environment** (see the [README](README.md#local-development)):

   ```bash
   python -m venv .venv
   # Windows (PowerShell): .\.venv\Scripts\Activate.ps1
   # macOS / Linux:        source .venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Preview your changes** with live reload:

   ```bash
   mkdocs serve
   ```

5. **Check the build** before pushing. This is the same check CI runs:

   ```bash
   mkdocs build --strict
   ```

6. **Commit and push**, then **open a pull request** against `main`. Describe
   what changed and why, and include screenshots for visual changes.

## Conventions

### Documentation pages

- Pages are Markdown files in `docs/`, grouped by section
  (`python/`, `foundations/`, `machine-learning/`, `deep-learning/`, `projects/`).
- Use lowercase, hyphenated file names: `docs/machine-learning/my-topic.md`.
- Every new page must be added to the `nav` section of `mkdocs.yml`.
- Start each page with front matter containing a `title` and `description`.
- Use relative links between pages (`../roadmap.md`), so MkDocs can validate them.
- Put images in `docs/assets/images/` and always provide alt text.

### Notebooks and code

- Notebooks go in `notebooks/`, code in `code/`, grouped by section.
- Clear large outputs from notebooks before committing.
- Keep example dependencies out of the root `requirements.txt`, which is
  reserved for the documentation website.

### Commits

- Write clear, imperative commit messages, for example
  `Fix broken link on roadmap page`.
- Keep each pull request focused on one change.

## Code of conduct

Be respectful, constructive, and welcoming. Assume good intent, and focus
feedback on the work, not the person.

## License

By contributing, you agree that your contributions are licensed under the
[MIT License](LICENSE).
