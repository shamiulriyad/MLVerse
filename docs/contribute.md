---
title: Contribute
description: How to contribute to MLVerse, plus a quick reference for writing pages.
hide:
  - navigation
---

# Contribute

<div class="mv-page-intro" markdown>
MLVerse is open source and contributions are welcome, from fixing a typo to
improving the website. This page summarises the workflow. The full guide lives
in [`CONTRIBUTING.md`](https://github.com/shamiulriyad/MLVerse/blob/main/CONTRIBUTING.md).
</div>

## Ways to contribute

- **Report an issue**: spotted a broken link, a typo, or a layout problem?
  [Open an issue](https://github.com/shamiulriyad/MLVerse/issues).
- **Improve the docs**: clarify wording, fix formatting, or improve accessibility.
- **Improve the website**: styling, templates, and configuration improvements.
- **Suggest ideas**: open an issue to discuss before starting larger changes.

!!! warning "Learning content is curated"
    The learning material (topics, lessons, notebooks) follows a planned roadmap
    maintained by the project owner. Please open an issue to discuss before
    submitting new learning content.

## Contribution workflow

1. **Fork** the repository and clone your fork.
2. **Create a branch** for your change: `git checkout -b fix/short-description`.
3. **Set up the environment** and preview the site with `mkdocs serve`
   (see [Getting Started](getting-started.md#run-the-website-locally)).
4. **Build in strict mode** to catch broken links before you push:

    ```bash
    mkdocs build --strict
    ```

5. **Commit** with a clear message and **push** your branch.
6. **Open a pull request** against `main`, describing what changed and why.

## Writing pages: quick reference

MLVerse pages are written in Markdown and rendered with
[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/reference/).
The following features are enabled in `mkdocs.yml`.

### Admonitions

```markdown
!!! note "Optional title"
    Admonition content, indented by four spaces.

??? tip "Collapsible block"
    Hidden until the reader expands it.
```

!!! note "Optional title"
    Admonition content, indented by four spaces.

??? tip "Collapsible block"
    Hidden until the reader expands it.

Available types include `note`, `abstract`, `info`, `tip`, `success`,
`question`, `warning`, `failure`, `danger`, `bug`, `example`, and `quote`.

### Content tabs

````markdown
=== "Windows"

    ```powershell
    .\.venv\Scripts\Activate.ps1
    ```

=== "macOS / Linux"

    ```bash
    source .venv/bin/activate
    ```
````

=== "Windows"

    ```powershell
    .\.venv\Scripts\Activate.ps1
    ```

=== "macOS / Linux"

    ```bash
    source .venv/bin/activate
    ```

### Code blocks

Code blocks get syntax highlighting and a copy button automatically. Add a
title or line numbers when helpful:

````markdown
```python title="hello.py" linenums="1"
def greet(name: str) -> str:
    return f"Hello, {name}!"

print(greet("MLVerse"))
```
````

```python title="hello.py" linenums="1"
def greet(name: str) -> str:
    return f"Hello, {name}!"

print(greet("MLVerse"))
```

### Math

Inline math uses `$...$` and block math uses `$$...$$` (rendered with MathJax):

```markdown
The Pythagorean identity $a^2 + b^2 = c^2$ inline, or as a block:

$$
\sum_{i=1}^{n} i = \frac{n(n+1)}{2}
$$
```

The Pythagorean identity $a^2 + b^2 = c^2$ inline, or as a block:

$$
\sum_{i=1}^{n} i = \frac{n(n+1)}{2}
$$

### Diagrams

Mermaid diagrams are supported in fenced code blocks:

````markdown
```mermaid
flowchart LR
  A[Watch] --> B[Read] --> C[Implement]
```
````

```mermaid
flowchart LR
  A[Watch] --> B[Read] --> C[Implement]
```

### Adding a new page

1. Create a Markdown file in the right folder, for example
   `docs/machine-learning/my-topic.md`.
2. Add it to the `nav` section of `mkdocs.yml` under the matching heading.
3. Run `mkdocs build --strict` to confirm there are no broken links.
