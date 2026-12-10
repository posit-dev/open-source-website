---
title: 'We can have it all: Updates on text rendering in R'
date: 2026-11-16T00:00:00.000Z
people:
  - Thomas Lin Pedersen
description: >
  A roundup of recent developments across the R graphics and text-rendering
  stack, including systemfonts, textshaping, marquee, svglite, and ragg.
image: featured.jpeg
image-alt: >-
  Collage of text from magazines with various fonts. By Heather Green at
  https://unsplash.com/photos/a-collage-of-black-and-white-letters-and-numbers-gUSgDLS1ua4
topics:
  - Visualization
software:
  - marquee
  - ragg
  - svglite
  - systemfonts
other_software:
  - textshaping
languages:
  - R
source: tidyverse
hidesubscription: false
---


<!--
TODO:
- [x] Add image (1920×1080 PNG or JPG) and image-alt
- [ ] Open a PR against main for a Netlify preview
-->

I am extremely excited to give what may be a final update to my efforts in bringing R's font rendering capabilities into a global, modern, age. Why final? Well, the truth is I have no more items on my list as I write this blog post, the latest round of updates to systemfonts, textshaping, marquee, ragg, and svglite now provides everything I ever dreamed of when I started out on this long-winded quest.

There are three main topics of this blog post: Vertical text layout, variable fonts, and equations. But before we dig into them, please allow me to indulge in some retrospection.

## What is the purpose of open source?

I know that heading is quite presumptuous, as if I can give a definitive answer to that. However, I can give *an* answer to it that at least aligns with my own ethos. Open source is a way of leveling the playing field and giving everyone access to quality software tools irrespective of economic means. For data visualization, these tools are meant to allow everyone around the world to be able to communicate clearly with their audience about the data they expose. While the dataviz community has provided that in spades when it comes to putting dots and lines on a coordinate system, we have had a tremendous bias when it comes to the text we have allowed users to adorn their plots with. If you were not communicating in a western language it is quite possible that you have had to struggle at some point getting the text part of the plot to look correct. I feel viscerally that this is a failure of our dataviz community and it has driven my many years of trying to improve the situation in R.

Nothing embodies this more than finally being able to correctly lay out text for vertical scripts like the beautiful traditional Mongolian script, and support the intricacies of vertical Japanese writing with mixed latin text and digits. It's not about the number of users that will end up needing this, but about allowing every culture to communicate data natively and feel seen by our community.

## Vertical text writing

With the lofty aspirations out of the way, let's dive into what supporting vertical text entails and where it can be used. I'll start with one large caveat: Vertical text is only supported through the new *glyph* API in the R graphics engine. That means that regular text elements cannot tap into the feature (that includes classic `text()` calls in base graphics as well as `textGrob()` calls in grid --- which incidentally includes all ggplot2 uses). In fact, you can only use it --- to my knowledge --- through the interfaces provided by marquee; those are:

- `marquee_grob()`
- `geom_marquee()`
- `element_marquee()`

This is not because I want to force-feed marquee into everything but because the classic text API in the graphics engine makes some very hard and fundamental assumptions about the horizontality of the text. That also means that the remainder of this section will focus on marquee.

With the exception of the Mongolian script family, vertical writing is an optional choice, thus only Mongolian scripts will turn on vertical writing by their mere presence; for scripts such as the CJK family it is opt in:

``` r
library(grid)
library(marquee)

mongolian_text <- "ᠮᠣᠩᠭᠣᠯ ᠪᠢᠴᠢᠭ"
japanese_text <- "日本語のテキスト"

grid.draw(marquee_grob(mongolian_text))
grid.draw(marquee_grob(japanese_text, x = 0.4))
grid.draw(marquee_grob(japanese_text, classic_style(text_direction = "ttb")))
```

<img src="index.markdown_strict_files/figure-markdown_strict/unnamed-chunk-1-1.png" width="768" />

Most users will probably tend to use vertical text with either Chinese, Japanese, or Korean as these are the dominant languages to support vertical writing. However, the writing direction in itself is not the only thing that makes up a block of text. All the styling that we think of when picturing markdown text: italic for emphasis, bold for strong, arabic digits for ordered lists, etc., are all western conventions (this holds for both vertical and horizontal shaping of CJK text, btw). To support a more culturally accurate rendering of CJK I've added a number of new knobs and features to marquee's rendering engine and added a `vertical_style()`

