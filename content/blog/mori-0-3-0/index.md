---
title: 'mori 0.3.0: faster, composable, and built on project mizu'
date: 2026-12-14T00:00:00.000Z
people:
  - Charlie Gao
description: >
  mori 0.3.0 is the first release built on project mizu, vendoring its C layer
  from the mizu and libmizu shared core. S4 objects are supported, subsetting a
  shared vector is faster, and shared objects compose without copying.
image: featured.jpg
image-alt: >
  A misty river flows over rocks through a dense green forest, with sunlight
  filtering through the canopy and catching the fog above the water.
topics:
  - Machine Learning
software:
  - mori
languages:
  - R
tags:
  - Parallelism
photo:
  url: >-
    https://unsplash.com/photos/a-misty-river-flows-through-a-dense-green-forest-SuBBqNHMS_M
  author: John Wilander
hidesubscription: false
---


We're delighted to announce the release of mori 0.3.0, our package for sharing R objects across processes via shared memory.
If you missed it, the [mori 0.1.0 announcement](../../blog/2026-04-23_mori-0-1-0/) introduces the package and the ideas behind it.

This release marks a milestone, as it's the first to be built on **project mizu**, the infrastructure for state-of-the-art parallelism we introduced last month with [libmizu, mizu and pymizu](../../blog/2026-11-05_mizu-0-1-0/).
mori's entire C layer is now vendored from upstream: the ALTREP view layer from mizu, and the shared memory layer from libmizu.

When we introduced mizu, we said it was first and foremost a C library, with R and Python as equal bindings.
mori 0.3.0 takes advantage of this architecture, as everything mori does in C, including allocating regions, building ALTREP views, and serializing objects compactly, now shares the same code as mizu and pymizu, and is derived from a single source.

<img src="project-mizu.svg" data-fig-alt="The mizu, libmizu and mori logos side by side." />

The advantages of this approach are twofold:

- Improvements to the shared core --- for performance, object support, and robustness --- land once in mizu and reach mori automatically. Much of what's below arrived this way.
- The same core underpins work in the wider ecosystem --- parallelisation for Tidymodels, async for Shiny, zero-copy R ↔ Python interchange --- so what you build using mori today remains compatible as the rest of the ecosystem develops.

Taking a concrete example: a mori string region is now laid out exactly as an Arrow `large_utf8` array.
The bytes a mori process writes are able to be read by mizu, pymizu, and Arrow without conversion, so we can have the same zero-copy views interoperate as widely as possible.

<div class="callout callout-important" role="note" aria-label="Important">
<div class="callout-header">
<span class="callout-title">One breaking change</span>
</div>
<div class="callout-body">

The shared region layout has changed: regions created by mori 0.3.0 are incompatible with those created by mori 0.2.x.
Processes that share regions on one machine must run the same mori minor version.
Objects used within a single process are unaffected.

</div>
</div>

## Faster, all the way down

Subsetting a shared vector used to be slower than subsetting a plain vector, and taking a slice could silently materialize a full private copy of the data.
Both are fixed in this release: `[` on a shared atomic vector is now as fast as on a plain vector, and a slice of a shared object stays shared.
These bugs were found by Michael Mayer, one of Posit's excellent Solutions Engineers, while testing mori against real workloads.

Subsetting a 400 MB shared numeric vector, compared with its plain copy (on an Apple M4 Pro):

| Slice               | Plain  | Shared |
|---------------------|--------|--------|
| 1 element           | \<1 µs | \<1 µs |
| 10,000 elements     | 9.9 µs | 8.9 µs |
| 1,000,000 elements  | 954 µs | 841 µs |
| 10,000,000 elements | 9.8 ms | 8.7 ms |

Speed is at parity throughout, and actually the shared vector is slightly faster, as its pages are faulted in already.

The write path is faster too:

- `share()` of attribute-heavy objects and nested lists used to re-serialize every element just to measure its size before writing it, and this is now a single pass.
- `map_shared()` now reuses a cached read-only mapping for recently opened regions, so a process that repeatedly opens the same region, such as a worker in a loop, often doesn't need to re-write the region at all.

## Composition without copying

If you `share()` a list or data frame that already holds a shared element, mori now stores a reference to that element's existing region instead of copying its data into the new one.

You can build larger shared structures out of smaller ones, such as a shared model object referencing shared training data, and pay for the underlying data only once.
The shared element keeps its original `shared_name()`, so it remains independently addressable as well.

<img src="mori-compose.svg" data-fig-alt="Two-panel diagram. Before: sharing a list holding an already-shared vector x copies x&#39;s data into the new region, leaving two copies in memory. With mori 0.3.0: the new region stores only a reference to x&#39;s existing region, so one copy is kept and x keeps its name." />

## Hardened for real workloads

There are many fixes that mori gets for free, inherited from the extensive work being done at mizu:

- An important addition is support for S4 objects built on vectors or lists, which arrives with this release.
- There are also a number of quieter fixes to upfront validation for preventing later errors, and handling of edge cases.
- We also tackled a number of bugs, such as a forked child process potentially unlinking its parent's live region, and `share()` leaking its region if a write fails partway through.

## Looking ahead

mori is the first of many packages to be built on project mizu.
Because the C core is shared, each round of work on libmizu or mizu becomes a mori improvement the next time we vendor it.

[mori](https://mori.r-lib.org) 0.3.0 is on CRAN and you can install it with:

``` r
install.packages("mori")
```

If you run into problems, please file an issue on [GitHub](https://github.com/r-lib/mori).

The benefits of project mizu are flowing to other pivotal packages in the R ecosystem, and we'll have more to share soon!
