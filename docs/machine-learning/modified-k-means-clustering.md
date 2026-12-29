---
title: Modified K-Means (Farthest-Pair Initialization)
description: "A proposed modification of K-Means for K = 2: start from the two data points that are farthest apart. Algorithm, formulas, a complete five-point example, pseudocode, complexity, limitations and an evaluation plan."
---

# Modified K-Means Clustering: Farthest-Pair Initialization (K = 2)

<div class="mv-page-intro" markdown>
Standard K-Means usually starts from randomly chosen centroids. This page
describes a **proposed modification** that changes only that first step: for
two clusters, it starts from the **two data points that are farthest apart**.
Everything after the start is ordinary K-Means. The page explains the idea, the
mathematics, a complete example worked by hand, and an honest look at what the
modification can and cannot do.
</div>

<div class="mv-player mv-player--video mv-lesson-video">
  <a class="mv-player__screen" href="https://www.youtube.com/watch?v=YpzPiyNy3OA" target="_blank" rel="noopener"
     data-mv-video="YpzPiyNy3OA" data-mv-title="Modified K-Means Clustering: Farthest-Pair Initialization (K = 2) | Step-by-Step Example | MLVerse"
     aria-label="Play the video lesson: Modified K-Means Clustering, Farthest-Pair Initialization (YouTube)">
    <img class="mv-player__thumb" src="../../assets/images/video-modified-k-means.jpg" alt="" width="1280" height="720" decoding="async">
    <svg class="mv-player__play" viewBox="0 0 64 64" width="64" height="64" aria-hidden="true" focusable="false">
      <circle cx="32" cy="32" r="27" stroke="currentColor" stroke-width="1.5"/>
      <path d="M26 21.5 L44 32 L26 42.5 Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
    </svg>
  </a>
  <div class="mv-player__bar mv-player__bar--video">
    <span class="mv-player__kicker">Builds on Module 01 · Video lesson</span>
    <span class="mv-player__title">Modified K-Means Clustering: Farthest-Pair Initialization (K = 2)</span>
    <a class="mv-player__channel" href="https://www.youtube.com/@shamiulriyaddev" target="_blank" rel="noopener">
      MLVerse on YouTube
      <span class="mv-player__handle">@shamiulriyaddev</span>
    </a>
  </div>
</div>

