---
title: K-Means Clustering
description: "K-Means clustering from first principles: clusters, centroids, distance, the algorithm step by step, WCSS, a full worked example and practical limitations."
---

# K-Means Clustering: Theory and Intuition

<div class="mv-page-intro" markdown>
K-Means is one of the simplest and most widely used ways to find groups in data
that has no labels. This page builds the idea from the ground up: what
clustering is, how K-Means works step by step, the mathematics behind it, and a
complete example worked out by hand.
</div>

<ul class="mv-lesson-meta" aria-label="About this lesson">
  <li><span>Module</span> 01</li>
  <li><span>Format</span> Theory only</li>
  <li><span>Video</span> 17 min</li>
  <li><span>Reading</span> about 20 min</li>
</ul>

<div class="mv-actions mv-lesson-actions">
  <a class="mv-btn mv-btn--primary" href="#video-lesson"><span class="mv-btn__icon"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><path d="M8 5.5v13l10.5-6.5z"/></svg></span>Watch the video</a>
  <a class="mv-btn mv-btn--secondary" href="#learning-objectives">Start reading <span class="mv-btn__arrow" aria-hidden="true">&darr;</span></a>
  <a class="mv-btn mv-btn--secondary" href="https://github.com/shamiulriyad/MLVerse/blob/main/notes/machine-learning/k-means-clustering.md">Quick reference</a>
</div>

<nav class="mv-lesson-map" aria-labelledby="mv-lesson-map-title">
  <p class="mv-lesson-map__head" id="mv-lesson-map-title">In this lesson <span>15 sections · 5 parts</span></p>
  <div class="mv-lesson-map__grid">
  <div class="mv-lesson-map__group">
    <p class="mv-lesson-map__part"><span>Part 1</span> Start here</p>
    <ol>
      <li><a href="#video-lesson"><span class="mv-lesson-map__num">01</span>Video lesson</a></li>
      <li><a href="#learning-objectives"><span class="mv-lesson-map__num">02</span>Learning objectives</a></li>
      <li><a href="#prerequisites"><span class="mv-lesson-map__num">03</span>Prerequisites</a></li>
    </ol>
  </div>
  <div class="mv-lesson-map__group">
    <p class="mv-lesson-map__part"><span>Part 2</span> Core ideas</p>
    <ol>
      <li><a href="#clustering-fundamentals"><span class="mv-lesson-map__num">04</span>Clustering fundamentals</a></li>
      <li><a href="#k-means-concepts"><span class="mv-lesson-map__num">05</span>K-Means concepts</a></li>
    </ol>
  </div>
  <div class="mv-lesson-map__group">
    <p class="mv-lesson-map__part"><span>Part 3</span> How it works</p>
    <ol>
      <li><a href="#algorithm-workflow"><span class="mv-lesson-map__num">06</span>Algorithm workflow</a></li>
      <li><a href="#mathematical-formulas"><span class="mv-lesson-map__num">07</span>Mathematical formulas</a></li>
      <li><a href="#complete-numerical-example"><span class="mv-lesson-map__num">08</span>Worked example, by hand</a></li>
    </ol>
  </div>
  <div class="mv-lesson-map__group">
    <p class="mv-lesson-map__part"><span>Part 4</span> In practice</p>
    <ol>
      <li><a href="#advantages-and-limitations"><span class="mv-lesson-map__num">09</span>Advantages and limitations</a></li>
      <li><a href="#practical-considerations"><span class="mv-lesson-map__num">10</span>Practical considerations</a></li>
      <li><a href="#applications"><span class="mv-lesson-map__num">11</span>Applications</a></li>
      <li><a href="#common-beginner-mistakes"><span class="mv-lesson-map__num">12</span>Common beginner mistakes</a></li>
    </ol>
  </div>
  <div class="mv-lesson-map__group">
    <p class="mv-lesson-map__part"><span>Part 5</span> Review</p>
    <ol>
      <li><a href="#key-takeaways"><span class="mv-lesson-map__num">13</span>Key takeaways</a></li>
      <li><a href="#check-your-understanding"><span class="mv-lesson-map__num">14</span>Check your understanding</a></li>
      <li><a href="#learning-resources"><span class="mv-lesson-map__num">15</span>Learning resources</a></li>
    </ol>
  </div>
  </div>