``` r
systemfonts::require_font("Noto Serif JP")
systemfonts::require_font("Noto Sans JP")
japanese_demo <- "# 縦書きの技術

日本語の縦書きでは、*圏点*による強調や傍線、縦中横など、**独特の組版技術**が用いられます。詳しくは[こちらの文書](https://www.w3.org/TR/jlreq/)をご覧ください。令和7年の今でも、`R` という言語名は90度回転して表示されます。

縦書き文書の作り方は次の通りです。

1. 用紙を用意する
2. 右上から書き始める
3. 列を左へ進める"

style <- vertical_style(
  base_size = 18, 
  mixed = "tate", 
  body_font = "Noto Serif JP",
  strong_font = "Noto Sans JP"
)

grid.newpage()
grid.draw(marquee_grob(japanese_demo, style = style,
                       width = unit(16, "cm"), height = unit(12, "cm")))
```

<img src="index.markdown_strict_files/figure-markdown_strict/unnamed-chunk-2-1.png" width="768" />

What you see is vertical shaping using kenten marks for emphasis, along with an alternative sans-serif font for strong. Latin text is rotated (e.g. the code span) but digits are kept upright in runs up to 4 digits (tate-cho-yoko). It also showcases a new feature where numbered lists pick up their ordinal characters from the text they use directly. Here it uses the kanji characters for 1, 2, and 3.

There are many more subtleties to vertical layout and I hope I've done a good job at addressing them. Please let me know if there are any deficiencies and I'll do my best to fix them.

## Variable fonts

Variable fonts are the last modern font technology to gain support in the text stack. Before going further, let's briefly describe what they are.

