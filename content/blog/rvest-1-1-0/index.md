---
title: rvest 1.1.0
date: 2026-12-01T00:00:00.000Z
people:
  - Hadley Wickham
description: >
  rvest 1.1.0 makes live scraping with read_html_live() stable, much faster, and
  much more capable, with new tools for waiting, interacting, downloading, and
  saving pages.
image: featured.jpg
image-alt: A green combine harvester working a brown soybean field under a blue sky.
topics:
  - Data Wrangling
software:
  - rvest
languages:
  - R
source: tidyverse
photo:
  url: >-
    https://unsplash.com/photos/green-truck-on-brown-field-under-blue-sky-during-daytime-_pBBkarmFTs
  author: James Baltz
---


We're excited to announce the release of [rvest](https://rvest.tidyverse.org) 1.1.0! rvest helps you scrape (or harvest) data from web pages. You can install it from CRAN with:

``` r
install.packages("rvest")
```

The big news in this release is that `read_html_live()` is no longer experimental, and we've made a bunch of improvements to make it much faster, more powerful, and more robust. `read_html_live()` drives a real copy of Chrome (via [chromote](https://rstudio.github.io/chromote/)), so you can scrape sites that build their content with JavaScript, and interact with them by clicking, typing, and scrolling.

This post covers [performance](#performance), [interacting with pages](#interacting-with-pages), [getting things out of the browser](#getting-things-out-of-the-browser), and a few [breaking changes](#breaking-changes). You can see a full list of changes in the [release notes](https://github.com/tidyverse/rvest/releases/tag/v1.1.0).

``` r
library(rvest)
```

## Performance

Previously, `html_elements()` on a live page asked the browser for each matching element one at a time. Now it takes a single snapshot of the page and does the selection in R, so the cost no longer grows with the number of elements you select. To see the difference, I served a page with a 200 × 5 table from a local [webfakes](https://webfakes.r-lib.org) server (to avoid network noise) and timed some common operations in rvest 1.0.5 and 1.1.0:

| Task                                              | 1.0.5 | 1.1.0 | Speedup |
|---------------------------------------------------|------:|------:|--------:|
| `html_elements()` + `html_text2()` on 1,000 cells | 1.38s | 0.13s |     10× |
| `html_table()`                                    | 0.53s | 0.11s |      5× |
| Open three pages, extract table and cell text     | 4.49s | 0.50s |      9× |

The more elements you select, the bigger the win. As well as being faster, the snapshot approach has some nice side effects: CSS selectors are evaluated by selectr, just like with `read_html()`, and selecting `<html>`, `<head>`, or `<body>` now returns the correct elements.

## Interacting with pages

Many sites render content with JavaScript after the page loads, so the element you want might not exist yet when you go looking for it. The new `$wait_for()` method waits until an element appears:

``` r
sess <- read_html_live("https://www.example.com/search")
sess$wait_for(".results")
sess |> html_elements(".results li") |> html_text2()
```

There are also new tools for filling in forms. `$select()` picks an option from a `<select>` dropdown, either by its `value` or its visible `text`, and `$type()` gains a `clear` argument to remove any existing text first:

``` r
sess$type("#query", "rvest", clear = TRUE)
sess$select("#sort", text = "Most recent")
sess$click("button[type=submit]")
sess$wait_for(".results")
```

All the interaction methods (`$click()`, `$press()`, `$select()`, `$type()`, etc.) now:

- Gain a `timeout` argument that controls how long to wait for the element to appear (previously this was always 5 seconds).
- Error immediately on invalid CSS selectors.
- Use the first element if a selector matches more than one.

Additionally, `read_html_live()` now errors immediately if a page fails to load instead of hanging. It also gains `mode = "visible"` to show the browser window, which is handy when you're figuring out how to interact with a page, and `view = "mobile"` to use a mobile viewport.

## Getting things out of the browser

Sometimes you need to download a file. That's now easy with the new `$download()` method, which clicks an element, waits for the download to finish, and returns the path to the file:

``` r
path <- sess$download("a.export")
data <- readr::read_csv(path)
```

You can also save the current state of the page with `$screenshot()`, `$save_pdf()`, and `$save_html()`. These are great for debugging (what does the browser actually see?) and for archiving a page as it was when you scraped it:

``` r
sess$screenshot("page.png")
sess$save_pdf("page.pdf")
sess$save_html("page.html")
```

## Breaking changes

- Functions deprecated in rvest 1.0.0 have been removed: `set_values()`, `submit_form()`, `xml_tag()`, `xml_node()`, `xml_nodes()`, `back()`, `forward()`, `jump_to()`, `follow_link()`, `html_session()`, `guess_encoding()`, and `repair_encoding()`.

- rvest no longer re-exports the magrittr pipe. We recommend using the base pipe (`|>`) instead, but if you still need `%>%`, load magrittr yourself.

- httr is now a suggested package rather than a dependency. If you use `status_code()`, `headers()`, or `cookies()` with a session, you'll need to load httr yourself.

- `html_table()` now always warns if you supply `fill`. Previously, `fill = TRUE` was silently accepted.

## Acknowledgements

A big thanks to all 13 contributors who helped make this release possible: [@92amartins](https://github.com/92amartins), [@cpenaloza](https://github.com/cpenaloza), [@gaborcsardi](https://github.com/gaborcsardi), [@gayol-openrxiv](https://github.com/gayol-openrxiv), [@hadley](https://github.com/hadley), [@intuser](https://github.com/intuser), [@JBGruber](https://github.com/JBGruber), [@jeis4wpi](https://github.com/jeis4wpi), [@jennybc](https://github.com/jennybc), [@jeroen](https://github.com/jeroen), [@jeroenjanssens](https://github.com/jeroenjanssens), [@sims1253](https://github.com/sims1253), and [@taekop](https://github.com/taekop).
