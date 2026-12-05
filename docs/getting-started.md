---
title: Getting Started
description: How MLVerse is organised and how to use the learning hub.
---

# Getting Started

<div class="mv-page-intro" markdown>
Welcome to **MLVerse**, an open-source learning ecosystem for Artificial
Intelligence and Machine Learning. This page explains how the platform is
organised so you can find your way around as new material is published.
</div>

!!! info "Content is added progressively"
    MLVerse is in its foundation phase. The structure of the site is in place,
    and learning material will be published section by section. Follow the
    [GitHub repository](https://github.com/shamiulriyad/MLVerse) to see updates
    as they land.

## How MLVerse is organised

Every topic in MLVerse can combine up to three complementary formats:

<div class="grid cards" markdown>

-   :material-play-circle-outline:{ .lg .middle } __Video lessons__

    ---

    Structured lessons published on the
    [MLVerse YouTube channel](https://www.youtube.com/@shamiulriyaddev).

-   :material-code-braces:{ .lg .middle } __Code & notebooks__

    ---

    Python implementations and Jupyter notebooks stored in the
    [repository](https://github.com/shamiulriyad/MLVerse).

-   :material-notebook-outline:{ .lg .middle } __Notes & documentation__

    ---

    Written notes, explanations, and references, right here on this website.

</div>

## Where to go next

| If you want to…                 | Go to                              |
| ------------------------------- | ---------------------------------- |
| See the planned learning path   | [Learning Roadmap](roadmap.md)     |
| Browse material by category     | [Resources](resources.md)          |
| Start with programming tools    | [Python](python/index.md)          |
| Read the mathematics section    | [Mathematical Foundations](foundations/index.md) |
| Read the machine learning section | [Machine Learning](machine-learning/index.md) |
| Read the deep learning section  | [Deep Learning](deep-learning/index.md) |
| Work on hands-on projects       | [Practical Projects](projects/index.md) |
| Help improve MLVerse            | [Contribute](contribute.md)        |

## Where things live in the repository

```text
MLVerse/
├── docs/        # This website (Markdown pages)
├── notebooks/   # Jupyter notebooks
├── code/        # Python source code and scripts
├── notes/       # Supplementary learning notes
└── resources/   # Reference material and supporting files
```

## Run the website locally

You can preview this website on your own machine. Full instructions are in the
repository [README](https://github.com/shamiulriyad/MLVerse#local-development).

=== "Windows (PowerShell)"

    ```powershell
    git clone https://github.com/shamiulriyad/MLVerse.git
    cd MLVerse
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    mkdocs serve
    ```

=== "macOS / Linux"

    ```bash
    git clone https://github.com/shamiulriyad/MLVerse.git
    cd MLVerse
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    mkdocs serve
    ```

Then open <http://127.0.0.1:8000/> in your browser.
