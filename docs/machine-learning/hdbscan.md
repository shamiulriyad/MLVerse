---
title: HDBSCAN
description: "HDBSCAN from first principles: core distance, mutual reachability, the spanning tree, the condensed tree and cluster stability, with derivations, a complete seven-point example worked by hand, parameters and limitations."
---

# HDBSCAN: Hierarchical Density-Based Clustering

<div class="mv-page-intro" markdown>
HDBSCAN looks at the data at **every density level**, builds a tree of clusters,
and keeps the clusters that **survive the longest**. It needs no ε and no number
of clusters. This page explains the idea, the mathematics and why it works, and
solves a complete example by hand.
</div>

<div class="mv-player mv-player--video mv-lesson-video">
  <a class="mv-player__screen" href="https://www.youtube.com/watch?v=xUT--B7I064" target="_blank" rel="noopener"
     data-mv-video="xUT--B7I064" data-mv-title="HDBSCAN Clustering Explained: Theory, Derivations and a Full Example by Hand | MLVerse"
     aria-label="Play the video lesson: HDBSCAN, Hierarchical Density-Based Clustering (YouTube)">
    <img class="mv-player__thumb" src="../../assets/images/video-hdbscan.jpg" alt="" width="1280" height="720" decoding="async">
    <svg class="mv-player__play" viewBox="0 0 64 64" width="64" height="64" aria-hidden="true" focusable="false">
      <circle cx="32" cy="32" r="27" stroke="currentColor" stroke-width="1.5"/>
      <path d="M26 21.5 L44 32 L26 42.5 Z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>
    </svg>
  </a>
  <div class="mv-player__bar mv-player__bar--video">
    <span class="mv-player__kicker">Module 04 · Video lesson</span>
    <span class="mv-player__title">HDBSCAN: Hierarchical Density-Based Clustering</span>
    <a class="mv-player__channel" href="https://www.youtube.com/@shamiulriyaddev" target="_blank" rel="noopener">
      MLVerse on YouTube
      <span class="mv-player__handle">@shamiulriyaddev</span>
    </a>
  </div>
</div>

!!! info "Theory only"
    This page covers concepts, derivations and calculations. There is no code
    here; an implementation can build on these ideas later.

<div class="grid cards" markdown>

