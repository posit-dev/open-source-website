---
title: 'conflicted 1.3.0: Which filter() did you mean?'
date: 2026-12-16T00:00:00.000Z
people:
  - Hadley Wickham
description: >
  Learn how conflicted lets you choose which `filter()` to use and how
  conflicted resolves ambiguous function names and what's new in 1.3.0.
image: featured.jpg
image-alt: Two great egrets fighting in midair with their wings outstretched.
photo:
  url: https://unsplash.com/photos/two-crane-fighting-while-flying-qlaot0VrqTM
  author: Chris Sabor
source: tidyverse
topics:
  - Best Practices
software:
  - conflicted
languages:
  - R
hidesubscription: false
---


We're delighted to announce the release of [conflicted](https://conflicted.r-lib.org/) 1.3.0.
conflicted gives you an alternative to R's usual way of deciding which function to use when two packages provide functions with the same name.

You can install it from CRAN with:

``` r
install.packages("conflicted")
```

It's been over eight years (!!) since I [first wrote about conflicted](../../blog/2018-06-02_conflicted/), so before we get to what's new, let me remind you why you might want to use it.

## Why use conflicted?

What does `filter()` do?
If you use dplyr, you probably think of `filter()` as the function that keeps rows of a data frame.
If you work with time series, you might think of `filter()` as the function that applies a linear filter to a time series.
(In hindsight, I think it was a mistake to call the dplyr function `filter()`, but that ship has sailed.)

How does R decide which `filter()` to use?
By default, the last package you attach wins.
When you run `library(dplyr)`, R tells you that `dplyr::filter()` masks `stats::filter()`.
But it's easy to miss that message at the top of your script, and the call to `filter()` might be hundreds of lines away.

conflicted takes a different approach: it waits until you use an ambiguous name, then forces you to make a choice.

``` r
library(conflicted)
library(dplyr)

filter(mtcars, cyl == 8)
```

    Error:
    ! [conflicted] filter found in 2 packages.
    Either pick the one you want with `::`:
    • dplyr::filter
    • stats::filter
    Or declare a preference with `conflicts_prefer()`:
    • `conflicts_prefer(dplyr::filter)`
    • `conflicts_prefer(stats::filter)`

## Choose once or for the whole session

If you only need `filter()` once, you can tell R exactly which function you want with `::`:

``` r
dplyr::filter(mtcars, cyl == 8)
```

But if you use `filter()` as often as I do, typing `dplyr::` every time gets old pretty quickly.
I ended the original post wondering how to avoid writing `filter <- dplyr::filter` at the start of every session.
These days, I recommend putting a call to `conflicts_prefer()` just after your `library()` calls:

``` r
conflicts_prefer(dplyr::filter)
```

    [conflicted] Will prefer dplyr::filter over any other package.

Now `filter()` refers to the dplyr function for the rest of the session.
And if you do need to apply a linear filter to a time series, you can still use `stats::filter()`.

## What's new in 1.3.0?

Now that you've told conflicted which `filter()` you want, what should happen when you type `?filter`?
Previously, R would show you a list of help pages and you'd have to make the same choice all over again.
Now `?filter` and `help(filter)` take you straight to the documentation for `dplyr::filter()`.

You'll also find out sooner if you've made a typo like `conflicts_prefer(dplyr::fliter)`, because conflicted now checks that the package exports the function.
And if you haven't attached the package yet, conflicted tells you that your preference will take effect when you do.

Finally, if you always want the same preferences, you can put them in your `.Rprofile`:

``` r
if (interactive()) {
  library(conflicted)
  conflicts_prefer(dplyr::filter, dplyr::lag)
}
```

There's a subtlety here: R runs your `.Rprofile` **before** it attaches the default packages, including stats.
conflicted now makes sure your preferences take effect after those packages are attached.
If you're sharing a script with someone else, I'd still recommend putting your preferences in the script so it works the same way for both of you.

