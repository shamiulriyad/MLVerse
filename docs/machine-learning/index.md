---
title: Machine Learning
description: "Core machine learning concepts, explanations, and practical implementations."
---

# ![](../assets/images/glyph-machine-learning.svg){ .mv-glyph .mv-art width="48" height="48" } Machine Learning

<div class="mv-page-intro" markdown>
Core machine learning concepts, explanations, and practical implementations.
</div>

## Start here

<div class="grid cards" markdown>

-   :material-chart-scatter-plot: __[K-Means Clustering](k-means-clustering.md)__

    ---

    Theory and intuition: clusters, centroids, Euclidean distance, the
    algorithm step by step, WCSS, and a complete example worked by hand.

    **Module 01** · [Notes](k-means-clustering.md) · [Video](https://youtu.be/0EebDZBKfHk)

-   :material-vector-line: __[Modified K-Means (Farthest Pair)](modified-k-means-clustering.md)__

    ---

    A proposed change to K-Means for K = 2: start from the two farthest data
    points. Algorithm, a five-point example worked by hand, limitations and an
    evaluation plan.

    **Module 02** · [Notes](modified-k-means-clustering.md) · [Video](https://youtu.be/YpzPiyNy3OA)

-   :material-dots-hexagon: __[DBSCAN](dbscan.md)__

    ---

    Clustering by density: ε and MinPts, core, border and noise points, a
    seven-point example worked by hand, and how to choose the parameters.

    **Module 03** · [Notes](dbscan.md) · [Video](https://youtu.be/PfaDDR_A0Ac)

-   :material-file-tree-outline: __[HDBSCAN](hdbscan.md)__

    ---

    Clustering at every density level: core and mutual reachability distances,
    the condensed tree, stability, derivations, and a seven-point example worked
    by hand.

    **Module 04** · [Notes](hdbscan.md) · [Video](https://youtu.be/xUT--B7I064)

-   :material-account-group-outline: __[Ensemble Learning](ensemble-learning.md)__

    ---

    Many models, one better answer: bagging, random forest, boosting, AdaBoost,
    XGBoost, CatBoost and stacking, each with its theory and an example worked
    by hand.

    **Module 05** · [Notes](ensemble-learning.md) · [Video](https://youtu.be/wYjyRlrMVC4)

</div>

More topics are added progressively. See the [Learning Roadmap](../roadmap.md)
for what is published so far.

## What you will find here

Pages in this section bring together:

- :material-notebook-outline: **Notes**: written explanations on this website.
- :material-play-circle-outline: **Video**: the related lesson on the [YouTube channel](https://www.youtube.com/@shamiulriyaddev).
- :material-code-braces: **Code**: implementations and notebooks in the [repository](https://github.com/shamiulriyad/MLVerse).

## Pages in this section

- [K-Means Clustering: Theory and Intuition](k-means-clustering.md): clusters, centroids, the algorithm step by step, WCSS and a fully worked example.
- [Modified K-Means: Farthest-Pair Initialization (K = 2)](modified-k-means-clustering.md): a proposed initialization that starts from the two farthest points, with a worked example, its limitations and an evaluation plan.
- [DBSCAN: Density-Based Clustering](dbscan.md): density, core, border and noise points, a fully worked example, choosing ε and MinPts, and practical limitations.
- [HDBSCAN: Hierarchical Density-Based Clustering](hdbscan.md): clusters of different densities, why the method works, a fully worked example, the parameters, and practical limitations.
- [Ensemble Learning: Many Models, One Better Answer](ensemble-learning.md): why a group of models beats its members, seven methods with worked examples, and how to choose one.

## Keep learning

<div class="grid cards" markdown>

-   :material-map-outline: __[Learning Roadmap](../roadmap.md)__

    ---

    See how MLVerse is organised into learning modules.

-   :material-compass-outline: __[Getting Started](../getting-started.md)__

    ---

    Learn how the platform works and where everything lives.

-   :material-youtube: __[YouTube channel](https://www.youtube.com/@shamiulriyaddev)__

    ---

    Subscribe to hear about new video lessons.

-   :material-github: __[GitHub repository](https://github.com/shamiulriyad/MLVerse)__

    ---

    Star or watch the repository to follow updates.

</div>

## Other sections

- [Python](../python/index.md)
- [Mathematical Foundations](../foundations/index.md)
- [Deep Learning](../deep-learning/index.md)
- [Practical Projects](../projects/index.md)

<!--
  Authoring tip: add new pages to this folder (for example `docs/machine-learning/my-topic.md`)
  and list them under "Machine Learning" in the `nav` section of mkdocs.yml.
-->