-   :material-notebook-outline: __Notes__

    ---

    This page, plus a one-page
    [quick reference](https://github.com/shamiulriyad/MLVerse/blob/main/notes/machine-learning/hdbscan.md)
    in the repository.

-   :material-play-circle-outline: __Video lesson__

    ---

    [Watch on YouTube](https://youtu.be/xUT--B7I064): the full lesson, 18 minutes,
    with English subtitles.

-   :material-school-outline: __Helpful first__

    ---

    [DBSCAN](dbscan.md): density, ε and core points. HDBSCAN builds directly on
    these ideas.

</div>

## Learning objectives

By the end of this page you should be able to:

1. Explain why a single ε fails when clusters have different densities.
2. Calculate **core distances** and **mutual reachability distances**.
3. Explain why a minimum spanning tree contains every density level.
4. Read a **condensed tree** and calculate the **stability** of a cluster.
5. Solve a small HDBSCAN example by hand.
6. Choose the minimum cluster size and k, and recognise the method's limits.

## Introduction

[DBSCAN](dbscan.md) defines a cluster as a dense region, and one number, ε,
decides what "dense" means for the whole dataset. Suppose the data contains two
tight groups close together and one loose group:

- With a **small ε**, the tight groups are found, but the loose group becomes noise.
- With a **large ε**, the loose group is found, but the tight groups merge.

There may be no ε that finds all three. **HDBSCAN** (Hierarchical Density-Based
Spatial Clustering of Applications with Noise) removes this choice. It examines
all density levels at once and selects the best clusters, even when they come
from different levels.

### Where it comes from

| Year | Method | Contribution |
| :---: | --- | --- |
| 1996 | DBSCAN | Clusters are dense regions; one density level |
| 1999 | OPTICS | One ordering of the points that covers many values of ε |
| 2013 | HDBSCAN | Density and hierarchy combined, with automatic cluster selection |
| 2017 | Accelerated HDBSCAN | Faster construction of the same kind of hierarchy |

### What kind of learning is it?

HDBSCAN is **unsupervised learning**: there are no labels and nothing to predict.
Within clustering it is both **density-based**, like DBSCAN, and
**hierarchical**, because it builds a tree. Its output is a label for each point
(a cluster or noise) and a **membership strength** between 0 and 1.

## The core intuition: islands in a rising sea

Imagine a landscape in which the height of the land is the density of the data.
Crowded areas are mountains, empty areas are low ground, and an island is a
cluster.

- **DBSCAN fixes one water level.** At a high level, only sharp peaks stay dry,
  and a wide, low hill is lost. At a low level, the hill appears, but two
  neighbouring peaks become one island.
- **HDBSCAN lets the water rise** from the bottom and watches every piece of
  land: when it separates from the rest, and when it finally sinks. Land that
  stands alone for a long time is a cluster. A small bump that vanishes at once
  is not.

## The parameters

| Parameter | Common name | Question it answers |
| --- | --- | --- |
| **Minimum cluster size** | `min_cluster_size` | What is the smallest group I would call a cluster? |
| **k** | `min_samples` | How many neighbours are used to measure density? |

!!! note "Does the point count itself?"
    On this page, **no**: the k-th nearest neighbour is found among the *other*
    points. The original paper and scikit-learn count the point itself, so
    **k = 2 here is `min_samples = 3` there**. The [DBSCAN page](dbscan.md)
    counts the point itself in MinPts. Check which convention your course uses.

## How it works

```mermaid
flowchart TD
    A["1 · Distances between all pairs"] --> B["2 · Core distance of every point"]
    B --> C["3 · Mutual reachability distances"]
    C --> D["4 · Minimum spanning tree"]
    D --> E["5 · Hierarchy: remove the longest links first"]
    E --> F["6 · Condense: ignore pieces that are too small"]
    F --> G["7 · Keep the most stable clusters; the rest is noise"]
```

**Step 1: Measure the distances** between all pairs of points.

**Step 2: Find the core distances.** For each point, take the distance to its
k-th nearest neighbour. Equal distances count separately: for the sorted
distances 1, 1, 7 and k = 2, the core distance is 1.

**Step 3: Calculate the mutual reachability distances.** For each pair, take the
largest of the two core distances and the real distance.

**Step 4: Build the minimum spanning tree** on the mutual reachability distances.
Add the shortest links first, and skip any link that would close a loop. For n
points, n − 1 links remain.

**Step 5: Read the hierarchy.** Remove the links from the longest to the
shortest. Each removal splits a group.

**Step 6: Condense the hierarchy.** At every split, count the points on each side:

| Sides that reach the minimum cluster size | What happens |
| :---: | --- |
| Both | A **true split**: the cluster ends and two new clusters are born |
| One | The small side **falls out**; the cluster continues without it |
| None | The cluster ends |

**Step 7: Select the clusters.** Calculate the stability of every cluster, and
keep the most stable ones that do not overlap. Points outside every selected
cluster are noise.

## Mathematical foundation

### Core distance

*Purpose: a number that says how crowded the area around a point is.*

$$
\operatorname{core}_k(p) = d\big(p, \mathrm{NN}_k(p)\big)
$$

\(\mathrm{NN}_k(p)\) is the k-th nearest neighbour of \(p\), and \(d\) is the
distance, here Euclidean:

$$
d(p, q) = \sqrt{(x_p - x_q)^2 + (y_p - y_q)^2}
$$

In a crowd, the k-th neighbour is close, so a **small** core distance means a
**dense** area.

### Mutual reachability distance

*Purpose: a distance that respects the density at both ends.*

$$
d_{\mathrm{mreach}}(a, b) = \max\{\operatorname{core}_k(a),\ \operatorname{core}_k(b),\ d(a, b)\}
$$

For example, with core(a) = 2, core(b) = 5 and d(a, b) = 3, the result is 5. A
point in a sparse area is pushed away from all others, which makes it a poor
bridge between clusters.

### Density level

*Purpose: a scale on which higher means denser.*

$$
\lambda = \frac{1}{\text{distance}}
$$

A link of length 2 breaks at \(\lambda = 0.5\); a link of length 0.5 breaks at
\(\lambda = 2\).

### Cluster stability

*Purpose: reward clusters that keep many points for a long time.*

$$
S(C) = \sum_{p \in C} \big(\lambda_p - \lambda_{\text{birth}}(C)\big)
$$

- \(\lambda_{\text{birth}}(C)\): the level at which \(C\) separates from its parent.
- \(\lambda_p\): the level at which point \(p\) leaves \(C\), or at which \(C\)
  splits or ends.
- The difference is the **lifetime** of \(p\) inside \(C\).

## Why it works: three derivations

### 1. Why the maximum?

Take DBSCAN at a level ε. Two points \(a\) and \(b\) are directly linked as core
points when three conditions hold:

$$
\operatorname{core}_k(a) \le \varepsilon, \qquad
\operatorname{core}_k(b) \le \varepsilon, \qquad
d(a, b) \le \varepsilon
$$

The first two say that both are core points; the third says that they are
neighbours. Three numbers are all at most ε exactly when the largest of them is:

$$
\max\{\operatorname{core}_k(a), \operatorname{core}_k(b), d(a, b)\} \le \varepsilon
\iff d_{\mathrm{mreach}}(a, b) \le \varepsilon
$$

So the mutual reachability distance is **the smallest ε at which DBSCAN links the
two points as core points**. Keeping all links of length at most ε gives DBSCAN's
clusters of core points at that ε, for every ε at once.

### 2. Why is a spanning tree enough?

Suppose the minimum spanning tree uses a link of length \(w\) between two sides,
although a shorter link also joins them. Replacing the long link by the shorter
one gives a tree with a smaller total. But the tree was already minimal, which is
a contradiction.

So the tree always uses a shortest link between the two sides. If two points are
connected in the full graph by links of length at most ε, they are also connected
in the tree by links of length at most ε. **Cutting the tree at any level gives
the same groups as cutting the full graph**, with n − 1 links instead of
n(n − 1)/2.

### 3. Where does stability come from?

Let \(n_C(\lambda)\) be the number of points still in \(C\) at level λ. The
evidence for a cluster is this number added up over all levels, which is an area:

$$
S(C) = \int_{\lambda_{\text{birth}}}^{\infty} n_C(\lambda)\, d\lambda
$$

Each point \(p\) adds 1 to \(n_C(\lambda)\) from \(\lambda_{\text{birth}}\) until
\(\lambda_p\), so it contributes exactly \(\lambda_p - \lambda_{\text{birth}}\) to
the area. Adding the contributions of all points gives the sum above.

**Check with numbers.** A cluster is born at 0.2, and five points leave at 0.4,
0.6, 0.6, 0.9 and 1.

- By level: \(5(0.2) + 4(0.2) + 2(0.3) + 1(0.1) = 2.5\)
- By point: \(0.2 + 0.4 + 0.4 + 0.7 + 0.8 = 2.5\)

## Complete seven-point example

**Given:** k = 2 (the point itself not counted), minimum cluster size = 3.

| Point | x | y |
| :---: | :---: | :---: |
| A | 1 | 1 |
| B | 1 | 2 |
| C | 2 | 1 |
| D | 6 | 6 |
| E | 6 | 7 |
| F | 7 | 6 |
| G | 12 | 1 |

### Step 1: All pairwise distances

| Pair | \(d\) | Pair | \(d\) | Pair | \(d\) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| A–B | √1 = 1.00 | B–D | √41 ≈ 6.40 | C–G | √100 = 10.00 |
| A–C | √1 = 1.00 | B–E | √50 ≈ 7.07 | D–E | √1 = 1.00 |
| A–D | √50 ≈ 7.07 | B–F | √52 ≈ 7.21 | D–F | √1 = 1.00 |
| A–E | √61 ≈ 7.81 | B–G | √122 ≈ 11.05 | D–G | √61 ≈ 7.81 |
| A–F | √61 ≈ 7.81 | C–D | √41 ≈ 6.40 | E–F | √2 ≈ 1.41 |
| A–G | √121 = 11.00 | C–E | √52 ≈ 7.21 | E–G | √72 ≈ 8.49 |
| B–C | √2 ≈ 1.41 | C–F | √50 ≈ 7.07 | F–G | √50 ≈ 7.07 |

### Step 2: Core distances

| Point | Nearest | 2nd nearest | Core distance |
| :---: | :---: | :---: | :---: |
| A | 1.00 (B) | 1.00 (C) | **1.00** |
| B | 1.00 (A) | 1.41 (C) | **1.41** |
| C | 1.00 (A) | 1.41 (B) | **1.41** |
| D | 1.00 (E) | 1.00 (F) | **1.00** |
| E | 1.00 (D) | 1.41 (F) | **1.41** |
| F | 1.00 (D) | 1.41 (E) | **1.41** |
| G | 7.07 (F) | 7.81 (D) | **7.81** |

### Step 3: Mutual reachability distances

The table is symmetric, so only one half is shown. Values in bold were raised above
the real distance by a core distance.

| | B | C | D | E | F | G |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A** | **1.41** | **1.41** | 7.07 | 7.81 | 7.81 | 11.00 |
| **B** | | 1.41 | 6.40 | 7.07 | 7.21 | 11.05 |
| **C** | | | 6.40 | 7.21 | 7.07 | 10.00 |
| **D** | | | | **1.41** | **1.41** | 7.81 |
| **E** | | | | | 1.41 | 8.49 |
| **F** | | | | | | **7.81** |

For example, F–G: max(1.41, 7.81, 7.07) = 7.81.

### Step 4: Minimum spanning tree

| Order | Link | Distance |
| :---: | :---: | :---: |
| 1 | A–B | 1.41 |
| 2 | A–C | 1.41 |
| 3 | D–E | 1.41 |
| 4 | D–F | 1.41 |
| 5 | B–D | 6.40 |
| 6 | D–G | 7.81 |

!!! tip "Equal distances"
    C–D is also 6.40, and F–G is also 7.81. Any of these choices gives a valid
    tree and the same groups at every level.

### Steps 5 and 6: Hierarchy and condensing

| Remove links of length | Pieces | Decision |
| :---: | --- | --- |
| 7.81 | {A, B, C, D, E, F} and {G} | G is 1 point, 1 < 3: **G falls out** |
| 6.40 | {A, B, C} and {D, E, F} | 3 and 3 points: **true split** |
| 1.41 | Single points | Both clusters end |

### Step 7: Stability

Convert the distances to density levels:

| Event | Distance | \(\lambda\) |
| --- | :---: | :---: |
| G leaves | 7.81 | 0.128 |
| {A, B, C} and {D, E, F} are born | 6.40 | 0.156 |
| Both end | 1.41 | 0.707 |

$$
S(\{A,B,C\}) = S(\{D,E,F\}) = 3 \times (0.707 - 0.156) = 3 \times 0.551 = 1.65
$$

For comparison, the cluster of all points:

$$
S(\text{all}) = 6 \times 0.156 + 1 \times 0.128 = 1.07
$$

The two children together have 3.31 (from the unrounded values), and
3.31 > 1.07, so the children are kept. In practice the cluster of all points is
normally not even a candidate.

### Final result

| Group | Points |
| --- | --- |
| Cluster 1 | A, B, C |
| Cluster 2 | D, E, F |
| Noise | G |

!!! warning "Two common mistakes"
    1. **Building the tree from the plain distances.** That is single linkage.
       HDBSCAN needs the mutual reachability distances from Step 3.
    2. **Stopping at the spanning tree.** The tree is only half of the method. The
       clusters appear after condensing and comparing stabilities.

## The effect of the parameters

**Minimum cluster size.** In the example, a minimum size of 4 leaves no valid
cluster below the top, because both groups have only 3 points. Every point
becomes noise. A larger value gives fewer, larger clusters. The most direct way to
choose it is to ask what the smallest useful group is.

**k.** A larger k measures density over a wider neighbourhood. The result is
smoother and more cautious: only denser areas form clusters, and more points
usually become noise. A common starting point is the same value as the minimum
cluster size.

## Optimisation and convergence

HDBSCAN chooses the set of clusters with the **largest total stability**:

$$
\max \sum_i \delta_i\, S(C_i), \qquad \delta_i \in \{0, 1\}
$$

under the condition that at most one cluster is chosen on every path from the
root to a leaf, so that chosen clusters never overlap.

There is no need to try every combination. Starting from the leaves, each cluster
is compared with the best its descendants can offer:

$$
\hat{S}(C) = \max\Big\{ S(C),\ \sum_{\text{children}} \hat{S}(\text{child}) \Big\}
$$

Separate branches do not influence each other, so the best choice in every branch
gives the best choice overall. The result is exact for this objective.

**Convergence.** Unlike [K-Means](k-means-clustering.md), HDBSCAN does not repeat
its steps until nothing changes, and it has no random start. It builds one tree of
n − 1 links, makes one pass up the tree, and stops.

!!! note "Ties"
    When many distances are exactly equal, programs that split a group in two at a
    time may break the ties in a different order. This can change a few labels.

**Cost.** Comparing all pairs takes \(O(n^2)\) time. Spatial indexes can make it
much faster when there are few dimensions.

## Assumptions

- Clusters are **denser than their surroundings**. If density is the same
  everywhere, there is nothing to find.
- The **distance is meaningful**. Bring the features to comparable scales first;
  see [feature scaling](k-means-clustering.md#feature-scaling).
- Every cluster of interest has **at least the minimum size**.
- There are **enough points** to estimate density, which becomes difficult in many
  dimensions.

## Strengths

- **Clusters of different density**, because they can come from different levels.
- **No ε and no K.** The number of clusters follows from the data and the settings.
- **Clusters of any shape, with noise**, as in DBSCAN.
- **An intuitive main parameter**: the smallest group you care about.
- **Repeatable**: no random start.

## Limitations

- **Cost.** Heavier than K-Means, and up to \(O(n^2)\).
- **It can mark many points as noise**, especially with a large k.
- **Many dimensions.** Distances become alike, and density loses its meaning.
- **It still has parameters**, and they change the result.
- **No cluster centre**, and no simple rule for assigning new points.

## Related algorithms compared

| Question | K-Means | DBSCAN | HDBSCAN |
| --- | --- | --- | --- |
| What do you choose? | K | ε and MinPts | Minimum cluster size and k |
| Density levels | – | One | All |
| Cluster shape | Roughly round | Any | Any |
| Different densities | Can struggle | Struggles with a single ε | Designed for it |
| Noise | No | Yes | Yes |
| Random start? | Usually yes | No | No |

- **DBSCAN** is like one horizontal cut through the tree. HDBSCAN can cut each
  branch at its own height.
- **Single linkage** builds the same kind of tree on the plain distances, so a thin
  line of stray points can join two clusters (*chaining*). The core distance
  prevents much of this.
- **OPTICS** also covers many density levels. Its output is an ordering of the
  points, from which clusters are extracted in a further step.

None of these is always better. For compact, round groups and a known K, K-Means is
simpler and faster.

## Applications

| Use | Why HDBSCAN fits |
| --- | --- |
| Location data | A busy centre and a quiet suburb have different densities |
| Customer groups | One large casual group and small loyal ones; the number of groups is unknown |
| Topics in documents | Text vectors, reduced to a few dimensions, form groups of uneven size |
| Unusual events | Points left as noise are candidates to inspect |

## Common misconceptions

| Claim | Correction |
| --- | --- |
| "HDBSCAN has no parameters." | It has no ε. The minimum cluster size and k still matter. |
| "It runs DBSCAN many times." | It builds one tree, which contains every level. |
| "Noise means bad data." | It means "not dense enough for these settings". |
| "The most stable clusters are always correct." | Stability is a sensible rule, not a proof. Inspect the result. |

## Key takeaways

- **Core distance** measures how dense the area around a point is.
- **Mutual reachability** is the ε at which two points become linked.
- The **spanning tree** holds every density level in n − 1 links.
- **Condensing** keeps only splits in which both sides reach the minimum size.
- **Stability** is the total lifetime of the points, and it decides which clusters
  are kept.

## Check your understanding

1. Why can one ε fail when clusters have different densities?
2. In the example, why is G noise and not a cluster?
3. Why is it enough to keep only the links of the spanning tree?
4. core(a) = 4, core(b) = 6 and d(a, b) = 5. What is the mutual reachability
   distance?
5. A cluster is born at λ = 0.2, and its four points leave at 0.5, 0.5, 0.8 and 1.
   Its children together have a stability of 1.7. Which do you keep?

??? success "Answers"
    1. An ε small enough to separate tight clusters treats loose clusters as noise,
       and an ε large enough for loose clusters can merge tight ones.
    2. When G separates at 7.81, it is a single point, below the minimum cluster size
       of 3, so it falls out.
    3. The tree always uses a shortest link between any two sides. Cutting it at any
       level therefore gives the same groups as cutting the full graph.
    4. max(4, 6, 5) = **6**.
    5. S(C) = 0.3 + 0.3 + 0.6 + 0.8 = **2.0**. Because 2.0 > 1.7, keep the **parent**.

## Learning resources

- [scikit-learn: `HDBSCAN` reference](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.HDBSCAN.html):
  the parameters `min_cluster_size` and `min_samples`, and the label `-1` for noise.
- [scikit-learn user guide: HDBSCAN](https://scikit-learn.org/stable/modules/clustering.html#hdbscan):
  the mutual reachability graph and the hierarchy.
- [DBSCAN](dbscan.md): the MLVerse lesson on density, core points and ε.

## References

1. Campello, R. J. G. B., Moulavi, D., and Sander, J. (2013). Density-based
   clustering based on hierarchical density estimates. *Advances in Knowledge
   Discovery and Data Mining (PAKDD 2013)*, 160–172.
2. Campello, R. J. G. B., Moulavi, D., Zimek, A., and Sander, J. (2015).
   Hierarchical density estimates for data clustering, visualization, and outlier
   detection. *ACM Transactions on Knowledge Discovery from Data*, 10(1), Article 5.
3. McInnes, L., and Healy, J. (2017). Accelerated hierarchical density based
   clustering. *2017 IEEE International Conference on Data Mining Workshops
   (ICDMW)*, 33–42.
4. Ankerst, M., Breunig, M. M., Kriegel, H.-P., and Sander, J. (1999). OPTICS:
   Ordering points to identify the clustering structure. *Proceedings of the 1999
   ACM SIGMOD International Conference on Management of Data*, 49–60.
5. Ester, M., Kriegel, H.-P., Sander, J., and Xu, X. (1996). A density-based
   algorithm for discovering clusters in large spatial databases with noise.
   *Proceedings of the 2nd International Conference on Knowledge Discovery and Data
   Mining (KDD-96)*, 226–231.