!!! warning "A proposed modification, not an established algorithm"
    Farthest-pair initialization is presented here as a **proposal to study**.
    It has not been shown to produce better clusterings than Standard K-Means.
    Any claim about its performance needs experimental evidence, and a
    [plan for that evaluation](#proposed-evaluation-plan) is included below.

<div class="grid cards" markdown>

-   :material-notebook-outline: __Notes__

    ---

    This page, plus a one-page
    [quick reference](https://github.com/shamiulriyad/MLVerse/blob/main/notes/machine-learning/modified-k-means-clustering.md)
    in the repository.

-   :material-play-circle-outline: __Video lesson__

    ---

    [Watch on YouTube](https://youtu.be/YpzPiyNy3OA): the full lesson, 17 minutes,
    with English subtitles.

-   :material-arrow-left-circle-outline: __Prerequisite__

    ---

    [K-Means Clustering: Theory and Intuition](k-means-clustering.md).
    This page assumes you know the standard algorithm.

</div>

## Learning objectives

By the end of this page you should be able to:

1. Explain how Standard K-Means initializes its centroids, and why the start
   can change the final result.
2. Define a **pairwise distance** and count the pairs in a dataset.
3. Find the **two farthest data points** and use them as initial centroids.
4. Run the rest of the K-Means loop by hand until it converges.
5. Discuss the potential advantages and the limitations of the modification
   without overstating them.

## Introduction

K-Means repeats two simple steps: assign every point to its nearest centroid,
then move every centroid to the mean of its points. Before that loop can start,
it needs **initial centroids**, and the loop only improves on whatever start it
is given. A different start can lead to a different final clustering.

The usual starts are random: pick K data points at random, or use a randomized
seeding such as K-Means++. The proposal on this page replaces that random choice
with a deterministic rule for \(K = 2\):

> Calculate the distance between every pair of data points, take the pair with
> the largest distance, and use those two points as the initial centroids.

## Motivation

The idea behind the proposal is easy to state:

- **Two clusters should start apart.** If both initial centroids start inside
  the same natural group, the first assignment splits that group and the loop
  has to recover. Two points that are as far apart as possible are unlikely to
  sit in the same tight group.
- **No randomness in the start.** Random initialization can give different
  results on different runs. With a fixed tie-breaking rule, the farthest pair is
  the same every time for the same dataset, so a run is exactly repeatable.
- **The whole dataset is considered.** The choice uses every pairwise distance,
  not one random draw.

These are reasons to **study** the method. They are not evidence that it works
better. A later section shows a simple case where it does poorly.

### Why the start matters: a small illustration

Take the five points used in the
[worked example](#complete-five-point-example) below:
A(2, 6), B(3, 2), C(4, 1), D(8, 6), E(9, 2). If Standard K-Means happens to
start from **A and B**, it converges to the clusters {A, D} and {B, C, E} with a
WCSS of about 39.33. Starting from **C and E** instead, it converges to
{A, B, C} and {D, E} with a WCSS of 24.5. Same data, same algorithm, different
starts, different answers.

## Difference from Standard K-Means

The **only** change is the initialization step. Assignment, update and the
stopping rule are unchanged.

| Step | Standard K-Means (as compared here) | Proposed Modified K-Means |
| --- | --- | --- |
| Initial centroids | Two data points chosen **at random** | The **two farthest** data points |
| Work before the loop | None beyond the random choice | All \(n(n-1)/2\) pairwise distances |
| Same data, two runs | Can give different results | Same result (with a fixed tie rule) |
| Assignment | Nearest centroid | Nearest centroid (same) |
| Update | Mean of the assigned points | Mean of the assigned points (same) |
| Stopping rule | No assignment changes | No assignment changes (same) |

```mermaid
flowchart LR
    S1["<b>Standard</b><br/>pick 2 data points at random"] --> L
    M1["<b>Proposed</b><br/>calculate all pairwise distances"] --> M2["farthest pair =<br/>initial centroids"] --> L
    L["<b>Same K-Means loop</b><br/>assign → update → repeat<br/>until no point changes cluster"]
```

!!! note "Not the same as K-Means++"
    **K-Means++** (Arthur and Vassilvitskii, 2007) also tries to spread the
    starting centroids out, but it is **randomized**: the first centroid is a
    random data point, and each further centroid is drawn at random with a
    probability proportional to its squared distance from the nearest centroid
    already chosen. It never computes all pairwise distances.

    The proposal on this page is **deterministic**: it computes every pairwise
    distance and takes the single farthest pair. The two methods can pick
    different starting points, and neither is assumed to be better here.

!!! info "Related ideas"
    Picking far-apart points is a familiar idea in initialization research. For
    example, *farthest-first traversal* (Gonzalez, 1985) and the maximin-style
    initialization of Katsavounidis, Kuo and Zhang (1994) choose each new
    centre as the point farthest from the centres already chosen. Anyone
    developing this proposal further should compare it with these methods and
    review the literature before describing it as new.

## Problem definition and scope

**Given:** a dataset of \(n\) points \(P_1, P_2, \dots, P_n\), each with two
features \((x, y)\), and the number of clusters \(K = 2\).

**Goal:** split the points into two clusters \(G_1\) and \(G_2\), and report the
final centroids \(\mathbf{c}_1\) and \(\mathbf{c}_2\).

**Scope of this page:**

- **K = 2 only.** Extending the idea to more clusters is a separate question and
  is not covered here.
- **Euclidean distance** in two dimensions, so every step can be drawn and
  checked by hand. The same formulas work with more features.
- The dataset must contain **at least two distinct points**; otherwise the
  largest pairwise distance is 0 and two clusters make no sense.
- As with any K-Means, features should be on comparable scales (see
  [feature scaling](k-means-clustering.md#feature-scaling)).

### Terms used on this page

| Term | Meaning |
| --- | --- |
| **Pairwise distance** | The distance between two data points, \(d(P_i, P_j)\) |
| **Farthest pair** | The two data points with the largest pairwise distance |
| **Initial centroids** | The starting centroids. Here they **are** data points (the farthest pair). |
| **Updated centroids** | Means of the assigned points. They are calculated positions, usually **not** data points. |
| **Iteration** | One assignment step followed by one update step |

## Algorithm steps

```mermaid
flowchart TD
    A["1. Calculate all pairwise distances"] --> B["2. Select the farthest pair<br/>as initial centroids"]
    B --> C["3. Assign each point<br/>to the nearest centroid"]
    C --> D["4. Update each centroid<br/>to the mean of its points"]
    D --> E["5. Reassign each point<br/>to the nearest updated centroid"]
    E --> F{"6. Did any assignment change?"}
    F -- "Yes" --> D
    F -- "No" --> G["Final clusters and centroids"]
```

**Step 1: Calculate pairwise distances.** Measure the Euclidean distance
between every pair of distinct points. With \(n\) points there are
\(n(n-1)/2\) unique pairs, because \(d(P_i, P_j) = d(P_j, P_i)\) and a point's
distance to itself is 0. *Why:* the farthest pair can only be found by
comparing all pairs.

**Step 2: Select the initial centroids.** Find the largest pairwise distance
\(d_{\max}\). The two points of that pair become the initial centroids
\(\mathbf{c}_1\) and \(\mathbf{c}_2\). *Why:* this is the proposed modification.
The two starting centroids are as far apart as the data allows.

**Step 3: Assign data points.** For every point, calculate its distance to both
centroids and assign it to the nearer one. *Why:* this creates the first two
clusters. Each initial centroid is itself a data point at distance 0, so each
cluster starts with at least one point.

**Step 4: Update centroids.** Replace each centroid with the mean of all points
currently assigned to it, coordinate by coordinate. *Why:* the mean is the
position with the smallest total squared distance to the cluster's points.

**Step 5: Reassign data points.** Calculate every point's distance to the
**updated** centroids and assign it to the nearer one. Some points may switch
clusters. *Why:* the centroids have moved, so the nearest centroid may have
changed.

**Step 6: Check convergence.** Compare the new assignments with the previous
ones. If no point changed its cluster, stop: the centroids would not move
either. Otherwise go back to Step 4. *Why:* once the assignments are stable,
further iterations change nothing.

**Final output:** the two clusters and their final centroids.

### Rules for ties and empty clusters

A complete algorithm must say what happens in the rare cases where a choice is
not unique. This page uses the following rules:

- **Tie for the farthest pair.** If several pairs share the largest distance,
  take the pair that comes first when pairs \((i, j)\) with \(i < j\) are listed
  in dataset order, comparing \(i\) first and then \(j\). The start is then
  fully deterministic.
- **Tie in assignment.** If a point is exactly equally distant from both
  centroids, it **stays in its current cluster**. In the very first assignment,
  where there is no current cluster, it goes to Cluster 1.
- **Comparing distances.** Compare **squared** distances, which avoids square
  roots and rounding. Rounded values are for display only.
- **Empty clusters.** The mean of zero points is undefined, so an
  implementation should never compute it silently. It needs an explicit rule,
  such as stopping with an error or keeping the previous centroid. For this
  method with \(K = 2\), a cluster cannot actually become empty: each initial
  centroid is a data point at distance 0 from itself, and after every update
  each centroid is the mean of its own cluster, so (as long as the two centroids
  differ) at least one of its points is strictly closer to it than to the other
  centroid. The guard is still worth
  keeping in any implementation.

None of these situations occurs in the worked example below, apart from equal
distances between pairs that are **not** the maximum, which do not affect the
choice.

## Mathematical formulas

### Euclidean distance

For two points \(P_i = (x_i, y_i)\) and \(P_j = (x_j, y_j)\):

$$
d(P_i, P_j) = \sqrt{(x_i - x_j)^2 + (y_i - y_j)^2}
$$

| Symbol | Meaning |
| --- | --- |
| \(P_i, P_j\) | Two data points |
| \(x_i, y_i\) | The coordinates (feature values) of \(P_i\) |
| \(x_i - x_j\) | The horizontal difference between the points |
| \(y_i - y_j\) | The vertical difference between the points |

**In words:** subtract the coordinates, square each difference, add them and
take the square root. It is Pythagoras' theorem.

### Number of pairs

$$
\text{number of unique pairs} = \binom{n}{2} = \frac{n(n-1)}{2}
$$

Each of the \(n\) points can pair with the other \(n - 1\), but every pair is
then counted twice, so divide by 2. For \(n = 5\): \(\frac{5 \times 4}{2} = 10\).

### Maximum pairwise distance

$$
d_{\max} = \max_{1 \le i < j \le n} d(P_i, P_j)
$$

**In words:** among all pairs of different points, the largest distance. The
two points that give \(d_{\max}\) become the initial centroids:

$$
(\mathbf{c}_1, \mathbf{c}_2) = (P_a, P_b) \quad \text{where} \quad d(P_a, P_b) = d_{\max}
$$

Writing \(i < j\) is the same as "for all \(i \ne j\)" without counting each
pair twice.

### Centroid (mean)

For a cluster with \(m\) points \((x_1, y_1), \dots, (x_m, y_m)\):

$$
C_x = \frac{x_1 + x_2 + \cdots + x_m}{m}, \qquad
C_y = \frac{y_1 + y_2 + \cdots + y_m}{m}
$$

| Symbol | Meaning |
| --- | --- |
| \(m\) | The number of points currently in the cluster |
| \(C_x\) | The average of their x-coordinates |
| \(C_y\) | The average of their y-coordinates |

**In words:** average the x values and, separately, the y values. The result is
usually a position between the points, not one of the data points.

### Within-Cluster Sum of Squares (WCSS)

Used here to follow the progress of the loop and to compare results:

$$
\text{WCSS} = \sum_{k=1}^{2} \sum_{P \in G_k} d(P, \mathbf{c}_k)^2
$$

**In words:** for every point, square its distance to **its own** centroid, then
add everything up. A smaller value means tighter clusters.

## Complete five-point example

One dataset is used from start to finish. Distances are shown rounded to two
decimals, and every comparison uses the exact squared values.

| Point | x | y |
| :---: | :---: | :---: |
| A | 2 | 6 |
| B | 3 | 2 |
| C | 4 | 1 |
| D | 8 | 6 |
| E | 9 | 2 |

### Step 1: All pairwise distances

With \(n = 5\) there are \(5 \times 4 / 2 = 10\) unique pairs.

| Pair | \(\Delta x\) | \(\Delta y\) | \(\Delta x^2 + \Delta y^2\) | Distance |
| :---: | :---: | :---: | :---: | :---: |
| A–B | 1 | 4 | 1 + 16 = 17 | 4.12 |
| A–C | 2 | 5 | 4 + 25 = 29 | 5.39 |
| A–D | 6 | 0 | 36 + 0 = 36 | 6.00 |
| **A–E** | **7** | **4** | **49 + 16 = 65** | **8.06** |
| B–C | 1 | 1 | 1 + 1 = 2 | 1.41 |
| B–D | 5 | 4 | 25 + 16 = 41 | 6.40 |
| B–E | 6 | 0 | 36 + 0 = 36 | 6.00 |
| C–D | 4 | 5 | 16 + 25 = 41 | 6.40 |
| C–E | 5 | 1 | 25 + 1 = 26 | 5.10 |
| D–E | 1 | 4 | 1 + 16 = 17 | 4.12 |

(\(\Delta x\) and \(\Delta y\) are absolute differences; the sign does not
matter once they are squared.)

### Step 2: The farthest pair

The largest value is \(d(A, E) = \sqrt{65} \approx 8.06\), and no other pair
reaches it, so there is no tie. Several smaller distances are equal to each
other (for example A–D and B–E are both 6), but only the maximum matters.

$$
\mathbf{c}_1 = A = (2, 6), \qquad \mathbf{c}_2 = E = (9, 2)
$$

These initial centroids are actual data points.

### Step 3: First assignment (iteration 1)

Because the initial centroids are the data points A and E, every distance
needed here already appears in the pairwise table.

| Point | d to c₁ = A (2, 6) | d to c₂ = E (9, 2) | Cluster |
| :---: | :---: | :---: | :---: |
| A | **0.00** | 8.06 | 1 |
| B | **4.12** | 6.00 | 1 |
| C | 5.39 | **5.10** | 2 |
| D | 6.00 | **4.12** | 2 |
| E | 8.06 | **0.00** | 2 |

Point C is the close call: \(\sqrt{29} \approx 5.39\) to A against
\(\sqrt{26} \approx 5.10\) to E, so C joins Cluster 2 even though it lies right
next to B.

- Cluster 1: A, B
- Cluster 2: C, D, E

### Step 4: Update the centroids

$$
\mathbf{c}_1 = \left(\frac{2+3}{2}, \frac{6+2}{2}\right) = (2.5,\ 4)
$$

$$
\mathbf{c}_2 = \left(\frac{4+8+9}{3}, \frac{1+6+2}{3}\right) = \left(\frac{21}{3}, \frac{9}{3}\right) = (7,\ 3)
$$

From here on the centroids are calculated means, not data points.

### Step 5: Reassign (iteration 2)

| Point | d to c₁ (2.5, 4) | d to c₂ (7, 3) | Cluster | Changed? |
| :---: | :---: | :---: | :---: | :---: |
| A | **2.06** | 5.83 | 1 | no |
| B | **2.06** | 4.12 | 1 | no |
| C | **3.35** | 3.61 | 1 | **yes, 2 → 1** |
| D | 5.85 | **3.16** | 2 | no |
| E | 6.80 | **2.24** | 2 | no |

For point C:
\(d(C, \mathbf{c}_1) = \sqrt{(4-2.5)^2 + (1-4)^2} = \sqrt{2.25 + 9} = \sqrt{11.25} \approx 3.35\)
and
\(d(C, \mathbf{c}_2) = \sqrt{(4-7)^2 + (1-3)^2} = \sqrt{9 + 4} = \sqrt{13} \approx 3.61\).
Since \(11.25 < 13\), C moves to Cluster 1.

### Step 6: Check convergence, then update again

One assignment changed, so the algorithm has **not** converged. Update the
centroids with the new clusters {A, B, C} and {D, E}:

$$
\mathbf{c}_1 = \left(\frac{2+3+4}{3}, \frac{6+2+1}{3}\right) = \left(\frac{9}{3}, \frac{9}{3}\right) = (3,\ 3)
$$

$$
\mathbf{c}_2 = \left(\frac{8+9}{2}, \frac{6+2}{2}\right) = (8.5,\ 4)
$$

### Iteration 3: reassign and check

| Point | d to c₁ (3, 3) | d to c₂ (8.5, 4) | Cluster | Changed? |
| :---: | :---: | :---: | :---: | :---: |
| A | **3.16** | 6.80 | 1 | no |
| B | **1.00** | 5.85 | 1 | no |
| C | **2.24** | 5.41 | 1 | no |
| D | 5.83 | **2.06** | 2 | no |
| E | 6.08 | **2.06** | 2 | no |

No point changed its cluster, so the centroids would not change either.
**The algorithm has converged** after three assignment rounds.

### Final result

| Cluster | Points | Final centroid |
| :---: | :---: | :---: |
| 1 | A, B, C | (3, 3) |
| 2 | D, E | (8.5, 4) |

The initial centroids were the data points A and E. The final centroids,
(3, 3) and (8.5, 4), are means and are not data points.

### Tracking the WCSS

| Stage | Centroids | Clusters | WCSS |
| --- | --- | --- | :---: |
| First assignment | (2, 6), (9, 2) | {A, B}, {C, D, E} | 60 |
| After update 1 | (2.5, 4), (7, 3) | {A, B}, {C, D, E} | 36.5 |
| After reassignment | (2.5, 4), (7, 3) | {A, B, C}, {D, E} | 34.75 |
| After update 2 (final) | (3, 3), (8.5, 4) | {A, B, C}, {D, E} | 24.5 |

Final WCSS: Cluster 1 gives \(10 + 1 + 5 = 16\) and Cluster 2 gives
\(4.25 + 4.25 = 8.5\), so \(16 + 8.5 = 24.5\). The value never increases, as
expected for K-Means.

!!! note "What this example does and does not show"
    Five points can be split into two non-empty clusters in only 15 ways, so all
    15 can be checked by hand. For this dataset, {A, B, C} and {D, E} has the
    lowest WCSS of all 15. Some random starts, such as C and E, also reach it;
    others, such as A and B, do not (see [Motivation](#why-the-start-matters-a-small-illustration)).
    One small hand-made example cannot show that the method is better in
    general. The [outlier case](#limitations) shows it can also fail.

## Pseudocode

```text
Algorithm: Farthest-Pair Initialized K-Means (K = 2)

Input:  points P[1..n] (n ≥ 2, at least two distinct), max_iter
Output: assignment g[1..n] in {1, 2}, centroids c1, c2

 1  // Steps 1–2: farthest pair (squared distances, no square roots needed)
 2  best ← −1
 3  for i ← 1 to n − 1:
 4      for j ← i + 1 to n:
 5          s ← squared_distance(P[i], P[j])
 6          if s > best:                    // strict ">" keeps the first pair on a tie
 7              best ← s;  a ← i;  b ← j
 8  c1 ← P[a];  c2 ← P[b]                   // initial centroids are data points
 9
10  // Step 3: first assignment (exact tie → Cluster 1)
11  for each point k:
12      g[k] ← 1 if sqd(P[k], c1) ≤ sqd(P[k], c2) else 2
13
14  // Steps 4–6: standard K-Means loop
15  for t ← 1 to max_iter:
16      if cluster 1 or cluster 2 is empty:
17          stop with an error              // explicit rule; never average zero points
18      c1 ← mean of points with g = 1
19      c2 ← mean of points with g = 2
20      changed ← false
21      for each point k:
22          d1 ← sqd(P[k], c1);  d2 ← sqd(P[k], c2)
23          new ← g[k]                      // exact tie → keep the current cluster
24          if d1 < d2: new ← 1
25          if d2 < d1: new ← 2
26          if new ≠ g[k]: g[k] ← new;  changed ← true
27      if not changed:
28          return g, c1, c2                // converged
29  return g, c1, c2                        // stopped by the safety limit
```

## Time complexity

Let \(n\) be the number of points, \(d\) the number of features, and \(T\) the
number of loop iterations.

| Part | Work | Order |
| --- | --- | --- |
| Pairwise distances (Steps 1–2) | \(n(n-1)/2\) distances, each costing \(O(d)\) | \(O(n^2 d)\) |
| One assignment step | \(2n\) distances | \(O(nd)\) |
| One update step | One pass over the points | \(O(nd)\) |
| Whole loop | \(T\) iterations | \(O(T\,n\,d)\) |
| **Total** | | \(O(n^2 d + T\,n\,d)\) |

Memory: the farthest pair can be tracked while the distances are computed, as
in the pseudocode, so the \(n \times n\) distance matrix never needs to be
stored. The extra memory is \(O(1)\) beyond the data.

The quadratic term grows quickly:

| n | Pairwise distances \(n(n-1)/2\) |
| ---: | ---: |
| 5 | 10 |
| 1,000 | 499,500 |
| 10,000 | 49,995,000 |
| 100,000 | 4,999,950,000 |

For comparison, picking two random data points costs almost nothing, and
K-Means++ seeding for \(K = 2\) needs one pass over the data, \(O(nd)\). For
small datasets the extra cost of the proposal is negligible. For large ones the
initialization can cost more than the clustering itself.

## Convergence and stopping condition

After the start, the method **is** Standard K-Means, so the usual convergence
argument applies:

1. The **assignment** step never increases the WCSS, because each point moves
   only to a centroid that is at least as close.
2. The **update** step never increases the WCSS, because the mean minimizes the
   sum of squared distances to a cluster's points.
3. With the tie rule above, a point changes cluster only when it becomes
   **strictly** closer to the other centroid, which strictly lowers the WCSS. So
   no assignment can repeat, and there are only finitely many ways to split
   \(n\) points into two groups. The loop must therefore stop.

**Stopping condition used here:** stop when no point changes its cluster. A
maximum number of iterations is kept as a safety limit, as in most
implementations.

Convergence means the algorithm reached a **stable** state. It does not mean the
state is the best possible clustering: K-Means can stop in a **local optimum**,
and a deterministic start does not change that.

## Potential advantages

- **Uses global information.** The initial centroids are chosen from the
  distances between all pairs of points, not from a single random draw.
- **Deterministic.** For a fixed dataset and a fixed tie-breaking rule, every
  run gives the same start and therefore the same result. That makes results
  easy to reproduce and to explain.
- **A clear starting separation.** The two starting centroids are as far apart
  as the data allows, so they cannot start next to each other. Whether that
  helps in practice is an open question for experiments.
- **Simple to explain and to check by hand**, as the example above shows.

## Limitations

- **Outliers are likely to be chosen.** An outlier lies far from everything, so
  it is very likely to belong to the farthest pair. Consider two tight groups of
  four points, one around (1.5, 1.5) and one around (7.5, 1.5), plus one
  outlier at (3, 12). The farthest pair is the outlier and the point (8, 1), at a distance of
  \(\sqrt{146} \approx 12.08\).
  K-Means then converges in two rounds to {outlier} and {all eight other
  points}: the outlier gets a cluster of its own and the two visible groups are
  merged. (The WCSS of that split is lower than that of the two-group split, so
  this also reflects the general outlier sensitivity of K-Means.)
- **The farthest pair may not reflect the cluster structure.** The two extreme
  points can sit at the ends of one long cluster, or both far out on the edges.
  Distance alone says nothing about where the dense groups are.
- **Quadratic cost.** Exact farthest-pair search needs \(O(n^2)\) distance
  calculations, which becomes expensive for large \(n\).
- **No guarantee of a better result.** A different start changes where K-Means
  begins, not what it optimizes. The final clustering can be the same as,
  better than, or worse than a random start.
- **Still a local method.** The loop can converge to a local optimum.
- **One run only.** Because the start is fixed, rerunning gives the same
  result. Random initialization can be rerun many times, keeping the best run,
  and a single deterministic start gives up that option.
- **Same assumptions as K-Means.** Feature scaling, roughly round clusters and
  sensitivity of the mean to extreme values all still apply.

## Proposed evaluation plan

This is a plan for experiments, not a report of results. No experimental
results exist for this proposal yet.

1. **Same data, same K.** Run both methods on exactly the same dataset with
   \(K = 2\), the same preprocessing (including feature scaling), the same
   distance, the same stopping rule and the same maximum number of iterations.
2. **Baselines.** Compare the proposal with:
    - Standard K-Means with random data-point initialization, repeated with
      many seeds (for example 50 or 100), reporting the mean, spread, best and
      worst results;
    - the common practice of keeping the best of several random runs (lowest
      WCSS);
    - optionally, K-Means++ seeding, the default in many libraries.
3. **Compare the initial centroids.** Where each method starts, how far apart
   the two starts are, and whether either start is an outlier.
4. **Compare the final assignments.** Whether both methods reach the same
   partition. Where true labels exist, measure agreement with them, for example
   with the Adjusted Rand Index.
5. **Compare the final WCSS (inertia).** Lower is tighter, but it is not the only
   measure of a meaningful clustering.
6. **Compare the number of iterations** until convergence, and the total running
   time including the \(O(n^2)\) initialization.
7. **Use several datasets**: well-separated groups, overlapping groups, groups
   of unequal size or spread, elongated groups, and some real datasets.
8. **Study outliers on purpose.** Add a controlled number of outliers at known
   distances and record how often the farthest pair includes one, and how that
   changes the final clusters.
9. **Report honestly.** Include cases where the proposal does worse, state every
   setting, and repeat random baselines enough times for the comparison to be
   fair.

## Future research directions

- **Experimental evaluation** following the plan above.
- **Robustness to outliers**, for example by detecting or down-weighting extreme
  points before the farthest pair is chosen, and measuring the effect.
- **Faster farthest-pair search.** In two dimensions the exact farthest pair can
  be found in \(O(n \log n)\) time using the convex hull (Preparata and Shamos,
  1985). In higher dimensions, approximate search or sampling could reduce the
  cost, at the price of exactness.
- **Comparison with related initializations** such as farthest-first
  traversal and K-Means++.
- **Other distance measures and feature scalings**, since the farthest pair
  depends on both.
- **More than two clusters**, a separate design question outside the scope of
  this page.

## Key takeaways

- The proposal changes **only** the initialization of K-Means: for \(K = 2\), the
  two farthest data points become the initial centroids.
- Finding them requires all \(n(n-1)/2\) pairwise distances, an \(O(n^2)\) cost.
- After the start, the usual loop runs: assign, update, reassign, until no
  point changes cluster.
- Initial centroids are data points; updated centroids are means.
- The start is deterministic and uses global information, but it is sensitive
  to outliers and is **not** guaranteed to give better clusters. Only careful
  experiments can show where it helps.

## Check your understanding

1. How many pairwise distances are there for 8 points?
2. In the example, why did point C start in Cluster 2 and end in Cluster 1?
3. Why are the initial centroids data points, while the final centroids usually
   are not?
4. Why is an outlier likely to be selected as an initial centroid?
5. How is this proposal different from K-Means++?

??? success "Answers"
    1. \(8 \times 7 / 2 = 28\).
    2. In iteration 1, C was slightly closer to E (\(\sqrt{26}\)) than to A
       (\(\sqrt{29}\)). After the update, it was closer to the new
       \(\mathbf{c}_1 = (2.5, 4)\) (\(\sqrt{11.25}\)) than to
       \(\mathbf{c}_2 = (7, 3)\) (\(\sqrt{13}\)).
    3. The method picks two existing points as the start. Every later centroid
       is a mean of several points, which usually falls between them.
    4. An outlier is far from all other points, so its distances to them are
       among the largest in the dataset.
    5. K-Means++ is randomized and needs \(O(nK)\) distances. The proposal is
       deterministic and computes all pairwise distances to take the single
       farthest pair.

## Learning resources

- [scikit-learn: `KMeans` reference](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html):
  shows the initialization options of a widely used implementation (`init`
  accepts `"k-means++"`, `"random"` or your own array of starting centroids),
  plus `n_init`, `max_iter` and `inertia_`. Useful for running the
  evaluation plan.
- [scikit-learn user guide: K-means](https://scikit-learn.org/stable/modules/clustering.html#k-means):
  explains the objective (inertia, the same quantity as WCSS), why the result
  depends on initialization, and how K-Means++ helps.
- [Google Machine Learning: Clustering](https://developers.google.com/machine-learning/clustering):
  a beginner-friendly course on clustering, including how to measure similarity
  and evaluate results.
- [K-Means Clustering: Theory and Intuition](k-means-clustering.md): the MLVerse
  lesson on the standard algorithm that this page builds on.

## References

1. Lloyd, S. P. (1982). Least squares quantization in PCM. *IEEE Transactions on
   Information Theory*, 28(2), 129–137.
2. MacQueen, J. (1967). Some methods for classification and analysis of
   multivariate observations. *Proceedings of the Fifth Berkeley Symposium on
   Mathematical Statistics and Probability*, Vol. 1, 281–297.
3. Arthur, D., and Vassilvitskii, S. (2007). k-means++: The advantages of careful
   seeding. *Proceedings of the 18th Annual ACM-SIAM Symposium on Discrete
   Algorithms (SODA)*, 1027–1035.
4. Gonzalez, T. F. (1985). Clustering to minimize the maximum intercluster
   distance. *Theoretical Computer Science*, 38, 293–306.
5. Katsavounidis, I., Kuo, C.-C. J., and Zhang, Z. (1994). A new initialization
   technique for generalized Lloyd iteration. *IEEE Signal Processing Letters*,
   1(10), 144–146.
6. Celebi, M. E., Kingravi, H. A., and Vela, P. A. (2013). A comparative study of
   efficient initialization methods for the k-means clustering algorithm.
   *Expert Systems with Applications*, 40(1), 200–210.
7. Preparata, F. P., and Shamos, M. I. (1985). *Computational Geometry: An
   Introduction*. Springer.