</nav>

## Video lesson

<div class="mv-player mv-player--video mv-lesson-video">
  <a class="mv-player__screen" href="https://www.youtube.com/watch?v=0EebDZBKfHk" target="_blank" rel="noopener"
     data-mv-video="0EebDZBKfHk" data-mv-title="K-Means Clustering Explained | Theory, Math &amp; Step-by-Step Example | MLVerse"
     aria-label="Play the video lesson: K-Means Clustering Explained (YouTube)">
    <img class="mv-player__thumb" src="https://i.ytimg.com/vi/0EebDZBKfHk/maxresdefault.jpg" alt="" width="1280" height="720" loading="lazy" decoding="async">
    <svg class="mv-player__play" viewBox="0 0 64 64" width="64" height="64" aria-hidden="true" focusable="false">
      <circle cx="32" cy="32" r="27" stroke="currentColor" stroke-width="1.5"/>
      <path d="M26 21.5 L44 32 L26 42.5 Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
    </svg>
  </a>
  <div class="mv-player__bar mv-player__bar--video">
    <span class="mv-player__kicker">Module 01 · Video lesson</span>
    <span class="mv-player__title">K-Means Clustering Explained: Theory, Math &amp; Step-by-Step Example</span>
    <a class="mv-player__channel" href="https://www.youtube.com/@shamiulriyaddev" target="_blank" rel="noopener">
      MLVerse on YouTube
      <span class="mv-player__handle">@shamiulriyaddev</span>
    </a>
  </div>
</div>

The video follows the same order as this page, so you can watch a section and
then read it here at your own pace.

## Learning objectives

By the end of this page you should be able to:

1. Explain what clustering is and why it is an **unsupervised** learning task.
2. Define the core terms: **K**, **data point**, **cluster**, **centroid** and **distance**.
3. Describe the K-Means algorithm step by step, including when it stops.
4. Calculate Euclidean distances, centroids and the **WCSS** by hand.
5. Recognise when K-Means works well and when it does not.

## Prerequisites

- Reading points on a 2D graph, such as \((3, 4)\).
- Basic arithmetic: squares, square roots and averages.

That is all. Every formula on this page is explained in plain words.

## Clustering fundamentals

### What is clustering?

**Clustering** means putting similar data points into the same group. A good
clustering has two properties:

- points **inside** a group are close to each other (high similarity), and
- points in **different** groups are far apart (low similarity).

"Similar" means close in terms of the features. If each point is a customer
described by two features, such as visits per month and spend per month, two
customers are similar when their points are close together on the graph.

### Why do we need clustering?

Most real-world data has no labels, and labelling it by hand is slow and
expensive. Clustering helps you:

- **discover hidden structure** in the data,
- **summarise large datasets** as a handful of meaningful groups, and
- **support decisions**, for example by tailoring a service to each group.

### Supervised vs unsupervised learning

| | Supervised learning | Unsupervised learning |
| --- | --- | --- |
| Labels | Every example comes with the correct answer | No labels |
| Goal | Learn from labels, then predict labels for new data | Find structure or groups on its own |
| Example | Classify an email as spam or not spam | Group customers by behaviour |

Clustering is the best-known unsupervised task, and K-Means is one of the most
popular clustering algorithms.

## K-Means concepts

### What is K-Means?

**K-Means** splits a dataset into **K** clusters. Each data point belongs to the
cluster whose **centroid** is nearest to it.

The name explains the method:

- **K** is the number of clusters, and **you choose it**.
- **Means** are averages: the centre of each cluster is the mean of the points
  in it. K clusters, K means.

### Core terms