See the [release notes](https://conflicted.r-lib.org/news/index.html) for the full list of changes.

## What about base R?

Since we first released conflicted, base R has also gained tools for managing conflicts.
Starting in R 3.6.0, you can set `options(conflicts.policy = "strict")` to make `library()` and `require()` report unresolved conflicts as errors.
See [Luke Tierney's blog post](https://developer.r-project.org/Blog/public/2019/03/19/managing-search-path-conflicts/) for details.

The main difference is when you have to make a choice.
With a strict policy, you have to resolve all conflicts up front, when you attach a package.
With conflicted, you can decide as you go.
If you use `filter()` but never call `lag()`, you never have to decide which `lag()` you want.

## Acknowledgements

Thanks to everyone who's contributed to conflicted since 1.0.0:
[@agila5](https://github.com/agila5),
[@AHoerner](https://github.com/AHoerner),
[@asadow](https://github.com/asadow),
[@batpigandme](https://github.com/batpigandme),
[@BorgeJorge](https://github.com/BorgeJorge),
[@Breza](https://github.com/Breza),
[@cboettig](https://github.com/cboettig),
[@cgoo4](https://github.com/cgoo4),
[@chenyangsu](https://github.com/chenyangsu),
[@Chris-Larkin](https://github.com/Chris-Larkin),
[@DanChaltiel](https://github.com/DanChaltiel),
[@DarwinAwardWinner](https://github.com/DarwinAwardWinner),
[@DavisVaughan](https://github.com/DavisVaughan),
[@deepjyot1991](https://github.com/deepjyot1991),
[@devillemereuil](https://github.com/devillemereuil),
[@dmstyers](https://github.com/dmstyers),
[@emilBeBri](https://github.com/emilBeBri),
[@emstruong](https://github.com/emstruong),
[@Farbfetzen](https://github.com/Farbfetzen),
[@genec1](https://github.com/genec1),
[@GildasLepennetier](https://github.com/GildasLepennetier),
[@gremms1](https://github.com/gremms1),
[@hadley](https://github.com/hadley),
[@heavywatal](https://github.com/heavywatal),
[@hxin](https://github.com/hxin),
[@ijlyttle](https://github.com/ijlyttle),
[@jaganmn](https://github.com/jaganmn),
[@jennybc](https://github.com/jennybc),
[@jeroenjanssens](https://github.com/jeroenjanssens),
[@jtelleria](https://github.com/jtelleria),
[@klmr](https://github.com/klmr),
[@krlmlr](https://github.com/krlmlr),
[@lionel-](https://github.com/lionel-),
[@M-Colley](https://github.com/M-Colley),
[@manomuthus](https://github.com/manomuthus),
[@markfairbanks](https://github.com/markfairbanks),
[@markusdumke](https://github.com/markusdumke),
[@MichaelChirico](https://github.com/MichaelChirico),
[@mlotinga](https://github.com/mlotinga),
[@moodymudskipper](https://github.com/moodymudskipper),
[@MPagel](https://github.com/MPagel),
[@mvaudel](https://github.com/mvaudel),
[@nerskin](https://github.com/nerskin),
[@njtierney](https://github.com/njtierney),
[@olesendan](https://github.com/olesendan),
[@olivermagnanimous](https://github.com/olivermagnanimous),
[@PathosEthosLogos](https://github.com/PathosEthosLogos),
[@romainfrancois](https://github.com/romainfrancois),
[@rorynolan](https://github.com/rorynolan),
[@rossellhayes](https://github.com/rossellhayes),
[@salauer](https://github.com/salauer),
[@SamGG](https://github.com/SamGG),
[@sanjmeh](https://github.com/sanjmeh),
[@siavash-babaei](https://github.com/siavash-babaei),
[@travis-leith](https://github.com/travis-leith),
[@TylerGrantSmith](https://github.com/TylerGrantSmith),
[@uhkeller](https://github.com/uhkeller),
[@vasili111](https://github.com/vasili111),
and [@wolski](https://github.com/wolski).
