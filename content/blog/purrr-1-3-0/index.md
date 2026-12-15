---
title: purrr 1.3.0
date: 2026-12-15T00:00:00.000Z
people:
  - Hadley Wickham
description: >
  purrr 1.3.0 promotes parallel maps out of experimental status, makes `map()`
  faster, and makes defunct the functions deprecated in purrr 1.0.0.
image: featured.jpg
image-alt: >-
  A black and white cat with green eyes resting its paws on a bamboo chair in
  front of a green wall.
photo:
  url: >-
    https://unsplash.com/photos/black-and-white-cat-lying-on-brown-bamboo-chair-inside-room-gKXKBY-C-Dk
  author: Manja Vitolic
source: tidyverse
topics:
  - Data Wrangling
software:
  - purrr
languages:
  - R
hidesubscription: false
---


We're delighted to announce the release of purrr 1.3.0! purrr enhances R's functional programming toolkit with a complete and consistent set of tools for working with functions and vectors.

You can install it from CRAN with:

``` r
install.packages("purrr")
```

This release makes parallel maps a stable part of purrr and makes `map()` noticeably faster. It also completes the clean-up that began all the way back in purrr 1.0.0, in December 2022: all the functions deprecated then are now defunct. You can see a full list of changes in the [release notes](https://github.com/tidyverse/purrr/releases/tag/v1.3.0).

``` r
library(purrr)
```

## Parallel maps are stable

`in_parallel()`, introduced in [purrr 1.1.0](../../blog/2025-07-10_purrr-1-1-0-parallel/), is no longer experimental. As part of this change, purrr now imports mirai and carrier, so you no longer need to install anything extra to use it; just set up some daemons with `mirai::daemons()`.

`in_parallel()` now also accepts existing functions, so you no longer need to define `.f` inside the call:

``` r
mirai::daemons(4)

slow_square <- function(x) {
  Sys.sleep(1)
  x^2
}
map(1:8, in_parallel(slow_square))
```

You can also now use parallel predicates with `keep()`, `discard()`, `compact()`, `map_if()`, and `modify_if()`:

``` r
keep(potentially_malformed_objects, in_parallel(\(m) expensive_sanity_check(m)))
```

Finally, parallel maps now share a single progress bar across all tasks, so `.progress = TRUE` behaves just as it does with a sequential map.

## Faster `map()`

All `map()` functions now have less overhead, especially on unclassed vectors. You'll notice this most when `.f` itself is very fast, as in the common cases of `map(x, names)` or `map_lgl(x, is.null)`:

``` r
x <- rep(list(NULL, 1, "a"), 1e5)
y <- rep(list(c(a = 1), list(b = 2)), 1e5)

bench::mark(
  map_lgl(x, is.null),
  map(y, names),
  check = FALSE
)
```

| Expression            | purrr 1.2.2 | purrr 1.3.0 |
|-----------------------|-------------|-------------|
| `map_lgl(x, is.null)` | 33 ms       | 14 ms       |
| `map(y, names)`       | 23 ms       | 10 ms       |

That's more than twice as fast in both cases.

Thanks to [@ErdaradunGaztea](https://github.com/ErdaradunGaztea) for help with this work! We've also rewritten `detect()`, `detect_index()`, `head_while()`, and `tail_while()` in C, making them considerably faster.

The speed-up comes with one small change in behaviour: `.f` is now called as `.f(.x_i, ...)` rather than `.f(.x[[i]], ...)`. This only affects functions that inspect their own call with `substitute()`, `match.call()`, or `sys.call()`.

## Deprecated functions are now defunct

All functions and arguments deprecated in purrr 1.0.0 are now defunct. These functions have been deprecated for almost four years, and removing them keeps purrr focused on its core purpose: functional programming with vectors and functions.

| Defunct                    | Replacement                      |
|----------------------------|----------------------------------|
| `cross()` and friends      | `tidyr::expand_grid()`           |
| `invoke()`                 | `exec()`                         |
| `invoke_map()` and friends | `map()` + `exec()`               |
| `lift_*()`                 | Write a small wrapper function   |
| `map_raw()` and friends    | `map_vec()`                      |
| `flatten_raw()`            | `list_c()`                       |
| `prepend()`                | `append(after = 0)`              |
| `rbernoulli()`             | `runif(n) < p`                   |
| `rdunif()`                 | `sample(a:b, n, replace = TRUE)` |
| `rerun()`                  | `map(1:n, \(i) ...)`             |
| `splice()`                 | `list_flatten()`                 |
| `update_list()`            | `list_modify()`                  |
| `vec_depth()`              | `pluck_depth()`                  |
| `when()`                   | `if`                             |

A few remaining deprecated features now warn every time you use them: `list_along()`, `invoke_map_df()`, `invoke_map_dfc()`, and passing pairlists, calls, or expressions to `map()` and friends.

If you haven't seen a deprecation warning from purrr in the last few years, you're probably all good. Otherwise, the quickest way to check is to run your code (or your package's tests) and look for errors.

## Acknowledgements

We'd like to thank everyone who contributed to this release by filing issues and submitting pull requests: [@AdaemmerP](https://github.com/AdaemmerP), [@ateucher](https://github.com/ateucher), [@bart1](https://github.com/bart1), [@brookslogan](https://github.com/brookslogan), [@cmansoo](https://github.com/cmansoo), [@DavisVaughan](https://github.com/DavisVaughan), [@ErdaradunGaztea](https://github.com/ErdaradunGaztea), [@hadley](https://github.com/hadley), [@hoxo-m](https://github.com/hoxo-m), [@jeis4wpi](https://github.com/jeis4wpi), [@jeroenjanssens](https://github.com/jeroenjanssens), [@jonbry](https://github.com/jonbry), [@jpoehl](https://github.com/jpoehl), [@krivit](https://github.com/krivit), [@LeonidasZhak](https://github.com/LeonidasZhak), [@lionel-](https://github.com/lionel-), [@mattwarkentin](https://github.com/mattwarkentin), [@mrv0for0vandeta](https://github.com/mrv0for0vandeta), [@novica](https://github.com/novica), [@rcannood](https://github.com/rcannood), [@robchallen](https://github.com/robchallen), [@shikokuchuo](https://github.com/shikokuchuo), [@sims1253](https://github.com/sims1253), and [@taekop](https://github.com/taekop).