| Term | Meaning | Example |
| --- | --- | --- |
| **Data point** | One observation, described by its features | A customer at \((3.8, 2.9)\) |
| **Cluster** | A group of similar data points | All low-spend, low-visit customers |
| **Centroid** | The mean position of all points in a cluster | The average of those customers' coordinates |
| **K** | The number of clusters, chosen in advance | \(K = 2\) |
| **Distance** | How far a point is from a centroid | Euclidean (straight-line) distance |

!!! tip "Keep the three ideas apart"
    A **data point** is real data. A **cluster** is a group of points. A
    **centroid** is the average position of a group, and it is usually **not**
    one of the data points.

## Algorithm workflow

```mermaid
flowchart TD
    A["1. Choose K"] --> B["2. Initialize K centroids"]
    B --> C["3. Calculate distances"]
    C --> D["4. Assign each point to the nearest centroid"]
    D --> E["5. Update each centroid to the mean of its points"]
    E --> F{"7. Converged?"}
    F -- "No: 6. Repeat" --> C
    F -- Yes --> G["Final clusters"]
```

**Step 1: Choose K.** Decide how many clusters you want. For example, \(K = 2\)
asks K-Means to split the data into two groups.

**Step 2: Initialize the centroids.** Place K starting centroids. Two simple
options are to pick K data points at random, or to pick K random positions in
the feature space. The start does not need to be good; the algorithm corrects
itself, although a poor start can lead to a poorer final result (see
[Sensitivity to initialization](#sensitivity-to-initialization)).

**Step 3: Calculate distances.** For every data point, measure its distance to
every centroid. With \(n\) points and \(K\) centroids that is \(n \times K\)
distances.

**Step 4: Assign points.** Each point joins the cluster of its **nearest**
centroid. A smaller distance means more similar, so the smallest distance
decides membership.

**Step 5: Update the centroids.** Move each centroid to the **mean of all the
points assigned to it**: the average of their x-coordinates and, separately,
the average of their y-coordinates.

**Step 6: Repeat.** With the new centroids, recalculate the distances, reassign
any points whose nearest centroid has changed, and update the centroids again.

**Step 7: Convergence.** Stop when any of these is true:

- no point changes its cluster (the assignments are stable),
- the centroids move less than a small tolerance, or
- a maximum number of iterations is reached (a safety limit).

## Mathematical formulas

### Euclidean distance

The straight-line distance between two points. Draw a right-angled triangle
between them: the horizontal side is the difference in \(x\), the vertical side
is the difference in \(y\), and Pythagoras gives the hypotenuse.

$$
d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}
$$

**In words:** square the difference in each coordinate, add them, then take the
square root.

**Example:** from \(P(2, 2)\) to \(Q(5, 6)\):
\(d = \sqrt{(5-2)^2 + (6-2)^2} = \sqrt{9 + 16} = \sqrt{25} = 5\).

With \(n\) features the rule is the same, summed over every feature \(j\):

$$
d(\mathbf{x}, \boldsymbol{\mu}) = \sqrt{\sum_{j=1}^{n} (x_j - \mu_j)^2}
$$

### Centroid

The centroid \(\boldsymbol{\mu}_k\) of cluster \(C_k\) is the mean of its points:

$$
\boldsymbol{\mu}_k = \frac{1}{|C_k|} \sum_{\mathbf{x} \in C_k} \mathbf{x}
$$

**In words:** \(|C_k|\) is the number of points in the cluster. Add up the
points and divide by how many there are, one coordinate at a time.

**Example:** for \((1, 2)\), \((3, 4)\) and \((5, 3)\):
\(\mu_x = \frac{1+3+5}{3} = 3\) and \(\mu_y = \frac{2+4+3}{3} = 3\), so the
centroid is \((3, 3)\).

### Within-Cluster Sum of Squares (WCSS)

WCSS measures how compact the clusters are:

$$
\text{WCSS} = \sum_{k=1}^{K} \sum_{\mathbf{x} \in C_k} \lVert \mathbf{x} - \boldsymbol{\mu}_k \rVert^2
$$

**In words:** for every point, take the squared distance to **its own**
centroid, then add these up over all points in all clusters.

A small WCSS means points sit close to their centroids, so the clusters are
tight. **The objective of K-Means is to make the WCSS as small as possible.**

### Why the loop converges

- The **assign** step gives every point its nearest centroid, which can only
  lower or keep each squared distance.
- The **update** step moves each centroid to the mean of its points, and the
  mean is the position with the smallest total squared distance to those points.

Neither step can increase the WCSS, so it falls or stays the same at every
iteration, and the algorithm settles into a stable state. That state is not
always the best possible clustering; it can be a *local* optimum.

## Complete numerical example

Six points, \(K = 2\). The same dataset is used throughout.

| Point | x | y |
| :---: | :---: | :---: |
| A | 2 | 2 |
| B | 3 | 1 |
| C | 4 | 3 |
| D | 5 | 7 |
| E | 6 | 9 |
| F | 7 | 5 |

### 1. Initial centroids

Choose two data points as the starting centroids:
\(C_1 = A = (2, 2)\) and \(C_2 = C = (4, 3)\).

### 2. Distance calculation (iteration 1)

Worked example for point D:

- \(d(D, C_1) = \sqrt{(5-2)^2 + (7-2)^2} = \sqrt{9 + 25} = \sqrt{34} \approx 5.83\)
- \(d(D, C_2) = \sqrt{(5-4)^2 + (7-3)^2} = \sqrt{1 + 16} = \sqrt{17} \approx 4.12\)

\(4.12 < 5.83\), so D is closer to \(C_2\). Doing the same for every point
(distances rounded to two decimals):

| Point | d to C₁ (2, 2) | d to C₂ (4, 3) | Cluster |
| :---: | :---: | :---: | :---: |
| A | **0.00** | 2.24 | 1 |
| B | **1.41** | 2.24 | 1 |
| C | 2.24 | **0.00** | 2 |
| D | 5.83 | **4.12** | 2 |
| E | 8.06 | **6.32** | 2 |
| F | 5.83 | **3.61** | 2 |

### 3. Initial cluster assignment

- Cluster 1: A, B
- Cluster 2: C, D, E, F

### 4. New centroid calculation

Each centroid is the mean of **all** the points assigned to it:

- \(C_1 = \left(\frac{2+3}{2}, \frac{2+1}{2}\right) = (2.5, 1.5)\)
- \(C_2 = \left(\frac{4+5+6+7}{4}, \frac{3+7+9+5}{4}\right) = \left(\frac{22}{4}, \frac{24}{4}\right) = (5.5, 6)\)

### 5. Updated distance calculation (iteration 2)

| Point | d to C₁ (2.5, 1.5) | d to C₂ (5.5, 6) | Cluster | Changed? |
| :---: | :---: | :---: | :---: | :---: |
| A | **0.71** | 5.32 | 1 | no |
| B | **0.71** | 5.59 | 1 | no |
| C | **2.12** | 3.35 | 1 | **yes, 2 → 1** |
| D | 6.04 | **1.12** | 2 | no |
| E | 8.28 | **3.04** | 2 | no |
| F | 5.70 | **1.80** | 2 | no |

### 6. Reassignment

Point C is now closer to \(C_1\):
\(d(C, C_1) = \sqrt{1.5^2 + 1.5^2} = \sqrt{4.5} \approx 2.12\) and
\(d(C, C_2) = \sqrt{1.5^2 + 3^2} = \sqrt{11.25} \approx 3.35\).
So C moves from Cluster 2 to Cluster 1.

- Cluster 1: A, B, C
- Cluster 2: D, E, F

Update the centroids again:

- \(C_1 = \left(\frac{2+3+4}{3}, \frac{2+1+3}{3}\right) = (3, 2)\)
- \(C_2 = \left(\frac{5+6+7}{3}, \frac{7+9+5}{3}\right) = (6, 7)\)

### 7. Final clustering result

Iteration 3, with \(C_1 = (3, 2)\) and \(C_2 = (6, 7)\):

| Point | d to C₁ (3, 2) | d to C₂ (6, 7) | Cluster | Changed? |
| :---: | :---: | :---: | :---: | :---: |
| A | **1.00** | 6.40 | 1 | no |
| B | **1.00** | 6.71 | 1 | no |
| C | **1.41** | 4.47 | 1 | no |
| D | 5.39 | **1.00** | 2 | no |
| E | 7.62 | **2.00** | 2 | no |
| F | 5.00 | **2.24** | 2 | no |

No assignment changed, so the centroids will not change either: **the algorithm
has converged.**

- Cluster 1: A, B, C with centroid \((3, 2)\)
- Cluster 2: D, E, F with centroid \((6, 7)\)

### Checking the WCSS

Squared distances from each point to its final centroid:

| Point | Cluster | Squared distance | Value |
| :---: | :---: | :---: | :---: |
| A | 1 | \((2-3)^2 + (2-2)^2\) | 1 |
| B | 1 | \((3-3)^2 + (1-2)^2\) | 1 |
| C | 1 | \((4-3)^2 + (3-2)^2\) | 2 |
| D | 2 | \((5-6)^2 + (7-7)^2\) | 1 |
| E | 2 | \((6-6)^2 + (9-7)^2\) | 4 |
| F | 2 | \((7-6)^2 + (5-7)^2\) | 5 |

WCSS \(= (1 + 1 + 2) + (1 + 4 + 5) = 4 + 10 = 14\).

Tracking the WCSS through the run shows it never increases:

| Stage | Centroids | Assignment | WCSS |
| --- | --- | --- | :---: |
| Start | (2, 2), (4, 3) | {A, B}, {C, D, E, F} | 72 |
| After update 1 | (2.5, 1.5), (5.5, 6) | {A, B}, {C, D, E, F} | 26 |
| After reassignment | (2.5, 1.5), (5.5, 6) | {A, B, C}, {D, E, F} | 19.25 |
| After update 2 (final) | (3, 2), (6, 7) | {A, B, C}, {D, E, F} | 14 |

## Advantages and limitations

| Advantages | Limitations |
| --- | --- |
| Simple to understand and explain | K must be chosen in advance |
| Fast, and scales to large datasets | The result depends on the initial centroids |
| Each centroid is an interpretable "typical member" of its cluster | Sensitive to outliers |
| Works well for compact, well-separated clusters | Needs features on comparable scales |
| | Struggles with non-spherical or very unequal clusters |

## Practical considerations

### Choosing K

Too small a K merges groups that should be separate; too large a K splits
natural groups. A common aid is the **Elbow Method**: compute the WCSS for
several values of K and plot it. WCSS keeps falling as K grows (with one cluster
per point it reaches zero), but after a certain K the drop slows sharply. That
bend, the "elbow", is often a sensible K. Combine it with domain knowledge about
how many groups make sense.

### Feature scaling

Distance treats every feature equally, so a feature with a large range
dominates. Take two customers who differ by 35 years in age and by 1,000 in
monthly income:

$$
d = \sqrt{35^2 + 1000^2} = \sqrt{1{,}225 + 1{,}000{,}000} \approx 1000.6
$$

Age contributes about 0.12% of the squared distance: the 35-year gap barely
counts. Scale features to comparable ranges before clustering, for example with
**standardization** (mean 0, standard deviation 1) or **min-max scaling** (range
0 to 1).

### Sensitivity to initialization

Different starting centroids can lead to different final clusters, because
K-Means can settle in a local optimum. A poor start might merge two real groups
and split a third. Two standard remedies:

- run K-Means several times from different starts and keep the result with the
  **lowest WCSS**;
- use **K-Means++**, an initialization that spreads the starting centroids
  far apart.

### Effect of outliers

The mean is pulled by extreme values. The points \((1,1)\), \((2,1)\), \((1,2)\)
and \((2,2)\) have centroid \((1.5, 1.5)\). Add one outlier at \((10, 10)\) and
the centroid jumps to \(\left(\frac{16}{5}, \frac{16}{5}\right) = (3.2, 3.2)\).
Inspect the data for outliers before clustering and handle them deliberately.

### Suitable and unsuitable cluster shapes

K-Means works best for **compact, roughly round clusters of similar size**.
Because each point goes to its nearest centroid, the boundary between two
clusters is always a straight line (with more clusters, straight-edged
regions). Shapes such as two concentric rings or two interlocking crescents
("moons") are cut straight through and the true groups are missed. Other
clustering algorithms suit such data better.

## Applications

- **Customer segmentation:** group customers by behaviour, such as visits and
  spending, to design offers for budget, regular and premium segments.
- **Document grouping:** after converting text into numerical features, group
  articles on the same topic (sports, politics, technology).
- **Image compression (colour quantization):** treat each pixel's colour as a
  data point, cluster the colours into K groups, and repaint each pixel with its
  centroid colour, so the image uses only K colours.

## Common beginner mistakes

| Misunderstanding | Correct explanation |
| --- | --- |
| "The centroid is one of the data points." | It is the mean position of the cluster, usually not an actual point. |
| "K-Means finds K by itself." | You choose K; the Elbow Method and domain knowledge help. |
| "K-Means always finds the best clustering." | It can stop in a local optimum; the starting centroids matter. |
| "Feature scaling does not matter." | Features with large ranges dominate the distance. |
| "A cluster is a true class label." | Clusters are similarity groups; people interpret what they mean. |
| "K-Means works for clusters of any shape." | It suits compact, roughly round clusters. |
| "The centroid is updated using only the newly assigned points." | It is recomputed from **all** points currently in the cluster. |

## Key takeaways

- Clustering groups similar points **without labels**; it is unsupervised learning.
- In K-Means, **K** is the number of clusters (your choice) and a **centroid** is
  the mean position of a cluster.
- The algorithm is a loop: **assign** each point to its nearest centroid,
  **update** each centroid to the mean of its points, and **repeat** until
  the assignments stop changing.
- Its objective is to **minimise the WCSS**, which never increases during the loop.
- In practice, watch the choice of K, feature scaling, initialization,
  outliers and cluster shape.

## Check your understanding

1. Why is a centroid usually not one of the data points?
2. If K equals the number of data points, what is the WCSS?
3. Why should features be scaled before running K-Means?
4. In the example above, why did point C move from Cluster 2 to Cluster 1?
5. Why can two runs with the same K give different results?

??? success "Answers"
    1. It is an average of several points, which generally lands between them.
    2. Zero: every point is its own centroid, so every distance is 0.
    3. Otherwise the feature with the largest range dominates the distance.
    4. After the first update, \(C_1 = (2.5, 1.5)\) was closer to C (2.12) than
       \(C_2 = (5.5, 6)\) was (3.35).
    5. The starting centroids differ, and K-Means can settle in different local optima.

## Learning resources

- [scikit-learn: `KMeans` reference](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html):
  the reference page for a widely used implementation, useful for seeing which
  settings exist in practice (number of clusters, initialization method, number
  of runs, tolerance, maximum iterations).
- [scikit-learn user guide: K-means](https://scikit-learn.org/stable/modules/clustering.html#k-means):
  a concise explanation of the algorithm and its objective (inertia, the same
  quantity as WCSS), with notes on its assumptions and limitations, alongside
  other clustering methods.
- [Google Machine Learning: Clustering](https://developers.google.com/machine-learning/clustering):
  a short, beginner-friendly course on clustering in general and K-Means in
  particular, including similarity measures and how to evaluate results.
- [StatQuest with Josh Starmer (YouTube)](https://www.youtube.com/@statquest):
  clear visual explanations of statistics and machine learning ideas, including
  K-Means clustering.
