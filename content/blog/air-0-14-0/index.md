---
title: "Air 0.14.0"
date: 2026-12-09
people:
  - Davis Vaughan
description: >
  Air 0.14.0 is here!
  Air can now natively format R code chunks inside Quarto and R Markdown documents.
  This post also rounds up everything new since 0.11.0: Air is roughly 3x faster thanks to a new R parser, we've greatly improved syntax error reporting in both Air and Positron, and you can now have a user level `air.toml`.
image: featured.jpg
image-alt: A book partly open with pages flapping in the air
photo:
  url: >-
    https://unsplash.com/photos/an-open-book-flying-in-the-air-L23ydbfeO2s
  author: Michaela St
topics:
  - Best Practices
software:
  - air
languages:
  - R
source: tidyverse
hidesubscription: false
---

We're very excited to announce that Air 0.14.0 is out now!
[Air](https://github.com/posit-dev/air) is an extremely fast R code formatter, capable of formatting entire projects in the blink of an eye.
This release post will serve as a round up of everything from 0.11.0 to 0.14.0.

If you use [Positron](https://positron.posit.co/), the Air extension has probably already updated you to the new release!
Otherwise, follow one of Air's [editor guides](https://posit-dev.github.io/air/editors.html) to install the latest version for your editor.

To see every bug fix, check out our [changelog](https://github.com/posit-dev/air/blob/main/CHANGELOG.md).

## Quarto and R Markdown

The headlining feature of 0.14.0 is that Air can now natively format R code chunks within Quarto, R Markdown, and (optionally) Markdown documents.

{{< video src="assets/air-format-qmd.mp4" title="Air formatting R within a markdown document" >}}

We've written a new [Markdown guide](https://posit-dev.github.io/air/markdown.html) that explains everything in detail, but we'll hit a few important points below.

### Positron

To enable Quarto and R Markdown formatting in Positron, tell Positron to use the Air extension for the `[quarto]` language, which covers both Quarto and R Markdown documents:

```json
{
    "[quarto]": {
        "editor.formatOnSave": true,
        "editor.defaultFormatter": "Posit.air-vscode"
    }
}
```

Note that you may already have `"editor.defaultFormatter": "quarto.quarto"`.
This allows Quarto to try and "pass through" formatting requests to language specific formatters such as Air and Ruff (for Python), but comes with some limitations.
If you rely on multi-language Quarto documents, then you'll probably want to keep this as is.

You can also format R code chunks in plain Markdown documents, but that is opt-in and requires [a bit more setup](https://posit-dev.github.io/air/editor-vscode.html#markdown).

### CLI

By default, Air's CLI will automatically format both Quarto and R Markdown documents with no extra setup due to Air's [default-include](https://posit-dev.github.io/air/configuration.html#configuration-default-include)s.

It's this simple to format R code chunks within dplyr's `README.Rmd` and within every vignette:

```bash
# Assume a working directory of ~/packages/dplyr
air format .
```

To opt-out of Quarto and R Markdown formatting through the CLI, `exclude` them in `air.toml` with:

```toml
[format]
exclude = [
  "*.[rR]md",
  "*.[qQ]md"
]
```

As you've probably come to expect with Air, formatting the R code chunks within these documents is extremely fast.
Here's what it looks like to search for and format the R code chunks within all 300+ R, Quarto, and R Markdown documents in the [`posit-dev/open-source-website`](https://github.com/posit-dev/open-source-website) repo that this website is built from:

{{< video src="assets/air-format-website.mp4" title="Air formatting all of open-source-website" >}}

### Errors and skip comments

In that video, you may have noticed that there were quite a few errors in those documents!
Those are the result of having R cells with R-ish pseudocode that doesn't actually parse, like this from a post on rig:

````markdown
```r
> getOption("repos")
                                                         P3M-manylinux
"https://packagemanager.posit.co/cran/__linux__/manylinux_2_28/latest"
                                                                  CRAN
                                         "https://cloud.r-project.org"
```
````

With Markdown-ish documents, when using format on save in Positron or `air format` from the command line, Air will find and format all valid R code chunks, even if there are also some invalid ones scattered throughout the document.
That said, if there are any invalid chunks, then `air format` will report them and `air format --check` will fail, requiring you to fix the issue to get a passing `--check`.

Sometimes (especially when teaching), you'd like to construct an invalid chunk to make a point.
For those cases, you can use an HTML skip comment of the form `<!-- fmt: skip -->`, like so:

````markdown
<!-- fmt: skip -->
```r
find_the_issue <- function(x {
  x + 1
}
```
````

This tells Air to ignore the next chunk entirely.

The big benefit of using `<!-- fmt: skip -->` over a standard `# fmt: skip` comment within the cell is that the HTML comment won't show up in your rendered results (i.e. your slides).

This can also be particularly useful to keep Air from mangling [Quarto code annotations](https://quarto.org/docs/authoring/code-annotation.html):

````markdown
<!-- fmt: skip -->
```r
library(tidyverse)
library(palmerpenguins)
penguins |>                                      # <1>
  mutate(                                        # <2>
    bill_ratio = bill_depth_mm / bill_length_mm, # <2>
    bill_area  = bill_depth_mm * bill_length_mm  # <2>
  )
```
````

### RStudio?

Adding Quarto and R Markdown support to Air's CLI is the first step towards RStudio support.
You can't use it in RStudio yet, but I am very motivated to make it so!
Please add a thumbs up to [this issue](https://github.com/rstudio/rstudio/issues/19902) if that is something you're looking forward to!

### A full markdown formatter?

Air is tightly scoped to only formatting the R code chunks within your Quarto, R Markdown, and Markdown documents.
If you're looking for a formatter that also formats prose, consider using [panache](https://panache.bz/) or [rumdl](https://github.com/rvben/rumdl), both of which can also be configured to call Air on embedded R code chunks.

If you use one of these, you'll want to turn off Air's native formatting with:

```toml
[format]
exclude = [
  "*.[rR]md",
  "*.[qQ]md"
]
```

Note that Air's `<!-- fmt: skip -->` won't work with these, but there is typically an alternative, like panache's `<!-- panache-ignore-format-start/end -->`.

## New R parser!

Since the beginning, Air has relied on [tree-sitter-r](https://github.com/r-lib/tree-sitter-r) to parse R files.
This proved to be a great symbiotic relationship!
As Air was tested against more and more R files, we could upstream fixes to tree-sitter-r, making it more robust.
Since tree-sitter-r is used by GitHub to power code navigation for R, and by [many other great tools](https://ropensci.org/blog/2026/04/02/tree-sitter-overview), this was a boon for the entire R ecosystem.
After years of improvements, I feel that tree-sitter-r can handle 99.999% of real life R scripts.

Even so, in Air we began to feel the pains of letting an external library parse R code for us:

- While tree-sitter-r is very fast, parsing was (surprisingly) taking >60% of a formatting call
- Air can't control the error messages or error recovery
- tree-sitter-r requires C, complicating our otherwise Rust only stack
- A few syntactic edge cases are very hard to fix in tree-sitter-r

Taken together, these pushed us to develop a new R parser in pure Rust, [air_r_parser](https://github.com/posit-dev/air/tree/main/crates/air_r_parser).

If you are building a Rust based project that needs to parse R files, we encourage you to use `air_r_parser` (for now, pin to a git SHA until we get it on crates.io).

### Speed boost

The new parser is a whopping 7x faster than the old one, which trickles down into 3x faster formatting.
Here's an `air format dplyr/` call on my M2 Mac across 0.12.0, 0.13.0 where we introduced the new parser, and 0.14.0 with a few more improvements:

- `0.12.0`: 307ms
- `0.13.0`: 162ms
- `0.14.0`: 105ms

### Error reporting

And that's not all!
Thanks to the new parser, Air now has *greatly* improved error reporting when it can't format a file due to a syntax error.

{{< video src="assets/air-errors.mp4" title="Air error reporting" >}}

As you might notice in the video, Positron now shares the exact same syntax diagnostics as Air, so your red squiggles should generally line up and report the same messages as Air itself.

It can also report issues with your `air.toml`:

```bash
> air format .

air.toml:2:15 configuration ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ✖ unknown variant `aut`, expected one of `auto`, `lf`, `crlf`, `native`

    1 │ [format]
  > 2 │ line-ending = "aut"
      │               ^^^^^


format ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ✖ Found 1 error.
```

And of course, it works with the new Quarto and R Markdown support too (though Positron doesn't use the same syntax diagnostics system for these):

````bash
> air format .

vignettes/programming.Rmd:140:16 parse ━━━━━━━━━━━━━━━━━━━━━

  ✖ Expected a newline or a `;` between two expressions.
  
    139 │     ```{r}
  > 140 │     my_fn <- f function() {}
        │                ^^^^^^^^
    141 │     ```
    142 │ 
  
  ℹ The first expression ends here.
  
    139 │     ```{r}
  > 140 │     my_fn <- f function() {}
        │     ^^^^^^^^^^
    141 │     ```
    142 │ 
  

format ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  ✖ Found 1 error.
````

## User level `air.toml`

Last but not least, Air now supports a [user level `air.toml`](https://posit-dev.github.io/air/configuration.html#user-level-configuration).
Place an `air.toml` at `~/.config/air/air.toml` on Mac / Linux and `%APPDATA%\air\air.toml` on Windows, and Air will recognize it in projects that don't currently have an `air.toml` of their own.

In general, we strongly advise using a *project* level `air.toml` over a user level one, but this can still be useful for developers with preferences that differ from the defaults when working in a project that doesn't have an `air.toml` yet.
And we've also heard that it's useful for enforcing corporate defaults on a shared Linux machine.