Normally, a font file would contain a specific combination of a typeface, weight, width, and style (ignoring font file formats that store collections). That means that the bold and normal weight version of a font are handled by two completely separate encodings. The idea behind variable fonts is to upend that. Rather than versions of typefaces existing as discrete and separate representations in different files, a single font specification should be able to encode it all and have e.g. the weight be specified along a continuous axis. While variable fonts are most often used to create font files with a continuous weight and/or width, it is important to stress that *anything* can be a variable axis in a variable font. The [*Climate Crisis*](https://fonts.google.com/specimen/Climate+Crisis) font erodes each letter along a year axis to encode climate change over time:

``` r
style_1979 <- modify_style(
  classic_style(base_size = 90), "base",
  family = "Climate Crisis",
  variation = systemfonts::font_variation(YEAR = 1979)
)
style_2026 <- modify_style(
  style_1979, "base",
  family = "Climate Crisis",
  variation = systemfonts::font_variation(YEAR = 2026)
)
style_2050 <- modify_style(
  style_1979, "base",
  family = "Climate Crisis",
  variation = systemfonts::font_variation(YEAR = 2050)
)

grid.newpage()
grid.draw(marquee_grob("1979", style_1979, x = 0.5, y = 1, hjust = "center", vjust = "top"))
grid.draw(marquee_grob("2026", style_2026, x = 0.5, y = 0.66, hjust = "center", vjust = "top"))
grid.draw(marquee_grob("2050", style_2050, x = 0.5, y = 0.33, hjust = "center", vjust = "top"))
```

<img src="index.markdown_strict_files/figure-markdown_strict/unnamed-chunk-3-1.png" width="672" />

While the above is a powerful (and morbid) demo, you'll often see variable fonts used to select just the right weight and width, more than anything else.

Variable fonts can be used in two ways: Through marquee as we saw above, and by registering fonts with a specific variable coordinate in systemfonts and using the registered name as the font name in regular text API calls:

``` r
systemfonts::register_variant(
  "Sloppy Shantell",
  family = "Shantell Sans",
  variation = systemfonts::font_variation(
    BNCE = -100, # Bounciness of baseline
    INFM = 100   # Informality of glyphs
  )
)

library(ggplot2)
ggplot(mtcars) + 
  geom_point(aes(mpg, disp)) + 
  labs(title = "I must write the title carefully") +
  theme_minimal(
    base_family = "Shantell Sans", 
    header_family = "Sloppy Shantell"
  )
```

    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"
    Warning in grid.Call(C_stringMetric, as.graphicsAnnot(x$label)): no font could
    be found for family "Sloppy Shantell"

    Warning in grid.Call(C_textBounds, as.graphicsAnnot(x$label), x$x, x$y, : no
    font could be found for family "Sloppy Shantell"
    Warning in grid.Call(C_textBounds, as.graphicsAnnot(x$label), x$x, x$y, : no
    font could be found for family "Sloppy Shantell"
    Warning in grid.Call(C_textBounds, as.graphicsAnnot(x$label), x$x, x$y, : no
    font could be found for family "Sloppy Shantell"
    Warning in grid.Call(C_textBounds, as.graphicsAnnot(x$label), x$x, x$y, : no
    font could be found for family "Sloppy Shantell"
    Warning in grid.Call(C_textBounds, as.graphicsAnnot(x$label), x$x, x$y, : no
    font could be found for family "Sloppy Shantell"
    Warning in grid.Call(C_textBounds, as.graphicsAnnot(x$label), x$x, x$y, : no
    font could be found for family "Sloppy Shantell"

    Warning in grid.Call.graphics(C_text, as.graphicsAnnot(x$label), x$x, x$y, : no
    font could be found for family "Sloppy Shantell"
    Warning in grid.Call.graphics(C_text, as.graphicsAnnot(x$label), x$x, x$y, : no
    font could be found for family "Sloppy Shantell"
    Warning in grid.Call.graphics(C_text, as.graphicsAnnot(x$label), x$x, x$y, : no
    font could be found for family "Sloppy Shantell"
    Warning in grid.Call.graphics(C_text, as.graphicsAnnot(x$label), x$x, x$y, : no
    font could be found for family "Sloppy Shantell"
    Warning in grid.Call.graphics(C_text, as.graphicsAnnot(x$label), x$x, x$y, : no
    font could be found for family "Sloppy Shantell"
    Warning in grid.Call.graphics(C_text, as.graphicsAnnot(x$label), x$x, x$y, : no
    font could be found for family "Sloppy Shantell"
    Warning in grid.Call.graphics(C_text, as.graphicsAnnot(x$label), x$x, x$y, : no
    font could be found for family "Sloppy Shantell"
    Warning in grid.Call.graphics(C_text, as.graphicsAnnot(x$label), x$x, x$y, : no
    font could be found for family "Sloppy Shantell"

<img src="index.markdown_strict_files/figure-markdown_strict/unnamed-chunk-4-1.png" width="768" />

The former method only works with graphics devices that support the new modern glyph API, while the latter only works with graphics devices that use systemfonts for font lookup. Shared for the two methods is that the graphics device also needs to know how to deal with variable fonts. Stick to ragg and svglite (and a yet-to-be-released PDF device that I'll have more to say about soon) and you'll live a happy life.

## Equations

R has been able to render equations in plots for many years (forever?), through the `expression()` syntax. However, the syntax was rather limited compared to LaTeX math and also required you to learn a second mini-language. Efforts to support LaTeX math have focused on translating it into the `expression()` counterpart but this obviously inherited the limited syntax offered. Rather than continue down that path I decided to add a fully self-contained LaTeX (and Typst) math parser and shaper to textshaping, and expose that in marquee with the well-known single and double `$` markers (for inline and display formats).

``` r
# The Maxwell–Boltzmann speed distribution at three temperatures
speeds <- seq(0, 2500, length.out = 500)
m <- 4.65e-26  # mass of an N2 molecule (kg)
k <- 1.381e-23 # Boltzmann constant (J/K)
df <- data.frame(
  v = rep(speeds, 3),
  T = rep(c("100 K", "300 K", "700 K"), each = length(speeds))
)
temp_K <- as.numeric(sub(" K", "", df$T))
df$f <- 4 * pi * (m / (2 * pi * k * temp_K))^1.5 * df$v^2 *
  exp(-m * df$v^2 / (2 * k * temp_K))

ggplot(df, aes(v, f, colour = T)) +
  geom_line(linewidth = 1) +
  labs(
    x = "Speed $\\left(\\frac{m}{s}\\right)$",
    y = "Probability density",
    colour = "Temperature",
    title = "Maxwell–Boltzmann distribution\n\n$$f(v) = 4\\pi \\left( \\frac{m}{2\\pi k_B T} \\right)^{3/2} v^2 \\exp\\left(-\\frac{mv^2}{2k_B T}\\right)$$"
  ) +
  theme_minimal() +
  theme(
    plot.title = element_marquee(lineheight = 1.5),
    axis.title.x = element_marquee()
  )
```

<img src="index.markdown_strict_files/figure-markdown_strict/unnamed-chunk-5-1.png" width="768" />

There are limits to the support since LaTeX math has a rich extension ecosystem and supporting everything would be overkill. If you find a need that is not yet supported, let me know and I'll add it --- the infrastructure is now ready.

## Non-text improvements in the stack

Apart from these three headline features, I've gone through the full graphic stack, fixing a large number of bugs at all levels. Very few of these fixes are user-visible so you'll remain blissfully unaware of my work. One thing that some of you may observe and enjoy is that systemfonts now much better finds default fonts on Linux. For a long time I've delegated this to the user's fontconfig setup, but this has bitten many and I've decided to be pragmatic and implement some heuristics. This means that especially the symbol font on Linux should be much more capable.

Another addition, submitted by [@RestlessTail](https://github.com/RestlessTail), is a new output format for ragg. `agg_sixel()` allows you to render plots directly to the terminal if it supports the sixel bitmap protocol. The output will be shown right after the `dev.off()` call, inline in the terminal. Thanks for the PR!

As hinted by a buried comment above I do have more to share in the avenue of PDF output, but that will get its own blog post in due time. Until then, happy text rendering.
