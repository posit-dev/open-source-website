---
title: "Great Tables `v1.2.0` and `v1.3.0`: interactive tables with GTI, themes and dark mode, and six new file formats"
description: >
  Great Tables v1.2.0 introduces GTI, a table class for interactive tables
  with column filters, a query language, exports, column profiles, row
  details, grouping, and linked tables, and it adds six new file formats to
  gtsave(). The v1.3.0 release that followed brings themes, automatic dark
  mode, and support for brand.yml.
people:
  - Rich Iannone
date: '2026-12-14'
image: assets/great-tables-v-1-3-0-release.png
image-alt: The Great Tables wordmark above the text "The v1.2.0 and v1.3.0 releases" and a smiling table illustration with hearts for eyes
software:
  - great-tables
languages:
  - Python
topics:
  - Publishing
tags:
  - Great Tables
  - Tables
  - Python Packages
---

<link rel="stylesheet" href="assets/gti/gti.css">
<script src="assets/gti/gti.js" defer></script>
<style>.prose gt-table table { margin-bottom: 0; }</style>

[Great Tables](https://posit-dev.github.io/great-tables/) `v1.2.0` was
released in November, and `v1.3.0` followed in December. The first of
these is the largest release of the package so far, and its main
addition is interactive tables. We rethought their design from the
beginning, with a few aims in mind. The tables should load and respond
quickly, even with tens of thousands of rows. They should offer as much
or as little as a given table needs, from a plain table that can be
sorted to one with filters, column profiles, and linked views. And they
should be made with the formatting and styling methods that people
already know from Great Tables' static tables, so that a table keeps all
of its parts when it becomes interactive.

The `v1.3.0` release gives every table a theme and a dark mode, and it
refines much of what `v1.2.0` introduced. Taken together, the two
releases bring four main additions:

1.  `GTI`, a new table class for interactive tables, whose `i_*()`
    methods add column filters, a query language, exports, column
    profiles, row details, grouping, and linked tables (the same engine
    now renders `opt_interactive()` tables as well)
2.  themes, defined once with the new `Theme` class and applied with
    `opt_theme()`, along with an automatic dark mode for every table
3.  six new file formats for `gtsave()`: Word, Excel, PowerPoint, RTF,
    Typst, and SVG
4.  a set of smaller formatting additions, among them box plots in
    `fmt_nanoplot()` and locale-aware date and time formats

The interactive tables in this post are not screenshots. Each one is the
HTML that Great Tables produced when the post was rendered, so every
table below can be sorted, filtered, and paged right here. `GTI` is
marked as experimental in these releases, which means that parts of its
API may still change as it gets more use. The examples draw on the
datasets bundled with the package (through `data.pl`, which provides
each one as a Polars DataFrame), and all of them run as written with
`v1.3.0` installed.

## Interactive tables with `GTI`

Until `v1.2.0`, `opt_interactive()` rendered tables with an external
JavaScript library, and several parts of a Great Tables table were not
carried over in full: the stub, row groups, spanners, footnotes, and
summary rows among them. The method now uses a rendering engine that
belongs to Great Tables itself. It starts from the same table that Great
Tables writes for static output and adds the interactive controls to it,
so every part of the table is kept, and the table works without an
internet connection. Here is a table of German and Italian cars from the
`gtcars` dataset, with row groups, a stub, and a spanner over the two
performance columns:

```python
import polars as pl
from great_tables import GT, GTI, data

euro_cars = (
    data.pl.gtcars
    .filter(pl.col("ctry_origin").is_in(["Germany", "Italy"]))
    .select("ctry_origin", "model", "year", "hp", "trq", "msrp")
)

(
    GT(euro_cars, rowname_col="model", groupname_col="ctry_origin")
    .tab_header(title="German and Italian cars")
    .tab_spanner(label="Performance", columns=["hp", "trq"])
    .cols_label(year="Year", hp="HP", trq="Torque", msrp="MSRP")
    .fmt_integer(columns=["year", "hp", "trq"], use_seps=False)
    .fmt_currency(columns="msrp", decimals=0)
    .opt_interactive(use_search=True, page_size_default=8)
)
```

<gt-table>
<div id="dqwypkwrsk" style="padding-left:0px;padding-right:0px;padding-top:10px;padding-bottom:10px;overflow-x:auto;overflow-y:auto;width:auto;height:auto;">
<style>
#dqwypkwrsk table {
          font-family: var(--gt-font-family, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif);
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
#dqwypkwrsk {
  --_gt-background: var(--gt-table-background-color, var(--gt-color-background, #FFFFFF));
  --_gt-border: var(--gt-color-border, #D3D3D3);
  --_gt-border-strong: var(--gt-color-border-strong, #A8A8A8);
  --_gt-stripe: var(--gt-color-stripe, #F4F4F4);
  --_gt-text-dark: var(--gt-table-font-color, var(--gt-color-foreground, #333333));
  --_gt-text-light: var(--gt-table-font-color-light, #FFFFFF);
  --_gt-font-color-table: var(--_gt-text-dark);
  --_gt-font-color-heading: var(--_gt-text-dark);
  --_gt-font-color-column-labels: var(--_gt-text-dark);
  --_gt-font-color-row-group: var(--_gt-text-dark);
  --_gt-font-color-stub: var(--_gt-text-dark);
  --_gt-font-color-stub-row-group: var(--_gt-text-dark);
  --_gt-font-color-summary-row: var(--_gt-text-dark);
  --_gt-font-color-grand-summary-row: var(--_gt-text-dark);
  --_gt-font-color-footnotes: var(--_gt-text-dark);
  --_gt-font-color-source-notes: var(--_gt-text-dark);
  --_gt-font-color-row-striping: var(--_gt-text-dark);
}
@supports (color: light-dark(#000, #fff)) {
  #dqwypkwrsk {
    --_gt-background: light-dark(var(--gt-table-background-color, var(--gt-color-background, #FFFFFF)), var(--gt-table-background-color, var(--gt-color-background, #1E1E1E)));
    --_gt-border: light-dark(var(--gt-color-border, #D3D3D3), var(--gt-color-border, #4A4A4A));
    --_gt-border-strong: light-dark(var(--gt-color-border-strong, #A8A8A8), var(--gt-color-border-strong, #6E6E6E));
    --_gt-stripe: light-dark(var(--gt-color-stripe, #F4F4F4), var(--gt-color-stripe, #2A2A2A));
    --_gt-text-dark: light-dark(var(--gt-table-font-color, var(--gt-color-foreground, #333333)), var(--gt-table-font-color, #333333));
    --_gt-text-light: light-dark(var(--gt-table-font-color-light, #FFFFFF), var(--gt-table-font-color-light, var(--gt-color-foreground, #E0E0E0)));
    --_gt-font-color-table: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-heading: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-column-labels: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-grand-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-footnotes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-source-notes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-striping: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
  }
}
@layer {
  body[data-jp-theme-light="false"] #dqwypkwrsk,
  body.vscode-dark #dqwypkwrsk,
  body.vscode-high-contrast:not(.vscode-high-contrast-light) #dqwypkwrsk,
  body.quarto-dark #dqwypkwrsk,
  [data-bs-theme="dark"] #dqwypkwrsk,
  body.dark-theme[data-theme="dark"] #dqwypkwrsk {
    color-scheme: dark;
  }
  body[data-jp-theme-light="true"] #dqwypkwrsk,
  body.vscode-light #dqwypkwrsk,
  body.vscode-high-contrast-light #dqwypkwrsk,
  body.quarto-light #dqwypkwrsk,
  [data-bs-theme="light"] #dqwypkwrsk,
  body.light-theme[data-theme="light"] #dqwypkwrsk {
    color-scheme: light;
  }
}
@scope (body[data-jp-theme-light="false"], body.vscode-dark, body.vscode-high-contrast:not(.vscode-high-contrast-light), body.quarto-dark, [data-bs-theme="dark"], body.dark-theme[data-theme="dark"]) {
  #dqwypkwrsk {
    color-scheme: dark;
  }
}
@scope (body[data-jp-theme-light="true"], body.vscode-light, body.vscode-high-contrast-light, body.quarto-light, [data-bs-theme="light"], body.light-theme[data-theme="light"]) {
  #dqwypkwrsk {
    color-scheme: light;
  }
}
#dqwypkwrsk thead, #dqwypkwrsk tbody, #dqwypkwrsk tfoot, #dqwypkwrsk tr, #dqwypkwrsk td, #dqwypkwrsk th { border-style: none; }
#dqwypkwrsk tr { background-color: transparent; }
#dqwypkwrsk p { margin: 0; padding: 0; }
 #dqwypkwrsk .gt_table { display: table; border-collapse: collapse; line-height: normal; margin-left: var(--gt-table-margin-left, auto); margin-right: var(--gt-table-margin-right, auto); color: var(--_gt-font-color-table); font-size: var(--gt-table-font-size, var(--gt-font-size, 16px)); font-weight: var(--gt-table-font-weight, normal); font-style: var(--gt-table-font-style, normal); background-color: var(--_gt-background); width: var(--gt-table-width, auto); border-top-style: var(--gt-table-border-top-style, solid); border-top-width: var(--gt-table-border-top-width, 2px); border-top-color: var(--gt-table-border-top-color, var(--_gt-border-strong)); border-right-style: var(--gt-table-border-right-style, none); border-right-width: var(--gt-table-border-right-width, 2px); border-right-color: var(--gt-table-border-right-color, var(--_gt-border)); border-bottom-style: var(--gt-table-border-bottom-style, solid); border-bottom-width: var(--gt-table-border-bottom-width, 2px); border-bottom-color: var(--gt-table-border-bottom-color, var(--_gt-border-strong)); border-left-style: var(--gt-table-border-left-style, none); border-left-width: var(--gt-table-border-left-width, 2px); border-left-color: var(--gt-table-border-left-color, var(--_gt-border)); }
 #dqwypkwrsk .gt_caption { padding-top: 4px; padding-bottom: 4px; }
 #dqwypkwrsk .gt_title { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-title-font-size, 125%); font-weight: var(--gt-heading-title-font-weight, initial); padding-top: var(--gt-heading-padding, 4px); padding-bottom: var(--gt-heading-padding, 4px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-bottom-color: var(--_gt-background); border-bottom-width: 0; }
 #dqwypkwrsk .gt_subtitle { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-subtitle-font-size, 85%); font-weight: var(--gt-heading-subtitle-font-weight, initial); padding-top: calc(var(--gt-heading-padding, 4px) - 1px); padding-bottom: calc(var(--gt-heading-padding, 4px) + 1px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-top-color: var(--_gt-background); border-top-width: 0; }
 #dqwypkwrsk .gt_heading { background-color: var(--gt-heading-background-color, var(--_gt-background)); text-align: var(--gt-heading-align, center); border-bottom-color: var(--_gt-background); border-left-style: var(--gt-heading-border-lr-style, none); border-left-width: var(--gt-heading-border-lr-width, 1px); border-left-color: var(--gt-heading-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-heading-border-lr-style, none); border-right-width: var(--gt-heading-border-lr-width, 1px); border-right-color: var(--gt-heading-border-lr-color, var(--_gt-border)); }
 #dqwypkwrsk .gt_bottom_border { border-bottom-style: var(--gt-heading-border-bottom-style, solid); border-bottom-width: var(--gt-heading-border-bottom-width, 2px); border-bottom-color: var(--gt-heading-border-bottom-color, var(--_gt-border)); }
 #dqwypkwrsk .gt_col_headings { border-top-style: var(--gt-column-labels-border-top-style, solid); border-top-width: var(--gt-column-labels-border-top-width, 2px); border-top-color: var(--gt-column-labels-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-column-labels-border-lr-style, none); border-left-width: var(--gt-column-labels-border-lr-width, 1px); border-left-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-border-lr-style, none); border-right-width: var(--gt-column-labels-border-lr-width, 1px); border-right-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); }
 #dqwypkwrsk .gt_col_heading { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); border-left-style: var(--gt-column-labels-vlines-style, none); border-left-width: var(--gt-column-labels-vlines-width, 1px); border-left-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-vlines-style, none); border-right-width: var(--gt-column-labels-vlines-width, 1px); border-right-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: calc(var(--gt-column-labels-padding, 5px) + 1px); padding-left: var(--gt-column-labels-padding-horizontal, 5px); padding-right: var(--gt-column-labels-padding-horizontal, 5px); overflow-x: hidden; }
 #dqwypkwrsk .gt_column_spanner_outer { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); padding-top: 0; padding-bottom: 0; padding-left: 4px; padding-right: 4px; }
 #dqwypkwrsk .gt_column_spanner_outer:first-child { padding-left: 0; }
 #dqwypkwrsk .gt_column_spanner_outer:last-child { padding-right: 0; }
 #dqwypkwrsk .gt_column_spanner { border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: var(--gt-column-labels-padding, 5px); overflow-x: hidden; display: inline-block; width: 100%; }
 #dqwypkwrsk .gt_spanner_row { border-bottom-style: hidden; }
 #dqwypkwrsk .gt_group_heading { padding-top: var(--gt-row-group-padding, 8px); padding-bottom: var(--gt-row-group-padding, 8px); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); text-transform: var(--gt-row-group-text-transform, inherit); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-row-group-border-left-style, none); border-left-width: var(--gt-row-group-border-left-width, 1px); border-left-color: var(--gt-row-group-border-left-color, var(--_gt-border)); border-right-style: var(--gt-row-group-border-right-style, none); border-right-width: var(--gt-row-group-border-right-width, 1px); border-right-color: var(--gt-row-group-border-right-color, var(--_gt-border)); vertical-align: middle; text-align: left; }
 #dqwypkwrsk .gt_empty_group_heading { padding: 0.5px; color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); vertical-align: middle; }
 #dqwypkwrsk .gt_from_md> :first-child { margin-top: 0; }
 #dqwypkwrsk .gt_from_md> :last-child { margin-bottom: 0; }
 #dqwypkwrsk .gt_row { padding-top: var(--gt-data-row-padding, 8px); padding-bottom: var(--gt-data-row-padding, 8px); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); margin: 10px; border-top-style: var(--gt-table-body-hlines-style, solid); border-top-width: var(--gt-table-body-hlines-width, 1px); border-top-color: var(--gt-table-body-hlines-color, var(--_gt-border)); border-left-style: var(--gt-table-body-vlines-style, none); border-left-width: var(--gt-table-body-vlines-width, 1px); border-left-color: var(--gt-table-body-vlines-color, var(--_gt-border)); border-right-style: var(--gt-table-body-vlines-style, none); border-right-width: var(--gt-table-body-vlines-width, 1px); border-right-color: var(--gt-table-body-vlines-color, var(--_gt-border)); vertical-align: middle; overflow-x: hidden; }
 #dqwypkwrsk .gt_stub { color: var(--_gt-font-color-stub); background-color: var(--gt-stub-background-color, var(--_gt-background)); font-size: var(--gt-stub-font-size, 100%); font-weight: var(--gt-stub-font-weight, initial); text-transform: var(--gt-stub-text-transform, inherit); border-right-style: var(--gt-stub-border-style, solid); border-right-width: var(--gt-stub-border-width, 2px); border-right-color: var(--gt-stub-border-color, var(--_gt-border)); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); }
 #dqwypkwrsk .gt_indent_1 { text-indent: var(--gt-stub-indent-length, 5px); }
 #dqwypkwrsk .gt_indent_2 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 2); }
 #dqwypkwrsk .gt_indent_3 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 3); }
 #dqwypkwrsk .gt_indent_4 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 4); }
 #dqwypkwrsk .gt_indent_5 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 5); }
 #dqwypkwrsk .gt_stub_row_group { color: var(--_gt-font-color-stub-row-group); background-color: var(--gt-stub-row-group-background-color, var(--_gt-background)); font-size: var(--gt-stub-row-group-font-size, 100%); font-weight: var(--gt-stub-row-group-font-weight, initial); text-transform: var(--gt-stub-row-group-text-transform, inherit); border-right-style: var(--gt-stub-row-group-border-style, solid); border-right-width: var(--gt-stub-row-group-border-width, 2px); border-right-color: var(--gt-stub-row-group-border-color, var(--_gt-border)); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); vertical-align: top; }
 #dqwypkwrsk .gt_row_group_first td { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #dqwypkwrsk .gt_row_group_first th { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #dqwypkwrsk .gt_striped { color: var(--_gt-font-color-row-striping); background-color: var(--gt-row-striping-background-color, var(--_gt-stripe)); }
 #dqwypkwrsk .gt_table_body { border-top-style: var(--gt-table-body-border-top-style, solid); border-top-width: var(--gt-table-body-border-top-width, 2px); border-top-color: var(--gt-table-body-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-table-body-border-bottom-style, solid); border-bottom-width: var(--gt-table-body-border-bottom-width, 2px); border-bottom-color: var(--gt-table-body-border-bottom-color, var(--_gt-border)); }
 #dqwypkwrsk .gt_summary_row { color: var(--_gt-font-color-summary-row); background-color: var(--gt-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-summary-row-text-transform, inherit); padding-top: var(--gt-summary-row-padding, 8px); padding-bottom: var(--gt-summary-row-padding, 8px); padding-left: var(--gt-summary-row-padding-horizontal, 5px); padding-right: var(--gt-summary-row-padding-horizontal, 5px); }
 #dqwypkwrsk .gt_first_summary_row { border-top-style: var(--gt-summary-row-border-style, solid); border-top-width: var(--gt-summary-row-border-width, 2px); border-top-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #dqwypkwrsk .gt_last_summary_row_top { border-bottom-style: var(--gt-summary-row-border-style, solid); border-bottom-width: var(--gt-summary-row-border-width, 2px); border-bottom-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #dqwypkwrsk .gt_grand_summary_row { color: var(--_gt-font-color-grand-summary-row); background-color: var(--gt-grand-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-grand-summary-row-text-transform, inherit); padding-top: var(--gt-grand-summary-row-padding, 8px); padding-bottom: var(--gt-grand-summary-row-padding, 8px); padding-left: var(--gt-grand-summary-row-padding-horizontal, 5px); padding-right: var(--gt-grand-summary-row-padding-horizontal, 5px); }
 #dqwypkwrsk .gt_first_grand_summary_row_bottom { border-top-style: var(--gt-grand-summary-row-border-style, double); border-top-width: var(--gt-grand-summary-row-border-width, 6px); border-top-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #dqwypkwrsk .gt_last_grand_summary_row_top { border-bottom-style: var(--gt-grand-summary-row-border-style, double); border-bottom-width: var(--gt-grand-summary-row-border-width, 6px); border-bottom-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #dqwypkwrsk .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #dqwypkwrsk .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #dqwypkwrsk .gt_left { text-align: left; }
 #dqwypkwrsk .gt_center { text-align: center; }
 #dqwypkwrsk .gt_right { text-align: right; font-variant-numeric: tabular-nums; }
 #dqwypkwrsk .gt_font_normal { font-weight: normal; }
 #dqwypkwrsk .gt_font_bold { font-weight: bold; }
 #dqwypkwrsk .gt_font_italic { font-style: italic; }
 #dqwypkwrsk .gt_super { font-size: 65%; }
 #dqwypkwrsk .gt_footnotes { color: var(--_gt-font-color-footnotes); background-color: var(--gt-footnotes-background-color, var(--_gt-background)); border-bottom-style: none; border-bottom-width: 2px; border-bottom-color: #D3D3D3; border-left-style: none; border-left-width: 2px; border-left-color: #D3D3D3; border-right-style: none; border-right-width: 2px; border-right-color: #D3D3D3; }
 #dqwypkwrsk .gt_footnote { margin: 0px; font-size: 90%; padding-top: 4px; padding-bottom: 4px; padding-left: 5px; padding-right: 5px; }
 #dqwypkwrsk .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #dqwypkwrsk .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #dqwypkwrsk .gt_footnote_marks { font-size: 75%; vertical-align: 0.4em; position: initial; }
 #dqwypkwrsk .gt_asterisk { font-size: 100%; vertical-align: 0; }
 #dqwypkwrsk .gt_table a { color: inherit; font-weight: inherit; text-decoration: underline; text-underline-position: under; text-underline-offset: auto; }
</style>
<table class="gt_table" aria-labelledby="title" data-quarto-disable-processing="true" data-quarto-bootstrap="false">
<thead>
  <tr class="gt_heading">
    <td colspan="5" class="gt_heading gt_title gt_font_normal" id="title">German and Italian cars</td>
  </tr>
<tr class="gt_col_headings gt_spanner_row">
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="2" colspan="1" scope="col"></th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="2" colspan="1" scope="col" id="year">Year</th>
  <th class="gt_center gt_columns_top_border gt_column_spanner_outer" rowspan="1" colspan="2" scope="colgroup" id="Performance">
    <span class="gt_column_spanner">Performance</span>
  </th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="2" colspan="1" scope="col" id="msrp">MSRP</th>
</tr>
<tr class="gt_col_headings">
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="hp">HP</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="trq">Torque</th>
</tr>
</thead>
<tbody class="gt_table_body">
  <tr class="gt_group_heading_row">
    <th class="gt_group_heading" colspan="5" scope="colgroup" id="Italy">Italy</th>
  </tr>
  <tr>
    <th scope="row" id="stub-1" class="gt_row gt_left gt_stub">458 Speciale</th>
    <td headers="Italy stub-1 year" class="gt_row gt_right">2015</td>
    <td headers="Italy stub-1 Performance hp" class="gt_row gt_right">597</td>
    <td headers="Italy stub-1 Performance trq" class="gt_row gt_right">398</td>
    <td headers="Italy stub-1 msrp" class="gt_row gt_right">$291,744</td>
  </tr>
  <tr>
    <th scope="row" id="stub-2" class="gt_row gt_left gt_stub">458 Spider</th>
    <td headers="Italy stub-2 year" class="gt_row gt_right">2015</td>
    <td headers="Italy stub-2 Performance hp" class="gt_row gt_right">562</td>
    <td headers="Italy stub-2 Performance trq" class="gt_row gt_right">398</td>
    <td headers="Italy stub-2 msrp" class="gt_row gt_right">$263,553</td>
  </tr>
  <tr>
    <th scope="row" id="stub-3" class="gt_row gt_left gt_stub">458 Italia</th>
    <td headers="Italy stub-3 year" class="gt_row gt_right">2014</td>
    <td headers="Italy stub-3 Performance hp" class="gt_row gt_right">562</td>
    <td headers="Italy stub-3 Performance trq" class="gt_row gt_right">398</td>
    <td headers="Italy stub-3 msrp" class="gt_row gt_right">$233,509</td>
  </tr>
  <tr>
    <th scope="row" id="stub-4" class="gt_row gt_left gt_stub">488 GTB</th>
    <td headers="Italy stub-4 year" class="gt_row gt_right">2016</td>
    <td headers="Italy stub-4 Performance hp" class="gt_row gt_right">661</td>
    <td headers="Italy stub-4 Performance trq" class="gt_row gt_right">561</td>
    <td headers="Italy stub-4 msrp" class="gt_row gt_right">$245,400</td>
  </tr>
  <tr>
    <th scope="row" id="stub-5" class="gt_row gt_left gt_stub">California</th>
    <td headers="Italy stub-5 year" class="gt_row gt_right">2015</td>
    <td headers="Italy stub-5 Performance hp" class="gt_row gt_right">553</td>
    <td headers="Italy stub-5 Performance trq" class="gt_row gt_right">557</td>
    <td headers="Italy stub-5 msrp" class="gt_row gt_right">$198,973</td>
  </tr>
  <tr>
    <th scope="row" id="stub-6" class="gt_row gt_left gt_stub">GTC4Lusso</th>
    <td headers="Italy stub-6 year" class="gt_row gt_right">2017</td>
    <td headers="Italy stub-6 Performance hp" class="gt_row gt_right">680</td>
    <td headers="Italy stub-6 Performance trq" class="gt_row gt_right">514</td>
    <td headers="Italy stub-6 msrp" class="gt_row gt_right">$298,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-7" class="gt_row gt_left gt_stub">FF</th>
    <td headers="Italy stub-7 year" class="gt_row gt_right">2015</td>
    <td headers="Italy stub-7 Performance hp" class="gt_row gt_right">652</td>
    <td headers="Italy stub-7 Performance trq" class="gt_row gt_right">504</td>
    <td headers="Italy stub-7 msrp" class="gt_row gt_right">$295,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-8" class="gt_row gt_left gt_stub">F12Berlinetta</th>
    <td headers="Italy stub-8 year" class="gt_row gt_right">2015</td>
    <td headers="Italy stub-8 Performance hp" class="gt_row gt_right">731</td>
    <td headers="Italy stub-8 Performance trq" class="gt_row gt_right">509</td>
    <td headers="Italy stub-8 msrp" class="gt_row gt_right">$319,995</td>
  </tr>
  <tr>
    <th scope="row" id="stub-9" class="gt_row gt_left gt_stub">LaFerrari</th>
    <td headers="Italy stub-9 year" class="gt_row gt_right">2015</td>
    <td headers="Italy stub-9 Performance hp" class="gt_row gt_right">949</td>
    <td headers="Italy stub-9 Performance trq" class="gt_row gt_right">664</td>
    <td headers="Italy stub-9 msrp" class="gt_row gt_right">$1,416,362</td>
  </tr>
  <tr>
    <th scope="row" id="stub-10" class="gt_row gt_left gt_stub">Aventador</th>
    <td headers="Italy stub-10 year" class="gt_row gt_right">2015</td>
    <td headers="Italy stub-10 Performance hp" class="gt_row gt_right">700</td>
    <td headers="Italy stub-10 Performance trq" class="gt_row gt_right">507</td>
    <td headers="Italy stub-10 msrp" class="gt_row gt_right">$397,500</td>
  </tr>
  <tr>
    <th scope="row" id="stub-11" class="gt_row gt_left gt_stub">Huracan</th>
    <td headers="Italy stub-11 year" class="gt_row gt_right">2015</td>
    <td headers="Italy stub-11 Performance hp" class="gt_row gt_right">610</td>
    <td headers="Italy stub-11 Performance trq" class="gt_row gt_right">413</td>
    <td headers="Italy stub-11 msrp" class="gt_row gt_right">$237,250</td>
  </tr>
  <tr>
    <th scope="row" id="stub-12" class="gt_row gt_left gt_stub">Gallardo</th>
    <td headers="Italy stub-12 year" class="gt_row gt_right">2014</td>
    <td headers="Italy stub-12 Performance hp" class="gt_row gt_right">550</td>
    <td headers="Italy stub-12 Performance trq" class="gt_row gt_right">398</td>
    <td headers="Italy stub-12 msrp" class="gt_row gt_right">$191,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-13" class="gt_row gt_left gt_stub">Granturismo</th>
    <td headers="Italy stub-13 year" class="gt_row gt_right">2016</td>
    <td headers="Italy stub-13 Performance hp" class="gt_row gt_right">454</td>
    <td headers="Italy stub-13 Performance trq" class="gt_row gt_right">384</td>
    <td headers="Italy stub-13 msrp" class="gt_row gt_right">$132,825</td>
  </tr>
  <tr>
    <th scope="row" id="stub-14" class="gt_row gt_left gt_stub">Quattroporte</th>
    <td headers="Italy stub-14 year" class="gt_row gt_right">2016</td>
    <td headers="Italy stub-14 Performance hp" class="gt_row gt_right">404</td>
    <td headers="Italy stub-14 Performance trq" class="gt_row gt_right">406</td>
    <td headers="Italy stub-14 msrp" class="gt_row gt_right">$99,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-15" class="gt_row gt_left gt_stub">Ghibli</th>
    <td headers="Italy stub-15 year" class="gt_row gt_right">2016</td>
    <td headers="Italy stub-15 Performance hp" class="gt_row gt_right">345</td>
    <td headers="Italy stub-15 Performance trq" class="gt_row gt_right">369</td>
    <td headers="Italy stub-15 msrp" class="gt_row gt_right">$70,600</td>
  </tr>
  <tr class="gt_group_heading_row">
    <th class="gt_group_heading" colspan="5" scope="colgroup" id="Germany">Germany</th>
  </tr>
  <tr>
    <th scope="row" id="stub-16" class="gt_row gt_left gt_stub">6-Series</th>
    <td headers="Germany stub-16 year" class="gt_row gt_right">2016</td>
    <td headers="Germany stub-16 Performance hp" class="gt_row gt_right">315</td>
    <td headers="Germany stub-16 Performance trq" class="gt_row gt_right">330</td>
    <td headers="Germany stub-16 msrp" class="gt_row gt_right">$77,300</td>
  </tr>
  <tr>
    <th scope="row" id="stub-17" class="gt_row gt_left gt_stub">i8</th>
    <td headers="Germany stub-17 year" class="gt_row gt_right">2016</td>
    <td headers="Germany stub-17 Performance hp" class="gt_row gt_right">357</td>
    <td headers="Germany stub-17 Performance trq" class="gt_row gt_right">420</td>
    <td headers="Germany stub-17 msrp" class="gt_row gt_right">$140,700</td>
  </tr>
  <tr>
    <th scope="row" id="stub-18" class="gt_row gt_left gt_stub">M4</th>
    <td headers="Germany stub-18 year" class="gt_row gt_right">2016</td>
    <td headers="Germany stub-18 Performance hp" class="gt_row gt_right">425</td>
    <td headers="Germany stub-18 Performance trq" class="gt_row gt_right">406</td>
    <td headers="Germany stub-18 msrp" class="gt_row gt_right">$65,700</td>
  </tr>
  <tr>
    <th scope="row" id="stub-19" class="gt_row gt_left gt_stub">M5</th>
    <td headers="Germany stub-19 year" class="gt_row gt_right">2016</td>
    <td headers="Germany stub-19 Performance hp" class="gt_row gt_right">560</td>
    <td headers="Germany stub-19 Performance trq" class="gt_row gt_right">500</td>
    <td headers="Germany stub-19 msrp" class="gt_row gt_right">$94,100</td>
  </tr>
  <tr>
    <th scope="row" id="stub-20" class="gt_row gt_left gt_stub">M6</th>
    <td headers="Germany stub-20 year" class="gt_row gt_right">2016</td>
    <td headers="Germany stub-20 Performance hp" class="gt_row gt_right">560</td>
    <td headers="Germany stub-20 Performance trq" class="gt_row gt_right">500</td>
    <td headers="Germany stub-20 msrp" class="gt_row gt_right">$113,400</td>
  </tr>
  <tr>
    <th scope="row" id="stub-21" class="gt_row gt_left gt_stub">R8</th>
    <td headers="Germany stub-21 year" class="gt_row gt_right">2015</td>
    <td headers="Germany stub-21 Performance hp" class="gt_row gt_right">430</td>
    <td headers="Germany stub-21 Performance trq" class="gt_row gt_right">317</td>
    <td headers="Germany stub-21 msrp" class="gt_row gt_right">$115,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-22" class="gt_row gt_left gt_stub">RS 7</th>
    <td headers="Germany stub-22 year" class="gt_row gt_right">2016</td>
    <td headers="Germany stub-22 Performance hp" class="gt_row gt_right">560</td>
    <td headers="Germany stub-22 Performance trq" class="gt_row gt_right">516</td>
    <td headers="Germany stub-22 msrp" class="gt_row gt_right">$108,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-23" class="gt_row gt_left gt_stub">S6</th>
    <td headers="Germany stub-23 year" class="gt_row gt_right">2016</td>
    <td headers="Germany stub-23 Performance hp" class="gt_row gt_right">450</td>
    <td headers="Germany stub-23 Performance trq" class="gt_row gt_right">406</td>
    <td headers="Germany stub-23 msrp" class="gt_row gt_right">$70,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-24" class="gt_row gt_left gt_stub">S7</th>
    <td headers="Germany stub-24 year" class="gt_row gt_right">2016</td>
    <td headers="Germany stub-24 Performance hp" class="gt_row gt_right">450</td>
    <td headers="Germany stub-24 Performance trq" class="gt_row gt_right">406</td>
    <td headers="Germany stub-24 msrp" class="gt_row gt_right">$82,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-25" class="gt_row gt_left gt_stub">S8</th>
    <td headers="Germany stub-25 year" class="gt_row gt_right">2016</td>
    <td headers="Germany stub-25 Performance hp" class="gt_row gt_right">520</td>
    <td headers="Germany stub-25 Performance trq" class="gt_row gt_right">481</td>
    <td headers="Germany stub-25 msrp" class="gt_row gt_right">$114,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-26" class="gt_row gt_left gt_stub">AMG GT</th>
    <td headers="Germany stub-26 year" class="gt_row gt_right">2016</td>
    <td headers="Germany stub-26 Performance hp" class="gt_row gt_right">503</td>
    <td headers="Germany stub-26 Performance trq" class="gt_row gt_right">479</td>
    <td headers="Germany stub-26 msrp" class="gt_row gt_right">$129,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-27" class="gt_row gt_left gt_stub">SL-Class</th>
    <td headers="Germany stub-27 year" class="gt_row gt_right">2016</td>
    <td headers="Germany stub-27 Performance hp" class="gt_row gt_right">329</td>
    <td headers="Germany stub-27 Performance trq" class="gt_row gt_right">354</td>
    <td headers="Germany stub-27 msrp" class="gt_row gt_right">$85,050</td>
  </tr>
  <tr>
    <th scope="row" id="stub-28" class="gt_row gt_left gt_stub">718 Boxster</th>
    <td headers="Germany stub-28 year" class="gt_row gt_right">2017</td>
    <td headers="Germany stub-28 Performance hp" class="gt_row gt_right">300</td>
    <td headers="Germany stub-28 Performance trq" class="gt_row gt_right">280</td>
    <td headers="Germany stub-28 msrp" class="gt_row gt_right">$56,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-29" class="gt_row gt_left gt_stub">718 Cayman</th>
    <td headers="Germany stub-29 year" class="gt_row gt_right">2017</td>
    <td headers="Germany stub-29 Performance hp" class="gt_row gt_right">300</td>
    <td headers="Germany stub-29 Performance trq" class="gt_row gt_right">280</td>
    <td headers="Germany stub-29 msrp" class="gt_row gt_right">$53,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-30" class="gt_row gt_left gt_stub">911</th>
    <td headers="Germany stub-30 year" class="gt_row gt_right">2016</td>
    <td headers="Germany stub-30 Performance hp" class="gt_row gt_right">350</td>
    <td headers="Germany stub-30 Performance trq" class="gt_row gt_right">287</td>
    <td headers="Germany stub-30 msrp" class="gt_row gt_right">$84,300</td>
  </tr>
  <tr>
    <th scope="row" id="stub-31" class="gt_row gt_left gt_stub">Panamera</th>
    <td headers="Germany stub-31 year" class="gt_row gt_right">2016</td>
    <td headers="Germany stub-31 Performance hp" class="gt_row gt_right">310</td>
    <td headers="Germany stub-31 Performance trq" class="gt_row gt_right">295</td>
    <td headers="Germany stub-31 msrp" class="gt_row gt_right">$78,100</td>
  </tr>
</tbody>
</table>
</div>
<script type="application/json" data-gti-spec>{"version":1,"nrows":31,"columns":[{"id":"model","role":"stub","kind":"string","align":"left","header":null,"sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"year","role":"data","kind":"number","align":"right","header":"year","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"hp","role":"data","kind":"number","align":"right","header":"hp","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"trq","role":"data","kind":"number","align":"right","header":"trq","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"msrp","role":"data","kind":"number","align":"right","header":"msrp","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null}],"query_columns":[],"spanners":[{"id":"Performance","level":0,"columns":["hp","trq"],"header":"Performance"}],"stub":{"columns":["model"],"groups_as_column":false},"groups":[{"id":"Italy","rows":[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14]},{"id":"Germany","rows":[15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30]}],"body":[{"group":"Italy"},0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,{"group":"Germany"},15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30],"ranks":{"model":[1,2,0,3,10,13,12,11,18,9,17,14,16,23,15,4,30,19,20,21,24,25,26,27,28,8,29,5,6,7,22],"year":[1,1,0,2,1,3,1,1,1,1,1,0,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,3,3,2,2],"hp":[18,17,17,21,15,22,20,24,25,23,19,14,11,7,4,2,6,8,16,16,9,16,10,10,13,12,3,0,0,5,1],"trq":[8,8,8,21,20,18,15,17,22,16,10,8,7,9,6,4,11,9,14,14,3,19,9,9,13,12,5,0,0,1,2],"msrp":[25,24,21,23,20,27,26,28,30,29,22,19,17,11,3,5,18,2,10,13,15,12,4,7,14,16,9,1,0,8,6]},"striping":{"stub":false,"body":false},"controls":{"sorting":true,"search":true,"resizing":false,"selection":null,"bar":false},"pagination":{"enabled":true,"page_size":8,"page_sizes":[10,25,50,100],"size_select":false,"info":true,"type":"numbers"},"display":{"highlight":false,"compact":false,"wrap":"auto","monospace":false,"parts":false,"row_numbers":false,"row_start":0,"dimensions":false,"data_kind":null},"layout":{"height":null,"responsive":"scroll","stack_below":420},"filters":[],"profiles":[],"view":{"filter":null,"sort":[],"hidden":[],"group_by":null},"export":{"formats":[],"filename":"table","code":null},"view_state":{"url":false,"storage":false,"key":null,"undo":false},"details":[],"link":null,"colors":[]}</script>
</gt-table>

The row groups, the spanner, and the currency formatting all come
through, and sorting a column sorts the rows within their groups. Every
option of `opt_interactive()` now has an effect, so a table that already
used the method needs no changes to benefit from the new engine.

For tables that readers will spend time with, there is now a second
table class, `GTI`. A `GTI` table is built in exactly the same way as a
`GT` table, with the same formatting and styling methods (and an
existing `GT` table can be turned into one with `GTI.from_gt()`). It
adds a family of methods prefixed with `i_` that determine what readers
can do with it. Many of these work column by column: which columns get
filters and of what kind, which can be hidden, moved, pinned, or grouped
by, how the rows can be exported, and what view the table opens with. A
control bar beneath the table collects the search, the page controls,
and buttons for the table's panels. The `films` dataset lists every film
in competition at the Cannes Film Festival since 1946. Its running times
are stored as text like `"1h 44m"`, so we'll first convert those to
minutes, and we'll put a space after each comma in the lists of country
and language codes so that a long list can wrap.

```python
films = data.pl.films.select(
    "year",
    "title",
    "director",
    pl.col("countries_of_origin", "languages").str.replace_all(",", ", "),
    minutes=(
        pl.col("run_time").str.extract(r"(\d+)h").cast(pl.Int32).fill_null(0) * 60
        + pl.col("run_time").str.extract(r"(\d+)m").cast(pl.Int32).fill_null(0)
    ),
)

(
    GTI(films)
    .tab_header(
        title="Films in competition at Cannes",
        subtitle="All 1,895 films, from 1946 to 2026",
    )
    .cols_label(
        year="Year", title="Film", director="Director",
        countries_of_origin="Countries", languages="Languages", minutes="Minutes",
    )
    .fmt_integer(columns="year", use_seps=False)
    .i_cols_filter(columns=["year", "minutes"], type="range")
    .i_cols_filter(columns=["director", "countries_of_origin"], type="text")
    .i_view(sort="-year")
    .i_export(["csv", "clipboard"], filename="cannes-films")
)
```

<gt-table data-gti-bar>
<div id="lqeiawgyhm" style="padding-left:0px;padding-right:0px;padding-top:10px;padding-bottom:10px;overflow-x:auto;overflow-y:auto;width:auto;height:auto;">
<style>
#lqeiawgyhm table {
          font-family: var(--gt-font-family, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif);
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
#lqeiawgyhm {
  --_gt-background: var(--gt-table-background-color, var(--gt-color-background, #FFFFFF));
  --_gt-border: var(--gt-color-border, #D3D3D3);
  --_gt-border-strong: var(--gt-color-border-strong, #A8A8A8);
  --_gt-stripe: var(--gt-color-stripe, #F4F4F4);
  --_gt-text-dark: var(--gt-table-font-color, var(--gt-color-foreground, #333333));
  --_gt-text-light: var(--gt-table-font-color-light, #FFFFFF);
  --_gt-font-color-table: var(--_gt-text-dark);
  --_gt-font-color-heading: var(--_gt-text-dark);
  --_gt-font-color-column-labels: var(--_gt-text-dark);
  --_gt-font-color-row-group: var(--_gt-text-dark);
  --_gt-font-color-stub: var(--_gt-text-dark);
  --_gt-font-color-stub-row-group: var(--_gt-text-dark);
  --_gt-font-color-summary-row: var(--_gt-text-dark);
  --_gt-font-color-grand-summary-row: var(--_gt-text-dark);
  --_gt-font-color-footnotes: var(--_gt-text-dark);
  --_gt-font-color-source-notes: var(--_gt-text-dark);
  --_gt-font-color-row-striping: var(--_gt-text-dark);
}
@supports (color: light-dark(#000, #fff)) {
  #lqeiawgyhm {
    --_gt-background: light-dark(var(--gt-table-background-color, var(--gt-color-background, #FFFFFF)), var(--gt-table-background-color, var(--gt-color-background, #1E1E1E)));
    --_gt-border: light-dark(var(--gt-color-border, #D3D3D3), var(--gt-color-border, #4A4A4A));
    --_gt-border-strong: light-dark(var(--gt-color-border-strong, #A8A8A8), var(--gt-color-border-strong, #6E6E6E));
    --_gt-stripe: light-dark(var(--gt-color-stripe, #F4F4F4), var(--gt-color-stripe, #2A2A2A));
    --_gt-text-dark: light-dark(var(--gt-table-font-color, var(--gt-color-foreground, #333333)), var(--gt-table-font-color, #333333));
    --_gt-text-light: light-dark(var(--gt-table-font-color-light, #FFFFFF), var(--gt-table-font-color-light, var(--gt-color-foreground, #E0E0E0)));
    --_gt-font-color-table: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-heading: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-column-labels: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-grand-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-footnotes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-source-notes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-striping: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
  }
}
@layer {
  body[data-jp-theme-light="false"] #lqeiawgyhm,
  body.vscode-dark #lqeiawgyhm,
  body.vscode-high-contrast:not(.vscode-high-contrast-light) #lqeiawgyhm,
  body.quarto-dark #lqeiawgyhm,
  [data-bs-theme="dark"] #lqeiawgyhm,
  body.dark-theme[data-theme="dark"] #lqeiawgyhm {
    color-scheme: dark;
  }
  body[data-jp-theme-light="true"] #lqeiawgyhm,
  body.vscode-light #lqeiawgyhm,
  body.vscode-high-contrast-light #lqeiawgyhm,
  body.quarto-light #lqeiawgyhm,
  [data-bs-theme="light"] #lqeiawgyhm,
  body.light-theme[data-theme="light"] #lqeiawgyhm {
    color-scheme: light;
  }
}
@scope (body[data-jp-theme-light="false"], body.vscode-dark, body.vscode-high-contrast:not(.vscode-high-contrast-light), body.quarto-dark, [data-bs-theme="dark"], body.dark-theme[data-theme="dark"]) {
  #lqeiawgyhm {
    color-scheme: dark;
  }
}
@scope (body[data-jp-theme-light="true"], body.vscode-light, body.vscode-high-contrast-light, body.quarto-light, [data-bs-theme="light"], body.light-theme[data-theme="light"]) {
  #lqeiawgyhm {
    color-scheme: light;
  }
}
#lqeiawgyhm thead, #lqeiawgyhm tbody, #lqeiawgyhm tfoot, #lqeiawgyhm tr, #lqeiawgyhm td, #lqeiawgyhm th { border-style: none; }
#lqeiawgyhm tr { background-color: transparent; }
#lqeiawgyhm p { margin: 0; padding: 0; }
 #lqeiawgyhm .gt_table { display: table; border-collapse: collapse; line-height: normal; margin-left: var(--gt-table-margin-left, auto); margin-right: var(--gt-table-margin-right, auto); color: var(--_gt-font-color-table); font-size: var(--gt-table-font-size, var(--gt-font-size, 16px)); font-weight: var(--gt-table-font-weight, normal); font-style: var(--gt-table-font-style, normal); background-color: var(--_gt-background); width: var(--gt-table-width, auto); border-top-style: var(--gt-table-border-top-style, solid); border-top-width: var(--gt-table-border-top-width, 2px); border-top-color: var(--gt-table-border-top-color, var(--_gt-border-strong)); border-right-style: var(--gt-table-border-right-style, none); border-right-width: var(--gt-table-border-right-width, 2px); border-right-color: var(--gt-table-border-right-color, var(--_gt-border)); border-bottom-style: var(--gt-table-border-bottom-style, solid); border-bottom-width: var(--gt-table-border-bottom-width, 2px); border-bottom-color: var(--gt-table-border-bottom-color, var(--_gt-border-strong)); border-left-style: var(--gt-table-border-left-style, none); border-left-width: var(--gt-table-border-left-width, 2px); border-left-color: var(--gt-table-border-left-color, var(--_gt-border)); }
 #lqeiawgyhm .gt_caption { padding-top: 4px; padding-bottom: 4px; }
 #lqeiawgyhm .gt_title { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-title-font-size, 125%); font-weight: var(--gt-heading-title-font-weight, initial); padding-top: var(--gt-heading-padding, 4px); padding-bottom: var(--gt-heading-padding, 4px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-bottom-color: var(--_gt-background); border-bottom-width: 0; }
 #lqeiawgyhm .gt_subtitle { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-subtitle-font-size, 85%); font-weight: var(--gt-heading-subtitle-font-weight, initial); padding-top: calc(var(--gt-heading-padding, 4px) - 1px); padding-bottom: calc(var(--gt-heading-padding, 4px) + 1px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-top-color: var(--_gt-background); border-top-width: 0; }
 #lqeiawgyhm .gt_heading { background-color: var(--gt-heading-background-color, var(--_gt-background)); text-align: var(--gt-heading-align, center); border-bottom-color: var(--_gt-background); border-left-style: var(--gt-heading-border-lr-style, none); border-left-width: var(--gt-heading-border-lr-width, 1px); border-left-color: var(--gt-heading-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-heading-border-lr-style, none); border-right-width: var(--gt-heading-border-lr-width, 1px); border-right-color: var(--gt-heading-border-lr-color, var(--_gt-border)); }
 #lqeiawgyhm .gt_bottom_border { border-bottom-style: var(--gt-heading-border-bottom-style, solid); border-bottom-width: var(--gt-heading-border-bottom-width, 2px); border-bottom-color: var(--gt-heading-border-bottom-color, var(--_gt-border)); }
 #lqeiawgyhm .gt_col_headings { border-top-style: var(--gt-column-labels-border-top-style, solid); border-top-width: var(--gt-column-labels-border-top-width, 2px); border-top-color: var(--gt-column-labels-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-column-labels-border-lr-style, none); border-left-width: var(--gt-column-labels-border-lr-width, 1px); border-left-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-border-lr-style, none); border-right-width: var(--gt-column-labels-border-lr-width, 1px); border-right-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); }
 #lqeiawgyhm .gt_col_heading { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); border-left-style: var(--gt-column-labels-vlines-style, none); border-left-width: var(--gt-column-labels-vlines-width, 1px); border-left-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-vlines-style, none); border-right-width: var(--gt-column-labels-vlines-width, 1px); border-right-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: calc(var(--gt-column-labels-padding, 5px) + 1px); padding-left: var(--gt-column-labels-padding-horizontal, 5px); padding-right: var(--gt-column-labels-padding-horizontal, 5px); overflow-x: hidden; }
 #lqeiawgyhm .gt_column_spanner_outer { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); padding-top: 0; padding-bottom: 0; padding-left: 4px; padding-right: 4px; }
 #lqeiawgyhm .gt_column_spanner_outer:first-child { padding-left: 0; }
 #lqeiawgyhm .gt_column_spanner_outer:last-child { padding-right: 0; }
 #lqeiawgyhm .gt_column_spanner { border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: var(--gt-column-labels-padding, 5px); overflow-x: hidden; display: inline-block; width: 100%; }
 #lqeiawgyhm .gt_spanner_row { border-bottom-style: hidden; }
 #lqeiawgyhm .gt_group_heading { padding-top: var(--gt-row-group-padding, 8px); padding-bottom: var(--gt-row-group-padding, 8px); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); text-transform: var(--gt-row-group-text-transform, inherit); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-row-group-border-left-style, none); border-left-width: var(--gt-row-group-border-left-width, 1px); border-left-color: var(--gt-row-group-border-left-color, var(--_gt-border)); border-right-style: var(--gt-row-group-border-right-style, none); border-right-width: var(--gt-row-group-border-right-width, 1px); border-right-color: var(--gt-row-group-border-right-color, var(--_gt-border)); vertical-align: middle; text-align: left; }
 #lqeiawgyhm .gt_empty_group_heading { padding: 0.5px; color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); vertical-align: middle; }
 #lqeiawgyhm .gt_from_md> :first-child { margin-top: 0; }
 #lqeiawgyhm .gt_from_md> :last-child { margin-bottom: 0; }
 #lqeiawgyhm .gt_row { padding-top: var(--gt-data-row-padding, 8px); padding-bottom: var(--gt-data-row-padding, 8px); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); margin: 10px; border-top-style: var(--gt-table-body-hlines-style, solid); border-top-width: var(--gt-table-body-hlines-width, 1px); border-top-color: var(--gt-table-body-hlines-color, var(--_gt-border)); border-left-style: var(--gt-table-body-vlines-style, none); border-left-width: var(--gt-table-body-vlines-width, 1px); border-left-color: var(--gt-table-body-vlines-color, var(--_gt-border)); border-right-style: var(--gt-table-body-vlines-style, none); border-right-width: var(--gt-table-body-vlines-width, 1px); border-right-color: var(--gt-table-body-vlines-color, var(--_gt-border)); vertical-align: middle; overflow-x: hidden; }
 #lqeiawgyhm .gt_stub { color: var(--_gt-font-color-stub); background-color: var(--gt-stub-background-color, var(--_gt-background)); font-size: var(--gt-stub-font-size, 100%); font-weight: var(--gt-stub-font-weight, initial); text-transform: var(--gt-stub-text-transform, inherit); border-right-style: var(--gt-stub-border-style, solid); border-right-width: var(--gt-stub-border-width, 2px); border-right-color: var(--gt-stub-border-color, var(--_gt-border)); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); }
 #lqeiawgyhm .gt_indent_1 { text-indent: var(--gt-stub-indent-length, 5px); }
 #lqeiawgyhm .gt_indent_2 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 2); }
 #lqeiawgyhm .gt_indent_3 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 3); }
 #lqeiawgyhm .gt_indent_4 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 4); }
 #lqeiawgyhm .gt_indent_5 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 5); }
 #lqeiawgyhm .gt_stub_row_group { color: var(--_gt-font-color-stub-row-group); background-color: var(--gt-stub-row-group-background-color, var(--_gt-background)); font-size: var(--gt-stub-row-group-font-size, 100%); font-weight: var(--gt-stub-row-group-font-weight, initial); text-transform: var(--gt-stub-row-group-text-transform, inherit); border-right-style: var(--gt-stub-row-group-border-style, solid); border-right-width: var(--gt-stub-row-group-border-width, 2px); border-right-color: var(--gt-stub-row-group-border-color, var(--_gt-border)); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); vertical-align: top; }
 #lqeiawgyhm .gt_row_group_first td { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #lqeiawgyhm .gt_row_group_first th { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #lqeiawgyhm .gt_striped { color: var(--_gt-font-color-row-striping); background-color: var(--gt-row-striping-background-color, var(--_gt-stripe)); }
 #lqeiawgyhm .gt_table_body { border-top-style: var(--gt-table-body-border-top-style, solid); border-top-width: var(--gt-table-body-border-top-width, 2px); border-top-color: var(--gt-table-body-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-table-body-border-bottom-style, solid); border-bottom-width: var(--gt-table-body-border-bottom-width, 2px); border-bottom-color: var(--gt-table-body-border-bottom-color, var(--_gt-border)); }
 #lqeiawgyhm .gt_summary_row { color: var(--_gt-font-color-summary-row); background-color: var(--gt-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-summary-row-text-transform, inherit); padding-top: var(--gt-summary-row-padding, 8px); padding-bottom: var(--gt-summary-row-padding, 8px); padding-left: var(--gt-summary-row-padding-horizontal, 5px); padding-right: var(--gt-summary-row-padding-horizontal, 5px); }
 #lqeiawgyhm .gt_first_summary_row { border-top-style: var(--gt-summary-row-border-style, solid); border-top-width: var(--gt-summary-row-border-width, 2px); border-top-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #lqeiawgyhm .gt_last_summary_row_top { border-bottom-style: var(--gt-summary-row-border-style, solid); border-bottom-width: var(--gt-summary-row-border-width, 2px); border-bottom-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #lqeiawgyhm .gt_grand_summary_row { color: var(--_gt-font-color-grand-summary-row); background-color: var(--gt-grand-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-grand-summary-row-text-transform, inherit); padding-top: var(--gt-grand-summary-row-padding, 8px); padding-bottom: var(--gt-grand-summary-row-padding, 8px); padding-left: var(--gt-grand-summary-row-padding-horizontal, 5px); padding-right: var(--gt-grand-summary-row-padding-horizontal, 5px); }
 #lqeiawgyhm .gt_first_grand_summary_row_bottom { border-top-style: var(--gt-grand-summary-row-border-style, double); border-top-width: var(--gt-grand-summary-row-border-width, 6px); border-top-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #lqeiawgyhm .gt_last_grand_summary_row_top { border-bottom-style: var(--gt-grand-summary-row-border-style, double); border-bottom-width: var(--gt-grand-summary-row-border-width, 6px); border-bottom-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #lqeiawgyhm .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #lqeiawgyhm .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #lqeiawgyhm .gt_left { text-align: left; }
 #lqeiawgyhm .gt_center { text-align: center; }
 #lqeiawgyhm .gt_right { text-align: right; font-variant-numeric: tabular-nums; }
 #lqeiawgyhm .gt_font_normal { font-weight: normal; }
 #lqeiawgyhm .gt_font_bold { font-weight: bold; }
 #lqeiawgyhm .gt_font_italic { font-style: italic; }
 #lqeiawgyhm .gt_super { font-size: 65%; }
 #lqeiawgyhm .gt_footnotes { color: var(--_gt-font-color-footnotes); background-color: var(--gt-footnotes-background-color, var(--_gt-background)); border-bottom-style: none; border-bottom-width: 2px; border-bottom-color: #D3D3D3; border-left-style: none; border-left-width: 2px; border-left-color: #D3D3D3; border-right-style: none; border-right-width: 2px; border-right-color: #D3D3D3; }
 #lqeiawgyhm .gt_footnote { margin: 0px; font-size: 90%; padding-top: 4px; padding-bottom: 4px; padding-left: 5px; padding-right: 5px; }
 #lqeiawgyhm .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #lqeiawgyhm .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #lqeiawgyhm .gt_footnote_marks { font-size: 75%; vertical-align: 0.4em; position: initial; }
 #lqeiawgyhm .gt_asterisk { font-size: 100%; vertical-align: 0; }
 #lqeiawgyhm .gt_table a { color: inherit; font-weight: inherit; text-decoration: underline; text-underline-position: under; text-underline-offset: auto; }
</style>
<table class="gt_table" aria-labelledby="title-2" aria-describedby="subtitle" data-quarto-disable-processing="true" data-quarto-bootstrap="false">
<thead>
  <tr class="gt_heading">
    <td colspan="6" class="gt_heading gt_title gt_font_normal" id="title-2">Films in competition at Cannes</td>
  </tr>
  <tr class="gt_heading">
    <td colspan="6" class="gt_heading gt_subtitle gt_font_normal gt_bottom_border" id="subtitle">All 1,895 films, from 1946 to 2026</td>
  </tr>
<tr class="gt_col_headings">
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="year">Year</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="title">Film</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="director">Director</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="countries_of_origin">Countries</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="languages">Languages</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="minutes">Minutes</th>
</tr>
</thead>
<tbody class="gt_table_body">
  <tr>
    <td headers="year" class="gt_row gt_right">1946</td>
    <td headers="title" class="gt_row gt_left">The Lovers</td>
    <td headers="director" class="gt_row gt_left">Giacomo Gentilomo</td>
    <td headers="countries_of_origin" class="gt_row gt_left">IT</td>
    <td headers="languages" class="gt_row gt_left">it</td>
    <td headers="minutes" class="gt_row gt_right">90</td>
  </tr>
  <tr>
    <td headers="year" class="gt_row gt_right">1946</td>
    <td headers="title" class="gt_row gt_left">Anna and the King of Siam</td>
    <td headers="director" class="gt_row gt_left">John Cromwell</td>
    <td headers="countries_of_origin" class="gt_row gt_left">US</td>
    <td headers="languages" class="gt_row gt_left">en</td>
    <td headers="minutes" class="gt_row gt_right">128</td>
  </tr>
  <tr>
    <td headers="year" class="gt_row gt_right">1946</td>
    <td headers="title" class="gt_row gt_left">Blood and Fire</td>
    <td headers="director" class="gt_row gt_left">Anders Henrikson</td>
    <td headers="countries_of_origin" class="gt_row gt_left">SE</td>
    <td headers="languages" class="gt_row gt_left">sv</td>
    <td headers="minutes" class="gt_row gt_right">100</td>
  </tr>
  <tr>
    <td headers="year" class="gt_row gt_right">1946</td>
    <td headers="title" class="gt_row gt_left">Letter from the Dead</td>
    <td headers="director" class="gt_row gt_left">Johan Jacobsen</td>
    <td headers="countries_of_origin" class="gt_row gt_left">DK</td>
    <td headers="languages" class="gt_row gt_left">da</td>
    <td headers="minutes" class="gt_row gt_right">78</td>
  </tr>
  <tr>
    <td headers="year" class="gt_row gt_right">1946</td>
    <td headers="title" class="gt_row gt_left">Brief Encounter</td>
    <td headers="director" class="gt_row gt_left">David Lean</td>
    <td headers="countries_of_origin" class="gt_row gt_left">GB</td>
    <td headers="languages" class="gt_row gt_left">en, fr</td>
    <td headers="minutes" class="gt_row gt_right">86</td>
  </tr>
  <tr>
    <td headers="year" class="gt_row gt_right">1946</td>
    <td headers="title" class="gt_row gt_left">Caesar and Cleopatra</td>
    <td headers="director" class="gt_row gt_left">Gabriel Pascal</td>
    <td headers="countries_of_origin" class="gt_row gt_left">GB</td>
    <td headers="languages" class="gt_row gt_left">en</td>
    <td headers="minutes" class="gt_row gt_right">138</td>
  </tr>
  <tr>
    <td headers="year" class="gt_row gt_right">1946</td>
    <td headers="title" class="gt_row gt_left">Camões</td>
    <td headers="director" class="gt_row gt_left">José Leitão de Barros</td>
    <td headers="countries_of_origin" class="gt_row gt_left">PT</td>
    <td headers="languages" class="gt_row gt_left">pt</td>
    <td headers="minutes" class="gt_row gt_right">118</td>
  </tr>
  <tr>
    <td headers="year" class="gt_row gt_right">1946</td>
    <td headers="title" class="gt_row gt_left">Girl No. 217</td>
    <td headers="director" class="gt_row gt_left">Mikhail Romm</td>
    <td headers="countries_of_origin" class="gt_row gt_left">SU</td>
    <td headers="languages" class="gt_row gt_left">ru</td>
    <td headers="minutes" class="gt_row gt_right">91</td>
  </tr>
  <tr>
    <td headers="year" class="gt_row gt_right">1946</td>
    <td headers="title" class="gt_row gt_left">Red Meadows</td>
    <td headers="director" class="gt_row gt_left">Bodil Ipsen, Lau Lauritzen</td>
    <td headers="countries_of_origin" class="gt_row gt_left">DK</td>
    <td headers="languages" class="gt_row gt_left">da, de</td>
    <td headers="minutes" class="gt_row gt_right">85</td>
  </tr>
  <tr>
    <td headers="year" class="gt_row gt_right">1946</td>
    <td headers="title" class="gt_row gt_left">The Last Chance</td>
    <td headers="director" class="gt_row gt_left">Leopold Lindtberg</td>
    <td headers="countries_of_origin" class="gt_row gt_left">CH</td>
    <td headers="languages" class="gt_row gt_left">en, it, de, fr</td>
    <td headers="minutes" class="gt_row gt_right">113</td>
  </tr>
  </tbody>
</table>
</div>
<script type="application/json" data-gti-rows>{"rows":[10,1885],"tr":{"v":["\u003ctr\u003e"]},"key":null,"cells":[{"tag":{"v":["\u003ctd headers=\"year\" class=\"gt_row gt_right\"\u003e"]},"html":{"v":["1946","1947","1949","1951","1952","1953","1954","1955","1956","1957","1958","1959","1960","1961","1962","1963","1964","1965","1966","1967","1968","1969","1970","1971","1972","1973","1974","1975","1976","1977","1978","1979","1980","1981","1982","1983","1984","1985","1986","1987","1988","1989","1990","1991","1992","1993","1994","1995","1996","1997","1998","1999","2000","2001","2002","2003","2004","2005","2006","2007","2008","2009","2010","2011","2012","2013","2014","2015","2016","2017","2018","2019","2020","2021","2022","2023","2024","2025","2026"],"i":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,36,36,36,36,36,36,36,36,36,36,36,36,36,36,36,36,36,36,36,37,37,37,37,37,37,37,37,37,37,37,37,37,37,37,37,37,37,37,37,38,38,38,38,38,38,38,38,38,38,38,38,38,38,38,38,38,38,38,38,39,39,39,39,39,39,39,39,39,39,39,39,39,39,39,39,39,39,39,39,40,40,40,40,40,40,40,40,40,40,40,40,40,40,40,40,40,40,40,40,40,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,42,42,42,42,42,42,42,42,42,42,42,42,42,42,42,42,42,42,43,43,43,43,43,43,43,43,43,43,43,43,43,43,43,43,43,43,43,44,44,44,44,44,44,44,44,44,44,44,44,44,44,44,44,44,44,44,44,44,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,49,49,49,49,49,49,49,49,49,49,49,49,49,49,49,49,49,49,49,49,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,55,55,55,55,55,55,55,55,55,55,55,55,55,55,55,55,55,55,55,55,56,56,56,56,56,56,56,56,56,56,56,56,56,56,56,56,56,56,56,57,57,57,57,57,57,57,57,57,57,57,57,57,57,57,57,57,57,57,57,57,58,58,58,58,58,58,58,58,58,58,58,58,58,58,58,58,58,58,58,58,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,61,61,61,61,61,61,61,61,61,61,61,61,61,61,61,61,61,61,61,61,62,62,62,62,62,62,62,62,62,62,62,62,62,62,62,62,62,62,62,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,65,65,65,65,65,65,65,65,65,65,65,65,65,65,65,65,65,65,65,65,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,68,68,68,68,68,68,68,68,68,68,68,68,68,68,68,68,68,68,68,68,68,69,69,69,69,69,69,69,69,69,69,69,69,69,69,69,69,69,69,69,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,72,72,72,72,72,72,72,72,72,72,72,72,72,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,74,74,74,74,74,74,74,74,74,74,74,74,74,74,74,74,74,74,74,74,74,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78]}},{"tag":{"v":["\u003ctd headers=\"title\" class=\"gt_row gt_left\"\u003e"]},"html":{"v":["Dunia","The Queen\u0026#x27;s Flower","Gaslight","Gilda","The Great Glinka","Torment","The Bandit","The Stone Flower","The Battle of the Rails","Beauty and the Beast","Pastoral Symphony","His Young Wife","Mr. Orchid","The Three Musketeers","Make Mine Music","María Candelaria","Men Without Wings","Neecha Nagar","The Adventurous Bachelor","Notorious","Patrie","Rhapsody in Blue","Rome, Open City","The Captive Heart","The Lost Weekend","The Magic Bow","The Seventh Veil","Três Dias Sem Deus","Un giorno nella vita","A Lover\u0026#x27;s Return","The Turning Point","Wonder Man","Zdravstvuy, Moskva!","Zoya","Antoine and Antoinette","Boomerang!","Crossfire","Dumbo","Flesh Will Surrender","Ivy","Song of Dolores","The Captain\u0026#x27;s Daughter","The Cat","The Lovers of the Pont Saint-Jean","Les jeux sont faits","The Damned","Marouf, the Cairo Cobbler","Mine Own Executioner","Paris 1900","Possessed","A Ship to India","Lost in the Dark","The Schoolmistress","The Chase","The Jolson Story","The Strange Love of Martha Ivers","Two Women","Ziegfeld Follies","Act of Violence","Almafuerte","An Act of Murder","At the Grand Balcony","The Original Sin","The Last Illusion","Girls in Gingham","Eine große Liebe","El bait el kabir","Eroica","Foreign Harbour","House of Strangers","Images d\u0026#x27;Ethiopie","Lies of Love","The Walls of Malapaga","Lost Boundaries","The Adventures of Antar and Abla","On Our Own Land","The Hidden Room","Keep an Eye on Amelia","Pueblerina","Rendezvous in July","Return to Life","Bitter Rice","Sertão","The Passionate Friends","The Queen of Spades","The Set-Up","The Third Man","Without Honor","A Place in the Sun","All About Eve","Reckless","Bright Victory","Caiçara","The Falling Star","The Deadly Dreams","Four in a Jeep","The Devil Is a Woman","Miss Julie","Paris Vice Squad","Path of Hope","The Forbidden Christ","Juliette, or Key of Dreams","Dream of a Cossack","The Yacht Isabel Arrived This Afternoon","Dance of Fire","The Honesty of the Lock","La virgen gitana","Le Piège","Los isleros","Los Olvidados","The Sin of Harold Diddlebock","Marihuana","Miracle in Milan","Musorgskiy","Side Street Story","The New China","Unvanquished City","Rumbo","The Last Mission","The Browning Version","The Tales of Hoffmann","Különös házasság","Édouard et Caroline","Amar Bhoopali","An American in Paris","Man in the Storm","Cry, the Beloved Country","Desires","Der Weibsteufel","Detective Story","Two Cents Worth of Hope","Encore","Fanfan la Tulipe","The Tale of Genji","Cops and Robbers","No Greater Love","One Summer of Happiness","Son of the Nile","The Overcoat","The Absentee","A Night of Love","The Smugglers\u0026#x27; Banquet","María Morena","Nami","Dead City","We Are All Murderers","Emergency Landing","The Evil Forest","Pasó en mi barrio","Mexican Bus Ride","Furrows","The Medium","Othello","Tico-Tico no Fubá","Three Women","Umberto D.","Under the Thousand Lanterns","Viva Zapata!","1. April 2000","Awaara","Barabbas","Welcome Mr. Marshall!","Bongolo","Call Me Madam","Come Back, Little Sheba","Dedication of the Great Buddha","Doña Francisquita","Flamenco","Él","For the Sake of My Intemperate Youth","Children of Hiroshima","Gendai-jin","Endless Horizons","I Confess","Intimate Relations","The Wayward Wife","Rossana","La vie passionnée de Clémenceau","Las tres perfectas casadas","The Wages of Fear","Monsieur Hulot\u0026#x27;s Holiday","Lili","Light in the High Plains","Green Magic","Perfidy","The Bandit","Peter Pan","Emergency Ward","The Village","Indiscretion of an American Wife","The Heart of the Matter","The Sun Shines Bright","The White Reindeer","Before the Deluge","Adventures of the Barber of Seville","Beneath the 12-Mile Reef","Neapolitan Carousel","Circus Fandango","Chronicle of Poor Lovers","Comedians","The Great Adventure","The Last Bridge","Do Bigha Zamin","The Martyr of Calvary","The Boy and the Fog","The Monster","Naked Amazon","From Here to Eternity","Gate of Hell","Kiskrajcár","Knave of Hearts","Knights of the Round Table","Love Letter","Komedianti","Windfall in Athens","Bread of Love","Flesh and the Woman","Little Boy Lost","Maddalena","Man of Africa","Stars of the Russian Ballet","Mayurpankh","Memories of a Mexican","An Inlet of Muddy Water","Song of the Sea","Pamposh","Five Boys from Barska Street","Love in a Hot Climate","Si mis campos hablaran","The Blazing Sun","As Long as You\u0026#x27;re Near Me","Marina\u0026#x27;s Destiny","The Kidnappers","The Living Desert","All Is Possible in Granada","The Great Warrior Skanderbeg","A Kid for Two Farthings","Bad Day at Black Rock","Biraj Bahu","A Big Family","Boot Polish","Carmen Jones","The Crucified Lovers","Lost Continent","Fire in the Night","Die Mücke","Black Dossier","Rififi","East of Eden","Heroes of Shipka","Life or Death","Hill 24 Doesn\u0026#x27;t Answer","The Sign of Venus","Jedda","The Gold of Naples","Liliomfi","Ludwig II","The Miracle of Marcelino","Marty","Onna no koyomi","Dog\u0026#x27;s Heads","Roots","Romeo and Juliet","Samba Fantástico","Senhime","Stella","The Country Girl","The End of the Affair","Un extraño en la escalera","The Protar Affair","Shadow","Dalibor","El último perro","Wild Love","Hanka","I\u0026#x27;ll Cry Tomorrow","I Live in Fear","The Railroad Man","The Roof","Merry-Go-Round","The Hidden One","The Silent World","The Mystery of Picasso","The Phantom Horse","Marie Antoinette Queen of France","Mother","Seagulls Die in the Harbour","Mozart","Othello","Pather Panchali","Road to Life","Christ in Bronze","Seven Years in Tibet","The Leech","Shevagyachya Shenga","Sob o Céu da Bahia","Smiles of a Summer Night","Talpa","Afternoon of the Bulls","The Harder They Fall","The Man in the Gray Flannel Suit","The Man Who Knew Too Much","The Man Who Never Was","A Girl in Black","Item One","The Unwilling Doctor","Walk Into Paradise","Yield to the Night","Duped Till Doomsday","He Who Must Die","The Seventh Seal","Valley of Peace","Don Quixote","The Harvest Month","Faustina","Friendly Persuasion","Funny Face","Gotoma the Buddha","Guendalina","High Tide at Noon","Whither?","Kanal","Rice","Two Confessions","The House of the Angel","The Mill of Good Luck","Nights of Cabiria","Qivitoq","Rekava","Rose Bernd","Lapland Calendar","Shiroi sanmyaku","Sissi: The Young Empress","The Forty-First","The Bachelor Party","A Man Escaped","Yangtse Incident: The Story of H.M.S. Amethyst","Earth","Lost Children","The Thistles of the Baragan","The Spessart Inn","Desire Under the Elms","The Flute and the Arrow","Young Husbands","Goha","Girl and the River","A Man of Straw","La caleta olvidada","Vengeance","The Cranes Are Flying","Mon oncle","Nine Lives","Brink of Life","Orders to Kill","Parash Pathar","Pardesi","Rosaura at 10 O\u0026#x27;Clock","Sissi: The Fateful Years of an Empress","The Brothers Karamazov","The Long, Hot Summer","A Matter of Dignity","Iron Flower","Visages de bronze","Snow Country","Suburban Romance","Araya","Compulsion","Eva","Fanfare","Miss April","Arms and the Man","Hiroshima mon amour","Court Martial","The Soldiers of Pancho Villa","Lajwanti","The 400 Blows","Honeymoon","Bloody Twilight","Middle of the Night","Nazarín","Black Orpheus","A Home for Tanya","Policarpo","Portuguese Rhapsody","Room at the Top","A Midsummer Night\u0026#x27;s Dream","The Snowy Heron","Stars","The Sinner","The Diary of Anne Frank","Desire","Train Without a Timetable","Sugar Harvest","Édes Anna","L\u0026#x27;avventura","Ballad of a Soldier","Cidade Ameaçada","The Lady with the Dog","The Ninth Circle","Home from the Hill","The Chasers","The Virgin Spring","Odd Obsession","When the Woman Butts In","America as Seen by a Frenchman","La dolce vita","La Procesión","The Hole","The Delinquents","Macario","Seven Days... Seven Nights","Never on Sunday","Letter Never Sent","The Savage Innocents","First Lesson","Paw","If the Wind Frightens You","Sons and Lovers","Sujata","The Enchanting Shadow","Telegrame","The Young One","Bad Luck","The First Mass","A Raisin in the Sun","Goodbye Again","The Joy of Living","The Fourteenth Day","Darclée","The Last Witness","The Judge","The Brute","That Forward Center Died at Dawn","The Knife","I Like Mike","Two Women","The Hand in the Trap","Girl with a Suitcase","The Lovemakers","Sky Above and Mud Beneath","The Cossacks","Madalena","Mother Joan of the Angels","Her Brother","A Song About the Gray Pigeon","Plein sud","Chronicle of Flaming Years","The Hoodlum Priest","The Mark","The Passionate Demons","The Wastrel","The Long Absence","Viridiana","A Taste of Honey","Advise \u0026amp; Consent","All Fall Down","Âmes et rythmes","Joseph the Dreamer","Cléo from 5 to 7","Foundry Town","The Bread of Those Early Years","The Goddess","Divorce Italian Style","The Impossible Goodbye","And Love Has Vanished","The Exterminating Angel","Elektra","Harry and the Butler","In the Steps of Buddha","Adorable Julia","When the Trees Were Tall","Konga Yo","L\u0026#x27;eclisse","The Small Stranger","The Lovers of Teruel","Children of the Sun","Liberté 1","Long Day\u0026#x27;s Journey Into Night","A Dog\u0026#x27;s Life","The Man from the First Century","O Pagador de Promessas","Plácido","Captive Flock","The Trial of Joan of Arc","A Bomb Was Stolen","The Female: Seventy Times Seven","The Innocents","The Magnificent Concubine","Like Two Drops of Water","Alvorada","The Cassandra Cat","Carom Shots","Codine","The Good Love","El otro Cristóbal","I fidanzati","The Leopard","How to Be Loved","A Cozy Cottage","The Conjugal Bed","The Cage","Empress Wu Tse-Tien","Rat Trap","Les Abysses","Lord of the Flies","The Venerable Ones","Optimistic Tragedy","Glory Sky","Of Whales, the Moon, and Men","Harakiri","This Sporting Life","To Kill a Mockingbird","Tobacco","What Ever Happened to Baby Jane?","Greed in the Sun","Black God, White Devil","Dead Woman from Beverly Hills","Last Night","The Red Lanterns","The Cry","Raven\u0026#x27;s End","The White Caravan","The Ape Woman","The Girl in Mourning","The Soft Skin","The Umbrellas of Cherbourg","Mujhe Jeene Do","One Potato, Two Potato","Drama of the Lark","Passenger","Me First","Walking the Streets of Moscow","Seduced and Abandoned","Woman in the Dunes","Alone Across the Pacific","The Pumpkin Eater","The Visit","The World of Henry Orient","Vidas Secas","Loving Couples","Clay","The Sin","Snakes and Ladders","The Amphitheatre","A Girl Danced Into His Life","Circus Angel","There Was an Old Couple","Torrid Noon","The Moment of Truth","Zhavoronok","Kwaidan","The 317th Platoon","The Uninhibited","My Home Is Copacabana","Men and Women","The Shop on Main Street","The Forest of the Hanged","The First Day of Freedom","Prodosia","Always Further On","The Collector","The Hill","The Ipcress File","The Knack ...and How to Get It","Yoyo","The Hour and Turn of Augusto Matraga","Alfie","Hello, That\u0026#x27;s Me!","Chimes at Midnight","With the East Wind","Young Törless","Doctor Zhivago","Dýmky","Es","Pharaoh","L\u0026#x27;armata Brancaleone","Lenin in Poland","Mademoiselle","Modesty Blaise","Morgan: A Suitable Case for Treatment","Ön","The Ashes","Rascoala","Seconds","Signore \u0026amp; signori","Hunger","The Nun","The Round-Up","The Hawks and the Sparrows","A Man and a Woman","We Still Kill the Old Way","Accident","Blow-Up","Hagbard and Signe","Elvira Madigan","Hotel for Strangers","The Killing Game","Katerina Izmailova","L\u0026#x27;immorale","Misunderstood","The Unknown Man of Shandigor","The Winds of the Aures","Mon amour Mon amour","Monday\u0026#x27;s Child","Degree of Murder","Mouchette","Pedro Páramo","I Even Met Happy Gypsies","Entranced Earth","Three Days and a Child","Ten Thousand Days","The Last Meeting","Ulysses","You\u0026#x27;re a Big Boy Now","Black Jesus","Twenty-Four Hours in the Life of a Woman","Anna Karenina","The Violent Four","Charlie Bubbles","The Red and the White","The Castle","Doktor Glas","The Upthrown Stone","Come Play with Me","Here We Go Round the Mulberry Bush","The Fireman\u0026#x27;s Ball","The Protagonists","Je t\u0026#x27;aime, je t\u0026#x27;aime","Joanna","Les Gauloises bleues","Playing Soldiers","A Report on the Party and the Guests","Peppermint Frappé","Petulia","Capricious Summer","Tevye and His Seven Daughters","The Girl on a Motorcycle","The Long Day\u0026#x27;s Dying","Trilogy","Kuroneko","Matthew\u0026#x27;s Days","Ådalen 31","Antonio Das Mortes","It Rains in My Village","Calcutta","Dillinger Is Dead","Don\u0026#x27;t Let the Angels Fall","Easy Rider","Spain Again","End of a Priest","The Confrontation","Flashback","Machine Gun McCain","If....","The Loves of Isadora Duncan","Le grand amour","My Night at Maud\u0026#x27;s","Manden der tænkte ting","Matzor","Metti, una sera a cena","Michael Kohlhaas - Der Rebell","Hymn to a Tired Man","Hunting Flies","Slaves","The Appointment","The Prime of Miss Jean Brodie","All My Good Countrymen","Z","The Buttercup Chain","Don Segundo Sombra","The Pizza Triangle","The Land","Harry Munter","The Dreamer","The Bamboo Incident","Tulips of Haarlem","Investigation of a Citizen Above Suspicion","Landscape After the Battle","Le dernier saut","Leo the Last","Les choses de la vie","M*A*S*H","Magasiskola","Malatesta","Metello","Azyllo Muito Louco","O Palácio dos Anjos","Ovoce stromu rajských jíme","Tell Me That You Love Me, Junie Moon","The Strawberry Statement","Une si simple histoire","¡Vivan los novios!","Élise ou la vraie vie","Printre colinele verzi","Apokal","Beg","Drive, He Said","Goya, historia de una soledad","The Ballad of Joe Hill","Johnny Got His Gun","La califfa","Le bateau sur l\u0026#x27;herbe","Murmur of the Heart","The Scoundrel","Loot","Mira","Death in Venice","Wake in Fright","Between Miracles","Pindorama","Raphaël ou le débauché","Sacco \u0026amp; Vanzetti","Love","Taking Off","The Go-Between","The Panic in Needle Park","Walkabout","A Soul to Devils","Family Life","A Fan\u0026#x27;s Notes","I Love You Rosa","Chinmoku","Chère Louise","Havoc","The Mattei Affair","Images","Jeremiah Johnson","King, Queen, Knave","The Working Class Goes to Heaven","The True Nature of Bernadette","The Surveyors","Hearth Fires","Malpertuis","Red Psalm","The Seduction of Mimi","We Won\u0026#x27;t Grow Old Together","Pearl in the Crown","Oil Lamps","Slaughterhouse-Five","Solaris","The Ruling Class","The Visitors","To Find a Man","Trotta","A Promessa","Ana and the Wolves","Belle","Hospitals: The White Mafia","Electra Glide in Blue","Love \u0026amp; Anarchy","Godspell","Jeremy","The Invitation","The Big Feast","The Mother and the Whore","The Death of a Lumberjack","La otra imagen","Fantastic Planet","Le Far-West","O Lucky Man!","Petöfi \u0026#x27;73","The Hourglass Sanatorium","Scarecrow","The Effect of Gamma Rays on Man-in-the-Moon Marigolds","The Hireling","One Hamlet Less","Monolog","We Want the Colonels","Daughters, Daughters","Ali: Fear Eats the Soul","Somewhere Beyond Love","The Holy Office","Garm Hava","Himiko","Arabian Nights","Once Upon a Time in the East","The Bear Cage","La prima Angélica","Les autres","Violins at the Ball","Cat\u0026#x27;s Play","Mahler","Milarepa","The Last Word","Saat el Tahrir Dakkat, Barra ya Isti Mar","Hopelessly Lost","Stavisky","Symptoms","The Conversation","The Last Detail","The Nickel Ride","The Nine Lives of Fritz the Cat","The Sugarland Express","Thieves Like Us","Alice Doesn\u0026#x27;t Live Here Anymore","Aloïse","Cher Victor","Chronicle of the Years of Fire","Pastoral: To Die in the Country","The Story of Sin","They Fought for Their Country","The Enigma of Kaspar Hauser","Lenny","Orders","Lotte in Weimar","Man Friday","Mariken van Nieumeghen","Do You Hear the Dogs Barking?","The Amulet of Ogum","The Passenger","Scent of a Woman","Special Section","The Valiant Ones","Electra, My Love","A Happy Divorce","Yuppi du","Actas de Marusia","Babatou, les trois conseils","Ugly, Dirty and Bad","Bugsy Malone","Cría cuervos","Sweet Revenge","Mrs. Dery Where Are You?","Kings of the Road","The Inheritance","La griffe et la dent","The Marquise of O","The Tenant","Mr. Klein","Next Stop, Greenwich Village","Nishant","Pascual Duarte","Shadow of Angels","Taxi Driver","A Child in the Crowd","Private Vices, Public Pleasures","3 Women","Bang!","Black Joy","Bound for Glory","Budapesti mesék","Car Wash","The American Friend","Elisa, My Life","Gruppenbild mit Dame","The Hunters","Ifigeneia","J.A. Martin Photographer","Kicma","La communion solennelle","The Lacemaker","The Truck","The Old Country Where Rimbaud Died","Padre padrone","Podranki","The Duellists","Un borghese piccolo piccolo","The Purple Taxi","A Special Day","A Dream of Passion","Empire of Passion","An Unmarried Woman","Bravo maestro","Ciao maschio","Coming Home","Despair","Die linkshändige Frau","Ecce bombo","A Very Moral Night","El recurso del método","The Tree of Wooden Clogs","Los ojos vendados","Los restos del naufragio","Midnight Express","Moy laskovyy i nezhnyy zver","Molière","Pretty Baby","Spirala","The Chant of Jimmie Blacksmith","The Shout","Violette Nozière","Who\u0026#x27;ll Stop the Rain","Apocalypse Now","Arven","Without Anesthesia","Caro papà","Days of Heaven","The Tin Drum","Een vrouw tussen hond en wolf","L\u0026#x27;ingorgo","La drôlesse","The Brontë Sisters","Allegro barbaro","My Brilliant Career","Norma Rae","Okupacija u 26 slika","Siberiade","Los sobrevivientes","Série noire","The China Syndrome","The Europeans","Victoria","Woyzeck","All That Jazz","Being There","Breaker Morant","Bye Bye Brasil","The Constant Factor","Ek Din Pratidin","Fantastica","Jaguar","Kagemusha","Kaltgestellt","Dedicatoria","La terrazza","Loulou","Mon oncle d\u0026#x27;Amérique","The Heiresses","Out of the Blue","Poseban tretman","A Leap in the Dark","Every Man for Himself","The Big Red One","The Long Riders","B.C. Rock","A Week\u0026#x27;s Vacation","Beau-père","Chariots of Fire","Cserepek","Man of Iron","Engel aus Eisen","Excalibur","Faktas","Heaven\u0026#x27;s Gate","The Skin","Tragedy of a Ridiculous Man","Les uns et les autres","Light Years Away","Looks and Smiles","Mephisto","Montenegro","Neige","Passion of Love","Patrimonio nacional","Possession","Quartet","Tulipää","Thief","A Ilha dos Amores","À toute allure","A Q zheng zhuan","Britannia Hospital","Cecilia","Sweet Inquest on Violence","Fitzcarraldo","Hammett","Identification of a Woman","Invitation au voyage","The Night of the Shooting Stars","La nuit de Varennes","Missing","Moonlighting","Another Way","Passion","Shoot the Moon","Smithereens","Tag der Idioten","The Return of the Soldier","Sandstorm","Yol","Carmen","Cross Creek","El sur","Eréndira","Heat and Dust","Kharij","L\u0026#x27;argent","The Wounded Man","One Deadly Summer","The Moon in the Gutter","The Death of Mario Ricci","The Wall","Merry Christmas Mr. Lawrence","The Meaning of Life","The Ballad of Narayama","Nostalghia","The Story of Piera","Tender Mercies","The King of Comedy","The Year of Living Dangerously","Vokzal dlya dvoikh","Visszaesök","Another Country","Bayan ko: Kapit sa patalim","Cal","Dges game utenebia","Henry IV","The Home and the World","La Pirate","The Holy Innocents","Diary for My Children","Paris, Texas","Quilombo","Success Is the Best Revenge","Voyage to Cythera","The Bounty","The Element of Crime","A Sunday in the Country","Under the Volcano","Vigil","Where the Green Ants Dream","Adieu Bonaparte","Birdy","Bliss","Derborence","Détective","Insignificance","Joshua Then and Now","Kiss of the Spider Woman","The Official Story","Le due vite di Mattia Pascal","Mask","Mishima: A Life in Four Chapters","When Father Was Away on Business","Pale Rider","Cop Au Vin","Colonel Redl","Rendez-vous","Saraba hakobune","Scemo di guerra","The Coca-Cola Kid","After Hours","Boris Godunov","Down by Law","Eu Sei Que Vou Te Amar","Fool for Love","Genesis","I Love You","La dernière image","Scene of the Crime","Max mon amour","Mona Lisa","The Sacrifice","Otello","Pobre mariposa","Rosa Luxemburg","Runaway Train","Ménage","The Fringe Dwellers","The Mission","Thérèse","ARIA","Az utolsó kézirat","Barfly","Champ d\u0026#x27;honneur","Chronicle of a Death Foretold","Wings of Desire","The Family","Dark Eyes","Pierre et Djemila","Repentance","Prick Up Your Ears","Shinran: Shiroi michi","Shy People","Under the Sun of Satan","The Belly of an Architect","The Glass Menagerie","Um Trem para as Estrelas","A Man in Love","Yeelen","Zegen","A World Apart","Wuthering Heights","Bird","Chocolat","Drowning by Numbers","El Dorado","Hai zi wang","Hanussen","A Short Film About Killing","L\u0026#x27;enfance de l\u0026#x27;art","L\u0026#x27;oeuvre au noir","El Lute II: mañana seré libre","Miles from Home","Os Canibais","Pascali\u0026#x27;s Island","Patty Hearst","Pelle the Conqueror","Sur","The Navigator: A Medieval Odyssey","Love and Fear","The Passenger – Welcome to Germany","A Cry in the Dark","Chimère","Spider\u0026#x27;s Web","Do the Right Thing","Time of the Gypsies","Moon Child","Francis of Asissi","Jesus of Montreal","Kuarup","Black Rain","The Women on the Roof","Lost Angels","Monsieur Hire","Mystery Train","Cinema Paradiso","Reunion","Rosalie Goes Shopping","Sex, Lies, and Videotape","Splendor","Sweetie","Torrents of Spring","Too Beautiful for You","Come See the Paradise","Cyrano De Bergerac","Daddy Nostalgia","Hidden Agenda","Ju Dou","La captive du désert","The King\u0026#x27;s Whore","Mother","Nouvelle vague","Interrogation","Rodrigo D: No futuro","Sting of Death","Everybody\u0026#x27;s Fine","Taxi Blues","The Law","The Ear","White Hunter Black Heart","Wild at Heart","A Rage in Harlem","Anna Karamazoff","Assassin of the Tsar","Barton Fink","Life on a String","Bix","Europa","Guilty by Suspicion","Homicide","Out of Life","Il portaborse","Jungle Fever","La Belle Noiseuse","The Flesh","The Double Life of Véronique","The Suspended Step of the Stork","Lune froide","Malina","Van Gogh","A Stranger Among Us","Au pays des Juliets","Basic Instinct","Crush","Dark at Noon","The Best Intentions","Dream of Light","The Journey","Howards End","Hyenas","The Stolen Children","The Sentinel","The Return of Casanova","Leolo","Luna Park","Of Mice and Men","An Independent Life","Simple Men","The Long Day Closes","The Player","Twin Peaks: Fire Walk with Me","Farewell My Concubine","Body Snatchers","Broken Highway","Dyuba-Dyuba","Falling Down","Fiorile","Frauds","Friends","The Puppetmaster","Faraway, So Close!","King of the Hill","The Man by the Shore","La scorta","Libera me","Louis: The Child King","My Favorite Season","Magnificat","Mazeppa","Much Ado About Nothing","Naked","Raining Stones","Splitting Heirs","The Piano","Barnabo of the Mountains","Caro Diario","A Confucian Confusion","Exotica","Dead Tired","To Live","Kurochka Ryaba","The Queen of the Night","Queen Margot","The Whores","The Violin Player","The Patriots","Mrs. Parker and the Vicious Circle","The Rice People","Burnt by the Sun","Pulp Fiction","Swaham","The Browning Version","The Hudsucker Proxy","Three Colours: Red","An Unforgettable Summer","A Pure Formality","Through the Olive Trees","Angels and Insects","Between the Devil and the Deep Blue Sea","Beyond Rangoon","Carrington","Dead Man","Ed Wood","Good Men, Good Women","Stories from the Kronen","Jefferson in Paris","Kids","Troubling Love","The City of Lost Children","La haine","Land and Freedom","Don\u0026#x27;t Forget You\u0026#x27;re Going to Die","The Convent","The Snails\u0026#x27; Senator","Sharaku","The Madness of King George","The Neon Bible","Ulysses\u0026#x27; Gaze","Underground","Waati","Shanghai Triad","Breaking the Waves","My Sex Life... Or How I Got Into an Argument","Crash","Fargo","Goodbye South, Goodbye","Kansas City","Drifting Clouds","The Second Time","The Eighth Day","Thieves","Po di Sangui","Ridicule","Secrets \u0026amp; Lies","Stealing Beauty","The Sunchaser","Temptress Moon","The Quiet Room","The Van","Earth","Three Lives and Only One Death","Too Late","A Self-Made Hero","Assassin(s)","Funny Games","Happy Together","The Prince of Homburg","Kini and Adams","L.A. Confidential","The Banned Woman","The Truce","Nil by Mouth","She\u0026#x27;s So Lovely","Taste of Cherry","The Brave","The End of Violence","The Ice Storm","The Serpent\u0026#x27;s Kiss","The Sweet Hereafter","The Well","The Eel","Welcome to Sarajevo","Western","Aprile","Those Who Love Me Can Take the Train","Claire Dolan","Foolish Heart","Dance Me to My Song","Fear and Loathing in Las Vegas","The Celebration","Flowers of Shanghai","Henry Fool","The Idiots","Illuminata","Khrustalyov, My Car!","The School of Flesh","Class Trip","La vendedora de rosas","The Dreamlife of Angels","Life Is Beautiful","Eternity and a Day","My Name Is Joe","The General","The Hole","Velvet Goldmine","8½ Women","The Letter","Cradle Will Rock","No One Writes to the Colonel","Felicia\u0026#x27;s Journey","Tales of Kish","Ghost Dog: The Way of the Samurai","Kadosh","Kikujiro","Humanity","The Nanny","Time Regained","Limbo","Love Will Tear Us Apart","Moloch","Our Happy Lives","Pola X","Rosetta","The Emperor and the Assassin","The Straight Story","All About My Mother","Wonderland","Bread and Roses","Chunhyang","Code Unknown","Dancer in the Dark","Esther Kahn","Turbulence","Eureka","Fast Food Fast Women","Taboo","Devils on the Doorstep","Harry, He\u0026#x27;s Here to Help","In the Mood for Love","Kippur","The Wedding","Sentimental Destinies","Nurse Betty","O Brother, Where Art Thou?","Songs from the Second Floor","Blackboards","The Golden Bowl","The Yards","Faithless","Yi Yi","Warm Water Under a Red Bridge","Desert Moon","Distance","In Praise of Love","The Profession of Arms","The Officers\u0026#x27; Ward","The Piano Teacher","Replay","The Son\u0026#x27;s Room","Millenium Mambo","Moulin Rouge!","Mulholland Dr.","What Time Is It There?","No Man\u0026#x27;s Land","Pau and His Brother","Roberto Succo","Kandahar","Shrek","Taurus","The Man Who Wasn\u0026#x27;t There","The Pledge","Va savoir","I\u0026#x27;m Going Home","24 Hour Party People","About Schmidt","All or Nothing","Bowling for Columbine","Chihwaseon","Demonlover","Irreversible","Kedma","The Adversary","My Mother\u0026#x27;s Smile","The Son","Marie-Jo and Her Two Lovers","The Man Without a Past","The Uncertainty Principle","Punch-Drunk Love","Unknown Pleasures","Russian Ark","Spider","Sweet Sixteen","Ten","The Pianist","Divine Intervention","Bright Future","Carandiru","That Day","Dogville","Elephant","Incantato","Little Lili","Les côtelettes","The Barbarian Invasions","Strayed","Mystic River","Father and Son","At Five in the Afternoon","Purple Butterfly","Shara","Swimming Pool","The Brown Bunny","The Tulse Luper Suitcases, Part 1: The Moab Story","Tiresia","Distant","2046","Clean","Look at Me","Nobody Knows","The Motorcycle Diaries","The Edukators","Exils","Fahrenheit 9/11","Ghost in the Shell 2: Innocence","Woman Is the Future of Man","The Holy Girl","The Consequences of Love","Mondovino","Oldboy","Shrek 2","Tropical Malady","The Ladykillers","The Life and Death of Peter Sellers","Life Is a Miracle","A History of Violence","Bashing","Battle in Heaven","Broken Flowers","Caché","Don\u0026#x27;t Come Knocking","Election","Free Zone","Tale of Cinema","Kilomètre Zéro","The Child","Last Days","Lemming","Manderlay","To Paint or Make Love","Once You\u0026#x27;re Born You Can No Longer Hide","Shanghai Dreams","Sin City","The Three Burials of Melquiades Estrada","Three Times","Where the Truth Lies","Babel","Chronicle of an Escape","Pan\u0026#x27;s Labyrinth","Fast Food Nation","Flanders","Climates","The Caiman","Days of Glory","Colossal Youth","The Family Friend","The Law of the Weakest","Lights in the Dusk","Marie Antoinette","When I Was a Singer","Red Road","Charlie Says","Southland Tales","Summer Palace","The Wind That Shakes the Barley","Volver","4 Months, 3 Weeks and 2 Days","Aleksandra","The Edge of Heaven","Death Proof","Import Export","The Banishment","The Diving Bell and the Butterfly","Love Songs","The Mourning Forest","My Blueberry Nights","No Country for Old Men","Paranoid Park","Persepolis","Promise Me This","Secret Sunshine","Breath","Silent Light","Tehilim","The Man from London","The Last Mistress","We Own the Night","Zodiac","Adoration","Blindness","Che","Delta","The Class","24 City","Gomorrah","Il Divo","Changeling","Frontier of Dawn","The Headless Woman","The Silence of Lorna","Lion\u0026#x27;s Den","Linha de Passe","My Magic","Palermo Shooting","Service","Synecdoche, New York","Two Lovers","A Christmas Tale","Waltz with Bashir","Three Monkeys","Antichrist","Thirst","Bright Star","Spring Fever","The White Ribbon","Enter the Void","Fish Tank","Inglourious Basterds","Kinatay","Wild Grass","Looking for Eric","Broken Embraces","Map of the Sounds of Tokyo","Taking Woodstock","The Time That Remains","A Prophet","Vengeance","Vincere","Face","In the Beginning","Another Year","Biutiful","Certified Copy","Of Gods and Men","Fair Game","Outside the Law","La nostra vita","The Princess of Montpensier","Uncle Boonmee Who Can Recall His Past Lives","Outrage","Poetry","Chongqing Blues","Route Irish","My Joy","Tender Son: The Frankenstein Project","The Housemaid","Tournée","A Screaming Man","Burnt by the Sun 2","Once Upon a Time in Anatolia","Drive","We Have a Pope","Hanezu no tsuki","Footnote","Hara-Kiri: Death of a Samurai","House of Tolerance","The Skin I Live In","The Source","The Kid with a Bike","Le Havre","Melancholia","Michael","Pater","Polisse","Sleeping Beauty","The Artist","The Tree of Life","This Must Be the Place","We Need to Talk About Kevin","Amour","After the Battle","Cosmopolis","In Another Country","Rust and Bone","The Taste of Money","Beyond the Hills","Holy Motors","The Hunt","Killing Them Softly","Lawless","Like Someone in Love","Moonrise Kingdom","Mud","On the Road","Paradise: Love","Post Tenebras Lux","Reality","The Angels\u0026#x27; Share","The Paperboy","In the Fog","You Ain\u0026#x27;t Seen Nothin\u0026#x27; Yet","Behind the Candelabra","Borgman","Grigris","Heli","Inside Llewyn Davis","Young \u0026amp; Beautiful","Jimmy P: Psychotherapy of a Plains Indian","The Great Beauty","Blue Is the Warmest Color","Venus in Fur","The Past","Age of Uprising: The Legend of Michael Kohlhaas","Nebraska","Only God Forgives","Only Lovers Left Alive","Like Father, Like Son","The Immigrant","A Touch of Sin","A Castle in Italy","Shield of Straw","Goodbye to Language","The Captive","Two Days, One Night","Foxcatcher","Still the Water","Jimmy\u0026#x27;s Hall","The Wonders","Leviathan","Maps to the Stars","Mommy","Mr. Turner","Wild Tales","Saint Laurent","Clouds of Sils Maria","The Homesman","The Search","Timbuktu","Winter Sleep","Carol","Chronic","Dheepan","Tale of Tales","The Measure of a Man","Louder Than Bombs","Macbeth","Marguerite \u0026amp; Julien","Mia madre","Mon Roi","The Assassin","Son of Saul","Mountains May Depart","Sicario","The Lobster","The Sea of Trees","Our Little Sister","Valley of Love","Youth","American Honey","Aquarius","Graduation","Elle","The Salesman","I, Daniel Blake","Julieta","It\u0026#x27;s Only the End of the World","The Unknown Girl","Loving","Slack Bay","Ma\u0026#x27; Rosa","The Handmaiden","From the Land of the Moon","Paterson","Personal Shopper","Staying Vertical","Sieranevada","The Last Face","The Neon Demon","Toni Erdmann","BPM (Beats Per Minute)","In the Fade","The Day After","Good Time","Happy End","Radiance","Jupiter\u0026#x27;s Moon","A Gentle Creature","L\u0026#x27;amant double","Redoubtable","Loveless","Okja","Rodin","The Beguiled","The Killing of a Sacred Deer","The Meyerowitz Stories (New and Selected)","The Square","Wonderstruck","You Were Never Really Here","3 Faces","The Wild Pear Tree","Ayka","BlacKkKlansman","Burning","Capernaum","Dogman","At War","Ash Is Purest White","Happy as Lazzaro","The Image Book","Girls of the Sun","LETO","Shoplifters","Asako I \u0026amp; II","Sorry Angel","Everybody Knows","Knife + Heart","Under the Silver Lake","Yomeddine","Cold War","A Hidden Life","Atlantics","Bacurau","Pain and Glory","Frankie","Parasite","The Traitor","It Must Be Heaven","The Whistlers","Young Ahmed","Les Misérables","Little Joe","Matthias \u0026amp; Maxime","Mektoub, My Love: Intermezzo","The Wild Goose Lake","Once Upon a Time in... Hollywood","Portrait of a Lady on Fire","Oh Mercy!","Sibyl","Sorry We Missed You","The Dead Don\u0026#x27;t Die","DNA","True Mothers","Peninsula","Des hommes","Another Round","Memories of My Father","Summer of 85","Heaven: To the Land of Happiness","Honki no shirushi: Gekijôban","Last Words","Lovers Rock","Mangrove","In the Dusk","The Story of My Wife","Annette","Benedetta","Bergman Island","Drive My Car","Flag Day","France","A Hero","Ahed\u0026#x27;s Knee","Casablanca Beats","Compartment Number 6","The Divide","The Restless","Paris, 13th District","Lingui","Memoria","Nitram","Petrov\u0026#x27;s Flu","Red Rocket","The French Dispatch","Titane","Everything Went Fine","Three Floors","The Worst Person in the World","Armageddon Time","Broker","Close","Crimes of the Future","EO","Brother and Sister","Decision to Leave","Holy Spider","The Eight Mountains","Leila\u0026#x27;s Brothers","Les Amandiers","Nostalgia","Pacifiction","R.M.N.","Showing Up","Stars at Noon","Tori and Lokita","Triangle of Sadness","Mother and Son","Cairo Conspiracy","Tchaikovsky\u0026#x27;s Wife","Anatomy of a Fall","Asteroid City","Banel \u0026amp; Adama","Asphalt City","Club Zero","Firebrand","A Brighter Tomorrow","Monster","Fallen Leaves","About Dry Grasses","Last Summer","La Chimera","The Taste of Things","Homecoming","Four Daughters","May December","Perfect Days","Youth (Spring)","Kidnapped","The Old Oak","The Zone of Interest","All We Imagine as Light","Anora","Bird","Wild Diamond","Emilia Perez","Caught by the Tides","Grand Tour","Kinds of Kindness","Beating Hearts","The Most Precious of Cargoes","Limonov: The Ballad","Marcello Mio","Megalopolis","Motel Destino","Oh Canada","Parthenope","The Girl with the Needle","The Apprentice","The Seed of the Sacred Fig","The Shrouds","The Substance","Three Kilometres to the End of the World","Sentimental Value","Alpha","Die My Love","Case 137","Eagles of the Republic","Eddington","Fuori","Young Mothers","Resurrection","The Little Sister","Nouvelle Vague","The Secret Agent","Renoir","Romería","Sirât","Sound of Falling","The History of Sound","The Mastermind","The Phoenician Scheme","Two Prosecutors","It Was Just an Accident","Woman and Child","Bitter Christmas","Coward","The Dreamed Adventure","The Beloved","Fjord","Another Day","Gentle Monster","Sheep in the Box","The Birthday Party","Parallel Tales","Hope","The Unknown","La bola negra","A Woman\u0026#x27;s Life","Minotaur","Moulin","Nagi Notes","A Man of His Time","Paper Tiger","All of a Sudden","The Man I Love","Fatherland"]}},{"tag":{"v":["\u003ctd headers=\"director\" class=\"gt_row gt_left\"\u003e"]},"html":{"v":["Muhammad Karim","Paul Calinescu","George Cukor","Charles Vidor","Lev Arnshtam","Alf Sjöberg","Alberto Lattuada","Aleksandr Ptushko","René Clément","Jean Cocteau, René Clément","Jean Delannoy","Mario Soldati","Miguel M. Delgado","Robert Cormack, Clyde Geronimi, Jack Kinney","Emilio Fernández","Frantisek Cáp","Chetan Anand","Otakar Vávra","Alfred Hitchcock","Louis Daquin","Irving Rapper","Roberto Rossellini","Basil Dearden","Billy Wilder","Bernard Knowles","Compton Bennett","Bárbara Virgínia","Alessandro Blasetti","Christian-Jaque","Fridrikh Ermler","H. Bruce Humberstone","Sergei Yutkevich","Jacques Becker","Elia Kazan","Edward Dmytryk","Ben Sharpsteen","Sam Wood","Benito Perojo","Mario Camerini","Mario Soffici","Henri Decoin","Jean Mauran","Anthony Kimmins","Nicole Védrès","Curtis Bernhardt","Ingmar Bergman","Camillo Mastrocinque","Márton Keleti","Arthur Ripley","Alfred E. Green","Lewis Milestone","Arnold Sjöstrand","Lemuel Ayers, Roy Del Ruth, Robert Lewis","Fred Zinnemann","Luis César Amadori","Michael Gordon","Helmut Käutner","Josef von Báky","Kurt Maetzig","Hans Bertram","Ahmad Kamel Mursi","Walter Kolm-Veltée","Hampe Faustman","Joseph L. Mankiewicz","Jean Pichonnier, Paul Pichonnier","Michelangelo Antonioni","Alfred L. Werker","Salah Abouseif","France Stiglic","Claude Autant-Lara","André Cayatte, Henri-Georges Clouzot, Jean Dréville","Giuseppe De Santis","João G. Martin","David Lean","Thorold Dickinson","Robert Wise","Carol Reed","Irving Pichel","George Stevens","José Antonio Nieves Conde","Mark Robson","Alberto Cavalcanti, Adolfo Celi, Tom Payne","Harald Braun","Paul Martin","Leopold Lindtberg","Tito Davison","Hervé Bromberger","Pietro Germi","Curzio Malaparte","Marcel Carné","Yuli Raizman","Carlos Hugo Christensen","Daniel Tinayre","Luis Escobar","Ramón Torrado","Martin Fric","Lucas Demare","Luis Buñuel","Preston Sturges","León Klimovsky","Vittorio De Sica","Grigoriy Roshal","Eduardo De Filippo","Sergey Gerasimov, Eduard Volk","Jerzy Zarzycki","Nikos Tsiforos","Anthony Asquith","Michael Powell, Emeric Pressburger","Shantaram Rajaram Vankudre","Vincente Minnelli","Kôzô Saeki","Zoltan Korda","Rolf Hansen","Wolfgang Liebeneiner","William Wyler","Renato Castellani","Harold French, Pat Jackson, Anthony Pelissier","Kôzaburô Yoshimura","Mario Monicelli, Steno","Arne Mattsson","Youssef Chahine","Julio Bracho","Ahmed Badrakhan","Henri Storck","José María Forqué, Pedro Lazaga","Noboru Nakamura","Frixos Iliadis","André Cayatte","Arne Skouen","Daniel Mangrané, Carlos Serrano de Osma","Gian Carlo Menotti","Orson Welles","Adolfo Celi","André Michel","Erich Engel","Raj Kapoor","Luis García Berlanga","André Cauvin","Walter Lang","Daniel Mann","Teinosuke Kinugasa","Ladislao Vajda","Edgar Neville","Kaneto Shindô","Minoru Shibuya","Jean Dréville","Charles Frank","Gilbert Prouteau","Roberto Gavaldón","Henri-Georges Clouzot","Jacques Tati","Charles Walters","Víctor Urruchúa","Gian Gaspare Napolitano","Vladimir Pogacic","Lima Barreto","Clyde Geronimi, Wilfred Jackson, Hamilton Luske","Tulio Demicheli","George More O\u0026#x27;Ferrall","John Ford","Erik Blomberg","Robert D. Webb","Ettore Giannini","Carlo Lizzani","Juan Antonio Bardem","Arne Sucksdorff","Bimal Roy","Miguel Morayta","Zygmunt Sulistrowski","Richard Thorpe","Kinuyo Tanaka","Vladimír Vlcek","Michael Cacoyannis","Robert Siodmak","George Seaton","Augusto Genina","Cyril Frankel","Gerbert Rappaport","Kishore Sahu","Carmen Toscano, Salvador Toscano","Tadashi Imai","Alberto Cavalcanti","Ezra Mir","Aleksander Ford","Georges Rouquier, Ricardo Muñoz Suay","José Bohr","Viktor Ivchenko, Isaak Shmaruk","Philip Leacock","James Algar","José Luis Sáenz de Heredia","John Sturges","Iosif Kheifits","Prakash Arora","Otto Preminger","Kenji Mizoguchi","Enrico Gras, Giorgio Moser, Leonardo Bonzi","Walter Reisch","Jules Dassin","Sergey Vasilev","Kamal El-Shaikh","Dino Risi","Charles Chauvel","Károly Makk","Delbert Mann","Seiji Hisamatsu","Benito Alazraki","Lev Arnshtam, Leonid Lavrovsky","Jean Manzon, René Persin","Keigo Kimura","Haralambie Boros","Jerzy Kawalerowicz","Václav Krska","Mauro Bolognini","Slavko Vorkapich","Akira Kurosawa","Zoltán Fábri","Jacques-Yves Cousteau, Louis Malle","Kôji Shima","Mark Donskoy","Rik Kuypers, Ivo Michiels, Roland Verhavert","Karl Hartl","Satyajit Ray","Aleksey Maslyukov, Mechislava Mayevskaya","Hans Nieter","Salah Abouseif, Ahmad El-Sabawi, Amin Yousseff Ghurab","Shantaram Athavale","Ernesto Remani","Alfredo B. Crevenna","Nunnally Johnson","Ronald Neame","Boyan Danovski","Henry Jacques","Lee Robinson, Marcello Pagliero","J. Lee Thompson","Kurt Jung-Alsen","Grigoriy Kozintsev","Matti Kassila","Stanley Donen","Rajbans Khanna","Georges Nasser","Andrzej Wajda","Leopoldo Torre Nilsson","Victor Iliu","Federico Fellini","Erik Balling","Lester James Peries","Wolfgang Staudte","Per Høst, Anders Pentha","Sadao Imamura","Ernst Marischka","Grigoriy Chukhray","Robert Bresson","Michael Anderson","Zahari Zhandov","Milos Makovec","Kurt Hoffmann","Jacques Baratier","François Villiers","Bruno Gebel","Mikhail Kalatozov","Khwaja Ahmad Abbas, Vasili Pronin","Richard Brooks","Martin Ritt","János Herskó","Bernard Taisant","Shirô Toyoda","Zbynek Brynych","Margot Benacerraf","Richard Fleischer","Rolf Thiele","Bert Haanstra","Göran Gentele","Franz Peter Wirth","Alain Resnais","Kurt Meisel","Ismael Rodríguez","Narendra Suri","François Truffaut","Michael Powell","Andreas Labrinos","Marcel Camus","Lev Kulidzhanov","João Mendes","Jack Clayton","Jirí Trnka","Konrad Wolf","Shen Tien","Vojtech Jasný","Veljko Bulajic","Roberto Farias","Erik Løchen","Kon Ichikawa","Zdenek Podskalský","François Reichenbach","Francis Lauric","Carlos Saura","Peter Brook","Nicholas Ray","Rangel Vulchanov","Astrid Henning-Jensen","Emile Degelin","Jack Cardiff","Han Hsiang Li","Aurel Miheles, Gheorghe Naghi","Andrzej Munk","Daniel Petrie","Anatole Litvak","Zdravko Velimirovic","Mihai Iacob","René Múgica","Fons Rademakers","Peter Frye","Valerio Zurlini","Pierre-Dominique Gaisseau","Vasili Pronin","Dinos Dimopoulos","Stanislav Barabas","Gaston De Gerlache","Yuliya Solntseva","Irvin Kershner","Guy Green","Nils-Reinhardt Christensen","Henri Colpi","Tony Richardson","John Frankenheimer","Abdelaziz Ramdani","Alina Gross, Yoram Gross","Agnès Varda","Kiriô Urayama","Herbert Vesely","Stanislaw Jedryka","Aleksandar Petrovic","Bent Christensen","Pragnasoma Hettiarachi","Alfred Weidenmann","Yves Allégret","Raymond Rouleau","Jacques Séverac","Yves Ciampi","Sidney Lumet","Paolo Cavara, Gualtiero Jacopetti, Franco Prosperi","Oldrich Lipský","Anselmo Duarte","Ducho Mundrov","Ion Popescu-Gopo","Hugo Niebeling","Marcel Bluwal","Francisco Regueiro","Armand Gatti","Ermanno Olmi","Luchino Visconti","Wojciech Has","Tamás Fejér","Marco Ferreri","Robert Darène","Jean-Gabriel Albicocco","Nikos Papatakis","Manuel Antin","Samson Samsonov","Takis Kanellopoulos","Michel Brault, Pierre Perrault","Masaki Kobayashi","Lindsay Anderson","Robert Mulligan","Nikola Korabov","Robert Aldrich","Henri Verneuil","Glauber Rocha","Michael Pfleghar","Vasilis Georgiadis","Jaromil Jires","Bo Widerberg","Tamaz Meliava, Eldar Shengelaia","Manuel Summers","Jacques Demy","Moni Bhattacharjee","Larry Peerce","László Ranódy","Andrzej Munk, Witold Lesiewicz","Fernando Ayala","Georgiy Daneliya","Hiroshi Teshigahara","Bernhard Wicki","George Roy Hill","Nelson Pereira dos Santos","Mai Zetterling","Giorgio Mangiamele","Henry Barakat","Tamás Banovich","Albert Lamorisse","Zako Heskiya","Francesco Rosi","Nikita Kurikhin, Leonid Menaker","Pierre Schoendoerffer","Walter Hugo Khouri","Ján Kadár, Elmar Klos","Liviu Ciulei","Kostas Manoussakis","Luis Alcoriza","Sidney J. Furie","Richard Lester","Pierre Étaix","Roberto Santos","Lewis Gilbert","Frunze Dovlatyan","Mario Camus","Volker Schlöndorff","Ulrich Schamoni","Mario Monicelli","Joseph Losey","Karel Reisz","Mircea Muresan","Henning Carlsen","Jacques Rivette","Miklós Jancsó","Pier Paolo Pasolini","Claude Lelouch","Elio Petri","Gabriel Axel","Antonín Mása","Alain Jessua","Mikhail Shapiro","Luigi Comencini","Jean-Louis Roy","Mohammed Lakhdar-Hamina","Nadine Trintignant","Carlos Velo","Uri Zohar","Ferenc Kósa","Antonio Eceiza","Joseph Strick","Francis Ford Coppola","Dominique Delouche","Aleksandr Zarkhi","Albert Finney","Rudolf Noelte","Sándor Sára","Salvatore Samperi","Clive Donner","Milos Forman","Marcello Fondato","Michael Sarne","Michel Cournot","Bahrudin \u0026#x27;Bato\u0026#x27; Cengic","Jan Nemec","Jirí Menzel","Menahem Golan","Peter Collinson","Frank Perry","Witold Leszczynski","Louis Malle","George Kaczender","Dennis Hopper","Jaime Camino","Evald Schorm","Raffaele Andreassi","Giuliano Montaldo","Éric Rohmer","Jens Ravn","Gilberto Tofano","Giuseppe Patroni Griffi","Herbert J. Biberman","Costa-Gavras","Robert Ellis Miller","Ettore Scola","Kjell Grede","Dan Wolman","Raoul Coutard","Franco Brusati","Édouard Luntz","John Boorman","Claude Sautet","Robert Altman","István Gaál","Peter Lilienthal","Vera Chytilová","Stuart Hagmann","Abdellatif Ben Ammar","Michel Drach","Nicolae Breban","Paul Anczykowski","Aleksandr Alov, Vladimir Naumov","Jack Nicholson","Nino Quevedo","Dalton Trumbo","Alberto Bevilacqua","Gérard Brach","Jean-Paul Rappeneau","Silvio Narizzano","Ted Kotcheff","Nino Manfredi","Arnaldo Jabor","Michel Deville","Jerry Schatzberg","Nicolas Roeg","Kô Nakahira","Krzysztof Zanussi","Eric Till","Moshé Mizrahi","Masahiro Shinoda","Philippe de Broca","Peter Fleischmann","Sydney Pollack","Jerzy Skolimowski","Gilles Carle","Michel Soutter","Serge Korber","Harry Kümel","Lina Wertmüller","Maurice Pialat","Kazimierz Kutz","Juraj Herz","Andrei Tarkovsky","Peter Medak","Buzz Kulik","Johannes Schaaf","António de Macedo","André Delvaux","Luigi Zampa","James William Guercio","David Greene","Arthur Barron","Claude Goretta","Jean Eustache","Antoni Ribas","René Laloux","Jacques Brel","Ferenc Kardos","Paul Newman","Alan Bridges","Carmelo Bene","Ilya Averbakh","Rainer Werner Fassbinder","Arturo Ripstein","M.S. Sathyu","André Brassard","Marian Handwerker","Hugo Santiago","Ken Russell","Liliana Cavani","Binka Zhelyazkova","Heiny Srour","José Ramón Larraz","Hal Ashby","Robert Taylor","Steven Spielberg","Martin Scorsese","Liliane de Kermadec","Robin Davis","Shûji Terayama","Walerian Borowczyk","Sergey Bondarchuk","Werner Herzog","Bob Fosse","Michel Brault","Egon Günther","Jack Gold","Jos Stelling","King Hu","Adriano Celentano, Miky Del Prete","Miguel Littin","Jean Rouch","Alan Parker","Gyula Maár","Wim Wenders","François Bel, Gérard Vienne","Roman Polanski","Paul Mazursky","Shyam Benegal","Ricardo Franco","Daniel Schmid","Gérard Blain","Jan Troell","Anthony Simmons","István Szabó","Michael Schultz","Theodoros Angelopoulos","Jean Beaudin","Vlatko Gilic","René Féret","Marguerite Duras","Jean Pierre Lefebvre","Paolo Taviani, Vittorio Taviani","Nikolay Gubenko","Ridley Scott","Yves Boisset","Nagisa Ôshima","Rajko Grlic","Peter Handke","Nanni Moretti","Emil Loteanu","Ariane Mnouchkine","Fred Schepisi","Claude Chabrol","Anja Breien","Terrence Malick","Jacques Doillon","André Téchiné","Gillian Armstrong","Lordan Zafranovic","Andrey Konchalovskiy","Tomás Gutiérrez Alea","Alain Corneau","James Bridges","James Ivory","Bruce Beresford","Carlos Diegues","Mrinal Sen","Lino Brocka","Bernhard Sinkel","Jaime Chávarri","Márta Mészáros","Goran Paskaljevic","Marco Bellocchio","Jean-Luc Godard","Samuel Fuller","Walter Hill","Picha","Bertrand Tavernier","Bertrand Blier","Hugh Hudson","Thomas Brasch","Almantas Grikevicius","Michael Cimino","Bernardo Bertolucci","Alain Tanner","Ken Loach","Dusan Makavejev","Juliet Berto, Jean-Henri Roger","Andrzej Zulawski","Pirjo Honkasalo, Pekka Lehto","Michael Mann","Paulo Rocha","Robert Kramer","Fan Cen","Humberto Solás","Gérard Guérin","Peter Del Monte","Susan Seidelman","Werner Schroeter","Serif Gören, Yilmaz Güney","Víctor Erice","Ruy Guerra","Patrice Chéreau","Jean Becker","Jean-Jacques Beineix","Yilmaz Güney","Terry Jones","Shôhei Imamura","Peter Weir","Eldar Ryazanov","Zsolt Kézdi-Kovács","Marek Kanievska","Pat O\u0026#x27;Connor","Lana Gogoberidze","Roger Donaldson","Lars von Trier","John Huston","Vincent Ward","Ray Lawrence","Francis Reusser","Hector Babenco","Luis Puenzo","Peter Bogdanovich","Paul Schrader","Emir Kusturica","Clint Eastwood","Jim Jarmusch","Neil Jordan","Franco Zeffirelli","Raúl de la Torre","Margarethe von Trotta","Roland Joffé","Alain Cavalier","Robert Altman, Bruce Beresford, Bill Bryden, Jean-Luc Godard, Darek Jarman, Franc Roddam, Nicolas Roeg, Ken Russell, Charles Sturridge, Julien Temple","Barbet Schroeder","Jean-Pierre Denis","Nikita Mikhalkov","Tengiz Abuladze","Stephen Frears","Rentarô Mikuni","Peter Greenaway","Carlos Diegues, Tereza Gonzalez","Diane Kurys","Souleymane Cissé","Chris Menges","Yoshishige Yoshida","Claire Denis","Kaige Chen","Krzysztof Kieslowski","Francis Girod","Vicente Aranda","Gary Sinise","Manoel de Oliveira","James Dearden","Bille August","Fernando E. Solanas","Claire Devers","Spike Lee","Agustí Villaronga","Denys Arcand","Carl-Gustav Nykvist","Patrice Leconte","Giuseppe Tornatore","Percy Adlon","Steven Soderbergh","Jane Campion","Yimou Zhang, Fengliang Yang","Raymond Depardon","Axel Corti","Gleb Panfilov","Ryszard Bugajski","Víctor Gaviria","Kôhei Oguri","Pavel Lungin","Idrissa Ouedraogo","Karel Kachyna","David Lynch","Bill Duke","Rustam Khamdamov","Karen Shakhnazarov","Joel Coen, Ethan Coen","Pupi Avati","Irwin Winkler","David Mamet","Maroun Bagdadi","Daniele Luchetti","Patrick Bouchitey","Mehdi Charef","Paul Verhoeven","Alison Maclean","Raúl Ruiz","Djibril Diop Mambéty","Gianni Amelio","Arnaud Desplechin","Edouard Niermans","Jean-Claude Lauzon","Vitali Kanevsky","Hal Hartley","Terence Davies","Abel Ferrara","Laurie McInnes","Aleksandr Khvan","Joel Schumacher","Stephan Elliott","Elaine Proctor","Hsiao-Hsien Hou","Raoul Peck","Ricky Tognazzi","Roger Planchon","Bartabas","Kenneth Branagh","Mike Leigh","Robert Young","Mario Brenta","Edward Yang","Atom Egoyan","Michel Blanc","Yimou Zhang","Aurelio Grimaldi","Charles Van Damme","Eric Rochant","Alan Rudolph","Rithy Panh","Quentin Tarantino","Shaji N. Karun","Mike Figgis","Lucian Pintilie","Abbas Kiarostami","Philip Haas","Marion Hänsel","Christopher Hampton","Tim Burton","Montxo Armendáriz","Larry Clark","Mario Martone","Marc Caro, Jean-Pierre Jeunet","Mathieu Kassovitz","Xavier Beauvois","Mircea Daneliuc","Nicholas Hytner","David Cronenberg","Aki Kaurismäki","Mimmo Calopresti","Jaco Van Dormael","Flora Gomes","Rolf de Heer","Julio Medem","Raoul Ruiz","Jacques Audiard","Michael Haneke","Kar-Wai Wong","Curtis Hanson","Philippe Harel","Gary Oldman","Nick Cassavetes","Johnny Depp","Ang Lee","Philippe Rousselot","Samantha Lang","Michael Winterbottom","Manuel Poirier","Lodge Kerrigan","Terry Gilliam","Thomas Vinterberg","John Turturro","Aleksey German","Benoît Jacquot","Claude Miller","Erick Zonca","Roberto Benigni","Tsai Ming-liang","Todd Haynes","Tim Robbins","Abolfazl Jalili, Mohsen Makhmalbaf, Nasser Taghvai","Amos Gitai","Takeshi Kitano","Bruno Dumont","John Sayles","Nelson Lik-wai Yu","Aleksandr Sokurov","Jacques Maillot","Leos Carax","Jean-Pierre Dardenne, Luc Dardenne","Pedro Almodóvar","Im Kwon-taek","Shinji Aoyama","Amos Kollek","Wen Jiang","Dominik Moll","Olivier Assayas","Neil LaBute","Roy Andersson","Samira Makhmalbaf","James Gray","Liv Ullmann","Kore-eda Hirokazu","François Dupeyron","Catherine Corsini","Baz Luhrmann","Danis Tanovic","Marc Recha","Cédric Kahn","Mohsen Makhmalbaf","Andrew Adamson, Vicky Jenson","Joel Coen","Sean Penn","Alexander Payne","Michael Moore","Gaspar Noé","Nicole Garcia","Robert Guédiguian","Paul Thomas Anderson","Zhangke Jia","Elia Suleiman","Kiyoshi Kurosawa","Gus Van Sant","Ye Lou","Naomi Kawase","François Ozon","Vincent Gallo","Bertrand Bonello","Nuri Bilge Ceylan","Agnès Jaoui","Walter Salles","Hans Weingartner","Tony Gatlif","Naoko Kusumi, Mizuho Nishikubo, Mamoru Oshii","Hong Sang-soo","Lucrecia Martel","Paolo Sorrentino","Jonathan Nossiter","Park Chan-wook","Andrew Adamson, Kelly Asbury, Conrad Vernon","Apichatpong Weerasethakul","Ethan Coen, Joel Coen","Stephen Hopkins","Masahiro Kobayashi","Carlos Reygadas","Johnnie To","Hiner Saleem","Arnaud Larrieu, Jean-Marie Larrieu","Marco Tullio Giordana","Xiaoshuai Wang","Frank Miller, Quentin Tarantino, Robert Rodriguez","Tommy Lee Jones","Alejandro G. Iñárritu","Israel Adrián Caetano","Guillermo del Toro","Richard Linklater","Rachid Bouchareb","Pedro Costa","Lucas Belvaux","Sofia Coppola","Xavier Giannoli","Andrea Arnold","Richard Kelly","Cristian Mungiu","Fatih Akin","Ulrich Seidl","Andrey Zvyagintsev","Julian Schnabel","Christophe Honoré","Vincent Paronnaud, Marjane Satrapi","Lee Chang-dong","Kim Ki-duk","Raphaël Nadjari","Béla Tarr, Ágnes Hranitzky","Catherine Breillat","David Fincher","Fernando Meirelles","Kornél Mundruczó","Laurent Cantet","Matteo Garrone","Philippe Garrel","Pablo Trapero","Walter Salles, Daniela Thomas","Eric Khoo","Brillante Mendoza","Charlie Kaufman","Ari Folman","Isabel Coixet","Doug Liman","Sergey Loznitsa","Im Sang-soo","Mathieu Amalric","Mahamat-Saleh Haroun","Nicolas Winding Refn","Joseph Cedar","Takashi Miike","Radu Mihaileanu","Markus Schleinzer","Maïwenn","Julia Leigh","Michel Hazanavicius","Lynne Ramsay","Yousry Nasrallah","Andrew Dominik","John Hillcoat","Abbas Kiarostami, Banafsheh Modaressi","Wes Anderson","Jeff Nichols","Lee Daniels","Alex van Warmerdam","Amat Escalante","Abdellatif Kechiche","Asghar Farhadi","Arnaud des Pallières","Valeria Bruni Tedeschi","Bennett Miller","Alice Rohrwacher","Xavier Dolan","Damián Szifron","Abderrahmane Sissako","Michel Franco","Stéphane Brizé","Joachim Trier","Justin Kurzel","Valérie Donzelli","László Nemes","Denis Villeneuve","Yorgos Lanthimos","Guillaume Nicloux","Kleber Mendonça Filho","Alain Guiraudie","Cristi Puiu","Maren Ade","Robin Campillo","Benny Safdie, Josh Safdie","Bong Joon Ho","Noah Baumbach","Ruben Östlund","Jafar Panahi","Sergei Dvortsevoy","Nadine Labaki","Eva Husson","Kirill Serebrennikov","Ryûsuke Hamaguchi","Yann Gonzalez","David Robert Mitchell","Abu Bakr Shawky","Pawel Pawlikowski","Mati Diop","Juliano Dornelles, Kleber Mendonça Filho","Ira Sachs","Corneliu Porumboiu","Ladj Ly","Jessica Hausner","Yi\u0026#x27;nan Diao","Céline Sciamma","Justine Triet","Yeon Sang-ho","Fernando Trueba","Kôji Fukada","Steve McQueen","Sharunas Bartas","Ildikó Enyedi","Mia Hansen-Løve","Nadav Lapid","Nabil Ayouch","Juho Kuosmanen","Joachim Lafosse","Sean Baker","Julia Ducournau","Lukas Dhont","Ali Abbasi","Felix van Groeningen, Charlotte Vandermeersch","Saeed Roustayi","Albert Serra","Kelly Reichardt","Léonor Serraille","Tarik Saleh","Ramata-Toulaye Sy","Jean-Stéphane Sauvaire","Karim Aïnouz","Anh Hung Tran","Kaouther Ben Hania","Wang Bing","Jonathan Glazer","Payal Kapadia","Agathe Riedinger","Miguel Gomes","Gilles Lellouche","Magnus von Horn","Mohammad Rasoulof","Coralie Fargeat","Emanuel Parvu","Ari Aster","Bi Gan","Hafsia Herzi","Chie Hayakawa","Carla Simón","Oliver Laxe","Mascha Schilinski","Oliver Hermanus","Valeska Grisebach","Rodrigo Sorogoyen","Jeanne Herry","Marie Kreutzer","Léa Mysius","Na Hong-jin","Arthur Harari","Javier Calvo, Javier Ambrossi","Charline Bourgeois-Tacquet","Emmanuel Marre"],"i":[0,1,2,3,4,5,6,7,8,9,10,11,8,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,4,32,33,34,35,6,36,37,38,39,40,10,8,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,40,56,57,58,59,60,61,62,63,64,65,8,66,67,68,34,69,14,32,70,71,72,73,74,75,76,77,78,63,79,80,81,82,83,84,85,5,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,94,105,106,107,47,32,108,109,110,111,112,113,114,115,116,28,117,118,82,119,120,6,121,122,123,124,125,126,127,128,129,39,97,79,130,131,132,133,100,134,33,113,135,5,136,137,138,139,140,141,142,97,119,143,144,145,18,146,11,14,147,148,149,150,151,152,153,154,155,156,157,84,100,158,159,160,127,141,161,162,128,163,164,165,56,166,167,148,67,168,53,140,47,8,169,170,171,172,119,173,174,175,176,177,178,179,180,181,182,183,184,185,120,82,186,187,188,189,31,76,190,166,191,192,193,194,195,128,196,127,197,33,198,199,74,200,201,100,202,56,141,203,204,95,205,206,207,208,172,174,34,157,209,210,211,96,212,213,139,214,87,100,215,148,216,149,217,10,218,219,220,31,221,222,144,223,224,225,226,45,227,141,80,228,18,229,172,230,231,232,233,234,197,45,68,235,236,189,114,237,238,6,187,239,240,180,47,241,242,243,244,245,246,247,248,249,250,203,251,252,253,254,19,255,203,165,212,256,257,87,258,164,259,150,128,45,106,221,260,39,249,261,262,172,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,203,97,280,281,11,282,283,284,140,285,286,78,287,288,96,215,65,250,289,191,68,109,290,45,291,292,293,243,294,32,295,148,296,197,259,297,298,299,300,301,166,302,303,97,304,155,305,306,8,307,308,246,5,215,309,310,311,100,241,312,212,313,314,315,210,291,316,317,318,319,320,321,172,322,97,323,193,324,325,326,327,328,329,221,87,330,331,97,172,332,333,334,281,335,65,239,336,337,338,339,340,341,342,136,343,251,344,241,283,302,310,345,287,346,322,347,348,349,350,351,352,353,354,302,355,356,296,357,358,359,360,361,362,363,364,365,366,367,368,199,369,370,371,372,353,373,277,374,375,376,377,378,379,380,87,381,291,283,382,383,384,385,386,387,373,309,388,389,250,390,391,392,361,393,164,165,394,395,396,183,397,398,114,339,399,400,401,402,403,404,131,405,406,73,287,407,210,408,31,323,409,410,5,240,411,324,87,412,413,414,415,416,417,409,65,418,371,419,420,421,87,422,423,424,425,241,406,251,426,331,367,427,428,429,430,431,312,432,433,163,434,414,435,385,436,437,438,439,440,273,441,442,443,444,295,400,445,446,301,447,448,143,449,371,367,331,450,353,451,452,453,454,414,455,456,362,410,401,457,458,459,460,406,361,240,461,339,229,287,462,463,357,464,120,465,466,467,468,417,240,469,470,471,472,473,474,212,384,394,475,193,476,477,136,478,479,480,481,482,483,371,484,485,486,450,487,488,310,350,489,490,491,492,456,202,439,409,493,494,495,496,497,498,499,500,501,391,472,502,503,417,504,505,506,507,414,508,509,510,511,383,512,513,33,514,515,516,295,517,518,519,508,520,521,522,353,523,504,524,525,526,362,527,351,493,528,529,530,531,408,498,532,422,533,534,499,415,535,536,295,537,478,202,538,539,540,541,380,273,542,431,543,363,544,545,472,546,547,548,424,549,550,551,552,553,554,555,556,557,293,384,65,200,462,558,414,412,559,560,561,464,562,295,493,563,564,212,565,457,566,409,567,568,569,570,546,571,414,472,572,573,543,574,575,564,295,331,576,172,577,578,579,522,580,581,582,583,584,408,585,464,197,586,567,587,353,543,532,588,589,202,560,349,295,569,562,590,591,450,496,592,503,593,410,431,594,240,200,595,406,517,422,596,597,414,598,262,599,600,601,602,603,604,371,552,553,543,605,606,496,607,504,608,214,609,610,464,509,273,611,452,612,613,614,615,616,617,618,619,620,473,240,621,470,622,623,539,624,416,625,626,574,627,628,464,136,629,604,630,631,632,633,634,362,635,636,552,564,65,637,582,464,462,503,202,614,562,638,639,529,424,640,295,262,641,642,604,607,251,643,644,645,522,646,586,647,648,512,353,605,546,649,650,651,652,608,653,654,613,221,596,405,611,564,606,503,576,655,656,618,657,658,552,120,562,659,660,614,494,489,661,662,408,663,664,665,666,593,574,597,549,200,627,546,551,667,491,472,607,353,424,597,586,668,512,669,670,671,600,619,605,672,673,674,202,675,676,391,564,464,677,571,678,679,680,600,509,681,528,682,683,684,648,685,686,666,687,681,295,688,574,689,690,517,691,692,693,694,664,695,696,658,671,621,592,697,382,698,665,699,539,700,642,648,701,620,702,667,703,493,704,705,464,706,503,619,562,487,618,626,707,708,709,710,614,711,712,713,703,714,715,716,666,717,718,719,720,721,688,722,656,723,724,725,726,698,413,353,689,576,727,639,509,339,728,729,730,731,695,641,696,604,732,733,734,735,736,714,692,737,738,739,472,717,688,740,741,742,743,582,744,745,746,564,705,747,748,673,749,597,722,750,751,752,626,753,706,754,589,755,756,757,758,600,533,643,759,760,761,762,763,677,764,765,766,721,689,767,703,768,769,770,470,771,667,772,746,773,604,774,775,776,777,626,778,693,779,499,780,739,576,665,684,758,656,734,781,721,746,472,782,783,784,597,785,702,752,624,623,688,786,679,787,788,767,789,777,790,791,613,715,792,793,391,794,795,768,796,564,797,798,756,799,648,800,801,589,643,802,661,786,803,804,746,738,656,805,806,807,808,712,809,810,576,626,470,811,812,681,693,813,533,756,814,667,815,816,817,613,788,818,819,820,821,822,823,688,717,824,800,626,825,790,656,734,642,826,827,586,828,829,791,815,714,830,831,721,832,833,604,834,835,755,648,826,836,614,349,837,790,838,589,746,839,717,811,840,841,842,843,844,820,845,846,413,693,800,847,752,848,825,830,849,815,850,613,823,851,782,693,852,853,820,781,626,768,566,854,855,661,731,656,856,722,808,619,700,597,666,820,833,857,858,859,860,681,861,862,791,830,863,836,864,865,866,848,867,868,869,870,871,872,873,874,875,876,665,781,877,878,667,790,564,879,815,868,880,823,856,829,656,881,882,883,884,885,746,756,886,887,888,889,817,862,589,890,891,870,892,782,893,894,895,850,896,857,626,824,897,820,898,764,899,900,901,902,858,791,875,856,903,665,904,905,878,906,907,908,834,909,756,910,705,911,912,853,913,870,666,914,869,823,915,916,917,564,918,919,834,734,920,862,656,872,706,857,790,849,895,764,918,273,626,824,921,797,854,789,879,613,811,894,752,886,768,778,922,890,726,618,874,816,904,883,626,923,911,924,925,926,677,862,927,589,858,928,929,861,824,930,823,782,656,931,673,932,933,934,595,870,935,790,936,781,868,789,924,897,822,804,937,938,939,940,941,864,899,878,913,626,942,923,273,705,943,926,944,875,859,734,870,945,566,946,947,847,927,667,836,834,853,948,929,614,756,823,949,858,626,950,900,781,951,752,952,861,830,885,934,953,862,812,954,789,913,955,956,957,958,589,932,746,959,853,960,961,856,836,962,870,895,963,897,729,946,626,824,951,823,941,817,918,872,850,667,830,964,965,846,927,966,967,898,868,968,790,858,911,923,859,934,900,969,596,893,961,970,971,812,935,972,862,973,698,904,974,913,955,853,950,614,975,976,836,977,902,946,978,979,980,981,595,982,983,824,984,969,613,854,985,823,986,987,951,945,988,764,989,734,990,626,667,932,858,991,892,804,992,859,924,993,871,994,994,995,996,822,729,997,977,846,817,946,998,999,1000,838,1001,789,926,874,957,976,1002,940,1003,859,589,956,834,836,1004,781,503,734,872,1005,1006,1007,948,775,1008,897,1009,687,823,971,1010,1011,976,990,940,1012,1013,987,1014,589,836,782,862,908,950,1015,838,1016,812,564,1017,613,626,1018,1019,1002,895,1020,789,853,1021,961,1022,934,976,902,431,1014,664,870,1023,1005,1024,781,1025,1026,956,1003,935,829,1011,1027,775,823,1028,1029,889,963,1030,1031,1032,1033,1034,1009,940,923,972,1007,824,1004,1035,1036,897,1037,1038,836,1039,946,1040,1041,1042,1043,900,959,993,1044,834,977,984,981]}},{"tag":{"v":["\u003ctd headers=\"countries_of_origin\" class=\"gt_row gt_left\"\u003e"]},"html":{"v":["EG","RO","US","SU","SE","IT","FR","MX","CS","IN","GB","PT","AR","MA","HU","DE","DD","AT","BE","IT, FR","YU","FR, IT","BR","GB, US","ES","CH","VE, AR","AR, ES","ES, AR","SU, CN","PL","GR","JP","BE, DE","NO","IT, US","IT, MA, US","DE, FR","US, MX","VE","IT, BR","CH, GB","FI","ES, FR","AT, YU","FR, GB","FR, ES","CL","AL, SU","BG, SU","IL","AU","ES, IT","BR, FR","MX, CU","BG","MA, FR, EG, LB","FR, AU","LB","DK","LK","RO, FR","FR, TN","IN, SU","VE, FR","NL","FR, JP","GB, ES","BR, FR, IT","IT, FR, ES","DD, BG","TW","IT, FR, GB","HK","FR, US","FR, LI","IT, CY","MX, ES","AT, FR","FR, CG","MA, FR","FR, SN","DE, FR, BR","FR, RO","CU, FR","GA, FR","CA","FR, DE","US, IT, FR, DE","IT, ES","ES, FR, IT","ES, CH, US","IT, GB, US","CS, AT","SU, PL","GB, FR","DK, NO, SE","GB, IT","DK, IS, SE","DZ","HU, SU","DK, SE","CS, IT","IL, DE","BR, FR, DE","YU, FR","FR, DZ","CH, FR, IT","CS, BE","TN","SE, US","FR, IT, DE","FR, IT, RO","BE, NL","AU, US, GB","GB, AU","DE, US","BE, FR, DE","BE, FR","CH, FR","FR, CS","FR, BE","GB, LB, FR","FR, MX","TW, HK","FR, DK","NE, FR","CH, DE","IT, YU","GR, FR, DE","CH, FR, DE","FR, CA","FR, IE, IT","IT, CA","GR, CH, US","JP, FR","MX, CU, FR","ES, MX, FR","SU, DE","PL, FR","IT, FR, CA","DE, FR, PL","IT, FR, DE, ES","CU","DE, SE","FR, BR, AR","PH","JP, US","FR, HU","IT, FR, DE","FR, CH, DE, AT","HU, DE, AT","SE, GB","PT, JP","CN","CU, ES","DE, PE","FR, CH","DZ, FR","TR, CH","MX, FR, DE","TR, FR","GB, NZ, JP","IT, SU","AU, US","PH, FR","GB, IE","DE, FR, GB, US","GR, DE, IT, GB","GB, US, NZ","NZ","EG, FR","BR, US","IT, FR, DE, ES, GB","US, JP","YU, HU, AT, DE","SU, CS, DE, PL","US, DE","IN, CH, BE, FR","SE, FR, GB","NL, US, IT","DE, CS","GB, FR, US","IT, FR, CO","US, CA","FR, IT, GB, US","ML, FR, BF, DE","GB, ZW","JP, CH","FR, DE, CM","NL, GB","PT, FR, DE, IT, CH","AR, FR","NZ, AU","GB, CH, DE","AU, GB, US","YU, IT, GB","IT, DE","CA, FR","FR, DE, GB","GB, FR, IT","CN, JP","GB, FR, IT, AT","SU, IT","CO","SU, FR","BF, FR, GB, CH, DE","SU, GB","CN, DE, GB","DK, SE, FR, DE, CH","FR, BE, IT","FR, PL, NO","FR, GR, CH, IT","DE, AT","US, FR","FR, PT","SE, DK, FI, FR, DE, GB, IT, NO, IS","AR, FR, DE, IT, JP, MX, ES, GB","GB, JP, US","SN, FR, CH, GB, NL, IT","IT, FR, CH","FR, RU","FR, RU, GB","GB, IT, US","CN, HK","RU","US, FR, GB","GB, FR, ZA","FR, CA, HT, DE","AU, FR, NZ","HK, CN","RU, FR","MX, FR, US","FR, DE, IT","FR, DE, BE","KH, FR, CH, DE","GB, DE, US","FR, CH, PL","IR, FR","BE, FR, GB","US, DE, JP","JP, TW","ES, FR, DE","FR, DE, ES, BE, US","GB, FR, IT, DE, ES, US","PT, FR","GR, FR, IT, DE, GB, YU, RO, AL, BA","YU, FR, DE, BG, CZ, HU, GB, US","FR, ML, BF","FR, CN","DK, SE, FR, NL, NO, IS, ES, GB","GB, CA, US","TW, JP","FI, DE, FR","FR, GW, TN, PT","AU, IT, FR","IE, GB, US","HK, KR, JP","FR, BF","IT, FR, DE, CH","FR, DE, US","AR, BR, FR","DK, FR, NL, DE, SE, IT","ES, US, JP","FR, LU, BE","FR, IT, GR, DE","GB, DE, FR, ES","TW, FR","US, GB","GB, NL, LU, DE","FR, PT, ES","MX, FR, ES","CA, GB","IR","FR, DE, US, JP","IL, FR","FR, IT, PT","RU, DE, IT, CH","FR, CH, DE, JP","CN, FR, JP","GB, FR, DE, ES, IT, CH","KR","FR, AT, RO, DE","DK, DE, NL, IT, US, GB, FR, SE, FI, IS, NO","BR, CU, PT","FR, IT, US","JP, FR, GB","HK, FR","FR, RU, DE","SE, NO, DK, FR, DE","IR, IT, JP","SE, IT, DE, FI, NO","FR, CH, DE","IT, FR, DE, BG","FR, AT, DE","FR, BA, IT, BE, GB, SI","US, CA, DE","FR, IL, IT","FR, CH, ES","CN, JP, KR, FR","RU, DE, JP, CA, FI, DK","GB, DE, ES","IR, FR, US","FR, PL, DE, GB, US","FR, MA, DE, PS","BR, AR, IT","DK, NL, SE, DE, GB, FR, FI, NO, IT","US, AU","DE, FR, RU, IT, NL","CN, FR","GB, ES, IT, LU, NL, RU, HU, DE","TR","HK, CN, FR, IT, DE, NL","FR, CA, GB","GB, US, FR, AR, PE, CL, DE","KR, FR","AR, IT, NL, ES","AR, FR, IT, US","TH, FR, DE, IT","RS, FR, IT","US, CA, GB, DE","MX, FR, BE, DE","FR, AT, DE, IT","GB, FR, DE, US","IL, BE, FR, ES","FR, KR","FR, IQ, FI","DK, SE, NL, FR, DE, GB, IT, US","FR, MX, US","FR, TW","US, MX, FR","DZ, FR, MA, BE","PT, FR, CH","FI, DE, FR, IT, SE","US, FR, JP","GB, DK","IE, GB, DE, IT, ES, FR, CH","ES, US","RO, NL","DE, TR, IT","AT, FR, DE","CN, FR, HK, US","RS, FR","MX, FR, NL, DE","FR, IL, US","HU, DE, FR, IT","BR, CA, JP, GB, IT","FR, ES, US","HU, DE","CN, HK, JP","IT, BE","AR, FR, IT, ES","BE, FR, IT, DE","AR, KR, BR, ES","SG","DE, FR, IT","PH, FR, KR, HK","IL, FR, DE, US, FI, CH, BE, AU","TR, FR, IT","DK, DE, FR, SE, IT, PL","KR, US","AU, GB, FR","DE, AT, FR, IT, CA","FR, DE, IT, CA, JP","GB, NL","FR, PH, NL, JP","GB, FR, IT, BE, ES","US, TW","FR, BE, IT, AE","FR, TW, BE, NL","FR, IT, BE, IR","US, AE","FR, DZ, BE, TN, IT","TH, GB, FR, DE, ES, NL","DE, UA, NL","FR, BE, TD","TR, BA","JP, GB","BE, FR, IT","FI, FR, DE","DK, SE, FR, DE","FR, BE, US","IT, FR, IE","GB, US, ES","FR, EG","CA, FR, PT, IT","FR, BE, SG","RO, FR, BE","FR, US, GB, MX, CA, BR, AR","AT, DE, FR","GB, FR, BE, IT","DE, NL, BY, RU, LV","NL, BE, DK","TD, FR, BE","MX, NL, DE, FR","US, GB, FR","FR, BE, ES","FR, PL","FR, IT, BE","DK, FR, US, SE, BE, TH","GB, DE, GR, FR","CN, JP, FR","FR, JP, ES","GB, IE, FR, BE, JP","IT, CH, DE","CA, DE, FR, US","GB, FR, DE, US, BE","AR, ES, FR, GB","FR, DE, CH","FR, GE","FR, MR, QA","TR, FR, DE","GB, FR, AU, US","MX, FR","NO, FR, DK, US","TW, HK, CN","US, MX, HK","IE, GB, GR, FR, NL, US, BE","CH, GB, FR, IT","GB, FR, BE","ES, FR, US","FR, BE, CA, ES","FR, DE, CZ, BE","RO, FR, BA, HR, MK","US, BE, DK, FR","DE, AT, MC, RO, FR, CH","HU, DE, FR","FR, DE, LT, NL","FR, MM","RU, FR, DE, BE","SE, DE, FR, DK","IR, US","TR, MK, FR, DE, BA, BG, SE, QA","RU, DE, PL, CN, FR, KZ","US, CN","KR, JP","LB, US, FR, CY, QA, GB","IT, CH, FR, DE","FR, BE, GE, CH","ES, FR, IT, AR, DE","FR, MX, CH","EG, AT, US","PL, GB, FR, BE","FR, SN, BE","IT, FR, DE, BR","FR, QA, DE, CA, TR, PS","RO, FR, DE, CH, SE","AT, GB, DE, FR","US, GB, CN","DK, SE, NL","LT, FR, RS, CZ, LV, PT","FR, DE, BE, JP, MX, CH, US","FR, BE, NL","FR, BE, DE, SE, MX, BR, GB","US, GB, CA","FR, DE, IT, BE","FR, DE, IL","FR, MA","FI, RU, EE, DE","BE, FR, LU","TD, FR, BE, DE","CO, TH, FR, DE, MX, QA, GB, CN, US, CH","RU, FR, DE, CH","NO, FR, SE, DK","US, BR","BE, NL, FR","CA, GR, GB","PL, IT, GB","DK, DE, FR, SE, JO, IT","IT, BE, FR, GB","FR, ES, DE, PT, PF","RO, FR, BE, SE","FR, PA, US","GB, SE, DE, MX, FR, TR, DK, US, CH, GR","SE, FR, FI, DK","RU, FR, CH","FR, SN, ML, QA","AT, GB, DE, FR, DK, TR, US, QA, BA","FI, DE","TR, FR, DE, SE","FR, NO","IT, FR, CH, TR","FR, TN, DE, SA, CY","JP, DE","FR, LU, NL","US, GB, PL","FR, IN, NL, LU, IT","GB, US, FR, DE","FR, US, MX","PT, IT, FR, DE, JP, CN","IE, GB","BR, FR, DE, GB","DK, PL, SE","CA, DK, IE","IR, FR, DE","GB, US, FR","NO, FR, DE, DK, SE, GB","SE, FR, DK, FI, DE","US, FI","CN, FR, US","BR, FR, DE, NL","JP, FR, SG, PH, ID, QA","ES, DE","GB, SE, US","FR, DE, NL, LV, RO, LT, UA","IR, FR, LU","BE, FR, NL","DE, FR, BG, AT","RO, FR, NO, SE, DK, FI","FR, US, IT, BE","FR, DE, LV","JP, FR, PH, SG","US, BR, IT","FR, JP, DE, BE","PL, DE, IT, FR"],"i":[0,1,2,2,3,4,5,3,6,6,6,5,6,7,2,7,8,9,8,2,6,2,5,10,2,10,10,11,5,6,3,2,3,3,6,2,2,2,5,2,12,5,12,6,6,6,13,10,6,2,4,5,14,2,2,2,4,2,2,12,2,6,15,15,16,15,0,17,4,2,18,5,19,2,0,20,10,21,7,6,6,5,22,10,10,2,23,2,2,2,24,2,22,15,15,25,7,4,6,5,5,6,3,26,27,24,24,8,12,7,2,28,5,3,5,29,30,24,31,10,10,14,6,9,2,32,10,15,17,2,5,10,21,32,5,15,4,0,5,7,0,33,24,32,31,21,34,24,12,7,24,35,36,22,6,5,37,38,17,9,4,24,18,2,2,32,24,24,7,4,32,32,6,2,10,5,7,6,7,21,6,2,39,40,20,22,2,12,41,35,10,2,42,21,43,2,5,34,5,28,4,44,9,7,7,0,22,2,32,14,45,10,32,8,31,4,21,2,19,10,3,9,7,32,22,9,30,46,47,0,15,3,10,2,24,48,10,2,9,3,9,2,32,5,34,15,21,6,2,49,0,50,5,51,5,14,15,52,2,32,8,7,3,53,32,31,2,23,54,1,30,8,12,19,20,2,32,5,19,14,7,21,6,32,21,3,18,17,3,9,3,32,10,0,9,22,4,7,24,2,2,2,23,31,55,56,57,10,16,21,4,20,3,42,24,2,2,9,19,10,58,30,32,14,12,1,19,59,60,15,34,32,17,3,2,6,10,55,8,61,15,2,4,19,62,6,5,47,52,3,21,34,4,10,9,63,12,17,2,2,31,14,25,32,8,64,2,17,65,4,15,66,15,7,9,6,67,31,2,7,68,3,69,11,10,8,32,70,71,2,8,20,12,14,19,3,22,3,20,2,34,4,32,8,6,19,12,21,24,7,21,31,3,72,49,59,18,10,9,73,1,7,30,22,2,74,19,20,1,15,4,14,12,65,50,19,27,19,19,75,3,31,30,32,8,18,3,2,10,34,76,21,77,10,2,2,13,50,21,32,15,9,5,30,20,7,31,59,60,78,3,79,19,0,6,80,81,2,5,8,22,24,55,6,1,12,10,73,65,82,8,6,83,24,84,5,19,30,14,19,85,73,21,6,10,12,3,31,86,32,10,2,49,2,21,22,15,0,31,8,4,3,19,24,6,87,9,2,14,30,12,3,19,32,32,10,88,2,22,4,51,0,24,12,14,6,3,55,89,3,32,46,90,4,22,8,1,30,31,7,23,10,10,10,6,22,10,3,91,24,37,92,93,15,30,69,94,95,10,10,4,30,1,2,19,96,6,14,5,6,5,10,97,98,4,8,6,3,19,5,25,99,6,12,15,6,7,20,22,50,14,24,23,2,5,87,3,5,10,100,15,101,14,5,10,102,5,6,10,6,20,8,24,23,8,103,95,10,2,32,30,4,104,105,6,5,86,2,24,8,14,5,5,10,95,6,6,59,50,5,15,32,30,2,2,10,8,106,10,12,89,0,4,50,6,19,5,30,21,10,107,2,14,15,5,22,53,108,2,2,109,24,106,1,15,3,2,24,110,2,21,6,111,112,10,113,19,114,5,22,6,19,14,2,10,2,115,32,30,86,50,32,21,87,5,10,2,116,5,86,25,21,117,14,5,21,30,8,2,3,10,2,2,15,11,24,118,5,2,19,2,2,119,21,6,86,24,120,121,23,14,30,2,2,10,5,3,5,50,15,5,7,9,32,19,86,18,24,6,6,14,10,5,55,122,3,21,10,2,2,2,2,2,2,2,6,6,99,32,30,3,15,2,86,16,23,65,123,22,69,5,111,124,14,125,5,7,126,5,23,24,2,14,15,5,6,37,6,21,2,9,24,127,2,6,128,2,4,10,2,14,2,37,24,87,129,31,86,20,6,130,6,131,5,3,10,5,132,133,134,135,2,20,19,2,37,15,5,14,136,5,43,137,23,138,21,2,30,51,10,131,2,2,34,139,140,2,141,118,142,6,6,14,51,2,20,3,143,6,2,10,144,15,2,116,51,145,30,9,131,146,147,15,43,19,6,6,148,2,20,149,150,2,2,121,6,6,10,14,30,15,23,3,2,19,5,6,119,10,151,152,121,19,24,87,95,42,2,153,6,154,10,155,6,156,2,19,111,5,21,38,10,14,157,2,2,15,10,158,159,24,2,43,160,10,9,157,6,6,21,130,161,162,10,32,163,149,2,2,164,3,14,10,165,166,3,5,9,6,24,14,167,53,45,168,169,59,6,38,170,15,171,2,51,119,157,10,86,172,12,173,2,174,20,2,6,175,6,32,19,51,2,176,177,22,2,178,21,106,6,74,10,179,180,12,181,2,6,51,182,6,23,14,2,6,183,37,19,163,157,3,10,32,2,6,97,184,53,185,186,32,187,188,2,189,190,90,154,151,30,6,121,24,2,191,10,23,101,192,193,111,194,195,6,15,2,196,24,197,198,22,32,4,2,6,147,19,199,177,2,19,51,200,6,2,6,6,10,201,6,202,203,157,30,204,32,19,205,206,8,2,2,23,205,207,23,208,35,209,2,2,210,19,2,157,5,211,212,6,213,6,2,6,214,170,215,216,24,217,218,219,220,6,6,198,221,2,222,223,10,2,74,224,2,51,225,226,149,51,227,71,15,2,228,5,6,6,6,5,6,23,10,10,10,229,220,19,71,86,6,230,231,232,233,5,234,6,184,235,231,2,9,10,236,237,61,19,238,23,239,23,95,240,2,241,242,214,2,5,243,6,244,6,245,1,32,23,67,246,247,248,249,250,6,251,23,252,74,253,19,239,6,254,6,95,200,2,224,255,256,24,215,61,6,87,17,257,5,258,2,6,259,95,74,238,2,260,74,10,86,51,32,23,6,19,6,214,261,51,2,101,252,2,262,263,231,264,6,204,6,5,265,266,166,267,268,269,270,2,271,272,273,274,275,32,6,5,276,2,73,277,6,278,121,279,182,43,10,280,281,282,283,45,284,135,285,286,154,6,287,275,288,157,116,182,289,290,226,2,291,252,135,32,32,292,293,6,294,131,19,267,164,74,267,295,43,157,238,2,225,23,184,111,215,10,2,95,296,281,123,6,297,298,5,118,6,253,215,2,299,300,272,301,302,303,304,32,305,157,306,2,5,131,6,198,45,307,308,238,309,32,45,174,310,131,311,312,313,21,32,314,213,66,2,32,315,316,5,317,281,2,318,2,23,319,320,32,321,74,322,323,73,324,325,326,118,2,6,327,6,72,154,2,328,329,272,330,12,77,23,6,161,21,331,332,19,118,333,334,6,335,6,260,309,336,337,338,231,339,2,340,225,74,6,135,341,2,74,74,342,281,281,343,344,345,21,2,2,86,346,347,348,6,349,350,19,2,6,351,352,353,22,354,355,356,2,74,6,357,358,359,360,361,309,362,363,364,116,365,21,366,24,24,367,368,21,287,19,369,6,23,77,370,6,371,372,19,87,373,32,315,154,366,374,151,281,87,375,225,376,2,19,32,50,377,6,337,210,378,379,380,17,6,6,51,381,2,382,383,340,384,385,281,386,281,387,234,101,2,2,135,2,2,388,389,343,19,390,2,391,87,2,392,393,394,395,6,214,19,396,397,398,87,2,399,400,32,2,401,6,241,119,86,378,2,402,403,404,225,405,86,406,407,121,408,74,409,410,411,412,413,6,72,6,414,182,6,149,6,415,14,279,416,417,2,32,121,418,23,53,387,234,238,419,420,198,118,23,234,146,281,421,260,422,6,423,2,424,425,6,37,281,2,294,135,426,427,121,428,429,360,381,2,256,2,430,2,95,431,432,433,434,435,436,19,6,279,437,119,438,231,32,135,6,439,440,2,441,442,236,443,53,43,215,281,444,445,446,118,6,447,86,6,309,448,6,6,121,419,2,106,135,281,121,449,204,121,281,32,19,10,10,450,345,451,452,453,32,454,455,238,456,457,458,6,459,6,460,461,51,462,2,177,121,121,19,463,464,281,465,466,467,6,281,468,469,273,21,19,470,471,2,472,118,473,6,474,475,6,116,476,2,477,23,19,32,478,479,480,481,121,6,482,2,483,484,149,419,485,486,2,487,6,488,154,489,490,121,121,69,21,2,491,2,19,492,493,494,198,495,1,496,121,2,6,497,498,19,121,499,87,74,500,501,502,46,15,503,2,116,504,505,238,24,506,507,43,508,6,389,32,6,509,281,21,43,121,510,6,511,121,512,513,214,514]}},{"tag":{"v":["\u003ctd headers=\"languages\" class=\"gt_row gt_left\"\u003e"]},"html":{"v":["ar","ro","en, it","en, es, fr, de","ru","sv","it, de, en","fr, de","fr","it","es","en","cs, de","hi","cs","en, pt, fr","it, de","en, de","pt","ru, de","en, fr","fr, en, de, it","hu","en, es","fr, es, en","de","de, en","pl, sv, de","it, fr","sl","fr, en, de","en, de, ru, fr","fr, en","sv, fr","it, en","pl","el, de","mr","en, fr, de","ja","it, en, fr","fr, nl","el","en, no","es, en","en, fr, it, de","fr, en, es, de, it, ru","sr","fi","de, fr","en, el","fr, es, da, no","de, sr, en","ru, sv","hi, ur, en","fr, es, de","ru, sq","no","fr, it, en","bg, ru","en, he, de","en, de, it","nl, fr","bn","en, it, de","en, ar, fr","en, de, es","bg","sl, de, en","pl, de","da, kl","si","de, hu","de, no","hi, ru","de, el, hu, it, pt","en, pl, ru","nl","fr, ja, en","bg, de, el","zh","it, en, el","hr","sv, de","it, en, fr, de","en, el, ru","da","he","de, ru, sk","ta","None","nl, de","fr, ro","es, fr","pl, de, fr","fr, ar","el, en","ka, ru","fr, pt, en","hi, ur, bho, en","ru, en","ja, en","en, it, fr","fr, vi","sv, pt","sk, yi, de","pl, ru","en, sq","ru, ar","en, ru, fr","fr, en, it","en, fr, it, ar, de, nl","pl, fr, de, es","da, sv, no","fr, en, es","da, no, sv","sv, da","ro, sk, sr, rom","hu, ru","da, sv","hu, rom, el, ru","fr, nl, en","es, en, ca","hu, he, it","en, ru, fr, de","en, fr, it","fr, ru, en","sv, en","en, vi, fr","pl, en","en, ja, ko","es, en, de, fr, ca","en, sv, it","fr, it","en, it, pl, fr, ru, de","hu, de","en, cs, fr","hu, en","fr, ru","en, de, ru","en, he, es","es, fr, it","fr, cs","pl, yi, he","de, ar","es, he","ur, hi","it, ar","pl, fr, ru, de, it","en, es, de, fr","da, fr","it, de, fr, hu, en","de, en, fr","es, en, it","it, sc, de","en, ru","en, tr, fr","fr, el, it","en, fr, vi","sv, no","de, it, he, pl, ru","it, fr, es, de","sr, it, de, ru, fr","en, ru, it","en, af","en, bn","fil, tl","en, sv","lt, ru, de","en, sr, ru, fr, pl, de, uk","fr, en, de, ru","de, hu, en, fr","sr, en, sv","pt, ja","de, es, en, it","en, zh, de","en, es, fr","en, pl","fr, de, pl, it","en, fr, es","tr, ku","es, pt","tr","en, ja","it, ru","en, tl, fil, id","fil, en, tl","ru, ka","bn, en","en, ar, de","en, fr, pt, de","sr, hu","de, en, hu, fr","ru, fr","sv, is","de, pl, fr","en, gn, es","it, fr, de, en","oc, fr, de","de, en, fr, tr, he, es, ja","it, fr, hu","it, ru, fr","ka, ru, it, de","it, fr, en","bm, ff","en, zh, ja","en, sw, af, es","fr, en, ha, ar","da, sv, fi","en, it, es, ko","rom, sr, it, en, de, mk, sl","en, ja, it","mos","cs, ru","en, de, fr","fr, ar, en","fr, en, he","fr, pl, it","ku, fa, tr, fr, en, el","en, yi, he","es, pl, zh","wo, fr, ja","fr, de, ru, en","en, es, ko","en, af, zu","zh, ja","de, fr, en, it, ru","it, en, zh","en, he","km","ml","ro, fr, en","fa","nl, en","fr, zh","en, es, ca","fr, en, pt, de","en, el, bg, sq, sr, ro, ku, mk, de","sr, de, fr, en, ru","bm","fi, sv, en","kea","en, fr, de, es, it","en, nv","fr, it, ru","fr, sv","de, fr, it","zh, es, en","fr, en, ru, de, pl, it","en, sr, bs","da, de, en","el, en, it","sco, en","en, it, ja","fr, pt","en, ga, fr","es, ca","ko","fr, ro, en","en, de, cs","en, he, yi, it","zh, ja, en, fr","fr, es","zh, fr, es","he, ar","en, es, it","sv, ru","fa, ku","zh, en, ja, fr","fr, da, en","en, ja, zh","zh, fr, en","bs, fr, en, sr","es, fr, ca","fr, it, de, en","fa, en, ps, pl","ru, de, en","ko, ja","fr, en, ja","fr, es, it, en","he, ar, de, pl, ru, yi","zh, en","ru, fa","en, sco","ar, he, en","prs","zh, ja, vi","en, de, nl, fr, es","fr, en, zh","es, qu","fr, ar, es","en, ar","ja, zh, en","en, fr, it, es, pt","th","en, vi","sr, en, de, hu","en, he, ar, es","ku, ar, fr","en, zh","en, ar, es, ja, fr, ru","fi, ru","zh, de","en, ga","de, tr, en","de, ru, sk, cs, en","fr, en, fa, de","de, es, fr, en","hu, en, fr","en, ru, es","en, fr, he","fr, bm, es","it, zh, fr","fr, sq, ru","ta, nan, en","fr, it, ru, he","he, ar, de, en","ko, en, fr","de, it, pl","en, de, fr, it","fil, tl, en","ja, en, ca","zh, en, fr","fr, zh, en","es, zh, wo","it, ro","th, fr, lo","ko, en","it, de, en, es, pl, fr","fr, it, ro, ar","ko, en, tg","en, fr, zh","de, en, pl","de, en, sw","es, en, fr","it, ja, es, zh, fr, de, en","fr, fa","en, th","en, fr, ar, tr","en, da","fr, en, ru","fr, ar, bm, en","tr, en","ta, fr, en","hu, yi, de, ru, pl, fr, el, sk, he","en, es, uk","en, fr, el","en, es, de","fa, en","en, fr, sv, de","fr, de, en, ro","de, el, en, tr","hu, en, ar","fr, en, it, cs","ru, pt, uz","en, ko, es","fr, ja","sv, en, da","fa, az, tr","ru, ky","ar, am","fr, en, ar, it, de","fr, ku, en, ar","pl, fr, hr, de, ru, sr, it","wol, fr, ar, en","pt, en","en, fr, pt","it, pt, en","en, fr, ar, es, he, ja","ro, en, es","en, it, es, de","ko, en, zh","da, sv, fr, en, ru","es, it, en","lt, ru","en, fr, nl, de, it","en, sv, fr","ja, en, de, zh, ta, ko, id","he, fr, de","ru, fi, en","fr, de, en","pl, it, en, fr, es","fr, he","ko, zh, en","it, en, ne","ro, hu, de, en, fr, si","en, sv, de, fr, el, tgl, ak","ru, fr, it","fuf","it, fr, en, ko, el, hu","fi, ar","fr, en, cos, wol, it","ar, fr, en","it, he","de, pl, yi","ms, hi, mr","no, en","es, ca, fr, gl","es, fr, en, ar","ru, uk","bg, de, pl","no, en, ro, sv","de, fr, en","de, en, fr, ru"],"i":[0,1,2,3,4,5,6,4,7,8,8,9,8,10,11,10,12,13,14,15,8,11,16,17,11,11,11,18,9,8,19,20,4,4,8,11,11,11,9,11,10,9,10,8,8,21,8,11,8,11,5,9,22,23,11,11,5,11,17,10,11,24,25,26,25,25,0,25,27,2,8,9,28,11,0,29,11,8,10,8,30,9,18,20,11,11,31,11,11,20,10,11,18,25,25,32,10,33,8,9,9,8,4,10,10,10,10,14,10,10,11,10,34,4,2,4,35,10,36,11,11,22,8,37,38,39,11,25,25,11,9,20,8,39,40,25,5,0,9,10,0,41,10,39,42,8,43,10,10,10,10,11,11,18,8,9,25,23,25,13,5,44,8,11,11,39,10,10,10,5,39,39,8,45,11,9,10,8,10,46,30,11,10,9,47,18,11,10,17,34,11,17,48,49,10,50,9,51,9,10,5,52,13,10,10,0,18,11,39,22,32,11,39,14,42,53,8,20,9,11,4,54,10,39,18,13,35,55,10,0,25,4,11,11,10,56,11,11,13,4,13,11,39,9,57,25,8,58,11,59,0,60,9,11,9,22,25,10,61,39,14,10,4,18,39,42,11,11,10,1,35,14,10,9,47,11,39,9,9,22,10,8,8,39,8,4,62,25,4,63,4,39,11,0,37,18,5,10,10,23,64,65,66,42,67,0,11,11,25,8,5,68,4,48,10,11,20,13,9,11,0,69,39,22,10,1,9,70,71,25,43,39,72,4,11,7,11,67,14,1,25,11,5,9,0,8,9,10,10,4,8,73,5,38,63,74,10,75,76,11,42,22,8,39,14,10,11,25,77,5,25,78,25,10,13,32,23,42,11,10,18,4,9,18,20,14,39,79,80,17,14,47,10,22,81,4,18,4,82,11,57,83,39,14,8,84,10,8,10,10,8,85,4,11,67,86,8,11,13,80,1,11,35,18,11,20,40,47,1,25,5,22,10,77,87,6,10,9,9,8,4,42,35,39,88,8,19,11,20,57,11,8,44,11,11,11,0,87,8,39,25,63,9,35,47,10,42,86,89,25,4,8,34,0,8,0,8,11,9,14,18,10,67,32,90,10,11,80,91,25,14,8,92,93,10,9,28,94,22,9,8,80,8,8,11,10,4,42,8,39,11,11,67,11,95,18,25,0,96,14,5,97,9,10,98,32,99,11,22,35,10,100,9,39,101,11,20,102,18,5,11,0,10,10,22,8,4,67,34,4,39,103,10,104,18,105,1,106,42,10,11,11,107,11,8,18,11,108,11,10,25,109,14,25,35,9,4,110,111,11,5,112,1,11,9,113,8,22,9,114,9,11,11,115,116,14,8,4,9,9,8,95,8,23,25,8,10,117,18,87,22,10,11,11,9,8,4,9,11,118,25,119,120,9,11,14,9,121,11,8,47,14,44,23,14,87,11,11,11,39,35,5,18,47,8,9,11,23,122,14,123,16,34,11,124,8,8,86,87,9,26,39,35,11,2,125,14,126,11,10,9,0,127,87,128,9,9,129,8,11,8,130,22,25,9,18,18,14,11,11,0,131,8,1,25,4,11,10,132,11,9,8,133,8,11,77,134,11,9,18,8,34,135,11,11,11,136,39,35,11,87,101,8,25,34,20,20,11,9,8,8,8,77,137,9,138,35,14,139,19,45,11,11,25,18,44,8,9,11,9,140,11,8,141,8,8,10,142,8,11,22,143,11,11,11,9,4,28,87,144,9,145,146,39,147,8,8,10,8,8,22,17,9,67,0,4,32,11,11,11,11,11,11,11,11,7,8,0,39,148,4,25,11,32,25,11,77,10,18,149,9,30,80,22,150,9,44,8,9,102,10,11,22,26,9,90,25,133,8,11,13,10,25,23,30,151,11,5,11,11,22,23,152,153,49,42,42,8,47,8,32,8,8,154,4,155,9,32,9,50,39,11,47,11,11,11,49,9,22,93,9,93,10,156,4,157,11,35,11,11,8,11,158,159,35,9,2,160,77,161,8,8,22,11,11,162,19,10,8,11,38,11,25,23,163,164,18,129,165,8,166,39,25,10,9,8,8,72,11,47,9,133,45,167,8,8,8,20,22,35,25,11,168,169,9,9,170,11,11,171,172,8,9,93,38,20,48,11,173,8,80,11,10,8,174,175,40,8,16,133,176,177,22,178,179,11,25,11,8,180,10,11,10,181,11,63,8,8,8,8,8,182,183,11,39,184,9,11,11,185,4,22,11,186,11,187,9,188,32,10,22,23,18,11,96,11,189,8,23,11,11,95,11,11,8,110,11,11,190,44,9,11,101,191,11,8,192,32,39,9,11,11,193,102,18,11,13,8,8,8,32,11,194,9,10,195,11,8,11,196,8,197,22,11,198,9,199,200,201,8,202,11,39,11,8,2,11,18,203,204,205,206,39,11,207,11,10,80,135,129,8,8,10,11,18,11,11,208,93,11,16,26,11,8,25,209,210,10,2,110,18,39,5,11,8,211,9,17,17,11,9,11,11,8,183,8,32,11,80,8,32,4,8,35,10,39,9,4,212,213,11,23,11,4,100,11,80,11,214,11,11,215,9,11,216,9,217,218,8,7,32,219,8,11,11,32,5,220,10,17,221,9,222,8,8,4,11,4,11,11,11,11,80,11,11,4,223,28,11,224,225,226,11,8,9,90,8,8,9,8,11,11,11,11,11,9,227,80,228,32,80,4,10,133,9,8,216,11,229,193,176,230,11,11,8,231,8,232,11,233,11,11,11,11,225,10,20,23,9,234,8,235,8,236,1,39,11,11,237,238,239,80,11,8,167,11,80,11,240,9,8,8,241,8,11,242,243,80,11,11,10,244,245,8,8,246,247,9,11,11,8,248,11,11,232,11,23,11,11,11,11,39,249,8,40,8,32,10,11,11,250,80,11,86,11,4,8,8,10,8,6,251,252,11,80,20,253,254,2,10,255,232,20,87,39,32,9,32,11,80,25,8,8,8,80,11,256,11,23,257,258,259,260,18,39,11,39,261,262,263,264,4,32,265,11,266,267,11,23,33,268,39,101,39,32,9,8,7,269,9,270,179,176,271,272,273,274,275,11,276,102,11,133,32,11,11,65,11,277,278,279,280,114,9,8,8,48,18,11,281,282,11,283,232,139,284,39,18,8,20,17,9,8,8,32,8,11,100,285,286,39,20,11,287,254,182,225,288,133,39,289,26,290,291,292,257,10,9,293,257,11,294,295,11,296,11,39,10,11,8,11,281,297,257,298,8,11,8,11,8,9,80,11,23,80,299,300,10,10,23,95,182,9,95,18,9,8,301,20,8,11,30,11,302,303,10,1,4,304,11,305,4,8,8,39,11,23,20,306,47,257,257,307,87,308,8,309,11,310,183,44,22,311,80,312,34,11,8,10,313,93,18,314,61,166,17,11,315,316,182,11,317,20,80,318,183,11,319,320,8,20,44,321,11,284,95,322,16,323,8,11,324,110,95,65,215,325,8,326,101,257,80,291,19,22,327,32,95,19,182,23,328,39,87,39,8,10,0,8,8,11,25,8,329,11,20,11,228,11,32,0,11,317,32,330,1,331,332,11,11,39,11,11,179,333,334,34,11,11,19,8,11,233,95,10,11,7,11,335,32,7,336,7,23,337,338,39,177,281,58,39,30,11,215,20,39,303,197,4,11,32,11,10,32,38,339,340,341,342,11,11,343,155,8,20,11,8,40,32,80,344,281,345,346,183,39,32,347,11,18,1,8,348,11,10,32,8,11,32,166,277,55,2,349,8,1,11,11,350,32,351,257,11,32,39,352,193,8,353,354,355,356,20,20,11,357,23,11,358,182,359,11,327,360,9,8,80,9,361,362,100,39,101,8,122,262,11,0,363,61,364,365,10,366,327,367,368,369,95,8,11,32,8,80,370,133,8,110,11,11,8,39,371,8,372,373,32,257,39,2,11,11,374,375,20,8,376,377,11,152,232,378,0,379,8,8,323,8,23,11,100,11,20,8,380,9,57,11,257,121,11,381,382,383,232,384,232,32,147,366,385,11,179,133,386,8,0,387,32,11,388,11,331,11,389,101,390,182,8,40,8,391,392,11,101,80,393,291,394,395,11,11,8,10,80,18,11,8,8,11,58,11,18,11,9,86,11,232,11,11,1,396,8,11,8,0,11,9,8,80,95,20,18,101,397,398,25,11,11,20,399,232,232,10,41,400,10,401,8,402,39,8,8,257,8,10,8,4,7,39,8,11,356,11,403]}},{"tag":{"v":["\u003ctd headers=\"minutes\" class=\"gt_row gt_right\"\u003e"]},"html":{"v":["106","21","114","110","116","101","83","89","85","96","100","95","136","75","102","79","122","135","103","104","94","108","98","86","84","88","64","91","99","92","105","90","82","70","128","123","65","11","111","112","120","69","73","138","97","81","80","133","125","121","113","76","115","78","109","193","129","131","77","74","87","107","72","118","130","124","93","145","149","137","132","117","126","200","153","63","119","71","158","152","30","180","144","150","174","161","127","139","60","185","186","134","62","147","183","154","197","234","140","196","167","217","178","146","177","175","168","164","260","142","275","156","219","184","155","170","59","141","195","143","157","238","171","160","176","159","162","173","148","181","163","151","188","212","232","169","179","165","166"],"i":[0,1,2,3,4,5,6,7,8,9,3,10,11,12,13,14,15,16,9,14,10,17,18,19,5,0,20,14,11,10,21,22,23,11,24,25,23,26,27,28,8,14,8,29,30,30,31,21,32,21,22,30,33,23,34,4,9,3,32,29,27,35,30,10,10,31,3,11,8,5,36,37,19,28,30,3,9,29,38,39,40,21,41,11,11,42,19,41,16,43,31,44,29,21,45,14,11,31,31,30,28,0,11,9,10,25,29,20,39,8,7,22,44,40,9,30,23,31,46,31,47,39,25,48,2,23,9,44,28,18,3,8,14,49,30,50,18,48,14,39,40,31,13,38,51,52,10,11,53,8,19,24,31,54,19,7,20,50,30,55,35,53,8,2,28,56,25,13,29,52,44,39,19,11,23,2,6,11,3,57,2,45,31,8,46,30,58,5,22,31,30,31,59,43,29,14,56,60,61,29,20,14,57,50,38,52,62,63,7,61,10,52,22,11,11,31,10,11,14,42,46,0,10,64,65,33,21,28,58,30,18,28,66,41,31,11,27,45,67,21,68,30,14,40,9,3,52,63,63,69,13,5,44,5,43,54,52,27,31,10,44,18,29,45,11,31,19,30,11,8,22,61,11,8,70,71,18,52,27,11,10,23,53,31,40,19,20,10,61,48,38,72,15,72,40,73,54,28,13,54,74,40,18,10,58,11,66,28,59,16,9,32,3,20,5,69,18,75,10,54,31,27,63,66,51,3,3,76,7,22,24,77,61,25,29,5,50,14,8,4,28,38,13,22,6,9,21,78,16,11,4,9,24,39,38,79,10,54,67,52,39,5,80,47,10,31,18,29,23,22,10,31,24,44,40,28,54,25,63,20,10,10,19,23,71,51,44,27,31,81,11,49,58,24,82,25,19,6,61,83,20,7,9,46,31,84,9,57,46,27,27,27,9,3,22,66,6,18,85,6,51,9,29,31,34,40,70,5,3,14,39,9,46,7,40,5,27,49,14,29,44,27,3,22,22,31,27,5,86,31,24,20,27,5,87,38,31,46,31,28,24,66,30,22,25,11,3,30,88,44,11,21,72,10,31,89,7,84,21,9,22,8,27,26,59,29,10,18,76,58,19,25,22,31,52,58,90,29,46,31,8,40,20,31,29,8,40,60,30,47,91,56,83,91,64,40,3,40,70,46,5,66,66,8,50,27,11,6,66,92,31,53,63,93,19,63,10,0,18,63,8,30,39,42,46,13,87,7,3,27,94,10,20,25,66,34,95,7,9,30,76,35,54,8,29,54,2,69,76,60,60,96,8,23,81,40,22,30,76,44,61,97,10,0,63,39,98,31,7,14,28,30,38,10,27,18,27,4,10,19,9,11,23,53,60,45,3,20,38,31,3,46,70,9,7,24,67,22,7,31,66,6,27,20,9,42,30,20,21,66,29,77,20,30,59,40,27,11,3,28,46,52,10,24,30,11,28,11,21,22,46,0,9,38,57,60,3,66,10,48,28,64,19,3,52,4,40,86,11,30,61,64,5,8,66,14,52,54,10,19,7,4,10,23,61,10,9,28,50,54,44,6,19,49,23,99,31,3,63,38,9,31,63,22,5,11,64,54,16,11,10,48,25,66,4,3,10,3,25,31,62,56,66,0,4,19,21,20,48,52,8,11,48,60,49,3,38,5,19,100,95,25,31,11,14,10,9,18,2,65,18,31,10,64,101,52,31,62,31,102,7,65,39,10,21,33,10,22,10,29,21,86,103,10,64,5,45,61,86,3,52,52,21,63,92,22,40,29,50,19,28,58,3,35,39,52,14,104,19,64,78,3,38,54,76,52,46,32,39,72,18,63,14,33,14,40,3,11,52,66,30,31,22,105,40,22,14,72,35,38,98,20,5,2,8,19,65,10,44,93,31,44,34,48,61,106,86,10,27,30,61,51,2,50,66,10,16,40,0,3,30,65,28,50,86,76,76,18,3,107,90,3,22,49,54,108,3,6,16,23,65,72,93,11,57,30,20,109,38,34,31,40,42,10,2,4,110,64,4,16,31,7,46,35,64,61,10,60,11,3,10,81,25,44,83,3,48,10,20,20,40,60,50,10,24,14,35,48,27,111,30,98,27,112,57,4,113,61,19,103,9,31,71,39,65,5,114,35,115,116,48,4,86,22,78,44,64,66,61,83,16,44,14,25,65,66,3,28,18,61,14,86,11,18,64,28,8,54,69,69,10,71,35,61,64,48,30,29,54,52,117,29,31,21,14,43,8,98,25,61,0,67,76,27,40,70,19,31,39,31,10,52,40,39,20,11,54,102,40,39,48,40,40,12,52,3,82,32,86,21,22,44,117,61,3,0,30,5,118,31,29,19,68,63,40,40,38,24,22,48,20,31,61,10,60,54,34,86,63,23,74,30,98,63,22,76,91,18,48,30,65,39,119,85,30,63,68,0,98,24,61,3,40,21,31,19,21,120,86,29,39,14,40,20,99,40,109,63,120,76,76,35,7,4,45,3,84,3,20,10,52,44,5,27,43,69,30,21,11,9,43,73,31,63,66,52,63,3,45,20,39,48,52,48,19,4,3,10,39,30,14,44,11,70,121,31,22,119,29,48,78,3,29,86,44,10,81,47,83,109,3,2,87,66,61,38,52,44,30,8,65,91,122,60,22,98,50,76,31,30,109,103,18,0,9,13,123,86,11,38,38,57,31,60,49,65,10,48,18,29,47,71,71,85,8,20,43,48,48,17,95,117,44,38,28,32,21,18,4,29,10,49,49,86,21,11,87,27,19,39,22,54,63,27,10,43,3,27,124,115,98,21,125,102,10,22,65,4,11,46,63,71,31,14,12,63,16,64,66,10,48,35,0,61,34,21,9,7,66,43,10,48,34,10,11,35,16,39,19,39,5,71,18,65,53,16,11,64,5,63,30,50,69,71,76,93,3,9,4,50,4,69,30,65,11,63,63,61,70,16,4,62,4,3,16,117,0,126,72,54,21,93,91,11,126,39,5,21,3,69,63,98,120,11,101,11,10,87,71,22,71,2,81,3,61,22,25,64,52,95,127,76,57,70,44,30,17,57,29,28,76,86,93,4,22,39,65,8,31,19,4,65,95,31,71,48,34,40,40,56,44,10,56,30,18,65,44,47,11,39,28,22,0,7,83,29,52,67,30,102,45,61,19,23,28,11,43,44,30,86,10,14,66,86,52,3,56,38,3,117,72,86,19,16,10,25,0,10,17,40,66,63,19,16,114,9,32,22,0,71,16,5,31,7,27,11,44,56,87,10,52,35,65,49,87,61,119,18,63,4,27,22,39,35,111,14,4,53,35,39,50,98,67,78,86,49,50,11,16,86,117,83,39,27,44,11,16,8,9,35,109,24,67,9,87,52,71,120,5,49,91,29,34,39,69,3,117,0,60,30,50,50,13,65,60,65,3,79,31,54,21,91,76,4,82,85,35,74,30,19,4,86,54,40,54,114,21,34,43,64,56,128,0,16,21,43,22,87,2,54,87,3,54,86,54,61,38,29,129,120,10,14,27,61,34,16,40,17,60,66,17,9,30,86,5,10,87,63,39,86,65,54,7,40,52,79,52,52,44,4,54,20,64,65,40,52,4,5,61,86,52,63,50,5,30,19,11,71,117,81,9,64,16,52,31,35,49,40,64,19,71,33,39,11,91,49,54,3,98,38,87,83,16,83,65,16,17,9,99,63,66,52,91,27,54,50,30,0,65,30,61,72,49,76,3,86,27,65,130,103,34,64,65,10,28,44,50,35,16,3,67,40,63,30,22,127,64,71,126,119,0,29,14,61,5,56,119,61,61,86,40,76,66,49,39,131,4,7,10,132,10,17,128,72,18,50,12,34,25,52,72,49,76,70,47,14,87,44,7,84,0,57,50,10,70,74,14,44,8,19,30,76,133,50,85,16,76,5,5,19,31,98,4,5,71,12,5,10,134,72,33,86,34,135,117,57,39,136,54,47,86,54,5,61,22,71,30,60,12,39,67,64,61,21,50,76,34,2,56,19,61,25,21,87,63,93,137,72,71,137,48,61,17,25,93,4,72,119,131,30,60,48,3,40,11,86,45,96,19,64,17,3,61,71,65,133,91,50,30,3,87,76,18,64,38,34,107,138,45,43,40,43,52,27,12,52,40,106,76,98,30,17,34,63,52,56,128,71,30,123,0,0,78,40,2,52,68,86,3,5,71,30,57,38,86,100,17,103,40,52,86,2,98,111,87,125,22,109,64,3,114,2,96,11,32]}}]}</script>
<script type="application/json" data-gti-spec>{"version":1,"nrows":1895,"columns":[{"id":"year","role":"data","kind":"number","align":"right","header":"year","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"title","role":"data","kind":"string","align":"left","header":"title","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"director","role":"data","kind":"string","align":"left","header":"director","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"countries_of_origin","role":"data","kind":"string","align":"left","header":"countries_of_origin","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"languages","role":"data","kind":"string","align":"left","header":"languages","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"minutes","role":"data","kind":"number","align":"right","header":"minutes","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null}],"query_columns":[],"spanners":[],"stub":{"columns":[],"groups_as_column":false},"groups":[],"body":[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,359,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,376,377,378,379,380,381,382,383,384,385,386,387,388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416,417,418,419,420,421,422,423,424,425,426,427,428,429,430,431,432,433,434,435,436,437,438,439,440,441,442,443,444,445,446,447,448,449,450,451,452,453,454,455,456,457,458,459,460,461,462,463,464,465,466,467,468,469,470,471,472,473,474,475,476,477,478,479,480,481,482,483,484,485,486,487,488,489,490,491,492,493,494,495,496,497,498,499,500,501,502,503,504,505,506,507,508,509,510,511,512,513,514,515,516,517,518,519,520,521,522,523,524,525,526,527,528,529,530,531,532,533,534,535,536,537,538,539,540,541,542,543,544,545,546,547,548,549,550,551,552,553,554,555,556,557,558,559,560,561,562,563,564,565,566,567,568,569,570,571,572,573,574,575,576,577,578,579,580,581,582,583,584,585,586,587,588,589,590,591,592,593,594,595,596,597,598,599,600,601,602,603,604,605,606,607,608,609,610,611,612,613,614,615,616,617,618,619,620,621,622,623,624,625,626,627,628,629,630,631,632,633,634,635,636,637,638,639,640,641,642,643,644,645,646,647,648,649,650,651,652,653,654,655,656,657,658,659,660,661,662,663,664,665,666,667,668,669,670,671,672,673,674,675,676,677,678,679,680,681,682,683,684,685,686,687,688,689,690,691,692,693,694,695,696,697,698,699,700,701,702,703,704,705,706,707,708,709,710,711,712,713,714,715,716,717,718,719,720,721,722,723,724,725,726,727,728,729,730,731,732,733,734,735,736,737,738,739,740,741,742,743,744,745,746,747,748,749,750,751,752,753,754,755,756,757,758,759,760,761,762,763,764,765,766,767,768,769,770,771,772,773,774,775,776,777,778,779,780,781,782,783,784,785,786,787,788,789,790,791,792,793,794,795,796,797,798,799,800,801,802,803,804,805,806,807,808,809,810,811,812,813,814,815,816,817,818,819,820,821,822,823,824,825,826,827,828,829,830,831,832,833,834,835,836,837,838,839,840,841,842,843,844,845,846,847,848,849,850,851,852,853,854,855,856,857,858,859,860,861,862,863,864,865,866,867,868,869,870,871,872,873,874,875,876,877,878,879,880,881,882,883,884,885,886,887,888,889,890,891,892,893,894,895,896,897,898,899,900,901,902,903,904,905,906,907,908,909,910,911,912,913,914,915,916,917,918,919,920,921,922,923,924,925,926,927,928,929,930,931,932,933,934,935,936,937,938,939,940,941,942,943,944,945,946,947,948,949,950,951,952,953,954,955,956,957,958,959,960,961,962,963,964,965,966,967,968,969,970,971,972,973,974,975,976,977,978,979,980,981,982,983,984,985,986,987,988,989,990,991,992,993,994,995,996,997,998,999,1000,1001,1002,1003,1004,1005,1006,1007,1008,1009,1010,1011,1012,1013,1014,1015,1016,1017,1018,1019,1020,1021,1022,1023,1024,1025,1026,1027,1028,1029,1030,1031,1032,1033,1034,1035,1036,1037,1038,1039,1040,1041,1042,1043,1044,1045,1046,1047,1048,1049,1050,1051,1052,1053,1054,1055,1056,1057,1058,1059,1060,1061,1062,1063,1064,1065,1066,1067,1068,1069,1070,1071,1072,1073,1074,1075,1076,1077,1078,1079,1080,1081,1082,1083,1084,1085,1086,1087,1088,1089,1090,1091,1092,1093,1094,1095,1096,1097,1098,1099,1100,1101,1102,1103,1104,1105,1106,1107,1108,1109,1110,1111,1112,1113,1114,1115,1116,1117,1118,1119,1120,1121,1122,1123,1124,1125,1126,1127,1128,1129,1130,1131,1132,1133,1134,1135,1136,1137,1138,1139,1140,1141,1142,1143,1144,1145,1146,1147,1148,1149,1150,1151,1152,1153,1154,1155,1156,1157,1158,1159,1160,1161,1162,1163,1164,1165,1166,1167,1168,1169,1170,1171,1172,1173,1174,1175,1176,1177,1178,1179,1180,1181,1182,1183,1184,1185,1186,1187,1188,1189,1190,1191,1192,1193,1194,1195,1196,1197,1198,1199,1200,1201,1202,1203,1204,1205,1206,1207,1208,1209,1210,1211,1212,1213,1214,1215,1216,1217,1218,1219,1220,1221,1222,1223,1224,1225,1226,1227,1228,1229,1230,1231,1232,1233,1234,1235,1236,1237,1238,1239,1240,1241,1242,1243,1244,1245,1246,1247,1248,1249,1250,1251,1252,1253,1254,1255,1256,1257,1258,1259,1260,1261,1262,1263,1264,1265,1266,1267,1268,1269,1270,1271,1272,1273,1274,1275,1276,1277,1278,1279,1280,1281,1282,1283,1284,1285,1286,1287,1288,1289,1290,1291,1292,1293,1294,1295,1296,1297,1298,1299,1300,1301,1302,1303,1304,1305,1306,1307,1308,1309,1310,1311,1312,1313,1314,1315,1316,1317,1318,1319,1320,1321,1322,1323,1324,1325,1326,1327,1328,1329,1330,1331,1332,1333,1334,1335,1336,1337,1338,1339,1340,1341,1342,1343,1344,1345,1346,1347,1348,1349,1350,1351,1352,1353,1354,1355,1356,1357,1358,1359,1360,1361,1362,1363,1364,1365,1366,1367,1368,1369,1370,1371,1372,1373,1374,1375,1376,1377,1378,1379,1380,1381,1382,1383,1384,1385,1386,1387,1388,1389,1390,1391,1392,1393,1394,1395,1396,1397,1398,1399,1400,1401,1402,1403,1404,1405,1406,1407,1408,1409,1410,1411,1412,1413,1414,1415,1416,1417,1418,1419,1420,1421,1422,1423,1424,1425,1426,1427,1428,1429,1430,1431,1432,1433,1434,1435,1436,1437,1438,1439,1440,1441,1442,1443,1444,1445,1446,1447,1448,1449,1450,1451,1452,1453,1454,1455,1456,1457,1458,1459,1460,1461,1462,1463,1464,1465,1466,1467,1468,1469,1470,1471,1472,1473,1474,1475,1476,1477,1478,1479,1480,1481,1482,1483,1484,1485,1486,1487,1488,1489,1490,1491,1492,1493,1494,1495,1496,1497,1498,1499,1500,1501,1502,1503,1504,1505,1506,1507,1508,1509,1510,1511,1512,1513,1514,1515,1516,1517,1518,1519,1520,1521,1522,1523,1524,1525,1526,1527,1528,1529,1530,1531,1532,1533,1534,1535,1536,1537,1538,1539,1540,1541,1542,1543,1544,1545,1546,1547,1548,1549,1550,1551,1552,1553,1554,1555,1556,1557,1558,1559,1560,1561,1562,1563,1564,1565,1566,1567,1568,1569,1570,1571,1572,1573,1574,1575,1576,1577,1578,1579,1580,1581,1582,1583,1584,1585,1586,1587,1588,1589,1590,1591,1592,1593,1594,1595,1596,1597,1598,1599,1600,1601,1602,1603,1604,1605,1606,1607,1608,1609,1610,1611,1612,1613,1614,1615,1616,1617,1618,1619,1620,1621,1622,1623,1624,1625,1626,1627,1628,1629,1630,1631,1632,1633,1634,1635,1636,1637,1638,1639,1640,1641,1642,1643,1644,1645,1646,1647,1648,1649,1650,1651,1652,1653,1654,1655,1656,1657,1658,1659,1660,1661,1662,1663,1664,1665,1666,1667,1668,1669,1670,1671,1672,1673,1674,1675,1676,1677,1678,1679,1680,1681,1682,1683,1684,1685,1686,1687,1688,1689,1690,1691,1692,1693,1694,1695,1696,1697,1698,1699,1700,1701,1702,1703,1704,1705,1706,1707,1708,1709,1710,1711,1712,1713,1714,1715,1716,1717,1718,1719,1720,1721,1722,1723,1724,1725,1726,1727,1728,1729,1730,1731,1732,1733,1734,1735,1736,1737,1738,1739,1740,1741,1742,1743,1744,1745,1746,1747,1748,1749,1750,1751,1752,1753,1754,1755,1756,1757,1758,1759,1760,1761,1762,1763,1764,1765,1766,1767,1768,1769,1770,1771,1772,1773,1774,1775,1776,1777,1778,1779,1780,1781,1782,1783,1784,1785,1786,1787,1788,1789,1790,1791,1792,1793,1794,1795,1796,1797,1798,1799,1800,1801,1802,1803,1804,1805,1806,1807,1808,1809,1810,1811,1812,1813,1814,1815,1816,1817,1818,1819,1820,1821,1822,1823,1824,1825,1826,1827,1828,1829,1830,1831,1832,1833,1834,1835,1836,1837,1838,1839,1840,1841,1842,1843,1844,1845,1846,1847,1848,1849,1850,1851,1852,1853,1854,1855,1856,1857,1858,1859,1860,1861,1862,1863,1864,1865,1866,1867,1868,1869,1870,1871,1872,1873,1874,1875,1876,1877,1878,1879,1880,1881,1882,1883,1884,1885,1886,1887,1888,1889,1890,1891,1892,1893,1894],"ranks":{"year":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,4,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,10,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,14,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,15,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,17,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,18,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,19,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,20,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,21,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,22,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,23,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,24,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,25,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,26,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,27,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,29,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,31,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,32,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,33,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,34,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,35,36,36,36,36,36,36,36,36,36,36,36,36,36,36,36,36,36,36,36,37,37,37,37,37,37,37,37,37,37,37,37,37,37,37,37,37,37,37,37,38,38,38,38,38,38,38,38,38,38,38,38,38,38,38,38,38,38,38,38,39,39,39,39,39,39,39,39,39,39,39,39,39,39,39,39,39,39,39,39,40,40,40,40,40,40,40,40,40,40,40,40,40,40,40,40,40,40,40,40,40,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,41,42,42,42,42,42,42,42,42,42,42,42,42,42,42,42,42,42,42,43,43,43,43,43,43,43,43,43,43,43,43,43,43,43,43,43,43,43,44,44,44,44,44,44,44,44,44,44,44,44,44,44,44,44,44,44,44,44,44,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,45,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,46,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,47,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,48,49,49,49,49,49,49,49,49,49,49,49,49,49,49,49,49,49,49,49,49,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,50,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,51,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,52,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,53,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,54,55,55,55,55,55,55,55,55,55,55,55,55,55,55,55,55,55,55,55,55,56,56,56,56,56,56,56,56,56,56,56,56,56,56,56,56,56,56,56,57,57,57,57,57,57,57,57,57,57,57,57,57,57,57,57,57,57,57,57,57,58,58,58,58,58,58,58,58,58,58,58,58,58,58,58,58,58,58,58,58,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,59,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,60,61,61,61,61,61,61,61,61,61,61,61,61,61,61,61,61,61,61,61,61,62,62,62,62,62,62,62,62,62,62,62,62,62,62,62,62,62,62,62,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,63,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,64,65,65,65,65,65,65,65,65,65,65,65,65,65,65,65,65,65,65,65,65,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,67,68,68,68,68,68,68,68,68,68,68,68,68,68,68,68,68,68,68,68,68,68,69,69,69,69,69,69,69,69,69,69,69,69,69,69,69,69,69,69,69,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,70,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,71,72,72,72,72,72,72,72,72,72,72,72,72,72,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,73,74,74,74,74,74,74,74,74,74,74,74,74,74,74,74,74,74,74,74,74,74,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,75,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,76,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,77,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78,78],"title":[1501,115,201,767,219,237,243,523,1115,1476,396,1580,515,522,1420,1744,1308,1632,1312,171,1048,579,933,1654,837,860,877,963,1292,980,1055,1129,1137,1336,1499,1506,1608,1756,1775,31,1665,1847,1871,1876,124,207,321,395,488,644,1221,1334,1339,1503,764,1361,858,893,1038,1089,50,807,1596,1342,1459,1637,1767,1874,67,93,103,144,1551,1479,526,410,414,438,495,591,618,771,1685,804,1291,998,1431,672,1098,1122,1127,188,1171,1558,1578,1606,1651,1843,40,83,1114,222,239,1393,1364,498,1368,899,1039,1053,1402,661,389,1705,331,1441,733,746,799,798,1616,855,896,942,1198,1541,1784,1149,1481,1329,1647,699,1882,99,104,842,323,357,351,359,1762,432,462,1646,313,973,1007,1220,1552,1290,39,1621,861,959,339,1812,427,1391,1050,884,513,1524,1016,1729,1726,1772,1779,1801,0,147,161,1819,206,242,305,346,386,485,1883,494,270,517,434,600,634,1687,1147,732,738,1683,915,782,777,542,1066,1308,1069,428,1677,629,1428,1641,1692,172,72,177,961,290,280,308,1418,1475,372,1519,1323,1530,958,507,516,688,690,692,814,693,1838,215,489,789,832,843,1239,868,876,106,1222,1029,482,818,1194,1321,135,857,1464,1492,86,1421,29,156,184,8,208,250,1359,806,477,365,192,1132,404,573,775,576,1612,648,1415,783,823,1527,859,1010,376,1141,1138,1156,1168,1243,1357,1388,1774,1574,1176,329,418,1835,551,607,603,1582,1589,881,1430,1614,1536,1561,853,923,1163,931,1016,1054,1133,277,1174,1487,1184,1216,1212,1271,76,1424,1516,1509,1510,22,643,1672,1807,1855,397,562,1607,1787,380,1425,473,505,510,537,545,575,1831,667,1130,1763,1445,1526,967,1102,1120,1145,737,1187,1206,1404,1304,32,1852,403,805,1652,1629,356,1401,1863,530,524,36,716,1790,1358,908,969,223,1013,1035,1037,1144,1205,1327,1498,37,637,1799,1215,1248,131,311,446,463,898,133,578,315,1625,734,1289,585,202,888,960,196,27,1084,1087,1140,38,1623,1237,1617,1369,355,1749,1250,1881,703,158,287,1472,1545,582,1343,1680,988,1827,100,721,714,1435,1367,828,1173,965,766,1594,479,1059,611,1224,1251,1386,1278,1708,157,1399,46,534,1461,1405,333,1483,1462,1330,1287,1470,602,1767,1422,525,1500,1207,1356,831,924,571,52,1077,279,1442,1517,1557,1686,1494,1798,57,73,85,1879,657,299,496,1325,1414,371,1454,111,1392,422,559,627,70,1826,694,704,1620,1502,271,770,792,17,1515,986,1078,246,1660,9,1396,1456,1507,781,97,1337,254,301,1417,415,606,1488,593,15,1351,1332,431,1111,757,797,1676,1011,528,991,557,1717,1736,1739,1822,541,193,342,740,1583,1360,1112,1691,1298,1409,1624,1666,939,1006,387,1045,870,1809,1167,1846,94,1575,1681,1702,1793,822,293,1615,1214,1295,21,289,1710,1746,1529,1873,698,1288,1668,946,878,1609,1403,1398,1096,98,1349,1432,1458,1469,1868,1443,80,568,272,1841,1865,375,400,440,1073,702,753,833,902,921,1885,1302,1110,1164,1200,596,1546,1590,1426,33,1816,66,203,547,426,590,1465,670,706,901,1671,1698,907,911,348,926,1061,601,437,1720,1282,1480,1769,1860,194,1760,114,1678,265,1584,1338,379,1673,306,572,1397,1573,647,655,759,1076,47,1064,1071,245,1285,1410,1496,1751,697,863,1880,125,640,241,367,384,405,1229,433,1350,487,830,612,1504,750,951,845,865,883,887,599,597,1210,1299,1569,87,1870,1331,381,1566,1474,558,1374,1307,1757,635,736,748,755,762,826,834,838,882,150,987,1023,1279,1638,1782,1877,1884,1094,127,173,393,538,1305,656,717,747,941,1597,796,895,344,1806,180,1075,1109,1154,812,1266,1413,1553,1808,53,461,19,605,274,285,561,1521,617,650,684,1701,1663,1643,563,840,1116,1602,1818,1060,994,1209,1217,1591,1682,1735,1753,41,109,176,589,420,813,529,651,1457,1318,1533,1366,727,464,744,985,1072,1444,1159,1381,1433,1005,913,1817,336,81,1218,1438,514,577,130,1001,1313,728,761,1797,258,836,890,1484,1153,588,1240,1261,1355,1477,1542,1544,1640,1714,82,95,268,283,1049,1635,1711,1389,754,1012,808,841,856,373,1296,1555,1162,1230,1674,421,23,1869,68,153,1768,231,324,1257,935,685,1455,723,1518,1650,932,966,970,1044,1177,1275,12,1095,5,160,195,211,230,247,1294,424,544,1449,613,645,675,719,1471,1662,1549,1025,1081,1376,1773,1577,54,18,430,108,213,286,309,358,366,406,59,416,1659,800,801,889,930,903,1092,1233,1341,1610,1796,1832,126,134,1842,252,338,1656,409,707,722,1326,92,944,977,996,1195,802,1263,1345,1390,1792,1850,88,175,216,235,1353,411,465,646,665,666,347,730,811,909,1429,1020,1088,30,447,1319,1497,151,60,170,264,325,844,435,451,458,565,1618,1748,765,776,795,879,917,964,1047,1056,1090,1103,1758,1712,28,1878,44,224,260,1256,481,549,610,636,1543,726,900,919,121,1046,1188,1213,1265,1587,1157,1856,249,320,417,439,564,673,701,1704,1004,1531,1365,1684,880,1522,1306,978,1634,1283,1467,1707,1802,1800,118,168,240,361,570,1439,713,1437,363,1041,1105,1249,1804,1322,1384,56,1780,1794,1828,69,186,200,352,399,632,658,689,1548,749,862,897,1824,1027,312,303,1121,1158,1160,1348,74,210,385,443,491,518,604,720,1161,866,910,1592,1015,1080,1142,1150,955,1407,1528,1728,63,149,162,262,281,1839,1394,334,1074,1124,1093,1186,1193,1778,1315,1412,1771,34,1853,1872,62,1851,185,275,394,412,548,552,51,705,708,413,891,1014,1043,1057,1062,1254,1538,817,1556,16,273,1232,374,1732,918,501,652,695,197,1699,803,914,953,288,1128,1143,1175,1234,1259,1745,1741,307,326,328,574,659,718,1468,923,982,633,1136,1245,449,1274,1485,1377,1830,1837,45,113,139,164,774,190,445,546,584,1019,615,662,711,1400,1372,1644,825,839,1788,55,146,166,322,335,1317,388,1460,594,598,1631,1604,1586,756,824,990,105,1202,1495,1567,1761,467,205,227,398,460,476,503,506,1576,466,683,1513,729,769,810,945,835,869,937,957,1108,1235,1564,163,251,14,453,341,1737,696,1579,1104,1694,1679,1560,936,1588,233,1099,1255,1329,1447,1719,107,43,1727,112,181,182,255,340,407,532,1246,649,677,1754,1346,724,735,383,1354,1622,1181,1505,1539,1770,1781,1805,1179,217,952,318,468,535,669,390,1600,1383,1713,1079,1131,1166,1242,1642,1280,1581,1675,403,1723,1742,49,140,511,554,1570,686,709,1310,1661,968,1182,1272,1324,1387,1450,1605,1645,1689,1380,1820,1821,128,1718,291,492,330,474,1340,490,569,1451,616,674,1595,292,731,1375,772,442,950,1408,1435,1789,7,1489,317,975,475,1270,520,664,678,595,1537,1731,784,816,904,1017,1083,1146,1385,1636,84,1848,214,284,300,332,441,1759,444,469,1264,360,560,626,687,1688,1169,983,984,1223,198,1416,1706,457,1854,1811,354,368,621,1572,1547,1565,1125,1627,892,928,940,1823,974,1058,1134,668,1191,1273,1511,1568,1785,608,3,65,91,212,269,350,638,671,1293,949,1626,854,1512,1667,1100,1783,1151,1231,1258,1281,1563,370,220,248,1286,378,423,628,791,763,1311,1247,954,471,142,1101,1180,1260,1328,1664,1733,369,1,294,793,976,1534,1379,452,455,521,1844,1436,1352,912,997,1192,1752,1473,1490,773,26,165,167,226,236,382,419,504,1268,680,1344,739,752,846,1738,1003,1178,1203,1653,1725,1829,154,282,1030,470,486,295,1333,337,304,1395,1486,778,852,1825,1117,266,1228,1252,1697,1803,6,79,1378,343,619,1309,1371,815,1535,943,972,1034,1067,1097,1165,218,1201,1277,1514,1482,1815,1875,71,199,267,349,1347,2,531,614,263,509,1427,1613,788,787,948,1028,1172,1262,1765,13,1810,1724,123,1715,221,1236,1693,436,480,630,681,1834,794,225,848,1267,1655,42,1790,1795,454,622,122,189,261,989,456,1022,725,1571,1776,1021,1082,276,1148,947,1284,1446,1747,48,234,1000,391,1813,550,493,556,592,1619,1628,1463,745,873,886,1051,1085,1211,1301,1658,1716,1814,102,75,314,620,1152,1648,183,580,1448,679,743,780,920,938,999,1032,1091,1113,1297,1554,625,1858,174,209,543,567,631,1861,653,1419,204,1791,1559,77,962,1008,1009,779,1453,58,11,1185,536,1335,1764,499,1244,654,1700,768,849,905,934,1836,1155,297,1440,1599,1730,1840,253,278,362,1269,1523,809,829,851,885,906,1303,1219,929,1197,1493,1598,1018,1786,1866,101,129,539,425,1593,609,660,642,1670,821,1208,827,1423,508,1052,1068,1241,1199,1478,1540,1740,152,624,1362,533,553,1107,663,20,700,1119,819,995,1135,1314,1466,1525,1630,1849,1859,4,1696,148,191,232,244,377,143,137,555,1452,527,710,1189,136,1225,448,691,1777,1857,302,25,145,155,1026,502,1036,1657,639,1690,1862,760,790,864,872,1695,1002,1086,993,1196,1226,1363,327,1755,1063,353,120,875,1253,566,586,742,820,847,623,1633,116,178,179,392,484,500,24,78,256,310,1370,1585,1040,786,874,971,1070,1118,1406,1734,450,1721,1703,132,228,296,319,401,229,345,581,1382,751,758,979,1024,1106,1190,1238,1743,1750,925,238,1276,110,141,159,138,298,478,10,916,459,64,741,712,1649,583,497,867,1065,1867,676,1550,1709,89,117,185,1833,429,259,540,682,169,1532,785,850,871,922,992,1042,1411,1300,1603,1611,1639,1722,1170,96,364,257,402,408,512,1864,1126,1491,981,1601,1123,1139,1204,1227,1434,1520,1562,1766,641,1845,187,316,1373,1316,483,119,519,1183,1320,1033,587,1669,715,61,894,927,956,35,1031,90,1508,472],"director":[325,477,63,474,221,310,497,702,147,575,718,773,315,175,579,48,34,40,838,440,441,647,838,696,857,252,296,179,761,50,595,400,871,121,142,130,196,155,45,182,306,354,907,579,415,246,241,123,34,896,125,641,646,372,441,838,445,88,742,202,394,157,720,109,49,583,106,574,305,606,674,372,369,490,554,360,15,1005,358,492,446,693,838,51,893,285,241,187,252,415,79,336,501,221,962,866,169,399,320,492,495,650,33,364,774,575,965,48,380,810,204,628,1036,163,215,607,825,653,598,605,814,584,992,344,240,909,464,825,748,87,680,720,415,915,990,562,1047,879,1019,1015,836,365,182,561,645,364,103,1035,34,511,16,373,499,753,307,78,104,211,646,605,495,326,760,9,81,992,259,246,1019,821,48,608,77,1006,212,953,563,238,605,103,520,708,442,50,173,647,252,329,870,375,422,176,1001,327,993,587,195,972,575,992,317,478,262,78,563,858,268,104,160,503,105,369,143,697,870,893,1050,305,953,720,838,848,538,994,672,103,864,319,114,205,324,541,168,944,32,272,37,322,496,1035,364,986,800,427,498,907,169,483,143,396,813,762,533,255,104,1007,78,505,246,911,519,962,230,172,992,556,369,563,225,904,653,124,580,444,529,672,319,241,972,363,462,998,598,666,926,212,18,810,992,1048,870,423,375,560,441,649,851,527,907,901,44,708,361,894,914,265,394,53,563,650,754,50,883,672,149,377,573,407,553,505,394,285,343,664,498,1015,932,822,34,800,321,74,944,720,576,985,275,261,578,1020,786,891,266,342,225,856,671,1041,706,595,552,225,105,666,414,303,810,153,503,701,422,104,394,87,901,535,646,266,843,654,672,517,131,919,1043,636,844,880,135,353,297,23,555,403,730,302,679,65,225,605,627,581,647,502,409,468,953,546,917,320,996,982,598,1048,693,342,869,396,285,990,263,394,545,1044,301,275,289,415,165,870,789,505,701,736,826,112,251,408,143,359,115,605,72,587,213,62,838,1045,698,1020,48,1048,841,284,793,992,576,977,666,809,980,231,462,545,930,314,1037,398,348,749,672,371,605,970,762,479,2,56,13,540,379,901,810,931,36,605,672,129,812,52,581,1038,693,321,833,421,1040,924,764,756,86,608,236,856,395,576,409,359,284,386,996,626,371,291,98,264,599,1018,950,631,859,359,450,747,789,621,899,947,686,658,589,863,745,853,374,339,678,519,981,436,145,948,631,623,302,417,714,567,613,73,279,323,810,382,545,409,134,318,734,619,334,376,623,841,949,29,342,1042,286,743,658,807,503,105,1004,516,592,37,549,604,1015,924,923,846,808,872,582,308,760,642,997,221,996,973,462,644,907,970,493,524,48,74,710,479,810,370,420,704,806,190,248,493,693,309,145,92,22,703,810,602,452,712,725,576,997,856,166,36,339,975,278,91,494,287,977,234,42,160,28,704,886,619,943,895,194,705,629,23,681,687,118,433,165,846,467,669,408,790,295,520,1017,145,339,36,596,631,316,227,425,271,704,819,335,589,524,808,1052,460,330,337,997,658,74,378,924,883,996,199,860,621,269,1035,543,210,827,292,248,74,1051,476,192,854,405,796,666,734,1004,983,762,939,3,608,689,738,772,38,411,751,145,208,31,351,596,454,925,284,599,952,750,99,688,335,556,705,493,461,739,557,551,258,716,657,804,792,286,854,942,463,248,331,692,905,366,704,588,665,528,513,318,66,797,246,154,475,93,165,80,603,432,588,220,107,189,631,443,331,90,840,416,589,277,1018,461,776,25,167,391,644,716,820,602,110,616,657,806,76,638,165,387,689,556,532,585,144,368,323,23,500,287,356,863,865,938,854,655,586,874,712,922,1002,908,1012,146,685,243,410,489,301,734,693,230,199,537,704,370,10,695,448,269,26,165,461,349,1016,666,298,1052,882,493,775,920,842,214,655,350,704,854,434,89,356,406,682,1016,165,36,959,672,438,995,839,189,637,447,766,746,850,644,1039,269,505,726,775,823,631,356,820,795,727,556,695,264,165,842,26,250,97,596,551,304,463,188,524,287,85,74,230,956,997,80,602,418,82,704,333,654,594,70,968,20,428,431,145,1012,146,356,151,161,551,717,331,590,18,133,426,269,665,23,719,227,341,630,453,900,1003,805,138,136,385,405,74,960,476,58,673,585,132,190,24,531,406,237,510,269,608,75,431,811,676,780,862,273,589,388,352,1012,1016,693,791,766,269,199,463,556,453,26,941,1013,25,712,912,165,654,999,888,431,717,856,769,439,451,189,1029,726,958,921,66,631,151,655,798,245,1049,633,590,768,565,630,901,418,642,719,1016,161,463,959,876,568,138,481,989,1012,1035,26,831,290,453,739,952,367,609,644,788,777,253,193,188,406,82,922,230,237,655,908,466,99,854,717,631,712,82,726,731,66,293,835,635,70,136,151,878,19,855,556,119,456,286,1016,269,744,350,954,934,837,70,665,794,776,162,229,928,921,181,1033,193,185,794,165,518,406,550,288,80,984,312,620,429,777,141,280,989,635,960,304,186,134,929,253,14,585,228,888,921,158,385,770,466,338,461,787,937,269,435,463,136,26,454,138,531,1031,832,117,340,453,889,1000,558,338,781,389,523,193,222,140,887,525,472,518,815,568,401,223,652,216,929,420,631,550,959,771,1013,665,924,668,779,57,834,141,999,280,431,232,328,100,239,449,781,312,991,357,955,854,222,518,6,570,39,473,766,933,244,384,1016,937,828,849,19,877,82,815,120,534,700,531,867,435,640,727,242,113,684,1030,70,110,769,116,174,257,27,852,744,816,913,699,472,550,600,338,0,799,648,476,184,466,963,384,715,431,566,643,624,661,531,1021,620,709,657,735,955,959,253,928,1030,568,100,218,472,384,854,17,707,412,82,283,770,700,132,673,518,881,934,512,829,600,413,661,675,522,630,389,203,802,286,311,737,0,486,1016,83,803,113,897,921,683,622,727,769,593,367,881,957,961,384,357,568,484,43,128,191,1000,260,868,959,531,476,971,966,794,620,964,110,113,7,466,60,946,152,630,829,482,733,41,419,577,455,518,222,784,683,531,392,675,568,100,888,918,61,726,1011,233,522,60,781,759,732,472,884,898,431,430,591,242,921,918,547,453,264,299,675,171,727,384,122,222,971,217,625,206,713,68,41,471,903,420,620,683,47,700,677,392,759,313,60,741,630,455,861,17,620,778,1046,41,218,531,0,882,247,542,367,834,568,347,815,191,136,228,82,193,41,898,1026,729,300,987,794,137,755,522,759,12,547,1008,362,969,677,728,383,601,765,488,767,67,94,267,935,253,218,656,164,466,675,1016,485,60,383,381,455,347,233,568,101,632,1024,294,967,384,113,35,404,346,847,152,755,727,817,785,765,597,17,927,1023,64,741,845,1026,531,784,201,41,274,816,974,71,508,183,729,522,267,347,988,253,571,536,164,830,156,170,430,219,113,281,937,548,569,1046,663,765,193,801,601,455,763,1009,256,1016,150,177,430,100,96,755,568,767,435,1026,675,313,64,816,150,23,531,784,402,83,247,413,485,630,971,1023,700,35,0,1021,235,817,216,138,94,946,571,1024,531,910,548,393,660,618,744,755,740,727,729,491,945,137,784,818,455,17,568,651,19,667,507,691,956,765,611,675,1034,218,383,413,393,201,577,961,69,480,1,1014,459,1008,974,164,663,531,572,910,23,937,46,618,59,267,300,100,765,4,882,111,102,47,740,466,547,430,1046,976,945,453,113,455,126,729,531,55,71,218,1022,700,209,137,759,967,691,5,755,966,690,413,663,940,470,514,979,727,667,384,612,1046,226,1032,347,547,345,765,64,544,201,779,111,531,784,1022,455,459,152,150,767,741,466,759,21,200,903,740,634,873,274,383,127,675,729,548,910,300,691,71,148,418,927,1032,752,885,966,611,424,755,906,929,571,724,663,940,1046,55,453,270,539,547,890,183,111,1025,224,8,782,956,662,509,784,397,148,630,247,198,455,564,465,1022,4,1028,816,207,100,515,531,466,667,729,1027,597,961,282,300,393,559,488,936,936,916,390,577,779,670,890,903,152,111,723,722,504,171,469,413,618,94,514,539,902,1014,506,300,727,470,430,547,610,218,463,100,767,54,276,892,976,643,30,201,530,185,455,885,615,951,539,515,1014,824,457,465,526,727,547,17,755,170,55,84,171,521,966,1016,1010,630,531,487,783,902,64,11,413,1046,694,1032,332,691,539,183,287,526,777,765,617,54,711,218,197,249,470,506,611,233,951,95,643,455,139,355,847,544,180,159,758,659,757,530,1014,910,424,892,784,610,978,875,201,458,639,547,614,111,721,108,437,178,71,612,559,254,430,890,397,782],"countries_of_origin":[336,480,442,104,259,259,418,454,104,56,123,424,480,480,454,442,336,454,145,145,145,336,145,388,480,388,77,326,77,480,145,480,336,259,480,259,259,418,336,145,454,480,454,454,145,480,480,480,336,480,1,336,1,145,145,145,384,259,145,480,442,336,311,480,480,480,442,480,480,1,480,145,86,86,84,86,123,11,442,480,25,336,346,480,123,510,259,210,388,145,145,336,39,259,259,480,294,480,480,480,126,480,39,86,86,56,388,442,145,336,336,145,454,508,3,126,126,77,1,388,480,127,336,454,336,455,413,126,301,259,259,311,145,326,480,365,259,86,11,480,336,259,210,365,336,86,442,123,336,388,123,26,126,365,301,210,404,126,1,388,126,363,361,39,145,336,91,503,11,326,442,126,25,480,480,365,126,126,388,442,365,365,145,480,259,336,388,145,388,210,145,480,507,339,510,39,480,1,61,363,259,480,139,210,130,480,336,404,336,127,442,17,326,388,388,123,39,480,365,311,200,259,365,77,301,442,210,480,346,259,454,326,388,365,39,326,413,197,63,123,86,454,259,480,126,0,259,480,326,454,326,480,365,336,404,86,210,145,480,38,123,321,336,18,336,311,86,135,480,365,77,388,454,43,365,301,480,294,389,424,413,77,1,346,510,480,365,336,346,311,388,210,145,365,210,454,25,11,454,326,454,365,259,123,326,39,442,388,126,480,480,480,294,301,37,386,149,259,84,210,442,510,454,139,126,480,480,326,346,259,380,413,365,311,1,424,346,104,382,86,404,365,11,454,480,145,259,37,77,425,86,480,442,346,250,145,336,63,135,454,210,404,442,259,326,328,1,11,480,480,301,311,56,365,77,509,480,11,400,442,86,219,86,388,326,145,268,301,480,388,47,454,357,418,259,77,365,85,475,480,77,510,1,311,346,454,39,454,510,480,404,442,365,77,145,346,1,210,126,388,210,301,454,358,38,104,25,259,326,306,424,388,413,39,480,254,346,510,424,86,442,311,1,400,321,346,3,346,346,223,454,301,413,365,77,25,454,480,259,404,343,210,391,259,480,480,384,321,210,365,86,326,336,413,510,388,301,104,382,13,454,167,346,123,145,385,247,480,336,77,39,126,37,145,424,1,259,306,400,93,77,145,243,126,83,336,346,413,311,346,258,306,210,145,259,1,454,301,49,365,259,480,38,480,210,39,86,123,301,77,442,454,346,126,145,176,326,480,311,413,1,454,346,365,365,259,501,480,39,442,18,123,126,1,311,145,454,37,345,454,365,197,132,442,39,77,424,413,301,388,294,259,259,259,145,39,259,454,128,126,91,360,78,86,413,357,461,270,259,259,442,413,424,480,346,112,145,311,336,145,336,259,285,110,442,77,145,454,346,336,56,120,145,1,86,145,388,510,39,321,311,126,294,480,336,176,454,336,259,316,86,114,311,336,259,80,336,145,259,145,510,77,126,294,77,323,270,259,480,365,413,442,44,511,145,336,49,480,126,77,311,336,336,259,270,145,145,104,321,336,86,365,413,480,480,259,77,194,259,1,345,123,442,321,145,346,336,413,210,259,60,480,311,86,336,39,43,79,480,480,466,126,194,424,86,454,480,126,451,480,210,145,213,217,259,34,346,24,336,39,145,346,311,480,259,480,260,365,413,49,321,365,210,176,336,259,480,103,336,49,56,210,28,311,336,210,413,77,480,454,259,480,480,86,418,126,27,336,480,346,480,480,58,210,145,49,126,175,151,294,311,413,480,480,259,336,454,336,321,86,336,388,326,365,346,49,25,126,145,145,311,259,336,37,288,454,210,259,480,480,480,480,480,480,480,145,145,120,365,413,454,86,480,49,84,294,400,231,39,357,336,213,477,311,193,336,388,399,336,294,126,480,311,86,336,145,91,145,210,480,326,126,57,480,145,364,480,442,259,480,311,480,91,126,176,304,301,49,510,145,59,145,164,336,454,259,336,205,340,302,368,480,510,346,480,91,86,336,311,390,336,130,136,294,457,210,480,413,18,259,164,480,480,404,415,347,480,96,27,355,145,145,311,18,480,510,454,81,145,480,259,100,86,480,103,18,163,413,326,164,410,374,86,130,346,145,145,204,480,510,351,170,480,480,151,145,145,259,311,413,86,294,454,480,346,336,145,58,259,313,448,151,346,126,176,270,139,480,423,145,64,259,82,145,99,480,346,213,336,210,503,259,311,168,480,480,86,259,121,469,126,480,130,394,259,326,168,145,145,210,59,470,291,259,365,362,351,480,480,23,454,311,259,411,283,454,336,326,145,126,311,94,43,200,303,299,104,145,503,408,86,125,480,18,58,168,259,49,48,1,356,480,502,510,480,145,513,145,365,346,18,480,456,490,39,480,327,210,194,145,254,259,447,403,1,90,480,145,18,281,145,294,311,480,145,350,91,346,362,168,454,259,365,480,145,285,486,43,214,387,365,300,366,480,180,402,132,64,313,413,145,151,126,480,421,259,294,114,5,409,213,262,21,145,86,480,514,126,344,52,39,365,442,480,145,374,346,183,490,480,346,18,277,145,480,145,145,259,72,145,278,460,168,413,75,365,346,458,36,77,480,480,294,458,459,294,65,363,116,480,480,156,346,480,168,336,239,202,145,87,145,480,145,493,408,240,444,126,6,287,453,348,145,145,52,244,480,246,286,259,480,254,70,480,18,434,494,351,18,282,475,86,480,166,336,145,145,145,336,145,294,259,259,259,19,348,346,475,49,145,307,438,397,185,336,177,145,486,375,438,480,326,259,266,173,425,346,330,294,29,294,270,491,480,373,131,493,480,336,182,145,280,145,419,424,365,294,268,305,512,228,174,117,145,261,294,479,254,141,346,29,145,203,145,270,277,480,70,22,320,126,240,425,145,176,11,310,336,162,480,145,354,270,254,330,480,191,254,259,49,18,365,294,145,346,145,493,2,18,480,114,479,480,108,138,438,224,145,75,145,336,215,264,283,476,496,290,241,480,395,54,329,192,324,365,145,336,216,480,306,435,145,171,151,68,281,130,259,274,376,148,107,200,42,368,218,369,64,145,309,324,245,168,103,281,450,334,494,480,449,479,368,365,365,169,352,145,146,164,346,476,23,254,476,150,130,168,330,480,434,294,486,213,240,259,480,270,487,376,231,145,206,172,336,27,145,141,240,480,74,436,54,263,333,238,227,365,40,168,111,480,336,164,145,52,200,482,97,330,66,365,200,502,269,164,467,308,165,210,365,297,87,219,480,365,377,9,336,8,376,480,464,480,294,433,488,365,393,254,147,275,306,322,222,209,27,480,145,119,145,358,64,480,233,252,54,504,1,391,294,145,470,210,122,420,346,27,142,495,145,267,145,191,66,318,137,431,438,101,480,14,434,254,145,368,67,480,254,254,432,376,376,396,207,315,210,480,480,49,41,199,312,145,71,337,346,480,145,7,31,10,39,452,95,412,480,254,145,325,473,105,379,20,66,88,187,289,103,236,210,279,126,126,506,157,210,309,346,253,145,294,391,212,145,481,195,346,176,465,365,377,64,279,102,313,376,176,160,434,468,480,346,365,321,372,145,137,156,30,143,115,11,145,145,18,161,480,359,295,14,196,53,376,159,376,427,177,114,480,480,368,480,480,255,12,396,346,273,480,98,176,480,401,462,398,499,145,493,346,154,237,211,176,480,109,265,365,480,73,145,373,58,49,30,480,221,284,341,434,50,49,276,4,151,179,254,201,230,471,271,392,145,358,145,406,281,145,351,145,478,311,68,505,319,480,365,151,62,294,43,427,177,330,272,134,52,27,294,177,410,376,152,191,181,145,426,480,483,89,145,91,376,480,146,368,314,188,151,229,440,379,161,480,320,480,443,480,270,335,474,437,489,378,381,346,145,68,342,58,155,438,365,368,145,133,232,480,124,416,266,248,43,130,240,376,353,242,429,27,145,15,49,145,66,498,145,145,151,272,480,194,368,376,151,118,75,151,376,365,346,259,259,383,315,178,158,153,365,497,186,330,184,226,144,145,32,145,463,76,18,441,480,490,151,151,346,407,484,376,35,55,417,145,376,106,338,329,210,346,198,428,480,235,27,292,145,446,439,145,103,249,480,16,294,346,365,140,472,234,349,151,145,251,480,367,225,351,272,500,208,480,298,145,257,64,422,317,151,151,357,210,480,45,480,346,113,51,331,52,296,424,405,151,480,145,445,492,346,151,69,176,254,46,371,129,197,86,293,480,103,190,332,330,126,33,92,130,430,145,12,365,145,256,376,210,130,151,189,145,370,151,485,220,493,414],"languages":[268,58,373,16,89,58,338,347,17,117,0,341,115,85,347,373,271,347,194,186,186,268,186,156,58,156,14,254,13,132,186,58,270,68,58,58,58,338,268,186,349,89,347,347,186,58,58,58,268,58,156,268,156,186,186,204,186,58,186,58,373,268,259,80,58,58,373,58,68,156,58,221,26,30,26,26,0,26,335,115,186,268,280,58,0,365,58,186,156,186,203,268,338,89,58,58,76,58,58,89,156,58,338,26,26,200,156,378,186,268,268,186,347,156,156,156,156,13,156,156,58,156,274,347,115,347,326,156,55,58,58,259,186,316,92,294,58,26,26,58,268,89,186,294,276,26,373,0,268,156,0,234,156,294,54,186,128,156,156,156,156,58,58,338,186,268,26,80,26,254,373,159,186,58,58,294,156,156,156,373,294,294,186,99,58,268,156,186,156,207,203,58,156,268,367,338,58,156,68,274,58,68,179,39,156,77,268,219,268,156,373,52,254,156,156,0,338,58,294,259,200,58,294,13,54,360,186,89,268,58,347,257,156,294,338,254,326,220,156,0,26,347,58,58,156,359,58,58,254,347,254,58,294,268,322,26,186,227,58,7,0,112,268,58,268,259,26,156,73,294,13,156,347,338,294,54,58,58,156,341,326,13,156,268,367,58,294,268,268,259,156,186,186,294,186,347,321,26,347,10,347,294,58,0,316,338,373,156,156,80,116,64,70,54,4,0,58,58,26,186,373,366,347,179,156,58,89,254,268,58,0,327,294,259,156,341,268,20,363,26,128,294,43,347,58,194,58,4,13,341,26,58,373,268,0,186,268,156,156,347,186,47,373,92,10,255,156,29,131,58,54,259,186,294,13,156,58,26,318,373,26,232,26,156,254,200,80,54,58,156,338,347,268,338,89,13,294,5,394,68,13,367,156,259,275,347,338,347,258,58,322,375,294,13,186,277,156,186,156,156,186,79,347,58,4,16,186,58,254,394,341,58,326,338,58,89,276,367,341,26,373,259,156,318,249,271,156,268,268,186,347,54,326,294,50,186,349,58,89,322,58,186,159,58,58,58,0,249,186,294,26,10,268,326,367,156,54,16,383,26,347,186,274,0,186,0,186,58,268,13,338,156,4,200,null,156,58,394,319,26,13,186,239,164,156,268,280,328,259,268,186,394,186,186,58,156,347,54,186,294,58,58,4,58,187,338,26,0,56,13,373,299,268,156,238,200,256,58,259,326,156,351,268,294,295,58,89,120,338,373,58,0,156,156,259,186,347,4,274,347,294,245,156,381,338,364,341,334,54,156,58,58,139,58,186,338,58,348,58,156,26,135,13,26,326,268,347,211,98,58,373,330,341,58,268,25,186,259,268,206,268,58,58,21,374,13,186,347,268,268,186,187,186,80,26,186,156,345,338,249,259,156,58,58,268,186,347,268,58,266,26,22,265,268,58,13,268,235,58,186,367,13,159,80,13,249,58,58,58,294,326,373,338,367,186,268,58,80,160,13,264,270,274,58,136,186,186,16,249,268,30,294,326,58,115,97,13,242,58,156,268,0,376,249,151,268,268,329,186,58,186,125,259,26,268,338,338,13,58,58,0,161,186,341,26,347,58,156,145,58,268,186,225,186,58,318,122,58,268,338,186,274,260,58,58,58,66,294,326,58,249,295,186,26,274,89,89,58,268,186,186,186,318,261,268,241,326,13,75,349,99,58,58,26,338,159,186,268,58,268,113,58,186,167,186,186,156,192,186,58,259,336,58,58,58,268,347,280,249,27,268,168,391,294,269,186,186,156,186,186,259,68,268,4,0,347,200,58,58,58,58,58,58,58,58,194,186,0,294,332,347,26,58,200,26,58,318,156,338,83,268,203,394,259,19,268,159,186,268,120,156,58,259,30,268,null,26,225,186,58,254,156,26,80,203,273,58,373,58,58,259,80,31,163,39,54,54,186,367,186,200,186,186,292,347,133,268,200,268,77,294,58,367,58,58,58,39,268,259,164,268,164,156,149,347,199,58,326,58,58,186,58,105,380,326,268,115,45,318,284,186,186,259,58,58,372,349,156,186,58,92,58,26,80,137,59,338,329,65,186,184,294,26,156,268,186,186,43,58,367,268,225,99,142,186,186,186,89,259,326,26,58,313,141,268,268,205,58,58,44,370,186,268,164,92,89,179,58,340,186,394,58,156,186,37,154,276,186,270,225,84,130,259,197,95,58,26,58,186,390,156,58,156,171,58,10,186,186,186,186,186,388,123,58,294,290,268,58,58,148,347,259,58,183,58,356,268,11,200,156,259,80,338,58,56,58,62,186,80,58,58,187,58,58,186,211,58,58,103,159,268,58,295,371,58,186,34,200,294,268,58,58,354,120,338,58,254,186,186,186,200,58,379,268,156,48,58,186,58,109,186,281,259,58,325,268,33,285,291,186,300,58,294,58,186,115,58,338,282,9,155,146,294,58,209,58,156,394,260,329,186,186,156,58,338,58,58,23,164,58,270,30,58,186,26,119,346,156,115,211,338,294,373,58,186,124,268,68,68,58,268,58,58,186,123,186,200,58,394,186,200,347,186,326,156,294,268,347,315,15,58,80,58,347,351,58,394,58,71,58,58,189,268,58,210,268,236,311,186,194,200,152,186,58,58,200,373,170,156,68,392,268,198,186,186,347,58,347,58,58,58,58,394,58,58,347,87,280,58,60,402,41,58,186,268,null,186,186,268,186,58,58,58,58,58,268,279,394,110,200,394,347,156,225,268,186,210,58,302,354,84,314,58,58,186,343,186,174,58,320,58,58,58,58,402,156,89,80,268,246,186,81,186,214,341,294,58,58,78,368,8,394,58,186,142,58,394,58,182,268,186,186,301,186,58,93,129,394,58,58,156,229,244,186,186,42,399,268,58,58,186,216,58,58,174,58,80,58,58,58,58,294,140,186,276,186,200,156,58,58,18,394,58,16,58,347,186,186,156,186,271,57,362,58,394,89,121,237,115,156,108,174,89,249,294,200,268,200,58,394,26,186,186,186,394,58,157,58,80,303,240,69,114,338,294,58,294,403,218,401,250,347,200,86,58,382,178,58,80,378,398,294,295,294,200,268,186,194,193,268,126,95,84,400,12,165,226,177,58,350,120,58,225,200,58,58,64,58,308,213,222,252,206,268,186,186,179,338,58,396,352,58,138,174,75,3,294,338,186,89,68,268,186,186,200,186,58,351,337,404,294,89,58,74,237,388,402,217,225,294,172,30,190,61,298,303,156,268,100,303,58,386,150,58,369,58,294,156,58,186,58,396,111,303,310,186,58,186,58,186,268,394,58,80,394,153,63,156,156,80,187,388,268,187,338,268,186,181,89,186,58,203,58,395,107,156,341,347,53,58,51,347,186,186,294,58,80,89,208,367,303,303,38,249,263,186,134,58,96,123,159,259,191,394,293,274,58,186,156,243,164,338,385,73,184,68,58,230,251,388,58,305,89,394,46,123,58,72,185,186,89,159,296,58,3,187,397,270,247,186,58,173,211,187,64,189,289,186,387,295,303,394,61,349,259,304,200,187,349,388,80,272,294,249,294,186,156,0,186,186,58,26,186,228,58,89,58,110,58,200,0,58,305,200,306,341,106,35,58,58,294,58,58,95,36,162,274,58,58,349,186,58,320,187,156,58,194,58,287,200,194,223,194,80,147,91,294,130,396,227,294,203,58,189,89,294,107,281,347,58,200,58,156,200,92,67,215,188,389,58,58,384,133,186,89,58,186,276,200,394,267,396,88,94,123,294,200,82,58,338,341,186,176,58,156,200,186,58,200,184,308,220,115,104,186,341,58,58,196,200,28,303,58,200,294,262,354,186,212,358,127,231,89,89,58,377,80,58,175,388,357,58,304,1,268,186,394,268,201,233,351,294,295,186,160,218,58,0,331,73,393,339,156,102,304,288,90,342,187,186,58,200,186,394,118,225,186,211,58,58,186,294,307,186,24,169,200,303,294,115,58,58,312,101,89,186,144,297,58,31,174,253,0,353,186,186,247,186,80,58,351,58,89,186,195,268,322,58,303,235,58,333,224,309,174,278,174,200,269,102,344,58,95,225,143,186,0,355,200,58,248,58,106,58,283,295,180,388,186,276,186,202,2,58,295,394,286,61,49,317,58,58,186,156,394,338,58,186,186,58,227,58,338,58,268,16,58,174,58,58,341,323,186,58,186,0,58,268,186,394,187,89,338,295,158,166,26,58,58,89,361,174,174,156,234,6,156,324,186,40,294,186,186,303,186,156,186,347,194,294,186,58,231,58,32],"minutes":[30,68,40,18,26,78,58,31,25,53,46,1,54,50,56,41,23,29,25,36,50,40,35,76,15,42,19,62,36,42,40,75,43,44,41,46,34,42,35,40,48,38,26,35,24,28,26,7,31,39,25,42,25,32,45,45,30,48,22,48,38,45,10,26,68,56,36,50,22,32,31,63,45,40,40,30,50,35,25,41,8,0,44,39,45,50,36,32,51,52,60,48,9,35,35,13,44,9,62,78,30,37,32,48,21,42,35,30,30,45,39,46,35,36,40,28,32,34,52,25,29,38,37,60,36,45,26,30,20,30,73,52,28,65,54,26,36,37,39,43,50,25,42,61,45,53,43,65,42,52,60,30,15,51,16,55,40,35,18,25,44,24,30,49,44,29,34,53,45,126,63,18,25,54,39,69,28,15,32,55,37,52,44,35,26,54,23,35,50,71,54,21,30,25,20,45,17,41,38,30,45,30,14,78,32,42,69,27,47,32,34,42,71,53,51,55,12,58,29,47,40,55,38,35,35,30,40,35,42,13,20,46,40,70,64,10,48,39,17,45,43,39,33,9,30,35,31,21,85,48,89,45,42,60,36,50,55,58,58,77,15,41,37,41,78,49,55,31,30,40,37,43,32,21,35,30,44,45,35,25,38,47,35,25,72,57,43,55,31,35,40,26,18,30,60,44,34,40,47,65,51,66,19,66,60,130,49,39,15,49,93,60,43,40,17,35,33,39,14,62,36,22,50,34,41,77,43,6,40,49,30,31,58,33,16,50,50,59,29,38,24,11,47,28,32,41,53,42,25,56,39,51,15,38,23,36,48,98,62,35,56,36,24,52,51,92,40,49,85,55,52,41,2,73,40,30,43,32,26,38,40,30,24,37,60,39,49,28,58,34,40,40,44,26,57,16,37,31,30,119,35,61,17,24,84,28,44,23,47,90,34,29,36,20,30,113,36,71,20,31,31,31,36,50,38,33,23,43,101,23,16,36,32,30,68,60,72,41,50,42,52,36,20,29,60,41,31,61,42,32,37,31,50,38,38,30,31,41,67,30,24,34,31,41,79,51,30,20,30,39,24,33,45,38,28,35,50,45,4,37,35,48,66,40,30,123,29,113,48,36,38,25,31,7,14,32,40,43,59,17,44,28,38,30,55,17,124,32,20,30,25,60,34,30,32,25,60,27,45,73,74,69,90,74,70,60,50,60,72,20,41,33,33,25,53,31,35,23,33,5,30,18,58,87,44,58,40,46,43,58,25,45,52,13,20,15,79,29,50,31,121,40,34,28,33,68,94,29,36,45,59,63,49,25,32,49,54,77,59,27,27,129,25,26,119,60,38,45,59,37,47,135,40,46,58,52,80,30,29,42,39,45,51,40,31,43,31,56,40,44,36,35,26,18,27,21,50,34,51,30,50,20,72,36,29,24,85,38,29,30,33,23,31,34,36,13,45,34,48,33,32,11,34,45,14,60,31,35,50,39,20,55,40,24,45,35,39,35,48,38,20,46,36,51,71,27,50,33,40,65,39,70,44,50,55,56,60,67,35,45,47,70,41,25,33,42,55,49,40,44,29,56,40,26,47,40,36,39,53,49,37,23,44,61,26,128,30,50,58,51,36,30,58,38,41,35,70,49,62,35,40,65,28,33,56,50,40,50,28,30,12,69,33,46,56,44,48,34,65,55,25,35,65,27,61,50,51,41,44,107,94,28,30,35,42,40,36,43,54,64,43,30,40,70,132,55,30,12,30,117,29,64,52,40,48,10,40,38,40,32,48,67,86,40,70,41,21,47,67,50,55,55,48,58,5,38,60,32,53,44,39,17,50,63,52,55,42,116,44,70,98,50,51,49,59,55,20,22,52,66,43,58,42,10,42,60,50,35,55,33,45,30,38,114,60,38,42,66,63,51,80,34,41,54,25,44,64,40,37,87,30,37,68,65,47,108,67,40,31,45,47,16,54,53,33,40,62,60,46,50,45,64,39,53,67,59,59,43,50,104,124,50,38,61,49,137,50,23,62,26,64,66,87,35,71,45,34,82,51,68,30,60,13,40,54,56,138,70,56,62,30,29,20,63,70,47,40,27,35,50,40,119,28,37,90,50,65,40,34,34,60,27,53,40,24,42,63,65,31,96,45,80,31,133,71,56,122,47,44,86,36,30,57,52,64,41,95,63,110,3,65,56,67,38,98,37,70,33,47,90,62,37,42,28,64,33,50,39,43,47,42,67,35,43,70,39,25,49,77,77,40,57,63,47,70,65,45,32,49,55,81,32,30,48,42,78,25,80,28,47,46,85,59,31,60,72,44,30,52,30,40,55,60,52,34,35,49,117,60,52,65,60,60,76,55,50,84,22,67,48,38,37,81,47,50,46,45,41,127,30,32,44,89,58,60,60,51,24,38,65,34,30,47,40,27,49,68,67,58,26,93,45,80,58,38,59,74,43,65,45,64,52,83,101,45,58,89,46,80,24,47,50,60,48,30,44,48,97,67,32,52,42,60,34,128,60,82,58,97,59,59,63,29,56,21,50,113,50,34,40,55,37,41,31,78,77,45,48,35,36,78,130,30,58,33,55,58,50,21,34,52,65,55,65,44,56,50,40,52,45,42,37,35,72,136,30,38,83,32,65,98,50,32,67,37,40,119,73,90,82,50,54,79,33,47,51,55,37,45,25,64,74,111,27,38,80,53,59,30,45,82,86,43,46,36,15,100,67,35,51,51,71,30,27,61,64,40,65,43,32,73,57,57,101,25,34,78,65,65,75,94,81,37,51,39,22,48,43,56,32,40,61,61,67,48,35,79,31,44,52,38,49,58,31,40,78,50,31,115,110,80,48,99,117,40,38,64,56,35,20,58,57,30,42,76,58,62,70,33,40,65,63,46,47,68,48,36,29,33,78,40,65,68,40,35,63,62,52,44,52,41,57,43,64,18,62,35,70,41,58,45,53,77,57,59,87,50,36,56,53,56,77,45,64,35,58,58,47,72,62,56,12,56,50,62,81,46,102,66,49,48,87,74,35,102,52,41,48,50,77,58,80,97,35,132,35,40,79,57,38,57,54,119,50,47,38,28,70,55,94,112,59,71,72,37,45,75,71,32,39,59,67,87,56,38,52,64,25,30,44,56,64,94,30,57,65,68,60,60,69,37,40,69,45,43,64,37,73,35,52,39,38,46,29,90,32,55,85,45,117,21,47,44,26,39,35,78,37,45,67,40,42,33,67,55,50,69,51,50,81,66,67,44,62,40,28,46,40,75,60,33,58,44,62,95,36,22,38,46,57,62,41,30,29,31,35,37,69,79,40,55,63,64,61,79,47,83,43,58,56,31,38,52,63,96,42,56,18,63,52,53,80,85,98,67,61,53,35,62,67,81,90,52,31,37,35,62,25,36,63,82,24,85,36,79,55,57,97,41,61,74,32,68,52,77,50,81,46,27,45,53,53,15,64,27,64,50,92,30,49,48,74,59,56,84,101,63,93,45,44,56,67,49,60,49,95,48,68,78,70,69,88,46,62,48,78,38,79,54,49,79,50,49,67,49,47,51,32,120,97,40,42,31,47,68,62,60,75,27,33,75,36,45,67,41,40,79,58,52,67,64,49,29,60,55,92,55,55,37,56,49,34,70,64,60,55,56,41,47,67,55,58,53,41,45,44,35,57,81,119,36,70,62,55,30,63,61,60,70,44,57,10,52,35,74,61,49,50,80,51,79,90,62,90,64,62,75,36,128,58,33,55,74,31,49,53,45,46,64,45,47,66,61,59,50,67,31,64,103,86,68,70,64,40,39,37,53,63,62,50,85,60,58,45,38,112,70,57,102,83,46,32,42,47,41,69,83,47,47,67,60,59,33,61,52,91,56,29,40,125,40,75,88,66,43,53,76,68,28,55,66,61,59,72,73,42,79,37,29,113,46,71,53,40,72,93,42,37,25,44,45,59,131,53,101,62,59,41,41,44,30,80,56,41,57,76,41,40,134,66,10,67,68,109,81,71,52,118,49,73,67,49,41,47,38,57,45,27,76,52,85,70,47,48,53,59,68,54,69,44,47,28,48,79,58,87,105,66,57,105,65,47,75,28,87,56,66,83,91,45,27,65,50,60,35,67,21,129,44,70,75,50,47,57,64,131,74,53,45,50,79,59,43,70,51,68,104,106,21,78,60,78,55,31,76,55,60,108,59,80,45,75,68,58,55,69,88,57,45,100,46,46,98,60,54,55,89,67,50,41,57,45,71,51,67,107,75,86,60,55,67,54,80,96,79,99,38,82,70,50,95,54,129,35,22]},"striping":{"stub":false,"body":false},"controls":{"sorting":true,"search":true,"resizing":true,"selection":null,"bar":true},"pagination":{"enabled":true,"page_size":10,"page_sizes":[10,25,50,100],"size_select":true,"info":true,"type":"jump"},"display":{"highlight":true,"compact":false,"wrap":"auto","monospace":false,"parts":false,"row_numbers":false,"row_start":0,"dimensions":false,"data_kind":"Polars DataFrame"},"layout":{"height":null,"responsive":"auto","stack_below":420},"filters":[{"column":"year","type":"range","values":[1946,1947,1949,1951,1952,1953,1954,1955,1956,1957,1958,1959,1960,1961,1962,1963,1964,1965,1966,1967,1968,1969,1970,1971,1972,1973,1974,1975,1976,1977,1978,1979,1980,1981,1982,1983,1984,1985,1986,1987,1988,1989,1990,1991,1992,1993,1994,1995,1996,1997,1998,1999,2000,2001,2002,2003,2004,2005,2006,2007,2008,2009,2010,2011,2012,2013,2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024,2025,2026],"missing":[]},{"column":"director","type":"text","values":null,"missing":[]},{"column":"countries_of_origin","type":"text","values":null,"missing":[]},{"column":"minutes","type":"range","values":[11,21,30,59,60,62,63,64,65,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,173,174,175,176,177,178,179,180,181,183,184,185,186,188,193,195,196,197,200,212,217,219,232,234,238,260,275],"missing":[]}],"profiles":[],"view":{"filter":null,"sort":[{"column":"year","descending":true}],"hidden":[],"group_by":null},"export":{"formats":["csv","clipboard"],"filename":"cannes-films","code":null},"view_state":{"url":false,"storage":false,"key":null,"undo":false},"details":[],"link":null,"colors":[]}</script>
</gt-table>

The table opens with the most recent festival at the top. The filter
buttons under the `Year` and `Minutes` labels narrow those columns to a
range, and the director and country columns accept text to match. The
export button in the control bar downloads the rows that remain after
filtering, in the order shown, or copies them to the clipboard as a
table that can be pasted into a document or a spreadsheet. The other
export formats are TSV, JSON, and code, and the last of these copies the
Polars, Pandas, or Narwhals code that filters and sorts the original
data in the way the reader's view does.

Paging through the table, you may notice that its height stays the same
from page to page, even though some titles and lists of languages are
much longer than others. This is how `GTI` tables behave by default:
every row is given the same number of lines, as many as the data needs
(up to four), and any text that is still too long ends in an ellipsis
and appears in full in a tooltip. A page with fewer rows, such as the
last one or one that remains after a filter, is kept as tall as a full
page.

This spares readers a common frustration with interactive tables. In
many of them, each row is as tall as its longest cell, so the table
grows and shrinks as readers page, sort, and filter, and the page
controls below it move each time, so that a reader clicking through the
pages has to keep finding the buttons again. The tables that avoid this
mostly do so by keeping every row to a single line, which would cut
short much of the text in a table like this one. Here the control bar
stays in one place, and its page counter can also be dragged sideways
(with a mouse or a finger) to move through many pages at once.

## Filtering, querying, and keeping the view

The `i_cols_filter()` method gives each column passed to it a filter
button below its label. The kind of filter depends on the column's data
unless `type=` names one: text matching for strings, a checklist of
values (a facet) for categorical columns or for text columns with only a
few distinct values, a numeric range, a pair of date fields, or a choice
of true or false for booleans. Facets, ranges, dates, and booleans
operate on the column's underlying values rather than on its formatted
text, so a range filter on a currency column compares numbers and not
strings with currency symbols in them.

<p style="text-align: center;"><img src="assets/gti-filters.webp" alt="Five kinds of column filter in GTI tables. A code panel shows calls of i_cols_filter() with type set to text, facet, range, date, and bool. Around it, each filter is shown open beneath its column label: a checklist of car makes with a row count beside each and three makes checked, a text field containing the word rain, a pair of date and time fields, at-least and at-most fields for the temperature, and a choice of any, yes, or no for gusts, each with its number of rows."></p>

The `gibraltar` dataset holds half-hourly weather readings from
Gibraltar's airport in May 2023. Below, its date and time columns are
combined into a single datetime column, and a new boolean column records
whether there were gusts. The conditions get a text filter (there are 22
distinct conditions, too many for a checklist), and the remaining
columns get the filter their types imply. The `filter=` argument of
`i_view()` sets the table to open with only the rainy readings from the
20th of the month onward.

```python
weather = (
    data.pl.gibraltar
    .with_columns(
        when=pl.concat_str(["date", "time"], separator=" ").str.to_datetime("%Y-%m-%d %H:%M"),
        gusts=pl.col("wind_gust") > 0,
    )
    .select("when", "condition", "temp", "humidity", "wind_speed", "pressure", "gusts")
)

(
    GTI(weather, id="gibraltar")
    .tab_header(title="Gibraltar weather, May 2023", subtitle="Half-hourly readings at the airport")
    .cols_label(
        when="Time", condition="Condition", temp="Temp. (°C)", humidity="Humidity",
        wind_speed="Wind (m/s)", pressure="Pressure (hPa)", gusts="Gusts",
    )
    .fmt_datetime(columns="when", date_style="day_m", time_style="Hm")
    .fmt_percent(columns="humidity", decimals=0)
    .fmt_number(columns="pressure", decimals=1, use_seps=False)
    .fmt_tf(columns="gusts", tf_style="yes-no")
    .i_cols_filter(columns="condition", type="text")
    .i_cols_filter(columns=["when", "temp", "humidity", "wind_speed", "pressure", "gusts"])
    .i_view(filter='condition contains "rain" and when >= "2023-05-20"')
    .i_view_state()
)
```

<gt-table data-gti-bar data-gti-tokens>
<div id="gibraltar" style="padding-left:0px;padding-right:0px;padding-top:10px;padding-bottom:10px;overflow-x:auto;overflow-y:auto;width:auto;height:auto;">
<style>
#gibraltar table {
          font-family: var(--gt-font-family, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif);
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
#gibraltar {
  --_gt-background: var(--gt-table-background-color, var(--gt-color-background, #FFFFFF));
  --_gt-border: var(--gt-color-border, #D3D3D3);
  --_gt-border-strong: var(--gt-color-border-strong, #A8A8A8);
  --_gt-stripe: var(--gt-color-stripe, #F4F4F4);
  --_gt-text-dark: var(--gt-table-font-color, var(--gt-color-foreground, #333333));
  --_gt-text-light: var(--gt-table-font-color-light, #FFFFFF);
  --_gt-font-color-table: var(--_gt-text-dark);
  --_gt-font-color-heading: var(--_gt-text-dark);
  --_gt-font-color-column-labels: var(--_gt-text-dark);
  --_gt-font-color-row-group: var(--_gt-text-dark);
  --_gt-font-color-stub: var(--_gt-text-dark);
  --_gt-font-color-stub-row-group: var(--_gt-text-dark);
  --_gt-font-color-summary-row: var(--_gt-text-dark);
  --_gt-font-color-grand-summary-row: var(--_gt-text-dark);
  --_gt-font-color-footnotes: var(--_gt-text-dark);
  --_gt-font-color-source-notes: var(--_gt-text-dark);
  --_gt-font-color-row-striping: var(--_gt-text-dark);
}
@supports (color: light-dark(#000, #fff)) {
  #gibraltar {
    --_gt-background: light-dark(var(--gt-table-background-color, var(--gt-color-background, #FFFFFF)), var(--gt-table-background-color, var(--gt-color-background, #1E1E1E)));
    --_gt-border: light-dark(var(--gt-color-border, #D3D3D3), var(--gt-color-border, #4A4A4A));
    --_gt-border-strong: light-dark(var(--gt-color-border-strong, #A8A8A8), var(--gt-color-border-strong, #6E6E6E));
    --_gt-stripe: light-dark(var(--gt-color-stripe, #F4F4F4), var(--gt-color-stripe, #2A2A2A));
    --_gt-text-dark: light-dark(var(--gt-table-font-color, var(--gt-color-foreground, #333333)), var(--gt-table-font-color, #333333));
    --_gt-text-light: light-dark(var(--gt-table-font-color-light, #FFFFFF), var(--gt-table-font-color-light, var(--gt-color-foreground, #E0E0E0)));
    --_gt-font-color-table: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-heading: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-column-labels: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-grand-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-footnotes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-source-notes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-striping: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
  }
}
@layer {
  body[data-jp-theme-light="false"] #gibraltar,
  body.vscode-dark #gibraltar,
  body.vscode-high-contrast:not(.vscode-high-contrast-light) #gibraltar,
  body.quarto-dark #gibraltar,
  [data-bs-theme="dark"] #gibraltar,
  body.dark-theme[data-theme="dark"] #gibraltar {
    color-scheme: dark;
  }
  body[data-jp-theme-light="true"] #gibraltar,
  body.vscode-light #gibraltar,
  body.vscode-high-contrast-light #gibraltar,
  body.quarto-light #gibraltar,
  [data-bs-theme="light"] #gibraltar,
  body.light-theme[data-theme="light"] #gibraltar {
    color-scheme: light;
  }
}
@scope (body[data-jp-theme-light="false"], body.vscode-dark, body.vscode-high-contrast:not(.vscode-high-contrast-light), body.quarto-dark, [data-bs-theme="dark"], body.dark-theme[data-theme="dark"]) {
  #gibraltar {
    color-scheme: dark;
  }
}
@scope (body[data-jp-theme-light="true"], body.vscode-light, body.vscode-high-contrast-light, body.quarto-light, [data-bs-theme="light"], body.light-theme[data-theme="light"]) {
  #gibraltar {
    color-scheme: light;
  }
}
#gibraltar thead, #gibraltar tbody, #gibraltar tfoot, #gibraltar tr, #gibraltar td, #gibraltar th { border-style: none; }
#gibraltar tr { background-color: transparent; }
#gibraltar p { margin: 0; padding: 0; }
 #gibraltar .gt_table { display: table; border-collapse: collapse; line-height: normal; margin-left: var(--gt-table-margin-left, auto); margin-right: var(--gt-table-margin-right, auto); color: var(--_gt-font-color-table); font-size: var(--gt-table-font-size, var(--gt-font-size, 16px)); font-weight: var(--gt-table-font-weight, normal); font-style: var(--gt-table-font-style, normal); background-color: var(--_gt-background); width: var(--gt-table-width, auto); border-top-style: var(--gt-table-border-top-style, solid); border-top-width: var(--gt-table-border-top-width, 2px); border-top-color: var(--gt-table-border-top-color, var(--_gt-border-strong)); border-right-style: var(--gt-table-border-right-style, none); border-right-width: var(--gt-table-border-right-width, 2px); border-right-color: var(--gt-table-border-right-color, var(--_gt-border)); border-bottom-style: var(--gt-table-border-bottom-style, solid); border-bottom-width: var(--gt-table-border-bottom-width, 2px); border-bottom-color: var(--gt-table-border-bottom-color, var(--_gt-border-strong)); border-left-style: var(--gt-table-border-left-style, none); border-left-width: var(--gt-table-border-left-width, 2px); border-left-color: var(--gt-table-border-left-color, var(--_gt-border)); }
 #gibraltar .gt_caption { padding-top: 4px; padding-bottom: 4px; }
 #gibraltar .gt_title { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-title-font-size, 125%); font-weight: var(--gt-heading-title-font-weight, initial); padding-top: var(--gt-heading-padding, 4px); padding-bottom: var(--gt-heading-padding, 4px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-bottom-color: var(--_gt-background); border-bottom-width: 0; }
 #gibraltar .gt_subtitle { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-subtitle-font-size, 85%); font-weight: var(--gt-heading-subtitle-font-weight, initial); padding-top: calc(var(--gt-heading-padding, 4px) - 1px); padding-bottom: calc(var(--gt-heading-padding, 4px) + 1px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-top-color: var(--_gt-background); border-top-width: 0; }
 #gibraltar .gt_heading { background-color: var(--gt-heading-background-color, var(--_gt-background)); text-align: var(--gt-heading-align, center); border-bottom-color: var(--_gt-background); border-left-style: var(--gt-heading-border-lr-style, none); border-left-width: var(--gt-heading-border-lr-width, 1px); border-left-color: var(--gt-heading-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-heading-border-lr-style, none); border-right-width: var(--gt-heading-border-lr-width, 1px); border-right-color: var(--gt-heading-border-lr-color, var(--_gt-border)); }
 #gibraltar .gt_bottom_border { border-bottom-style: var(--gt-heading-border-bottom-style, solid); border-bottom-width: var(--gt-heading-border-bottom-width, 2px); border-bottom-color: var(--gt-heading-border-bottom-color, var(--_gt-border)); }
 #gibraltar .gt_col_headings { border-top-style: var(--gt-column-labels-border-top-style, solid); border-top-width: var(--gt-column-labels-border-top-width, 2px); border-top-color: var(--gt-column-labels-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-column-labels-border-lr-style, none); border-left-width: var(--gt-column-labels-border-lr-width, 1px); border-left-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-border-lr-style, none); border-right-width: var(--gt-column-labels-border-lr-width, 1px); border-right-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); }
 #gibraltar .gt_col_heading { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); border-left-style: var(--gt-column-labels-vlines-style, none); border-left-width: var(--gt-column-labels-vlines-width, 1px); border-left-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-vlines-style, none); border-right-width: var(--gt-column-labels-vlines-width, 1px); border-right-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: calc(var(--gt-column-labels-padding, 5px) + 1px); padding-left: var(--gt-column-labels-padding-horizontal, 5px); padding-right: var(--gt-column-labels-padding-horizontal, 5px); overflow-x: hidden; }
 #gibraltar .gt_column_spanner_outer { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); padding-top: 0; padding-bottom: 0; padding-left: 4px; padding-right: 4px; }
 #gibraltar .gt_column_spanner_outer:first-child { padding-left: 0; }
 #gibraltar .gt_column_spanner_outer:last-child { padding-right: 0; }
 #gibraltar .gt_column_spanner { border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: var(--gt-column-labels-padding, 5px); overflow-x: hidden; display: inline-block; width: 100%; }
 #gibraltar .gt_spanner_row { border-bottom-style: hidden; }
 #gibraltar .gt_group_heading { padding-top: var(--gt-row-group-padding, 8px); padding-bottom: var(--gt-row-group-padding, 8px); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); text-transform: var(--gt-row-group-text-transform, inherit); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-row-group-border-left-style, none); border-left-width: var(--gt-row-group-border-left-width, 1px); border-left-color: var(--gt-row-group-border-left-color, var(--_gt-border)); border-right-style: var(--gt-row-group-border-right-style, none); border-right-width: var(--gt-row-group-border-right-width, 1px); border-right-color: var(--gt-row-group-border-right-color, var(--_gt-border)); vertical-align: middle; text-align: left; }
 #gibraltar .gt_empty_group_heading { padding: 0.5px; color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); vertical-align: middle; }
 #gibraltar .gt_from_md> :first-child { margin-top: 0; }
 #gibraltar .gt_from_md> :last-child { margin-bottom: 0; }
 #gibraltar .gt_row { padding-top: var(--gt-data-row-padding, 8px); padding-bottom: var(--gt-data-row-padding, 8px); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); margin: 10px; border-top-style: var(--gt-table-body-hlines-style, solid); border-top-width: var(--gt-table-body-hlines-width, 1px); border-top-color: var(--gt-table-body-hlines-color, var(--_gt-border)); border-left-style: var(--gt-table-body-vlines-style, none); border-left-width: var(--gt-table-body-vlines-width, 1px); border-left-color: var(--gt-table-body-vlines-color, var(--_gt-border)); border-right-style: var(--gt-table-body-vlines-style, none); border-right-width: var(--gt-table-body-vlines-width, 1px); border-right-color: var(--gt-table-body-vlines-color, var(--_gt-border)); vertical-align: middle; overflow-x: hidden; }
 #gibraltar .gt_stub { color: var(--_gt-font-color-stub); background-color: var(--gt-stub-background-color, var(--_gt-background)); font-size: var(--gt-stub-font-size, 100%); font-weight: var(--gt-stub-font-weight, initial); text-transform: var(--gt-stub-text-transform, inherit); border-right-style: var(--gt-stub-border-style, solid); border-right-width: var(--gt-stub-border-width, 2px); border-right-color: var(--gt-stub-border-color, var(--_gt-border)); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); }
 #gibraltar .gt_indent_1 { text-indent: var(--gt-stub-indent-length, 5px); }
 #gibraltar .gt_indent_2 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 2); }
 #gibraltar .gt_indent_3 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 3); }
 #gibraltar .gt_indent_4 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 4); }
 #gibraltar .gt_indent_5 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 5); }
 #gibraltar .gt_stub_row_group { color: var(--_gt-font-color-stub-row-group); background-color: var(--gt-stub-row-group-background-color, var(--_gt-background)); font-size: var(--gt-stub-row-group-font-size, 100%); font-weight: var(--gt-stub-row-group-font-weight, initial); text-transform: var(--gt-stub-row-group-text-transform, inherit); border-right-style: var(--gt-stub-row-group-border-style, solid); border-right-width: var(--gt-stub-row-group-border-width, 2px); border-right-color: var(--gt-stub-row-group-border-color, var(--_gt-border)); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); vertical-align: top; }
 #gibraltar .gt_row_group_first td { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #gibraltar .gt_row_group_first th { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #gibraltar .gt_striped { color: var(--_gt-font-color-row-striping); background-color: var(--gt-row-striping-background-color, var(--_gt-stripe)); }
 #gibraltar .gt_table_body { border-top-style: var(--gt-table-body-border-top-style, solid); border-top-width: var(--gt-table-body-border-top-width, 2px); border-top-color: var(--gt-table-body-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-table-body-border-bottom-style, solid); border-bottom-width: var(--gt-table-body-border-bottom-width, 2px); border-bottom-color: var(--gt-table-body-border-bottom-color, var(--_gt-border)); }
 #gibraltar .gt_summary_row { color: var(--_gt-font-color-summary-row); background-color: var(--gt-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-summary-row-text-transform, inherit); padding-top: var(--gt-summary-row-padding, 8px); padding-bottom: var(--gt-summary-row-padding, 8px); padding-left: var(--gt-summary-row-padding-horizontal, 5px); padding-right: var(--gt-summary-row-padding-horizontal, 5px); }
 #gibraltar .gt_first_summary_row { border-top-style: var(--gt-summary-row-border-style, solid); border-top-width: var(--gt-summary-row-border-width, 2px); border-top-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #gibraltar .gt_last_summary_row_top { border-bottom-style: var(--gt-summary-row-border-style, solid); border-bottom-width: var(--gt-summary-row-border-width, 2px); border-bottom-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #gibraltar .gt_grand_summary_row { color: var(--_gt-font-color-grand-summary-row); background-color: var(--gt-grand-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-grand-summary-row-text-transform, inherit); padding-top: var(--gt-grand-summary-row-padding, 8px); padding-bottom: var(--gt-grand-summary-row-padding, 8px); padding-left: var(--gt-grand-summary-row-padding-horizontal, 5px); padding-right: var(--gt-grand-summary-row-padding-horizontal, 5px); }
 #gibraltar .gt_first_grand_summary_row_bottom { border-top-style: var(--gt-grand-summary-row-border-style, double); border-top-width: var(--gt-grand-summary-row-border-width, 6px); border-top-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #gibraltar .gt_last_grand_summary_row_top { border-bottom-style: var(--gt-grand-summary-row-border-style, double); border-bottom-width: var(--gt-grand-summary-row-border-width, 6px); border-bottom-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #gibraltar .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #gibraltar .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #gibraltar .gt_left { text-align: left; }
 #gibraltar .gt_center { text-align: center; }
 #gibraltar .gt_right { text-align: right; font-variant-numeric: tabular-nums; }
 #gibraltar .gt_font_normal { font-weight: normal; }
 #gibraltar .gt_font_bold { font-weight: bold; }
 #gibraltar .gt_font_italic { font-style: italic; }
 #gibraltar .gt_super { font-size: 65%; }
 #gibraltar .gt_footnotes { color: var(--_gt-font-color-footnotes); background-color: var(--gt-footnotes-background-color, var(--_gt-background)); border-bottom-style: none; border-bottom-width: 2px; border-bottom-color: #D3D3D3; border-left-style: none; border-left-width: 2px; border-left-color: #D3D3D3; border-right-style: none; border-right-width: 2px; border-right-color: #D3D3D3; }
 #gibraltar .gt_footnote { margin: 0px; font-size: 90%; padding-top: 4px; padding-bottom: 4px; padding-left: 5px; padding-right: 5px; }
 #gibraltar .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #gibraltar .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #gibraltar .gt_footnote_marks { font-size: 75%; vertical-align: 0.4em; position: initial; }
 #gibraltar .gt_asterisk { font-size: 100%; vertical-align: 0; }
 #gibraltar .gt_table a { color: inherit; font-weight: inherit; text-decoration: underline; text-underline-position: under; text-underline-offset: auto; }
</style>
<table class="gt_table" aria-labelledby="gibraltar-title" aria-describedby="gibraltar-subtitle" data-quarto-disable-processing="true" data-quarto-bootstrap="false">
<thead>
  <tr class="gt_heading">
    <td colspan="7" class="gt_heading gt_title gt_font_normal" id="gibraltar-title">Gibraltar weather, May 2023</td>
  </tr>
  <tr class="gt_heading">
    <td colspan="7" class="gt_heading gt_subtitle gt_font_normal gt_bottom_border" id="gibraltar-subtitle">Half-hourly readings at the airport</td>
  </tr>
<tr class="gt_col_headings">
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="gibraltar-when">Time</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="gibraltar-condition">Condition</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="gibraltar-temp">Temp. (°C)</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="gibraltar-humidity">Humidity</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="gibraltar-wind_speed">Wind (m/s)</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="gibraltar-pressure">Pressure (hPa)</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_center" rowspan="1" colspan="1" scope="col" id="gibraltar-gusts">Gusts</th>
</tr>
</thead>
<tbody class="gt_table_body">
  <tr>
    <td headers="gibraltar-when" class="gt_row gt_right">1 May 00:20</td>
    <td headers="gibraltar-condition" class="gt_row gt_left">Fair</td>
    <td headers="gibraltar-temp" class="gt_row gt_right">18.9</td>
    <td headers="gibraltar-humidity" class="gt_row gt_right">68%</td>
    <td headers="gibraltar-wind_speed" class="gt_row gt_right">6.7</td>
    <td headers="gibraltar-pressure" class="gt_row gt_right">1015.2</td>
    <td headers="gibraltar-gusts" class="gt_row gt_center">no</td>
  </tr>
  <tr>
    <td headers="gibraltar-when" class="gt_row gt_right">1 May 00:50</td>
    <td headers="gibraltar-condition" class="gt_row gt_left">Fair</td>
    <td headers="gibraltar-temp" class="gt_row gt_right">18.9</td>
    <td headers="gibraltar-humidity" class="gt_row gt_right">73%</td>
    <td headers="gibraltar-wind_speed" class="gt_row gt_right">7.2</td>
    <td headers="gibraltar-pressure" class="gt_row gt_right">1015.2</td>
    <td headers="gibraltar-gusts" class="gt_row gt_center">no</td>
  </tr>
  <tr>
    <td headers="gibraltar-when" class="gt_row gt_right">1 May 01:20</td>
    <td headers="gibraltar-condition" class="gt_row gt_left">Fair</td>
    <td headers="gibraltar-temp" class="gt_row gt_right">17.8</td>
    <td headers="gibraltar-humidity" class="gt_row gt_right">77%</td>
    <td headers="gibraltar-wind_speed" class="gt_row gt_right">6.7</td>
    <td headers="gibraltar-pressure" class="gt_row gt_right">1014.6</td>
    <td headers="gibraltar-gusts" class="gt_row gt_center">no</td>
  </tr>
  <tr>
    <td headers="gibraltar-when" class="gt_row gt_right">1 May 01:50</td>
    <td headers="gibraltar-condition" class="gt_row gt_left">Fair</td>
    <td headers="gibraltar-temp" class="gt_row gt_right">18.9</td>
    <td headers="gibraltar-humidity" class="gt_row gt_right">73%</td>
    <td headers="gibraltar-wind_speed" class="gt_row gt_right">6.7</td>
    <td headers="gibraltar-pressure" class="gt_row gt_right">1014.6</td>
    <td headers="gibraltar-gusts" class="gt_row gt_center">no</td>
  </tr>
  <tr>
    <td headers="gibraltar-when" class="gt_row gt_right">1 May 02:20</td>
    <td headers="gibraltar-condition" class="gt_row gt_left">Fair</td>
    <td headers="gibraltar-temp" class="gt_row gt_right">18.9</td>
    <td headers="gibraltar-humidity" class="gt_row gt_right">68%</td>
    <td headers="gibraltar-wind_speed" class="gt_row gt_right">6.7</td>
    <td headers="gibraltar-pressure" class="gt_row gt_right">1014.6</td>
    <td headers="gibraltar-gusts" class="gt_row gt_center">no</td>
  </tr>
  <tr>
    <td headers="gibraltar-when" class="gt_row gt_right">1 May 02:50</td>
    <td headers="gibraltar-condition" class="gt_row gt_left">Fair</td>
    <td headers="gibraltar-temp" class="gt_row gt_right">17.8</td>
    <td headers="gibraltar-humidity" class="gt_row gt_right">73%</td>
    <td headers="gibraltar-wind_speed" class="gt_row gt_right">6.7</td>
    <td headers="gibraltar-pressure" class="gt_row gt_right">1014.6</td>
    <td headers="gibraltar-gusts" class="gt_row gt_center">no</td>
  </tr>
  <tr>
    <td headers="gibraltar-when" class="gt_row gt_right">1 May 03:20</td>
    <td headers="gibraltar-condition" class="gt_row gt_left">Fair</td>
    <td headers="gibraltar-temp" class="gt_row gt_right">17.8</td>
    <td headers="gibraltar-humidity" class="gt_row gt_right">73%</td>
    <td headers="gibraltar-wind_speed" class="gt_row gt_right">7.2</td>
    <td headers="gibraltar-pressure" class="gt_row gt_right">1014.6</td>
    <td headers="gibraltar-gusts" class="gt_row gt_center">no</td>
  </tr>
  <tr>
    <td headers="gibraltar-when" class="gt_row gt_right">1 May 03:50</td>
    <td headers="gibraltar-condition" class="gt_row gt_left">Fair</td>
    <td headers="gibraltar-temp" class="gt_row gt_right">17.8</td>
    <td headers="gibraltar-humidity" class="gt_row gt_right">73%</td>
    <td headers="gibraltar-wind_speed" class="gt_row gt_right">6.3</td>
    <td headers="gibraltar-pressure" class="gt_row gt_right">1013.5</td>
    <td headers="gibraltar-gusts" class="gt_row gt_center">no</td>
  </tr>
  <tr>
    <td headers="gibraltar-when" class="gt_row gt_right">1 May 04:20</td>
    <td headers="gibraltar-condition" class="gt_row gt_left">Fair</td>
    <td headers="gibraltar-temp" class="gt_row gt_right">18.9</td>
    <td headers="gibraltar-humidity" class="gt_row gt_right">64%</td>
    <td headers="gibraltar-wind_speed" class="gt_row gt_right">4.0</td>
    <td headers="gibraltar-pressure" class="gt_row gt_right">1014.6</td>
    <td headers="gibraltar-gusts" class="gt_row gt_center">no</td>
  </tr>
  <tr>
    <td headers="gibraltar-when" class="gt_row gt_right">1 May 04:50</td>
    <td headers="gibraltar-condition" class="gt_row gt_left">Fair</td>
    <td headers="gibraltar-temp" class="gt_row gt_right">18.9</td>
    <td headers="gibraltar-humidity" class="gt_row gt_right">64%</td>
    <td headers="gibraltar-wind_speed" class="gt_row gt_right">3.1</td>
    <td headers="gibraltar-pressure" class="gt_row gt_right">1014.6</td>
    <td headers="gibraltar-gusts" class="gt_row gt_center">no</td>
  </tr>
  </tbody>
</table>
</div>
<script type="application/json" data-gti-rows>{"rows":[10,1421],"tr":{"v":["\u003ctr\u003e"]},"key":null,"cells":[{"tag":{"v":["\u003ctd headers=\"gibraltar-when\" class=\"gt_row gt_right\"\u003e"]},"html":{"v":["1 May 05:20","1 May 05:50","1 May 06:50","1 May 07:50","1 May 08:50","1 May 09:20","1 May 09:50","1 May 10:20","1 May 10:50","1 May 11:20","1 May 11:50","1 May 12:20","1 May 12:50","1 May 13:20","1 May 13:50","1 May 14:20","1 May 14:50","1 May 15:20","1 May 15:50","1 May 16:20","1 May 16:50","1 May 17:20","1 May 17:50","1 May 18:20","1 May 18:50","1 May 19:20","1 May 19:50","1 May 20:20","1 May 20:32","1 May 20:50","1 May 21:20","1 May 21:50","1 May 22:20","1 May 22:50","1 May 23:20","1 May 23:50","2 May 00:20","2 May 00:50","2 May 01:20","2 May 01:50","2 May 02:20","2 May 02:50","2 May 03:20","2 May 03:50","2 May 04:20","2 May 04:50","2 May 05:20","2 May 05:50","2 May 06:50","2 May 07:50","2 May 08:50","2 May 09:20","2 May 09:50","2 May 10:20","2 May 10:50","2 May 11:20","2 May 11:50","2 May 12:20","2 May 12:50","2 May 13:20","2 May 13:50","2 May 14:20","2 May 14:50","2 May 15:20","2 May 15:50","2 May 16:20","2 May 16:50","2 May 17:20","2 May 17:50","2 May 18:20","2 May 18:50","2 May 19:20","2 May 19:50","2 May 20:20","2 May 20:50","2 May 21:20","2 May 21:50","2 May 22:20","2 May 22:50","2 May 23:20","2 May 23:50","3 May 00:20","3 May 00:50","3 May 01:20","3 May 01:50","3 May 02:20","3 May 02:50","3 May 03:20","3 May 03:50","3 May 04:20","3 May 04:50","3 May 05:20","3 May 05:50","3 May 06:50","3 May 07:50","3 May 08:50","3 May 09:20","3 May 09:50","3 May 10:20","3 May 10:50","3 May 11:20","3 May 11:50","3 May 12:20","3 May 12:50","3 May 13:20","3 May 13:50","3 May 14:20","3 May 14:50","3 May 15:20","3 May 15:50","3 May 16:20","3 May 16:50","3 May 17:20","3 May 17:50","3 May 18:20","3 May 18:50","3 May 19:20","3 May 19:50","3 May 20:20","3 May 20:50","3 May 21:20","3 May 21:50","3 May 22:20","3 May 22:50","3 May 23:20","3 May 23:50","4 May 00:20","4 May 00:50","4 May 01:20","4 May 01:50","4 May 02:20","4 May 02:50","4 May 03:20","4 May 03:50","4 May 04:20","4 May 04:50","4 May 05:20","4 May 05:50","4 May 06:20","4 May 06:50","4 May 07:20","4 May 07:50","4 May 08:20","4 May 08:50","4 May 09:20","4 May 09:50","4 May 10:20","4 May 10:50","4 May 11:20","4 May 11:50","4 May 12:20","4 May 12:50","4 May 13:20","4 May 13:50","4 May 14:20","4 May 14:50","4 May 15:20","4 May 15:50","4 May 16:20","4 May 16:50","4 May 17:20","4 May 17:50","4 May 18:20","4 May 18:50","4 May 19:20","4 May 19:50","4 May 20:20","4 May 20:50","4 May 21:20","4 May 21:50","4 May 22:20","4 May 22:50","4 May 23:20","4 May 23:50","5 May 00:20","5 May 00:50","5 May 01:20","5 May 01:50","5 May 02:20","5 May 02:50","5 May 03:20","5 May 03:50","5 May 04:20","5 May 04:50","5 May 05:50","5 May 06:50","5 May 07:50","5 May 08:50","5 May 09:02","5 May 09:20","5 May 09:30","5 May 09:50","5 May 10:20","5 May 10:50","5 May 11:20","5 May 11:50","5 May 12:20","5 May 12:50","5 May 13:20","5 May 13:50","5 May 14:20","5 May 14:50","5 May 15:20","5 May 15:50","5 May 16:20","5 May 16:50","5 May 17:20","5 May 17:50","5 May 18:20","5 May 18:50","5 May 19:20","5 May 19:50","5 May 20:20","5 May 20:50","5 May 21:20","5 May 21:50","5 May 22:20","5 May 22:50","5 May 23:20","5 May 23:50","6 May 00:20","6 May 00:50","6 May 01:20","6 May 02:20","6 May 02:50","6 May 03:20","6 May 03:50","6 May 04:20","6 May 04:50","6 May 05:50","6 May 06:50","6 May 07:50","6 May 08:50","6 May 09:20","6 May 09:50","6 May 10:20","6 May 10:50","6 May 11:20","6 May 11:50","6 May 12:20","6 May 12:50","6 May 13:20","6 May 13:50","6 May 14:20","6 May 14:50","6 May 15:20","6 May 15:50","6 May 16:20","6 May 16:50","6 May 17:20","6 May 17:50","6 May 18:20","6 May 18:50","6 May 19:20","6 May 19:50","6 May 20:20","6 May 20:50","6 May 21:50","6 May 22:20","6 May 22:50","6 May 23:20","6 May 23:50","7 May 00:20","7 May 00:50","7 May 01:20","7 May 01:50","7 May 02:20","7 May 02:50","7 May 03:20","7 May 03:50","7 May 04:20","7 May 04:50","7 May 05:20","7 May 05:50","7 May 06:50","7 May 07:50","7 May 08:50","7 May 09:20","7 May 09:50","7 May 10:20","7 May 10:50","7 May 11:20","7 May 11:50","7 May 12:20","7 May 12:50","7 May 13:20","7 May 13:50","7 May 14:20","7 May 14:50","7 May 15:20","7 May 15:50","7 May 16:20","7 May 16:50","7 May 17:20","7 May 17:50","7 May 18:20","7 May 18:50","7 May 19:20","7 May 19:50","7 May 20:20","7 May 20:50","7 May 21:20","7 May 21:50","7 May 22:20","7 May 22:50","7 May 23:20","7 May 23:50","8 May 00:20","8 May 00:50","8 May 01:20","8 May 01:50","8 May 02:20","8 May 02:50","8 May 03:20","8 May 03:50","8 May 04:20","8 May 04:50","8 May 05:20","8 May 05:50","8 May 06:50","8 May 07:20","8 May 07:50","8 May 08:50","8 May 08:58","8 May 09:07","8 May 09:20","8 May 09:50","8 May 10:20","8 May 10:38","8 May 10:50","8 May 11:02","8 May 11:20","8 May 11:50","8 May 12:20","8 May 12:50","8 May 13:20","8 May 13:50","8 May 14:20","8 May 14:50","8 May 15:20","8 May 15:50","8 May 16:20","8 May 16:50","8 May 17:20","8 May 17:50","8 May 18:20","8 May 18:50","8 May 19:20","8 May 19:50","8 May 20:20","8 May 20:50","8 May 21:20","8 May 21:50","8 May 22:20","8 May 22:50","8 May 23:20","8 May 23:50","9 May 00:20","9 May 00:50","9 May 01:20","9 May 01:50","9 May 02:20","9 May 02:50","9 May 03:20","9 May 03:50","9 May 04:20","9 May 04:50","9 May 05:20","9 May 05:50","9 May 06:50","9 May 07:50","9 May 08:03","9 May 08:50","9 May 09:15","9 May 09:20","9 May 09:50","9 May 10:02","9 May 10:20","9 May 10:50","9 May 11:10","9 May 11:20","9 May 11:50","9 May 12:20","9 May 12:50","9 May 13:20","9 May 13:50","9 May 14:20","9 May 14:50","9 May 15:20","9 May 15:50","9 May 16:20","9 May 16:50","9 May 17:20","9 May 17:50","9 May 18:20","9 May 18:50","9 May 19:20","9 May 19:50","9 May 20:20","9 May 20:50","9 May 21:20","9 May 21:50","9 May 22:20","9 May 22:50","9 May 23:20","9 May 23:50","10 May 00:20","10 May 00:50","10 May 01:20","10 May 01:50","10 May 02:20","10 May 02:50","10 May 03:20","10 May 03:50","10 May 04:20","10 May 04:50","10 May 05:20","10 May 05:50","10 May 06:20","10 May 06:50","10 May 07:20","10 May 07:50","10 May 08:20","10 May 08:50","10 May 09:20","10 May 09:50","10 May 10:20","10 May 10:50","10 May 11:20","10 May 11:50","10 May 12:20","10 May 12:50","10 May 13:20","10 May 13:50","10 May 14:20","10 May 14:50","10 May 15:20","10 May 15:50","10 May 16:20","10 May 16:50","10 May 17:20","10 May 17:50","10 May 18:20","10 May 18:50","10 May 19:20","10 May 19:50","10 May 20:20","10 May 20:50","10 May 21:20","10 May 21:50","10 May 22:20","10 May 22:50","10 May 23:20","10 May 23:50","11 May 00:20","11 May 00:50","11 May 01:20","11 May 01:50","11 May 02:20","11 May 02:50","11 May 03:20","11 May 03:50","11 May 04:20","11 May 04:50","11 May 05:50","11 May 06:50","11 May 07:50","11 May 08:20","11 May 08:50","11 May 09:20","11 May 09:50","11 May 10:20","11 May 10:50","11 May 11:20","11 May 11:50","11 May 12:20","11 May 12:50","11 May 13:20","11 May 13:50","11 May 14:20","11 May 14:50","11 May 15:20","11 May 15:50","11 May 16:20","11 May 16:50","11 May 17:20","11 May 17:50","11 May 18:20","11 May 18:50","11 May 19:20","11 May 19:50","11 May 20:20","11 May 20:50","11 May 21:20","11 May 21:50","11 May 22:20","11 May 22:50","11 May 23:20","11 May 23:50","12 May 00:20","12 May 00:50","12 May 01:20","12 May 01:50","12 May 02:20","12 May 02:50","12 May 03:20","12 May 03:50","12 May 04:20","12 May 04:50","12 May 05:20","12 May 05:50","12 May 06:50","12 May 07:50","12 May 08:50","12 May 09:20","12 May 09:50","12 May 10:20","12 May 10:50","12 May 11:20","12 May 11:50","12 May 12:20","12 May 12:50","12 May 13:20","12 May 13:50","12 May 14:20","12 May 14:50","12 May 15:20","12 May 15:50","12 May 16:20","12 May 16:50","12 May 17:20","12 May 17:50","12 May 18:20","12 May 18:50","12 May 19:20","12 May 19:50","12 May 20:20","12 May 20:50","12 May 21:20","12 May 21:50","12 May 22:20","12 May 22:50","12 May 23:20","12 May 23:50","13 May 00:20","13 May 00:50","13 May 01:20","13 May 01:50","13 May 02:20","13 May 02:50","13 May 03:20","13 May 03:50","13 May 04:20","13 May 04:50","13 May 05:20","13 May 05:50","13 May 06:50","13 May 07:50","13 May 08:20","13 May 08:50","13 May 09:20","13 May 09:50","13 May 10:01","13 May 10:07","13 May 10:20","13 May 10:27","13 May 10:50","13 May 11:20","13 May 11:50","13 May 12:20","13 May 12:50","13 May 13:20","13 May 13:50","13 May 14:20","13 May 14:50","13 May 15:20","13 May 15:50","13 May 16:20","13 May 16:50","13 May 17:20","13 May 17:50","13 May 18:20","13 May 18:50","13 May 19:20","13 May 19:50","13 May 20:20","13 May 20:50","13 May 21:20","13 May 21:50","13 May 22:20","13 May 22:50","13 May 23:20","13 May 23:50","14 May 00:20","14 May 00:50","14 May 01:20","14 May 01:50","14 May 02:20","14 May 02:50","14 May 03:20","14 May 03:50","14 May 04:20","14 May 04:50","14 May 05:20","14 May 05:50","14 May 06:50","14 May 07:50","14 May 08:50","14 May 09:20","14 May 09:50","14 May 10:20","14 May 10:50","14 May 11:20","14 May 11:50","14 May 12:20","14 May 12:50","14 May 13:20","14 May 13:50","14 May 14:20","14 May 14:50","14 May 15:20","14 May 15:50","14 May 16:20","14 May 16:50","14 May 17:20","14 May 17:50","14 May 18:20","14 May 18:50","14 May 19:20","14 May 19:50","14 May 20:20","14 May 20:50","14 May 21:20","14 May 21:50","14 May 22:20","14 May 22:50","14 May 23:20","14 May 23:50","15 May 00:20","15 May 00:50","15 May 01:20","15 May 01:50","15 May 02:20","15 May 02:50","15 May 03:20","15 May 03:50","15 May 04:20","15 May 04:50","15 May 05:20","15 May 05:50","15 May 06:50","15 May 07:50","15 May 08:50","15 May 09:20","15 May 09:50","15 May 10:20","15 May 10:50","15 May 11:20","15 May 11:50","15 May 12:20","15 May 12:50","15 May 13:20","15 May 13:50","15 May 14:20","15 May 14:50","15 May 15:20","15 May 15:50","15 May 16:20","15 May 16:50","15 May 17:20","15 May 17:50","15 May 18:20","15 May 18:50","15 May 19:20","15 May 19:50","15 May 20:20","15 May 20:50","15 May 21:20","15 May 21:50","15 May 22:20","15 May 22:50","15 May 23:20","15 May 23:50","16 May 00:20","16 May 00:50","16 May 01:20","16 May 01:50","16 May 02:20","16 May 02:50","16 May 03:20","16 May 03:50","16 May 04:20","16 May 04:50","16 May 05:20","16 May 05:50","16 May 06:50","16 May 07:50","16 May 08:50","16 May 09:20","16 May 09:50","16 May 10:20","16 May 10:50","16 May 11:20","16 May 11:50","16 May 12:20","16 May 12:50","16 May 13:20","16 May 13:50","16 May 14:20","16 May 14:50","16 May 15:20","16 May 15:50","16 May 16:20","16 May 16:50","16 May 17:20","16 May 17:50","16 May 18:20","16 May 18:50","16 May 19:20","16 May 19:50","16 May 20:20","16 May 20:50","16 May 21:20","16 May 21:50","16 May 22:20","16 May 22:50","16 May 23:20","16 May 23:50","17 May 00:20","17 May 00:50","17 May 01:20","17 May 01:50","17 May 02:20","17 May 02:50","17 May 03:20","17 May 03:50","17 May 04:20","17 May 04:50","17 May 05:20","17 May 05:50","17 May 06:50","17 May 07:50","17 May 08:50","17 May 09:20","17 May 09:50","17 May 10:20","17 May 10:50","17 May 11:20","17 May 11:50","17 May 12:20","17 May 12:50","17 May 13:20","17 May 13:50","17 May 14:20","17 May 14:50","17 May 15:20","17 May 15:50","17 May 16:20","17 May 16:50","17 May 17:20","17 May 17:50","17 May 18:20","17 May 18:50","17 May 19:20","17 May 19:50","17 May 20:20","17 May 20:50","17 May 21:20","17 May 21:50","17 May 22:20","17 May 22:50","17 May 23:20","17 May 23:50","18 May 00:20","18 May 00:50","18 May 01:20","18 May 01:50","18 May 02:20","18 May 02:50","18 May 03:20","18 May 03:50","18 May 04:20","18 May 04:50","18 May 05:20","18 May 05:50","18 May 06:50","18 May 07:50","18 May 08:50","18 May 09:20","18 May 09:50","18 May 10:20","18 May 10:50","18 May 11:20","18 May 11:50","18 May 12:20","18 May 12:32","18 May 12:50","18 May 13:02","18 May 13:11","18 May 13:20","18 May 13:50","18 May 13:55","18 May 13:59","18 May 14:10","18 May 14:20","18 May 14:44","18 May 14:50","18 May 15:20","18 May 15:50","18 May 16:01","18 May 16:20","18 May 16:36","18 May 16:50","18 May 17:07","18 May 17:20","18 May 17:50","18 May 18:20","18 May 18:50","18 May 19:20","18 May 19:50","18 May 20:20","18 May 20:50","18 May 21:20","18 May 21:50","18 May 22:20","18 May 22:50","18 May 23:20","18 May 23:50","19 May 00:20","19 May 00:50","19 May 01:20","19 May 01:50","19 May 02:20","19 May 02:50","19 May 03:20","19 May 03:50","19 May 04:20","19 May 04:50","19 May 05:20","19 May 05:50","19 May 06:50","19 May 07:50","19 May 08:50","19 May 09:20","19 May 09:50","19 May 10:20","19 May 10:50","19 May 11:20","19 May 11:50","19 May 12:20","19 May 12:50","19 May 13:20","19 May 13:50","19 May 14:20","19 May 14:50","19 May 15:20","19 May 15:50","19 May 16:20","19 May 16:50","19 May 17:20","19 May 17:50","19 May 18:20","19 May 18:50","19 May 19:20","19 May 19:50","19 May 20:20","19 May 20:50","19 May 21:20","19 May 21:50","19 May 22:20","19 May 22:50","19 May 23:20","19 May 23:50","20 May 00:20","20 May 00:50","20 May 01:20","20 May 01:50","20 May 02:20","20 May 02:50","20 May 03:20","20 May 03:50","20 May 04:20","20 May 04:50","20 May 05:20","20 May 05:50","20 May 06:50","20 May 07:50","20 May 08:50","20 May 09:20","20 May 09:50","20 May 10:20","20 May 10:50","20 May 11:20","20 May 11:50","20 May 12:20","20 May 12:50","20 May 13:20","20 May 13:50","20 May 14:20","20 May 14:50","20 May 15:20","20 May 15:50","20 May 16:20","20 May 16:50","20 May 17:20","20 May 17:50","20 May 18:20","20 May 18:50","20 May 19:20","20 May 19:50","20 May 20:20","20 May 20:50","20 May 21:20","20 May 21:50","20 May 22:20","20 May 22:50","20 May 23:20","20 May 23:50","21 May 00:20","21 May 00:50","21 May 01:20","21 May 01:50","21 May 02:20","21 May 02:50","21 May 03:20","21 May 03:50","21 May 04:20","21 May 04:50","21 May 05:20","21 May 05:50","21 May 06:50","21 May 07:50","21 May 08:50","21 May 09:20","21 May 09:44","21 May 09:50","21 May 10:09","21 May 10:20","21 May 10:50","21 May 11:20","21 May 11:50","21 May 12:20","21 May 12:50","21 May 13:20","21 May 13:50","21 May 14:20","21 May 14:50","21 May 15:20","21 May 15:41","21 May 15:50","21 May 16:20","21 May 16:50","21 May 17:20","21 May 17:50","21 May 18:20","21 May 18:50","21 May 19:20","21 May 19:50","21 May 20:20","21 May 20:50","21 May 21:20","21 May 21:50","21 May 22:20","21 May 22:50","21 May 23:20","21 May 23:50","22 May 00:20","22 May 00:50","22 May 01:20","22 May 01:50","22 May 02:20","22 May 02:50","22 May 03:20","22 May 03:50","22 May 04:20","22 May 04:50","22 May 05:20","22 May 05:50","22 May 06:50","22 May 07:50","22 May 08:50","22 May 09:20","22 May 09:50","22 May 10:20","22 May 10:50","22 May 11:20","22 May 11:50","22 May 12:20","22 May 12:50","22 May 13:20","22 May 13:50","22 May 14:20","22 May 14:50","22 May 15:20","22 May 15:50","22 May 16:20","22 May 16:50","22 May 17:20","22 May 17:50","22 May 18:20","22 May 18:50","22 May 19:20","22 May 19:50","22 May 20:20","22 May 20:50","22 May 21:20","22 May 21:50","22 May 22:20","22 May 22:50","22 May 23:20","22 May 23:50","23 May 00:20","23 May 00:50","23 May 01:20","23 May 01:50","23 May 02:20","23 May 02:50","23 May 03:20","23 May 03:50","23 May 04:20","23 May 04:50","23 May 05:20","23 May 05:50","23 May 06:50","23 May 07:50","23 May 08:50","23 May 09:20","23 May 09:50","23 May 10:20","23 May 10:50","23 May 11:20","23 May 11:50","23 May 12:20","23 May 12:50","23 May 13:20","23 May 13:30","23 May 13:37","23 May 13:50","23 May 14:20","23 May 14:25","23 May 14:50","23 May 15:20","23 May 15:50","23 May 16:20","23 May 16:50","23 May 17:20","23 May 17:50","23 May 18:20","23 May 18:50","23 May 19:20","23 May 19:50","23 May 20:20","23 May 20:50","23 May 21:20","23 May 21:50","23 May 22:20","23 May 22:50","23 May 23:20","23 May 23:50","24 May 00:20","24 May 00:50","24 May 01:20","24 May 01:50","24 May 02:20","24 May 02:50","24 May 03:20","24 May 03:50","24 May 04:20","24 May 04:50","24 May 05:20","24 May 05:50","24 May 06:50","24 May 07:50","24 May 08:50","24 May 09:20","24 May 09:50","24 May 10:20","24 May 10:50","24 May 11:20","24 May 11:50","24 May 12:20","24 May 12:50","24 May 13:20","24 May 13:50","24 May 14:20","24 May 14:50","24 May 15:20","24 May 15:50","24 May 16:20","24 May 16:50","24 May 17:20","24 May 17:50","24 May 18:20","24 May 18:50","24 May 19:20","24 May 19:50","24 May 20:20","24 May 20:50","24 May 21:20","24 May 21:50","24 May 22:20","24 May 22:50","24 May 23:20","24 May 23:50","25 May 00:20","25 May 00:50","25 May 01:20","25 May 01:50","25 May 02:20","25 May 02:50","25 May 03:20","25 May 03:50","25 May 04:20","25 May 04:50","25 May 05:20","25 May 05:50","25 May 06:50","25 May 07:50","25 May 08:50","25 May 09:20","25 May 09:50","25 May 10:20","25 May 10:50","25 May 11:20","25 May 11:50","25 May 12:20","25 May 12:50","25 May 13:20","25 May 13:50","25 May 14:20","25 May 14:50","25 May 15:20","25 May 15:50","25 May 16:20","25 May 16:50","25 May 17:20","25 May 17:50","25 May 18:20","25 May 18:50","25 May 19:20","25 May 19:50","25 May 20:20","25 May 20:50","25 May 21:20","25 May 21:50","25 May 22:20","25 May 22:50","25 May 23:20","25 May 23:50","26 May 00:20","26 May 00:50","26 May 01:20","26 May 01:50","26 May 02:20","26 May 02:50","26 May 03:20","26 May 03:50","26 May 04:20","26 May 04:50","26 May 05:50","26 May 06:50","26 May 07:50","26 May 08:20","26 May 08:50","26 May 09:20","26 May 09:50","26 May 10:20","26 May 10:50","26 May 11:20","26 May 11:50","26 May 12:20","26 May 12:50","26 May 13:20","26 May 13:50","26 May 14:20","26 May 14:50","26 May 15:20","26 May 15:50","26 May 16:20","26 May 16:50","26 May 17:20","26 May 17:50","26 May 18:20","26 May 18:50","26 May 19:20","26 May 19:50","26 May 20:20","26 May 20:50","26 May 21:20","26 May 21:50","26 May 22:20","26 May 22:50","26 May 23:20","26 May 23:50","27 May 00:20","27 May 00:50","27 May 01:20","27 May 01:50","27 May 02:20","27 May 02:50","27 May 03:20","27 May 03:50","27 May 04:20","27 May 04:50","27 May 05:20","27 May 05:50","27 May 06:50","27 May 07:50","27 May 08:50","27 May 09:20","27 May 09:50","27 May 10:20","27 May 10:50","27 May 11:20","27 May 11:50","27 May 12:20","27 May 12:50","27 May 13:20","27 May 13:50","27 May 14:20","27 May 14:50","27 May 15:20","27 May 15:50","27 May 16:20","27 May 16:50","27 May 17:20","27 May 17:50","27 May 18:20","27 May 18:50","27 May 19:20","27 May 19:50","27 May 20:20","27 May 20:50","27 May 21:20","27 May 21:50","27 May 22:20","27 May 22:50","27 May 23:20","27 May 23:50","28 May 00:20","28 May 00:50","28 May 01:20","28 May 01:50","28 May 02:20","28 May 02:50","28 May 03:20","28 May 03:50","28 May 04:20","28 May 04:50","28 May 05:20","28 May 05:50","28 May 06:20","28 May 06:50","28 May 07:20","28 May 07:50","28 May 08:50","28 May 09:20","28 May 09:50","28 May 10:20","28 May 10:50","28 May 11:20","28 May 11:50","28 May 12:20","28 May 12:50","28 May 13:20","28 May 13:50","28 May 14:20","28 May 14:50","28 May 15:20","28 May 15:50","28 May 16:20","28 May 16:50","28 May 17:20","28 May 17:50","28 May 18:20","28 May 18:50","28 May 19:20","28 May 19:50","28 May 20:20","28 May 20:50","28 May 21:20","28 May 21:50","28 May 22:20","28 May 22:50","28 May 23:20","28 May 23:50","29 May 00:20","29 May 00:50","29 May 01:20","29 May 01:50","29 May 02:20","29 May 02:50","29 May 03:20","29 May 03:50","29 May 04:20","29 May 04:50","29 May 05:20","29 May 05:50","29 May 06:50","29 May 07:50","29 May 08:50","29 May 09:20","29 May 09:50","29 May 10:20","29 May 10:50","29 May 11:20","29 May 11:50","29 May 12:20","29 May 12:50","29 May 13:20","29 May 13:50","29 May 14:20","29 May 14:50","29 May 15:20","29 May 15:50","29 May 16:20","29 May 16:50","29 May 17:20","29 May 17:50","29 May 18:20","29 May 18:50","29 May 19:20","29 May 19:50","29 May 20:20","29 May 20:50","29 May 21:20","29 May 21:50","29 May 22:20","29 May 22:50","29 May 23:20","29 May 23:50","30 May 00:20","30 May 00:50","30 May 01:20","30 May 01:50","30 May 02:20","30 May 02:50","30 May 03:20","30 May 03:50","30 May 04:20","30 May 04:50","30 May 05:20","30 May 05:50","30 May 06:50","30 May 07:50","30 May 08:50","30 May 09:20","30 May 09:50","30 May 10:20","30 May 10:50","30 May 11:20","30 May 11:50","30 May 12:20","30 May 12:50","30 May 13:20","30 May 13:50","30 May 14:20","30 May 14:50","30 May 15:20","30 May 15:50","30 May 16:20","30 May 16:50","30 May 17:20","30 May 17:50","30 May 18:20","30 May 18:50","30 May 19:20","30 May 19:50","30 May 20:20","30 May 20:50","30 May 21:20","30 May 21:50","30 May 22:20","30 May 22:50","30 May 23:20","30 May 23:50","31 May 00:20","31 May 00:50","31 May 01:20","31 May 01:50","31 May 02:20","31 May 02:50","31 May 03:20","31 May 03:50","31 May 04:20","31 May 04:50","31 May 05:20","31 May 05:50","31 May 06:50","31 May 07:50","31 May 08:50","31 May 09:20","31 May 09:50","31 May 10:20","31 May 10:50","31 May 11:20","31 May 11:50","31 May 12:20","31 May 12:50","31 May 13:20","31 May 13:50","31 May 14:20","31 May 14:50","31 May 15:20","31 May 15:50","31 May 16:20","31 May 16:50","31 May 17:20","31 May 17:50","31 May 18:20","31 May 18:50","31 May 19:20","31 May 19:50","31 May 20:20","31 May 20:50","31 May 21:20","31 May 21:50","31 May 22:20","31 May 22:50","31 May 23:20","31 May 23:50"]}},{"tag":{"v":["\u003ctd headers=\"gibraltar-condition\" class=\"gt_row gt_left\"\u003e"]},"html":{"v":["Fair","Patches of Fog","Partly Cloudy","Mostly Cloudy","Fog","Light Rain","Cloudy","Light Drizzle","Fair / Windy","Mist","Partial Fog","Light Rain Shower","Rain Shower","Thunder","T-Storm","Heavy T-Storm / Windy","Heavy T-Storm","Light Rain with Thunder","Heavy Rain Shower","Showers in the Vicinity","Rain","Heavy Rain"],"i":[0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,3,4,4,4,5,5,6,6,5,6,7,7,4,6,6,6,6,6,3,3,3,3,3,3,3,6,3,3,3,3,3,3,3,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,2,6,2,3,6,6,6,8,3,3,8,8,8,0,0,0,3,2,2,2,2,2,3,3,2,2,3,3,2,3,3,3,3,3,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,3,3,3,3,3,3,3,2,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,4,4,1,1,1,0,0,0,2,0,0,0,0,3,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,6,6,3,3,3,3,3,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,4,1,1,1,1,1,1,1,1,3,3,3,3,2,2,2,3,3,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,9,3,0,1,1,4,4,1,10,10,10,1,10,10,5,10,10,1,10,10,10,10,10,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,6,6,6,6,3,3,3,6,3,3,3,3,3,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,6,6,6,6,3,3,6,3,0,3,3,3,0,2,3,3,3,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,0,0,0,0,0,6,6,3,2,3,6,11,12,11,12,12,11,11,3,3,2,2,3,0,2,0,0,0,0,0,0,0,0,0,0,0,0,2,0,2,2,3,2,0,3,6,2,3,6,2,6,0,2,6,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,2,2,3,3,3,3,3,3,2,0,0,0,0,0,0,2,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,5,6,11,6,6,11,6,6,6,6,6,11,6,6,6,6,3,3,3,0,0,0,0,0,0,6,6,6,6,6,6,3,3,6,6,6,6,6,6,6,6,0,0,3,3,3,3,3,3,3,3,3,13,13,14,15,15,14,16,16,16,14,17,17,14,14,12,12,17,14,11,11,11,18,12,11,11,3,3,3,2,0,0,6,6,2,0,0,0,0,0,0,0,3,6,6,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,19,19,19,2,19,3,3,19,19,19,3,3,0,0,0,0,0,2,6,0,0,0,0,0,0,6,2,2,0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,6,3,2,3,3,2,2,6,2,19,6,3,11,11,11,17,13,6,3,3,3,11,3,3,11,5,12,6,6,6,11,11,11,3,11,11,11,11,11,11,3,3,20,20,5,5,5,5,6,3,3,7,3,3,3,6,3,3,3,3,3,3,3,3,3,2,2,2,2,19,19,3,19,2,2,3,3,3,2,3,2,2,2,2,2,2,0,0,3,6,6,6,3,3,5,5,5,5,6,6,3,0,3,3,3,3,3,3,3,3,3,3,19,19,11,18,18,12,11,11,11,11,11,11,11,11,11,11,3,3,19,3,2,0,2,6,3,6,3,6,6,3,3,3,3,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,6,3,3,6,2,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,2,3,2,6,3,2,2,2,2,2,2,3,3,3,2,2,2,3,3,3,2,2,0,0,2,2,3,3,3,3,3,3,2,6,6,6,6,5,5,21,3,5,5,7,5,7,3,2,3,3,3,3,0,3,3,3,6,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,0,6,6,6,6,3,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,2,3,2,5,2,0,2,0,0,0,2,0,8,8,8,8,8,0,0,0,0,8,0,0,0,0,0,0,0,0,0,0,2,2,0,0,0,0,0,0,0,0,0,0,2,0,0,2,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0]}},{"tag":{"v":["\u003ctd headers=\"gibraltar-temp\" class=\"gt_row gt_right\"\u003e"]},"html":{"v":["17.8","17.2","18.9","21.1","22.2","20.0","16.1","22.8","23.9","26.1","25.0","27.8","30.0","27.2","28.9","15.0","13.9"],"i":[0,0,1,0,1,0,0,2,3,3,4,4,4,4,4,4,3,3,3,3,5,5,5,5,5,2,5,2,2,0,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,2,2,2,2,2,2,2,2,5,3,3,3,4,4,4,4,4,4,4,4,4,3,3,5,5,2,2,2,2,2,2,2,2,2,5,2,2,2,5,5,2,2,2,2,2,5,5,5,5,3,3,5,5,3,3,3,3,4,3,3,3,3,3,3,3,3,5,5,5,5,5,5,2,2,2,2,2,0,1,1,1,1,1,1,1,1,6,1,0,0,0,0,0,1,2,0,5,3,3,4,7,4,7,7,7,8,9,10,9,9,10,10,10,10,10,9,10,8,7,7,7,7,4,3,3,3,3,3,3,3,3,3,3,5,2,1,1,1,1,0,0,0,0,0,0,2,2,2,2,5,5,5,3,3,5,8,10,8,7,7,4,4,4,5,5,5,5,2,2,2,2,2,2,2,0,0,0,1,1,0,1,1,0,2,5,3,4,4,8,8,7,7,7,7,8,10,8,10,10,10,10,10,7,7,7,4,3,3,3,3,5,5,5,5,2,5,5,5,5,5,5,3,5,5,5,5,5,5,3,3,4,7,8,10,9,9,9,10,7,7,8,8,7,7,8,8,7,8,7,7,4,7,8,8,8,7,7,4,3,3,5,5,2,2,2,0,2,0,2,0,0,0,0,0,0,2,2,2,2,2,5,2,5,3,3,3,3,3,3,5,5,3,5,3,3,4,7,8,7,7,4,4,3,3,2,2,2,5,3,7,8,7,7,4,3,0,0,2,2,2,0,0,1,1,1,1,0,0,0,0,0,0,0,2,5,2,2,3,7,11,12,12,12,13,11,14,14,14,13,13,13,13,13,9,9,10,10,10,10,10,10,10,8,8,8,8,8,7,7,7,4,3,4,8,7,4,4,4,4,4,4,7,7,7,7,4,7,7,7,7,4,4,4,4,3,3,3,3,5,5,5,5,5,5,5,5,2,2,2,2,2,2,2,2,2,0,0,0,2,2,2,5,5,5,5,5,3,3,3,3,3,3,3,3,4,3,4,3,3,5,5,3,3,5,5,2,2,2,2,2,2,2,2,2,2,2,2,0,0,0,0,0,0,2,2,5,5,5,5,3,3,3,3,3,4,3,4,7,7,7,8,7,7,7,7,7,7,4,4,4,3,3,3,5,3,5,2,2,2,2,0,0,0,2,2,0,0,0,2,2,2,0,1,1,1,0,0,2,2,5,5,5,5,5,3,3,3,5,3,5,5,5,5,5,2,2,2,2,2,2,2,2,2,2,2,2,0,0,0,0,0,0,0,0,0,1,1,0,0,0,2,5,5,5,5,5,3,4,4,7,8,7,7,7,7,8,9,13,9,9,10,7,3,3,4,4,3,5,3,5,5,5,5,5,5,2,5,2,2,2,2,2,5,5,5,3,4,4,7,8,8,10,9,13,13,13,13,8,9,10,10,10,10,9,8,8,8,7,4,4,4,4,4,4,3,3,3,3,3,3,3,3,3,5,2,2,0,2,5,5,4,7,8,8,10,10,9,9,9,10,10,8,7,7,4,3,3,3,3,3,5,5,5,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,5,5,5,5,5,2,2,2,2,2,5,5,5,5,3,3,2,2,2,2,0,0,0,0,0,0,0,2,2,2,2,0,0,0,0,0,0,0,0,0,1,0,0,2,2,5,5,5,5,5,5,5,0,6,15,1,6,15,6,6,1,1,1,6,1,1,6,1,6,6,6,15,15,15,15,6,15,6,15,15,15,15,1,15,15,6,16,16,16,16,16,16,16,16,16,16,16,16,15,6,1,0,2,2,5,5,3,3,3,4,7,7,4,7,10,7,7,3,3,4,7,7,4,3,3,5,5,2,2,0,0,0,0,1,6,1,6,6,6,6,15,6,6,1,1,1,2,2,5,3,3,3,3,3,4,4,7,8,7,7,7,4,4,4,4,5,5,5,5,5,2,2,0,0,0,0,2,0,2,2,0,0,0,0,0,0,0,2,0,6,1,1,0,0,0,1,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,6,6,6,6,6,6,6,1,1,0,0,0,0,2,0,2,2,2,2,2,5,2,2,2,2,2,2,0,0,0,0,0,1,1,1,1,1,1,1,1,6,6,6,6,6,6,6,6,6,6,6,6,1,1,1,0,0,2,2,0,0,1,6,6,6,1,1,1,1,1,6,6,1,1,1,1,1,1,1,1,1,1,1,6,6,6,6,6,6,6,6,6,6,15,15,15,16,15,15,6,6,0,2,0,2,2,2,2,3,5,3,5,3,3,4,4,4,4,3,3,3,3,3,5,5,5,5,2,0,0,0,0,0,0,0,0,0,0,1,1,1,6,6,1,0,2,2,2,5,5,5,3,3,3,4,3,4,4,4,4,7,7,4,4,4,3,3,3,3,3,3,5,3,5,5,5,5,2,2,0,2,2,0,2,0,0,2,2,2,5,5,5,2,5,3,5,5,5,3,4,3,3,3,3,3,3,3,3,3,3,3,5,5,5,5,5,5,5,5,2,5,5,2,2,2,2,2,2,2,2,2,2,2,2,2,5,5,3,4,4,4,4,4,4,4,4,4,4,7,4,7,7,4,4,4,3,4,4,4,3,3,5,5,5,2,5,2,2,2,2,2,0,0,0,0,0,0,0,0,0,0,2,5,3,3,3,3,4,7,4,4,8,7,8,8,7,8,7,4,4,7,4,4,4,4,3,3,5,5,5,5,5,2,2,2,2,2,2,2,2,2,2,2,2,0,2,2,5,3,3,4,7,8,8,7,8,7,7,8,8,8,9,10,7,7,8,7,7,4,3,3,3,5,5,5,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,5,5,3,3,4,7,7,7,7,8,8,9,8,10,10,9,9,9,10,9,8,7,7,4,4,3,3,5,5,5,5,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,5,4,7,7,7,7,7,7,7,7,7,7,8,8,10,9,9,10,10,8,8,7,7,8,8,7,7,4,4]}},{"tag":{"v":["\u003ctd headers=\"gibraltar-humidity\" class=\"gt_row gt_right\"\u003e"]},"html":{"v":["73%","72%","88%","82%","77%","64%","68%","60%","78%","83%","94%","100%","69%","65%","61%","47%","54%","41%","39%","44%","50%","53%","56%","57%","51%","45%","37%","48%","42%","40%","49%","46%","52%","32%","28%","24%","43%","26%","29%","63%","59%","36%"],"i":[0,0,1,2,3,4,4,0,5,6,7,7,7,5,5,5,6,0,0,0,8,8,8,9,9,2,9,2,2,10,10,10,10,10,10,10,11,11,11,11,10,10,10,10,10,10,10,10,2,2,2,2,2,2,2,2,2,2,9,8,0,6,5,5,7,5,7,7,7,5,5,6,6,8,8,9,9,9,9,9,9,9,9,9,0,8,8,9,0,0,8,8,8,0,0,6,6,0,0,6,6,0,0,6,6,5,6,5,6,6,6,6,6,6,6,0,8,8,0,8,8,8,9,9,9,9,9,9,2,2,2,2,2,2,3,3,2,3,0,6,9,9,9,3,8,4,6,6,6,12,13,12,13,13,13,14,15,16,15,15,15,17,17,18,17,18,19,15,20,15,15,19,21,7,7,22,22,21,21,21,21,21,22,5,5,3,10,10,10,2,2,2,2,2,2,9,9,9,9,8,8,8,0,0,8,23,16,21,23,23,7,5,12,8,8,8,9,2,2,2,2,10,10,9,2,2,9,2,10,2,3,3,4,8,0,6,5,5,21,21,23,23,23,23,23,20,20,19,15,15,15,19,23,15,15,20,5,7,21,5,6,8,8,8,9,8,8,8,8,8,8,6,8,0,0,0,8,8,0,0,5,13,14,16,15,15,24,23,13,13,14,14,13,13,14,14,13,14,13,13,12,14,21,15,15,15,15,7,6,0,8,8,2,9,2,2,9,10,2,10,10,10,11,11,11,10,10,10,10,10,2,2,2,8,8,8,8,8,8,9,9,8,9,8,8,0,12,13,12,13,0,0,8,8,2,2,2,9,0,23,20,21,21,23,5,10,10,2,2,10,11,10,10,11,11,10,10,2,2,2,2,2,2,9,8,9,9,8,12,25,26,26,26,27,28,28,29,29,27,27,25,25,25,15,15,20,20,20,20,20,20,20,21,21,21,20,15,20,21,20,21,6,7,15,20,0,12,12,12,12,12,13,13,13,13,12,13,14,14,14,5,5,5,12,0,0,6,0,0,0,0,0,0,0,0,0,8,9,8,8,8,8,8,9,9,9,2,2,9,9,2,9,9,9,9,9,8,8,8,8,8,8,8,8,0,8,0,8,8,9,9,8,8,9,2,10,10,10,10,2,10,10,10,2,2,2,2,10,10,10,10,10,10,2,2,9,9,9,9,8,8,0,0,0,0,8,12,23,23,23,20,21,23,23,13,12,12,12,7,21,22,30,31,32,30,32,9,9,9,9,9,9,9,2,2,10,2,2,9,9,9,2,2,2,2,2,9,8,8,0,6,6,6,6,5,5,5,6,6,0,0,0,6,6,8,0,8,8,8,8,8,8,8,8,8,9,9,9,9,9,9,9,9,9,4,3,3,4,4,0,6,5,6,6,6,6,5,7,7,20,15,15,21,23,23,21,33,34,35,35,34,17,22,22,31,31,21,7,21,7,7,5,7,22,22,6,5,5,5,6,5,5,7,5,7,7,7,7,14,21,21,20,19,18,26,18,18,20,19,16,20,19,15,28,15,19,17,17,20,20,20,31,36,31,30,21,30,31,36,29,31,31,30,32,22,0,4,0,0,6,23,23,20,20,15,33,34,34,37,38,33,19,14,14,12,0,0,0,0,0,9,8,8,9,9,9,2,2,9,9,9,8,8,0,0,6,6,0,8,8,8,8,8,8,0,6,6,6,0,0,0,6,5,5,7,22,22,32,30,30,21,5,6,6,5,4,0,4,0,4,4,0,5,5,7,5,6,5,5,5,5,5,6,6,0,1,6,6,6,6,6,0,0,6,6,5,5,9,3,2,4,4,2,4,3,3,3,3,3,39,1,3,3,2,2,3,2,2,2,2,2,3,1,3,3,3,3,1,4,3,4,10,2,2,2,2,3,3,3,3,3,3,3,4,4,4,0,5,6,6,6,5,5,7,20,19,15,21,20,18,19,17,7,22,31,17,17,20,30,21,32,22,22,7,4,4,4,0,4,3,3,4,3,3,3,3,4,3,4,4,4,6,0,5,22,22,7,5,7,23,7,15,17,15,15,20,21,7,7,7,5,7,7,6,6,8,8,9,9,2,2,9,2,9,9,2,2,9,9,9,9,9,9,2,2,3,6,40,5,5,4,5,5,5,1,1,4,3,3,3,4,3,3,3,4,4,4,4,4,3,3,3,3,3,3,3,2,3,3,2,2,2,2,2,3,2,3,3,3,3,4,4,1,1,6,5,5,5,7,5,5,5,5,22,7,22,7,7,5,6,6,6,0,0,0,0,0,4,4,4,4,3,3,4,4,2,2,2,2,2,2,3,3,3,3,3,3,4,3,3,0,0,6,6,0,4,2,2,10,2,2,2,2,2,2,2,2,3,2,3,3,3,3,3,3,3,3,3,2,3,2,2,2,2,2,2,2,2,2,2,2,2,2,2,3,3,4,0,0,0,0,0,0,5,5,7,6,5,5,23,23,7,23,5,5,6,5,6,6,0,0,0,9,2,2,2,2,2,2,2,2,9,9,2,2,2,2,2,2,9,8,8,8,0,0,0,6,6,0,5,6,5,5,7,5,23,14,5,12,5,6,6,6,6,6,6,6,5,0,0,0,8,9,9,2,9,9,2,9,9,2,2,2,2,9,9,9,2,9,8,9,9,9,8,0,8,8,8,8,9,8,8,8,8,9,8,2,2,2,2,2,2,2,2,2,9,9,10,10,10,10,10,10,2,2,2,9,8,2,2,8,0,5,7,5,12,12,0,12,12,12,12,12,23,5,21,23,7,5,5,5,23,23,7,6,6,0,0,8,9,0,8,8,8,8,8,9,9,9,9,9,9,9,9,9,9,8,0,6,6,6,0,12,14,5,5,21,23,21,21,23,20,21,23,23,21,7,7,7,7,6,6,0,0,0,0,0,8,8,8,8,8,8,8,8,8,8,8,8,9,0,0,0,6,6,23,21,15,15,23,21,14,23,21,20,15,41,18,20,20,15,20,21,7,5,5,5,0,0,0,8,8,8,8,8,9,8,9,8,8,8,8,8,9,8,0,0,0,6,5,14,14,14,23,20,21,28,15,17,17,18,18,18,19,18,19,20,21,7,7,5,6,0,0,0,0,9,9,9,9,9,9,9,9,9,9,9,8,8,8,8,8,0,5,14,14,13,13,13,14,14,13,13,13,23,23,15,19,28,15,19,20,20,23,14,20,20,21,20,23,23]}},{"tag":{"v":["\u003ctd headers=\"gibraltar-wind_speed\" class=\"gt_row gt_right\"\u003e"]},"html":{"v":["3.6","2.2","0.4","0.9","2.7","1.3","3.1","4.0","4.5","5.4","6.3","6.7","5.8","7.2","9.4","7.6","8.9","8.0","0.0","11.2","9.8","10.3"],"i":[0,1,2,3,3,4,1,4,5,4,1,1,1,4,4,0,0,6,6,0,0,6,6,7,0,0,6,0,0,6,6,7,8,8,4,0,0,0,7,7,8,9,9,10,11,10,8,9,9,9,9,9,10,12,12,12,9,9,9,9,9,9,9,12,12,12,12,9,9,9,12,9,8,7,7,7,7,0,6,10,12,0,0,12,13,13,14,11,15,14,14,14,6,7,15,9,10,10,9,12,9,9,9,9,9,9,12,9,9,9,7,7,6,6,6,6,6,6,6,4,1,4,4,4,4,1,5,3,1,5,1,4,4,6,6,4,7,6,6,6,7,8,12,6,4,6,6,4,8,7,6,12,7,10,7,6,6,12,7,8,12,10,10,12,10,9,9,12,10,8,10,12,10,11,10,11,10,12,11,9,9,7,8,0,3,1,5,5,5,5,1,1,4,4,6,6,6,6,6,0,6,4,4,6,0,6,1,5,4,1,1,3,3,5,3,4,4,0,6,0,6,4,4,3,3,5,4,6,6,6,4,6,4,6,6,0,7,9,7,9,10,11,13,13,11,13,13,10,10,11,13,11,9,10,10,10,12,7,11,15,12,13,15,16,15,12,10,10,10,10,9,11,10,9,9,12,9,9,8,8,9,9,7,8,9,9,9,11,17,13,13,13,17,13,13,9,10,9,12,12,8,7,12,12,9,9,0,2,5,6,4,6,7,0,7,8,11,9,5,5,4,4,5,5,1,1,4,5,4,4,6,6,6,6,0,0,8,9,8,7,0,6,0,6,6,1,5,3,3,3,2,3,2,2,1,0,7,7,7,8,8,9,7,6,1,0,6,4,1,3,2,2,5,4,4,3,3,5,6,0,6,4,4,4,6,6,6,4,5,9,10,9,9,13,13,9,8,7,7,8,9,11,8,13,10,9,8,12,10,9,8,8,8,12,8,8,9,9,9,9,10,11,10,1,0,9,11,15,16,17,17,15,15,10,12,10,12,9,8,8,8,8,7,0,0,6,6,4,4,4,0,1,4,4,1,4,1,1,4,4,6,1,6,6,1,1,4,6,4,6,0,0,7,8,7,8,0,7,7,0,0,7,7,0,0,0,0,0,6,0,6,7,6,6,4,4,5,1,1,1,1,6,7,9,7,7,6,1,4,1,3,5,5,1,0,7,7,0,7,0,6,0,0,7,0,0,0,7,0,7,8,0,6,0,0,8,7,7,7,6,6,6,6,2,2,0,4,1,1,4,5,5,2,6,6,1,3,1,16,10,0,12,13,17,13,13,9,11,10,12,9,9,8,9,8,8,7,0,9,9,9,9,7,0,8,9,8,8,7,9,10,10,11,12,9,12,9,9,9,7,9,7,7,7,6,3,1,4,4,1,4,4,4,6,0,0,7,7,0,0,6,9,11,13,10,9,8,10,13,10,9,10,10,13,12,10,9,11,9,10,12,8,8,8,8,9,12,12,9,7,8,7,8,7,0,0,9,8,8,7,9,7,11,12,13,11,11,11,9,11,10,9,8,7,11,10,9,8,9,11,11,12,12,13,17,12,9,9,8,8,7,8,7,9,7,9,6,6,6,4,1,4,5,3,1,3,4,4,6,6,6,0,8,7,7,7,8,8,9,9,9,8,12,11,12,10,10,12,13,15,12,12,9,9,9,10,12,12,12,12,7,12,9,8,7,8,10,10,8,0,10,11,13,11,9,8,6,8,6,6,7,0,6,6,6,6,6,4,4,6,0,4,1,2,3,3,5,2,18,1,5,5,5,3,3,3,1,6,6,4,7,8,6,5,6,0,7,9,19,20,1,9,15,10,4,8,7,6,8,6,4,7,6,0,7,13,15,0,3,4,5,6,1,0,4,1,3,6,5,2,3,4,4,4,6,0,7,6,0,4,1,1,1,1,3,3,3,4,6,1,0,0,0,6,1,0,7,9,12,8,7,6,7,6,3,4,4,8,9,12,8,6,5,4,0,6,1,5,1,5,2,0,1,1,3,5,4,5,5,4,5,3,4,5,4,6,6,6,7,9,0,9,8,10,11,12,9,8,8,7,15,15,7,9,8,0,6,6,4,1,0,0,8,8,8,12,12,15,13,9,9,8,9,10,9,9,10,9,0,6,8,8,12,8,7,8,12,12,12,12,12,12,8,9,7,9,9,9,9,8,8,6,7,6,1,1,0,4,4,6,0,1,5,1,6,9,7,0,8,8,4,5,5,3,3,4,1,6,0,7,7,8,7,4,6,6,7,0,9,6,0,0,4,4,5,5,3,3,5,5,5,2,2,3,1,6,1,4,4,0,7,0,6,4,6,8,6,0,7,8,0,4,5,5,0,6,6,6,5,5,1,6,4,6,6,7,7,8,0,6,6,6,6,0,6,3,5,5,3,3,3,3,5,4,3,2,5,1,5,4,5,3,2,1,1,3,3,3,1,4,6,0,0,1,0,4,9,8,9,6,6,7,4,6,6,0,0,6,4,1,1,7,6,6,1,3,3,3,2,3,5,3,3,3,2,3,2,3,3,3,5,1,1,4,6,6,0,7,8,9,8,9,9,7,6,6,0,7,7,9,0,8,8,1,5,1,1,1,3,4,5,5,6,6,4,6,4,4,5,1,6,8,9,9,8,10,11,9,12,12,10,12,12,9,9,8,12,9,9,8,9,7,9,8,9,8,7,8,9,12,9,10,12,10,10,12,12,15,12,7,7,15,10,8,13,6,1,3,5,1,5,4,4,6,7,7,9,12,9,9,10,9,9,8,9,8,0,9,9,9,8,11,8,9,8,0,9,7,0,7,8,7,0,7,7,7,0,0,8,7,6,8,4,7,7,0,6,4,1,1,8,9,7,9,0,13,10,9,12,9,9,9,16,14,14,14,21,14,16,15,15,13,14,13,12,13,13,9,9,8,7,8,8,8,8,9,7,8,6,7,12,9,9,8,0,7,9,7,7,12,9,9,9,12,9,8,10,10,13,13,13,15,15,13,13,11,10,10,10,11,13,15,10,11,12,10,12,9,9,12,10,9,7,7,6,6,6,8,6,9,9,12,10,10,9,12,8,10,10,10,11,17,13,13,13,15,13,11,10,10,15,11,13,13,17,14,13,15,11,15,17,15,11,11,11,11,12,0,7,0,8,7,0,0,6,6,7,9,10,13,13,15,15,15,13,13,11,11,11,11,12,13,12,12,9,6,8,9,7,7,8]}},{"tag":{"v":["\u003ctd headers=\"gibraltar-pressure\" class=\"gt_row gt_right\"\u003e"]},"html":{"v":["1014.6","1015.2","1016.3","1013.5","1012.5","1017.3","1018.3","1019.3","1020.3","1021.3","1022.4","1011.5","1010.5","1009.5","1008.5","1007.5"],"i":[0,0,0,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2,1,1,1,1,1,1,0,0,0,0,0,1,1,1,2,2,2,2,2,2,2,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,3,3,3,3,4,4,4,4,4,4,4,4,3,3,3,3,3,0,0,0,3,3,3,3,0,3,3,3,0,1,0,2,2,1,2,2,2,2,5,5,2,2,2,2,2,2,2,2,2,2,2,2,2,2,5,5,5,6,6,6,7,7,7,7,7,7,7,7,6,6,6,6,6,6,6,6,6,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6,6,6,5,5,5,5,5,5,5,5,5,5,5,6,6,6,6,6,6,6,6,5,5,2,2,2,2,2,2,2,5,5,5,5,5,5,5,5,5,5,5,5,2,2,2,1,1,0,0,0,3,0,0,3,3,3,3,0,0,0,1,1,1,1,1,1,1,0,0,0,3,0,3,3,3,0,0,0,0,0,0,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,3,0,0,0,1,1,1,2,2,2,1,1,1,1,1,1,0,0,0,0,0,1,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,5,5,6,6,6,7,7,7,7,7,7,8,7,7,7,7,7,7,8,8,8,8,9,9,9,9,9,9,9,9,9,9,10,10,9,9,9,9,8,8,8,8,8,7,8,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6,6,6,6,6,6,6,6,6,6,6,6,6,7,6,6,6,7,7,7,6,6,6,6,6,5,5,5,2,2,2,1,1,1,1,1,1,1,1,1,1,2,2,2,2,2,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,2,2,5,5,5,5,6,6,6,6,6,5,5,5,5,5,2,2,2,2,1,1,1,1,1,1,1,1,1,2,2,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,3,3,3,3,4,4,4,4,4,4,4,4,4,3,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,11,11,12,12,12,12,12,13,13,13,13,12,12,12,11,11,11,11,11,11,11,11,11,11,11,11,11,11,4,4,3,3,3,0,0,0,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,5,5,5,6,6,6,6,6,6,6,6,6,6,5,5,5,5,5,5,5,5,6,6,6,6,7,7,7,6,6,6,6,6,5,5,5,5,2,2,2,2,2,2,2,2,5,5,5,6,6,6,6,6,6,6,6,5,5,5,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,3,3,4,4,4,4,4,11,11,4,4,4,4,4,4,4,4,4,4,4,4,4,11,11,11,11,12,12,12,12,12,12,12,12,12,12,12,12,11,11,11,11,11,11,11,11,11,12,12,13,12,12,12,12,12,11,11,11,11,11,4,4,3,3,3,3,3,3,3,3,4,4,4,4,4,3,3,3,3,3,3,3,0,0,0,0,0,0,0,0,0,3,3,3,3,3,3,3,3,3,0,0,0,0,0,1,1,1,1,1,1,1,1,2,2,2,2,1,1,1,2,1,1,1,1,1,1,1,2,5,5,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,1,2,2,2,2,2,2,2,2,2,2,2,2,1,1,0,0,0,3,3,3,3,0,3,3,0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,3,3,3,3,4,4,4,4,4,4,4,4,4,4,4,4,4,11,11,11,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,11,11,12,12,12,12,13,13,13,13,14,14,14,15,15,14,14,15,14,14,14,14,14,13,13,13,13,13,12,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,12,12,12,12,12,12,12,12,12,12,12,12,12,13,13,12,12,12,12,12,12,11,11,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,11,11,11,11,11,4,11,11,11,11,12,12,12,13,13,13,13,13,13,13,13,13,12,12,12,13,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,11,11,11,4,4,4,4,4,4,4,4,11,4,11,11,11,11,4,4,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,4,3,3,3,3,3,3,3,0,0,0,0,1,1,1,1,1,0,0,0,0,0,0,0,0,1,1,1,1,2,2,2,2,2,2,2,1,1,1,1,1,0,0,3,3,3,3,4,4,4,4,4,4,3,3,3,3,3,3,3,3,3,3,3,3,4,4,4,3,3,3,0,0,0,0,0,1,1,1,1,1,1,1,1,0,0,0,0,0,3,3,3,3,3,3,3,3,3,3,0,0,0,3,0,1,0,3,0,0,3,3,3,3,3,3,3,3,3,3,3,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,0,0,0,0,3,3,3,3,3,3,0,0,0,0,0,0,0,0,0,0,0,0,3,3,3,3,4,4,4,4,4,4,4,3,3,3,3,3,3,0,0,0,0,0,0,0,0,3,3,3,3,3,3,0,0,1,1,2,2,2,2,2,5,5,5,5,2,2,2,2,1,1,1,1,1,1,1,1,1,2,2,2,2,2,2,2,2,2,2,2,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,3,3,3,3,3,4,4,4,4,4,11,11,11,11,11,11,11,11,4,4]}},{"tag":{"v":["\u003ctd headers=\"gibraltar-gusts\" class=\"gt_row gt_center\"\u003e"]},"html":{"v":["no","yes"],"i":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]}}]}</script>
<script type="application/json" data-gti-spec>{"version":1,"nrows":1431,"columns":[{"id":"when","role":"data","kind":"datetime","align":"right","header":"gibraltar-when","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"condition","role":"data","kind":"string","align":"left","header":"gibraltar-condition","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"temp","role":"data","kind":"number","align":"right","header":"gibraltar-temp","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"humidity","role":"data","kind":"number","align":"right","header":"gibraltar-humidity","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"wind_speed","role":"data","kind":"number","align":"right","header":"gibraltar-wind_speed","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"pressure","role":"data","kind":"number","align":"right","header":"gibraltar-pressure","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"gusts","role":"data","kind":"boolean","align":"center","header":"gibraltar-gusts","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null}],"query_columns":[],"spanners":[],"stub":{"columns":[],"groups_as_column":false},"groups":[],"body":[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,359,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,376,377,378,379,380,381,382,383,384,385,386,387,388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416,417,418,419,420,421,422,423,424,425,426,427,428,429,430,431,432,433,434,435,436,437,438,439,440,441,442,443,444,445,446,447,448,449,450,451,452,453,454,455,456,457,458,459,460,461,462,463,464,465,466,467,468,469,470,471,472,473,474,475,476,477,478,479,480,481,482,483,484,485,486,487,488,489,490,491,492,493,494,495,496,497,498,499,500,501,502,503,504,505,506,507,508,509,510,511,512,513,514,515,516,517,518,519,520,521,522,523,524,525,526,527,528,529,530,531,532,533,534,535,536,537,538,539,540,541,542,543,544,545,546,547,548,549,550,551,552,553,554,555,556,557,558,559,560,561,562,563,564,565,566,567,568,569,570,571,572,573,574,575,576,577,578,579,580,581,582,583,584,585,586,587,588,589,590,591,592,593,594,595,596,597,598,599,600,601,602,603,604,605,606,607,608,609,610,611,612,613,614,615,616,617,618,619,620,621,622,623,624,625,626,627,628,629,630,631,632,633,634,635,636,637,638,639,640,641,642,643,644,645,646,647,648,649,650,651,652,653,654,655,656,657,658,659,660,661,662,663,664,665,666,667,668,669,670,671,672,673,674,675,676,677,678,679,680,681,682,683,684,685,686,687,688,689,690,691,692,693,694,695,696,697,698,699,700,701,702,703,704,705,706,707,708,709,710,711,712,713,714,715,716,717,718,719,720,721,722,723,724,725,726,727,728,729,730,731,732,733,734,735,736,737,738,739,740,741,742,743,744,745,746,747,748,749,750,751,752,753,754,755,756,757,758,759,760,761,762,763,764,765,766,767,768,769,770,771,772,773,774,775,776,777,778,779,780,781,782,783,784,785,786,787,788,789,790,791,792,793,794,795,796,797,798,799,800,801,802,803,804,805,806,807,808,809,810,811,812,813,814,815,816,817,818,819,820,821,822,823,824,825,826,827,828,829,830,831,832,833,834,835,836,837,838,839,840,841,842,843,844,845,846,847,848,849,850,851,852,853,854,855,856,857,858,859,860,861,862,863,864,865,866,867,868,869,870,871,872,873,874,875,876,877,878,879,880,881,882,883,884,885,886,887,888,889,890,891,892,893,894,895,896,897,898,899,900,901,902,903,904,905,906,907,908,909,910,911,912,913,914,915,916,917,918,919,920,921,922,923,924,925,926,927,928,929,930,931,932,933,934,935,936,937,938,939,940,941,942,943,944,945,946,947,948,949,950,951,952,953,954,955,956,957,958,959,960,961,962,963,964,965,966,967,968,969,970,971,972,973,974,975,976,977,978,979,980,981,982,983,984,985,986,987,988,989,990,991,992,993,994,995,996,997,998,999,1000,1001,1002,1003,1004,1005,1006,1007,1008,1009,1010,1011,1012,1013,1014,1015,1016,1017,1018,1019,1020,1021,1022,1023,1024,1025,1026,1027,1028,1029,1030,1031,1032,1033,1034,1035,1036,1037,1038,1039,1040,1041,1042,1043,1044,1045,1046,1047,1048,1049,1050,1051,1052,1053,1054,1055,1056,1057,1058,1059,1060,1061,1062,1063,1064,1065,1066,1067,1068,1069,1070,1071,1072,1073,1074,1075,1076,1077,1078,1079,1080,1081,1082,1083,1084,1085,1086,1087,1088,1089,1090,1091,1092,1093,1094,1095,1096,1097,1098,1099,1100,1101,1102,1103,1104,1105,1106,1107,1108,1109,1110,1111,1112,1113,1114,1115,1116,1117,1118,1119,1120,1121,1122,1123,1124,1125,1126,1127,1128,1129,1130,1131,1132,1133,1134,1135,1136,1137,1138,1139,1140,1141,1142,1143,1144,1145,1146,1147,1148,1149,1150,1151,1152,1153,1154,1155,1156,1157,1158,1159,1160,1161,1162,1163,1164,1165,1166,1167,1168,1169,1170,1171,1172,1173,1174,1175,1176,1177,1178,1179,1180,1181,1182,1183,1184,1185,1186,1187,1188,1189,1190,1191,1192,1193,1194,1195,1196,1197,1198,1199,1200,1201,1202,1203,1204,1205,1206,1207,1208,1209,1210,1211,1212,1213,1214,1215,1216,1217,1218,1219,1220,1221,1222,1223,1224,1225,1226,1227,1228,1229,1230,1231,1232,1233,1234,1235,1236,1237,1238,1239,1240,1241,1242,1243,1244,1245,1246,1247,1248,1249,1250,1251,1252,1253,1254,1255,1256,1257,1258,1259,1260,1261,1262,1263,1264,1265,1266,1267,1268,1269,1270,1271,1272,1273,1274,1275,1276,1277,1278,1279,1280,1281,1282,1283,1284,1285,1286,1287,1288,1289,1290,1291,1292,1293,1294,1295,1296,1297,1298,1299,1300,1301,1302,1303,1304,1305,1306,1307,1308,1309,1310,1311,1312,1313,1314,1315,1316,1317,1318,1319,1320,1321,1322,1323,1324,1325,1326,1327,1328,1329,1330,1331,1332,1333,1334,1335,1336,1337,1338,1339,1340,1341,1342,1343,1344,1345,1346,1347,1348,1349,1350,1351,1352,1353,1354,1355,1356,1357,1358,1359,1360,1361,1362,1363,1364,1365,1366,1367,1368,1369,1370,1371,1372,1373,1374,1375,1376,1377,1378,1379,1380,1381,1382,1383,1384,1385,1386,1387,1388,1389,1390,1391,1392,1393,1394,1395,1396,1397,1398,1399,1400,1401,1402,1403,1404,1405,1406,1407,1408,1409,1410,1411,1412,1413,1414,1415,1416,1417,1418,1419,1420,1421,1422,1423,1424,1425,1426,1427,1428,1429,1430],"ranks":{"when":[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,359,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,376,377,378,379,380,381,382,383,384,385,386,387,388,389,390,391,392,393,394,395,396,397,398,399,400,401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416,417,418,419,420,421,422,423,424,425,426,427,428,429,430,431,432,433,434,435,436,437,438,439,440,441,442,443,444,445,446,447,448,449,450,451,452,453,454,455,456,457,458,459,460,461,462,463,464,465,466,467,468,469,470,471,472,473,474,475,476,477,478,479,480,481,482,483,484,485,486,487,488,489,490,491,492,493,494,495,496,497,498,499,500,501,502,503,504,505,506,507,508,509,510,511,512,513,514,515,516,517,518,519,520,521,522,523,524,525,526,527,528,529,530,531,532,533,534,535,536,537,538,539,540,541,542,543,544,545,546,547,548,549,550,551,552,553,554,555,556,557,558,559,560,561,562,563,564,565,566,567,568,569,570,571,572,573,574,575,576,577,578,579,580,581,582,583,584,585,586,587,588,589,590,591,592,593,594,595,596,597,598,599,600,601,602,603,604,605,606,607,608,609,610,611,612,613,614,615,616,617,618,619,620,621,622,623,624,625,626,627,628,629,630,631,632,633,634,635,636,637,638,639,640,641,642,643,644,645,646,647,648,649,650,651,652,653,654,655,656,657,658,659,660,661,662,663,664,665,666,667,668,669,670,671,672,673,674,675,676,677,678,679,680,681,682,683,684,685,686,687,688,689,690,691,692,693,694,695,696,697,698,699,700,701,702,703,704,705,706,707,708,709,710,711,712,713,714,715,716,717,718,719,720,721,722,723,724,725,726,727,728,729,730,731,732,733,734,735,736,737,738,739,740,741,742,743,744,745,746,747,748,749,750,751,752,753,754,755,756,757,758,759,760,761,762,763,764,765,766,767,768,769,770,771,772,773,774,775,776,777,778,779,780,781,782,783,784,785,786,787,788,789,790,791,792,793,794,795,796,797,798,799,800,801,802,803,804,805,806,807,808,809,810,811,812,813,814,815,816,817,818,819,820,821,822,823,824,825,826,827,828,829,830,831,832,833,834,835,836,837,838,839,840,841,842,843,844,845,846,847,848,849,850,851,852,853,854,855,856,857,858,859,860,861,862,863,864,865,866,867,868,869,870,871,872,873,874,875,876,877,878,879,880,881,882,883,884,885,886,887,888,889,890,891,892,893,894,895,896,897,898,899,900,901,902,903,904,905,906,907,908,909,910,911,912,913,914,915,916,917,918,919,920,921,922,923,924,925,926,927,928,929,930,931,932,933,934,935,936,937,938,939,940,941,942,943,944,945,946,947,948,949,950,951,952,953,954,955,956,957,958,959,960,961,962,963,964,965,966,967,968,969,970,971,972,973,974,975,976,977,978,979,980,981,982,983,984,985,986,987,988,989,990,991,992,993,994,995,996,997,998,999,1000,1001,1002,1003,1004,1005,1006,1007,1008,1009,1010,1011,1012,1013,1014,1015,1016,1017,1018,1019,1020,1021,1022,1023,1024,1025,1026,1027,1028,1029,1030,1031,1032,1033,1034,1035,1036,1037,1038,1039,1040,1041,1042,1043,1044,1045,1046,1047,1048,1049,1050,1051,1052,1053,1054,1055,1056,1057,1058,1059,1060,1061,1062,1063,1064,1065,1066,1067,1068,1069,1070,1071,1072,1073,1074,1075,1076,1077,1078,1079,1080,1081,1082,1083,1084,1085,1086,1087,1088,1089,1090,1091,1092,1093,1094,1095,1096,1097,1098,1099,1100,1101,1102,1103,1104,1105,1106,1107,1108,1109,1110,1111,1112,1113,1114,1115,1116,1117,1118,1119,1120,1121,1122,1123,1124,1125,1126,1127,1128,1129,1130,1131,1132,1133,1134,1135,1136,1137,1138,1139,1140,1141,1142,1143,1144,1145,1146,1147,1148,1149,1150,1151,1152,1153,1154,1155,1156,1157,1158,1159,1160,1161,1162,1163,1164,1165,1166,1167,1168,1169,1170,1171,1172,1173,1174,1175,1176,1177,1178,1179,1180,1181,1182,1183,1184,1185,1186,1187,1188,1189,1190,1191,1192,1193,1194,1195,1196,1197,1198,1199,1200,1201,1202,1203,1204,1205,1206,1207,1208,1209,1210,1211,1212,1213,1214,1215,1216,1217,1218,1219,1220,1221,1222,1223,1224,1225,1226,1227,1228,1229,1230,1231,1232,1233,1234,1235,1236,1237,1238,1239,1240,1241,1242,1243,1244,1245,1246,1247,1248,1249,1250,1251,1252,1253,1254,1255,1256,1257,1258,1259,1260,1261,1262,1263,1264,1265,1266,1267,1268,1269,1270,1271,1272,1273,1274,1275,1276,1277,1278,1279,1280,1281,1282,1283,1284,1285,1286,1287,1288,1289,1290,1291,1292,1293,1294,1295,1296,1297,1298,1299,1300,1301,1302,1303,1304,1305,1306,1307,1308,1309,1310,1311,1312,1313,1314,1315,1316,1317,1318,1319,1320,1321,1322,1323,1324,1325,1326,1327,1328,1329,1330,1331,1332,1333,1334,1335,1336,1337,1338,1339,1340,1341,1342,1343,1344,1345,1346,1347,1348,1349,1350,1351,1352,1353,1354,1355,1356,1357,1358,1359,1360,1361,1362,1363,1364,1365,1366,1367,1368,1369,1370,1371,1372,1373,1374,1375,1376,1377,1378,1379,1380,1381,1382,1383,1384,1385,1386,1387,1388,1389,1390,1391,1392,1393,1394,1395,1396,1397,1398,1399,1400,1401,1402,1403,1404,1405,1406,1407,1408,1409,1410,1411,1412,1413,1414,1415,1416,1417,1418,1419,1420,1421,1422,1423,1424,1425,1426,1427,1428,1429,1430],"condition":[1,1,1,1,1,1,1,1,1,1,1,1,1,16,16,16,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,15,13,3,3,3,9,9,0,0,9,0,8,8,3,0,0,0,0,0,13,13,13,13,13,13,13,0,13,13,13,13,13,13,13,13,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,13,15,0,15,13,0,0,0,2,13,13,2,2,2,1,1,1,13,15,15,15,15,15,13,13,15,15,13,13,15,13,13,13,13,13,15,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,13,13,13,13,13,13,13,13,15,15,15,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,3,3,16,16,16,1,1,1,15,1,1,1,1,13,13,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,13,13,13,13,13,15,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,13,3,16,16,16,16,16,16,16,16,13,13,13,13,15,15,15,13,13,13,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,12,13,1,16,16,3,3,16,14,14,14,16,14,14,9,14,14,16,14,14,14,14,14,16,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,13,13,13,0,13,13,13,13,13,15,15,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,13,0,0,0,0,13,13,0,13,1,13,13,13,1,15,13,13,13,15,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,13,1,1,1,1,1,0,0,13,15,13,0,10,18,10,18,18,10,10,13,13,15,15,13,1,15,1,1,1,1,1,1,1,1,1,1,1,1,15,1,15,15,13,15,1,13,0,15,13,0,15,0,1,15,0,1,1,1,1,1,1,15,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,15,15,15,13,13,13,13,13,13,15,1,1,1,1,1,1,15,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,9,0,10,0,0,10,0,0,0,0,0,10,0,0,0,0,13,13,13,1,1,1,1,1,1,0,0,0,0,0,0,13,13,0,0,0,0,0,0,0,0,1,1,13,13,13,13,13,13,13,13,13,21,21,20,7,7,20,6,6,6,20,11,11,20,20,18,18,11,20,10,10,10,5,18,10,10,13,13,13,15,1,1,0,0,15,1,1,1,1,1,1,1,13,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,19,19,19,15,19,13,13,19,19,19,13,13,1,1,1,1,1,15,0,1,1,1,1,1,1,0,15,15,1,1,1,1,1,1,1,1,1,1,15,1,1,1,1,1,1,1,15,15,1,1,1,1,1,1,1,1,1,1,1,1,1,1,13,0,13,15,13,13,15,15,0,15,19,0,13,10,10,10,11,21,0,13,13,13,10,13,13,10,9,18,0,0,0,10,10,10,13,10,10,10,10,10,10,13,13,17,17,9,9,9,9,0,13,13,8,13,13,13,0,13,13,13,13,13,13,13,13,13,15,15,15,15,19,19,13,19,15,15,13,13,13,15,13,15,15,15,15,15,15,1,1,13,0,0,0,13,13,9,9,9,9,0,0,13,1,13,13,13,13,13,13,13,13,13,13,19,19,10,5,5,18,10,10,10,10,10,10,10,10,10,10,13,13,19,13,15,1,15,0,13,0,13,0,0,13,13,13,13,15,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,13,0,13,13,0,15,15,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,13,15,13,15,0,13,15,15,15,15,15,15,13,13,13,15,15,15,13,13,13,15,15,1,1,15,15,13,13,13,13,13,13,15,0,0,0,0,9,9,4,13,9,9,8,9,8,13,15,13,13,13,13,1,13,13,13,0,13,13,13,13,13,13,13,13,13,13,13,13,13,13,13,15,1,0,0,0,0,13,15,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,15,15,13,15,9,15,1,15,1,1,1,15,1,2,2,2,2,2,1,1,1,1,2,1,1,1,1,1,1,1,1,1,1,15,15,1,1,1,1,1,1,1,1,1,1,15,1,1,15,13,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,15,1,1,1,1,1],"temp":[5,5,4,5,5,4,4,4,5,5,4,4,3,4,3,4,4,5,7,7,8,8,8,8,8,8,7,7,7,7,6,6,6,6,6,5,6,5,5,4,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,4,5,5,5,5,5,5,5,5,6,7,7,7,8,8,8,8,8,8,8,8,8,7,7,6,6,5,5,5,5,5,5,5,5,5,6,5,5,5,6,6,5,5,5,5,5,6,6,6,6,7,7,6,6,7,7,7,7,8,7,7,7,7,7,7,7,7,6,6,6,6,6,6,5,5,5,5,5,4,3,3,3,3,3,3,3,3,2,3,4,4,4,4,4,3,5,4,6,7,7,8,9,8,9,9,9,10,12,11,12,12,11,11,11,11,11,12,11,10,9,9,9,9,8,7,7,7,7,7,7,7,7,7,7,6,5,3,3,3,3,4,4,4,4,4,4,5,5,5,5,6,6,6,7,7,6,10,11,10,9,9,8,8,8,6,6,6,6,5,5,5,5,5,5,5,4,4,4,3,3,4,3,3,4,5,6,7,8,8,10,10,9,9,9,9,10,11,10,11,11,11,11,11,9,9,9,8,7,7,7,7,6,6,6,6,5,6,6,6,6,6,6,7,6,6,6,6,6,6,7,7,8,9,10,11,12,12,12,11,9,9,10,10,9,9,10,10,9,10,9,9,8,9,10,10,10,9,9,8,7,7,6,6,5,5,5,4,5,4,5,4,4,4,4,4,4,5,5,5,5,5,6,5,6,7,7,7,7,7,7,6,6,7,6,7,7,8,9,10,9,9,8,8,7,7,5,5,5,6,7,9,10,9,9,8,7,4,4,5,5,5,4,4,3,3,3,3,4,4,4,4,4,4,4,5,6,5,5,7,9,14,16,16,16,13,14,15,15,15,13,13,13,13,13,12,12,11,11,11,11,11,11,11,10,10,10,10,10,9,9,9,8,7,8,10,9,8,8,8,8,8,8,9,9,9,9,8,9,9,9,9,8,8,8,8,7,7,7,7,6,6,6,6,6,6,6,6,5,5,5,5,5,5,5,5,5,4,4,4,5,5,5,6,6,6,6,6,7,7,7,7,7,7,7,7,8,7,8,7,7,6,6,7,7,6,6,5,5,5,5,5,5,5,5,5,5,5,5,4,4,4,4,4,4,5,5,6,6,6,6,7,7,7,7,7,8,7,8,9,9,9,10,9,9,9,9,9,9,8,8,8,7,7,7,6,7,6,5,5,5,5,4,4,4,5,5,4,4,4,5,5,5,4,3,3,3,4,4,5,5,6,6,6,6,6,7,7,7,6,7,6,6,6,6,6,5,5,5,5,5,5,5,5,5,5,5,5,4,4,4,4,4,4,4,4,4,3,3,4,4,4,5,6,6,6,6,6,7,8,8,9,10,9,9,9,9,10,12,13,12,12,11,9,7,7,8,8,7,6,7,6,6,6,6,6,6,5,6,5,5,5,5,5,6,6,6,7,8,8,9,10,10,11,12,13,13,13,13,10,12,11,11,11,11,12,10,10,10,9,8,8,8,8,8,8,7,7,7,7,7,7,7,7,7,6,5,5,4,5,6,6,8,9,10,10,11,11,12,12,12,11,11,10,9,9,8,7,7,7,7,7,6,6,6,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,6,6,6,6,6,5,5,5,5,5,6,6,6,6,7,7,5,5,5,5,4,4,4,4,4,4,4,5,5,5,5,4,4,4,4,4,4,4,4,4,3,4,4,5,5,6,6,6,6,6,6,6,4,2,1,3,2,1,2,2,3,3,3,2,3,3,2,3,2,2,2,1,1,1,1,2,1,2,1,1,1,1,3,1,1,2,0,0,0,0,0,0,0,0,0,0,0,0,1,2,3,4,5,5,6,6,7,7,7,8,9,9,8,9,11,9,9,7,7,8,9,9,8,7,7,6,6,5,5,4,4,4,4,3,2,3,2,2,2,2,1,2,2,3,3,3,5,5,6,7,7,7,7,7,8,8,9,10,9,9,9,8,8,8,8,6,6,6,6,6,5,5,4,4,4,4,5,4,5,5,4,4,4,4,4,4,4,5,4,2,3,3,4,4,4,3,4,4,4,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,2,2,2,2,2,2,3,3,4,4,4,4,5,4,5,5,5,5,5,6,5,5,5,5,5,5,4,4,4,4,4,3,3,3,3,3,3,3,3,2,2,2,2,2,2,2,2,2,2,2,2,3,3,3,4,4,5,5,4,4,3,2,2,2,3,3,3,3,3,2,2,3,3,3,3,3,3,3,3,3,3,3,2,2,2,2,2,2,2,2,2,2,1,1,1,0,1,1,2,2,4,5,4,5,5,5,5,7,6,7,6,7,7,8,8,8,8,7,7,7,7,7,6,6,6,6,5,4,4,4,4,4,4,4,4,4,4,3,3,3,2,2,3,4,5,5,5,6,6,6,7,7,7,8,7,8,8,8,8,9,9,8,8,8,7,7,7,7,7,7,6,7,6,6,6,6,5,5,4,5,5,4,5,4,4,5,5,5,6,6,6,5,6,7,6,6,6,7,8,7,7,7,7,7,7,7,7,7,7,7,6,6,6,6,6,6,6,6,5,6,6,5,5,5,5,5,5,5,5,5,5,5,5,5,6,6,7,8,8,8,8,8,8,8,8,8,8,9,8,9,9,8,8,8,7,8,8,8,7,7,6,6,6,5,6,5,5,5,5,5,4,4,4,4,4,4,4,4,4,4,5,6,7,7,7,7,8,9,8,8,10,9,10,10,9,10,9,8,8,9,8,8,8,8,7,7,6,6,6,6,6,5,5,5,5,5,5,5,5,5,5,5,5,4,5,5,6,7,7,8,9,10,10,9,10,9,9,10,10,10,12,11,9,9,10,9,9,8,7,7,7,6,6,6,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,6,6,7,7,8,9,9,9,9,10,10,12,10,11,11,12,12,12,11,12,10,9,9,8,8,7,7,6,6,6,6,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,6,8,9,9,9,9,9,9,9,9,9,9,10,10,11,12,12,11,11,10,10,9,9,10,10,9,9,8,8],"humidity":[31,34,35,34,31,34,34,34,29,29,34,34,33,39,37,35,35,34,29,31,26,26,26,29,29,29,31,34,34,34,36,36,36,38,38,39,38,39,39,40,40,40,40,40,40,40,41,41,41,41,40,40,40,40,40,40,40,40,39,39,39,39,39,39,39,39,39,39,38,36,34,31,29,29,26,29,26,26,26,29,29,31,31,36,36,38,38,38,38,38,38,38,38,38,34,36,36,38,34,34,36,36,36,34,34,31,31,34,34,31,31,34,34,31,31,29,31,29,31,31,31,31,31,31,31,34,36,36,34,36,36,36,38,38,38,38,38,38,39,39,39,39,39,39,37,37,39,37,34,31,38,38,38,37,36,35,31,31,31,32,30,32,30,30,30,27,15,22,15,15,15,9,9,7,9,7,12,15,18,15,15,12,21,26,26,23,23,21,21,21,21,21,23,29,29,37,40,40,40,39,39,39,39,39,39,38,38,38,38,36,36,36,34,34,36,24,22,21,24,24,26,29,32,36,36,36,38,39,39,39,39,40,40,38,39,39,38,39,40,39,37,37,35,36,34,31,29,29,21,21,24,24,24,24,24,18,18,12,15,15,15,12,24,15,15,18,29,26,21,29,31,36,36,36,38,36,36,36,36,36,36,31,36,34,34,34,36,36,34,34,29,30,27,22,15,15,19,24,30,30,27,27,30,30,27,27,30,27,30,30,32,27,21,15,15,15,15,26,31,34,36,36,39,38,39,39,38,40,39,40,40,40,41,41,41,40,40,40,40,40,39,39,39,36,36,36,36,36,36,38,38,36,38,36,36,34,32,30,32,30,34,34,36,36,39,39,39,38,34,24,18,21,21,24,29,40,40,39,39,40,41,40,40,41,41,40,40,39,39,39,39,39,39,38,36,38,38,36,32,13,6,6,6,16,10,10,8,8,16,16,13,13,13,15,15,18,18,18,18,18,18,18,21,21,21,18,15,18,21,18,21,31,26,15,18,34,32,32,32,32,32,30,30,30,30,32,30,27,27,27,29,29,29,32,34,34,31,34,34,34,34,34,34,34,34,34,36,38,36,36,36,36,36,38,38,38,39,39,38,38,39,38,38,38,38,38,36,36,36,36,36,36,36,36,34,36,34,36,36,38,38,36,36,38,39,40,40,40,40,39,40,40,40,39,39,39,39,40,40,40,40,40,40,39,39,38,38,38,38,36,36,34,34,34,34,36,32,24,24,24,18,21,24,24,30,32,32,32,26,21,23,17,14,20,17,20,38,38,38,38,38,38,38,39,39,40,39,39,38,38,38,39,39,39,39,39,38,36,36,34,31,31,31,31,29,29,29,31,31,34,34,34,31,31,36,34,36,36,36,36,36,36,36,36,36,38,38,38,38,38,38,38,38,38,35,37,37,35,35,34,31,29,31,31,31,31,29,26,26,18,15,15,21,24,24,21,4,2,0,0,2,9,23,23,14,14,21,26,21,26,26,29,26,23,23,31,29,29,29,31,29,29,26,29,26,26,26,26,27,21,21,18,12,7,6,7,7,18,12,22,18,12,15,10,15,12,9,9,18,18,18,14,11,14,17,21,17,14,11,8,14,14,17,20,23,34,35,34,34,31,24,24,18,18,15,4,2,2,1,3,4,12,27,27,32,34,34,34,34,34,38,36,36,38,38,38,39,39,38,38,38,36,36,34,34,31,31,34,36,36,36,36,36,36,34,31,31,31,34,34,34,31,29,29,26,23,23,20,17,17,21,29,31,31,29,35,34,35,34,35,35,34,29,29,26,29,31,29,29,29,29,29,31,31,34,33,31,31,31,31,31,34,34,31,31,29,29,38,37,39,35,35,39,35,37,37,37,37,37,28,33,37,37,39,39,37,39,39,39,39,39,37,33,37,37,37,37,33,35,37,35,40,39,39,39,39,37,37,37,37,37,37,37,35,35,35,34,29,31,31,31,29,29,26,18,12,15,21,18,7,12,9,26,23,14,9,9,18,17,21,20,23,23,26,35,35,35,34,35,37,37,35,37,37,37,37,35,37,35,35,35,31,34,29,23,23,26,29,26,24,26,15,9,15,15,18,21,26,26,26,29,26,26,31,31,36,36,38,38,39,39,38,39,38,38,39,39,38,38,38,38,38,38,39,39,37,31,25,29,29,35,29,29,29,33,33,35,37,37,37,35,37,37,37,35,35,35,35,35,37,37,37,37,37,37,37,39,37,37,39,39,39,39,39,37,39,37,37,37,37,35,35,33,33,31,29,29,29,26,29,29,29,29,23,26,23,26,26,29,31,31,31,34,34,34,34,34,35,35,35,35,37,37,35,35,39,39,39,39,39,39,37,37,37,37,37,37,35,37,37,34,34,31,31,34,35,39,39,40,39,39,39,39,39,39,39,39,37,39,37,37,37,37,37,37,37,37,37,39,37,39,39,39,39,39,39,39,39,39,39,39,39,39,39,37,37,35,34,34,34,34,34,34,29,29,26,31,29,29,24,24,26,24,29,29,31,29,31,31,34,34,34,38,39,39,39,39,39,39,39,39,38,38,39,39,39,39,39,39,38,36,36,36,34,34,34,31,31,34,29,31,29,29,26,29,24,27,29,32,29,31,31,31,31,31,31,31,29,34,34,34,36,38,38,39,38,38,39,38,38,39,39,39,39,38,38,38,39,38,36,38,38,38,36,34,36,36,36,36,38,36,36,36,36,38,36,39,39,39,39,39,39,39,39,39,38,38,40,40,40,40,40,40,39,39,39,38,36,39,39,36,34,29,26,29,32,32,34,32,32,32,32,32,24,29,21,24,26,29,29,29,24,24,26,31,31,34,34,36,38,34,36,36,36,36,36,38,38,38,38,38,38,38,38,38,38,36,34,31,31,31,34,32,27,29,29,21,24,21,21,24,18,21,24,24,21,26,26,26,26,31,31,34,34,34,34,34,36,36,36,36,36,36,36,36,36,36,36,36,38,34,34,34,31,31,24,21,15,15,24,21,27,24,21,18,15,5,7,18,18,15,18,21,26,29,29,29,34,34,34,36,36,36,36,36,38,36,38,36,36,36,36,36,38,36,34,34,34,31,29,27,27,27,24,18,21,10,15,9,9,7,7,7,12,7,12,18,21,26,26,29,31,34,34,34,34,38,38,38,38,38,38,38,38,38,38,38,36,36,36,36,36,34,29,27,27,30,30,30,27,27,30,30,30,24,24,15,12,10,15,12,18,18,24,27,18,18,21,18,24,24],"wind_speed":[13,14,13,13,13,13,14,12,8,6,7,4,1,2,2,5,4,5,3,5,4,4,4,5,5,7,7,6,6,7,7,6,6,8,7,7,6,7,7,6,6,8,9,9,5,7,7,7,8,8,9,10,10,12,13,12,9,10,10,10,10,10,12,11,11,11,10,10,10,10,10,10,10,11,11,11,11,10,10,10,11,10,9,8,8,8,8,7,6,12,11,7,7,11,14,14,18,13,15,18,18,18,6,8,15,10,12,12,10,11,10,10,10,10,10,10,11,10,10,10,8,8,6,6,6,6,6,6,6,5,4,5,5,5,5,4,3,2,4,3,4,5,5,6,6,5,8,6,6,6,8,9,11,6,5,6,6,5,9,8,6,11,8,12,8,6,6,11,8,9,11,12,12,11,12,10,10,11,12,9,12,11,12,13,12,13,12,11,13,10,10,8,9,7,2,4,3,3,3,3,4,4,5,5,6,6,6,6,6,7,6,5,5,6,7,6,4,3,5,4,4,2,2,3,2,5,5,7,6,7,6,5,5,2,2,3,5,6,6,6,5,6,5,6,6,7,8,10,8,10,12,13,14,14,13,14,14,12,12,13,14,13,10,12,12,12,11,8,13,15,11,14,15,17,15,11,12,12,12,12,10,13,12,10,10,11,10,10,9,9,10,10,8,9,10,10,10,13,16,14,14,14,16,14,14,10,12,10,11,11,9,8,11,11,10,10,7,1,3,6,5,6,8,7,8,9,13,10,3,3,5,5,3,3,4,4,5,3,5,5,6,6,6,6,7,7,9,10,9,8,7,6,7,6,6,4,3,2,2,2,1,2,1,1,4,7,8,8,8,9,9,10,8,6,4,7,6,5,4,2,1,1,3,5,5,2,2,3,6,7,6,5,5,5,6,6,6,5,3,10,12,10,10,14,14,10,9,8,8,9,10,13,9,14,12,10,9,11,12,10,9,9,9,11,9,9,10,10,10,10,12,13,12,4,7,10,13,15,17,16,16,15,15,12,11,12,11,10,9,9,9,9,8,7,7,6,6,5,5,5,7,4,5,5,4,5,4,4,5,5,6,4,6,6,4,4,5,6,5,6,7,7,8,9,8,9,7,8,8,7,7,8,8,7,7,7,7,7,6,7,6,8,6,6,5,5,3,4,4,4,4,6,8,10,8,8,6,4,5,4,2,3,3,4,7,8,8,7,8,7,6,7,7,8,7,7,7,8,7,8,9,7,6,7,7,9,8,8,8,6,6,6,6,1,1,7,5,4,4,5,3,3,1,6,6,4,2,4,17,12,7,11,14,16,14,14,10,13,12,11,10,10,9,10,9,9,8,7,10,10,10,10,8,7,9,10,9,9,8,10,12,12,13,11,10,11,10,10,10,8,10,8,8,8,6,2,4,5,5,4,5,5,5,6,7,7,8,8,7,7,6,10,13,14,12,10,9,12,14,12,10,12,12,14,11,12,10,13,10,12,11,9,9,9,9,10,11,11,10,8,9,8,9,8,7,7,10,9,9,8,10,8,13,11,14,13,13,13,10,13,12,10,9,8,13,12,10,9,10,13,13,11,11,14,16,11,10,10,9,9,8,9,8,10,8,10,6,6,6,5,4,5,3,2,4,2,5,5,6,6,6,7,9,8,8,8,9,9,10,10,10,9,11,13,11,12,12,11,14,15,11,11,10,10,10,12,11,11,11,11,8,11,10,9,8,9,12,12,9,7,12,13,14,13,10,9,6,9,6,6,8,7,6,6,6,6,6,5,5,6,7,5,4,1,2,2,3,1,0,4,3,3,3,2,2,2,4,6,6,5,8,9,6,3,6,7,8,10,21,19,4,10,15,12,5,9,8,6,9,6,5,8,6,7,8,14,15,7,2,5,3,6,4,7,5,4,2,6,3,1,2,5,5,5,6,7,8,6,7,5,4,4,4,4,2,2,2,5,6,4,7,7,7,6,4,7,8,10,11,9,8,6,8,6,2,5,5,9,10,11,9,6,3,5,7,6,4,3,4,3,1,7,4,4,2,3,5,3,3,5,3,2,5,3,5,6,6,6,8,10,7,10,9,12,13,11,10,9,9,8,15,15,8,10,9,7,6,6,5,4,7,7,9,9,9,11,11,15,14,10,10,9,10,12,10,10,12,10,7,6,9,9,11,9,8,9,11,11,11,11,11,11,9,10,8,10,10,10,10,9,9,6,8,6,4,4,7,5,5,6,7,4,3,4,6,10,8,7,9,9,5,3,3,2,2,5,4,6,7,8,8,9,8,5,6,6,8,7,10,6,7,7,5,5,3,3,2,2,3,3,3,1,1,2,4,6,4,5,5,7,8,7,6,5,6,9,6,7,8,9,7,5,3,3,7,6,6,6,3,3,4,6,5,6,6,8,8,9,7,6,6,6,6,7,6,2,3,3,2,2,2,2,3,5,2,1,3,4,3,5,3,2,1,4,4,2,2,2,4,5,6,7,7,4,7,5,10,9,10,6,6,8,5,6,6,7,7,6,5,4,4,8,6,6,4,2,2,2,1,2,3,2,2,2,1,2,1,2,2,2,3,4,4,5,6,6,7,8,9,10,9,10,10,8,6,6,7,8,8,10,7,9,9,4,3,4,4,4,2,5,3,3,6,6,5,6,5,5,3,4,6,9,10,10,9,12,13,10,11,11,12,11,11,10,10,9,11,10,10,9,10,8,10,9,10,9,8,9,10,11,10,12,11,12,12,11,11,15,11,8,8,15,12,9,14,6,4,2,3,4,3,5,5,6,8,8,10,11,10,10,12,10,10,9,10,9,7,10,10,10,9,13,9,10,9,7,10,8,7,8,9,8,7,8,8,8,7,7,9,8,6,9,5,8,8,7,6,5,4,4,9,10,8,10,7,14,12,10,11,10,10,10,17,18,18,18,20,18,17,15,15,14,18,14,11,14,14,10,10,9,8,9,9,9,9,10,8,9,6,8,11,10,10,9,7,8,10,8,8,11,10,10,10,11,10,9,12,12,14,14,14,15,15,14,14,13,12,12,12,13,14,15,12,13,11,12,11,10,10,11,12,10,8,8,6,6,6,9,6,10,10,11,12,12,10,11,9,12,12,12,13,16,14,14,14,15,14,13,12,12,15,13,14,14,16,18,14,15,13,15,16,15,13,13,13,13,11,7,8,7,9,8,7,7,6,6,8,10,12,14,14,15,15,15,14,14,13,13,13,13,11,14,11,11,10,6,9,10,8,8,9],"pressure":[8,8,7,7,7,7,7,6,7,7,7,7,7,8,8,8,8,9,9,9,9,9,9,9,9,9,9,9,9,8,8,8,8,8,8,7,7,7,7,7,8,8,8,9,9,9,9,9,9,9,9,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,7,7,7,6,6,6,6,5,5,5,5,5,5,5,5,6,6,6,6,6,7,7,7,6,6,6,6,7,6,6,6,7,8,7,9,9,8,9,9,9,9,10,10,9,9,9,9,9,9,9,9,9,9,9,9,9,9,10,10,10,11,11,11,12,12,12,12,12,12,12,12,11,11,11,11,11,11,11,11,11,11,12,12,12,12,12,12,12,12,12,12,12,12,12,12,11,11,11,10,10,10,10,10,10,10,10,10,10,10,11,11,11,11,11,11,11,11,10,10,9,9,9,9,9,9,9,10,10,10,10,10,10,10,10,10,10,10,10,9,9,9,8,8,7,7,7,6,7,7,6,6,6,6,7,7,7,8,8,8,8,8,8,8,7,7,7,6,7,6,6,6,7,7,7,7,7,7,8,8,8,8,8,8,8,8,7,7,7,7,7,7,7,7,6,7,7,7,8,8,8,9,9,9,8,8,8,8,8,8,7,7,7,7,7,8,8,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,10,10,11,11,11,12,12,12,12,12,12,13,12,12,12,12,12,12,13,13,13,13,14,14,14,14,14,14,14,14,14,14,15,15,14,14,14,14,13,13,13,13,13,12,13,12,12,12,12,12,12,12,12,12,12,12,12,12,12,12,11,11,11,11,11,11,11,11,11,11,11,11,11,12,11,11,11,12,12,12,11,11,11,11,11,10,10,10,9,9,9,8,8,8,8,8,8,8,8,8,8,9,9,9,9,9,8,8,8,8,8,8,7,7,7,7,7,7,8,8,8,8,9,9,10,10,10,10,11,11,11,11,11,10,10,10,10,10,9,9,9,9,8,8,8,8,8,8,8,8,8,9,9,8,8,8,8,8,8,7,7,7,7,7,7,7,7,7,7,7,8,8,8,8,8,8,7,7,7,7,7,6,6,6,6,5,5,5,5,5,5,5,5,5,6,6,6,6,6,6,6,6,6,6,6,6,5,5,5,5,5,6,6,6,6,6,6,6,6,6,6,6,5,5,5,5,4,4,3,3,3,3,3,2,2,2,2,3,3,3,4,4,4,4,4,4,4,4,4,4,4,4,4,4,5,5,6,6,6,7,7,7,8,8,8,8,8,8,8,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,10,10,10,11,11,11,11,11,11,11,11,11,11,10,10,10,10,10,10,10,10,11,11,11,11,12,12,12,11,11,11,11,11,10,10,10,10,9,9,9,9,9,9,9,9,10,10,10,11,11,11,11,11,11,11,11,10,10,10,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,8,8,8,8,8,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,8,7,7,7,7,7,6,6,5,5,5,5,5,4,4,5,5,5,5,5,5,5,5,5,5,5,5,5,4,4,4,4,3,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,4,4,4,4,3,3,2,3,3,3,3,3,4,4,4,4,4,5,5,6,6,6,6,6,6,6,6,5,5,5,5,5,6,6,6,6,6,6,6,7,7,7,7,7,7,7,7,7,6,6,6,6,6,6,6,6,6,7,7,7,7,7,8,8,8,8,8,8,8,8,9,9,9,9,8,8,8,9,8,8,8,8,8,8,8,9,10,10,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,9,8,9,9,9,9,9,9,9,9,9,9,9,9,8,8,7,7,7,6,6,6,6,7,6,6,7,7,7,7,7,8,8,8,8,8,8,8,7,7,7,7,6,6,6,6,5,5,5,5,5,5,5,5,5,5,5,5,5,4,4,4,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,4,3,3,3,3,2,2,2,2,1,1,1,0,0,1,1,0,1,1,1,1,1,2,2,2,2,2,3,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,2,3,3,3,3,3,3,4,4,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,4,4,4,4,5,4,4,4,4,3,3,3,2,2,2,2,2,2,2,2,2,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,4,4,5,5,5,5,5,5,5,5,4,5,4,4,4,4,5,5,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,5,5,6,6,6,6,6,6,6,7,7,7,7,8,8,8,8,8,7,7,7,7,7,7,7,7,8,8,8,8,9,9,9,9,9,9,9,8,8,8,8,8,7,7,6,6,6,6,5,5,5,5,5,5,6,6,6,6,6,6,6,6,6,6,6,6,5,5,5,6,6,6,7,7,7,7,7,8,8,8,8,8,8,8,8,7,7,7,7,7,6,6,6,6,6,6,6,6,6,6,7,7,7,6,7,8,7,6,7,7,6,6,6,6,6,6,6,6,6,6,6,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,8,8,8,8,8,8,8,8,8,8,8,8,7,7,7,7,7,7,7,7,7,7,7,8,8,8,8,8,8,8,7,7,7,7,7,7,7,7,6,7,7,7,7,7,7,7,8,8,8,8,8,8,8,8,8,7,7,7,7,6,6,6,6,6,6,7,7,7,7,7,7,7,7,7,7,7,7,6,6,6,6,5,5,5,5,5,5,5,6,6,6,6,6,6,7,7,7,7,7,7,7,7,6,6,6,6,6,6,7,7,8,8,9,9,9,9,9,10,10,10,10,9,9,9,9,8,8,8,8,8,8,8,8,8,9,9,9,9,9,9,9,9,9,9,9,9,8,8,8,8,8,8,8,8,8,8,8,8,8,8,7,7,7,7,7,7,6,6,6,6,6,5,5,5,5,5,4,4,4,4,4,4,4,4,5,5],"gusts":[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]},"striping":{"stub":false,"body":false},"controls":{"sorting":true,"search":true,"resizing":true,"selection":null,"bar":true},"pagination":{"enabled":true,"page_size":10,"page_sizes":[10,25,50,100],"size_select":true,"info":true,"type":"jump"},"display":{"highlight":true,"compact":false,"wrap":"auto","monospace":false,"parts":false,"row_numbers":false,"row_start":0,"dimensions":false,"data_kind":"Polars DataFrame"},"layout":{"height":null,"responsive":"auto","stack_below":420},"filters":[{"column":"when","type":"date","values":["2023-05-01T00:20:00","2023-05-01T00:50:00","2023-05-01T01:20:00","2023-05-01T01:50:00","2023-05-01T02:20:00","2023-05-01T02:50:00","2023-05-01T03:20:00","2023-05-01T03:50:00","2023-05-01T04:20:00","2023-05-01T04:50:00","2023-05-01T05:20:00","2023-05-01T05:50:00","2023-05-01T06:50:00","2023-05-01T07:50:00","2023-05-01T08:50:00","2023-05-01T09:20:00","2023-05-01T09:50:00","2023-05-01T10:20:00","2023-05-01T10:50:00","2023-05-01T11:20:00","2023-05-01T11:50:00","2023-05-01T12:20:00","2023-05-01T12:50:00","2023-05-01T13:20:00","2023-05-01T13:50:00","2023-05-01T14:20:00","2023-05-01T14:50:00","2023-05-01T15:20:00","2023-05-01T15:50:00","2023-05-01T16:20:00","2023-05-01T16:50:00","2023-05-01T17:20:00","2023-05-01T17:50:00","2023-05-01T18:20:00","2023-05-01T18:50:00","2023-05-01T19:20:00","2023-05-01T19:50:00","2023-05-01T20:20:00","2023-05-01T20:32:00","2023-05-01T20:50:00","2023-05-01T21:20:00","2023-05-01T21:50:00","2023-05-01T22:20:00","2023-05-01T22:50:00","2023-05-01T23:20:00","2023-05-01T23:50:00","2023-05-02T00:20:00","2023-05-02T00:50:00","2023-05-02T01:20:00","2023-05-02T01:50:00","2023-05-02T02:20:00","2023-05-02T02:50:00","2023-05-02T03:20:00","2023-05-02T03:50:00","2023-05-02T04:20:00","2023-05-02T04:50:00","2023-05-02T05:20:00","2023-05-02T05:50:00","2023-05-02T06:50:00","2023-05-02T07:50:00","2023-05-02T08:50:00","2023-05-02T09:20:00","2023-05-02T09:50:00","2023-05-02T10:20:00","2023-05-02T10:50:00","2023-05-02T11:20:00","2023-05-02T11:50:00","2023-05-02T12:20:00","2023-05-02T12:50:00","2023-05-02T13:20:00","2023-05-02T13:50:00","2023-05-02T14:20:00","2023-05-02T14:50:00","2023-05-02T15:20:00","2023-05-02T15:50:00","2023-05-02T16:20:00","2023-05-02T16:50:00","2023-05-02T17:20:00","2023-05-02T17:50:00","2023-05-02T18:20:00","2023-05-02T18:50:00","2023-05-02T19:20:00","2023-05-02T19:50:00","2023-05-02T20:20:00","2023-05-02T20:50:00","2023-05-02T21:20:00","2023-05-02T21:50:00","2023-05-02T22:20:00","2023-05-02T22:50:00","2023-05-02T23:20:00","2023-05-02T23:50:00","2023-05-03T00:20:00","2023-05-03T00:50:00","2023-05-03T01:20:00","2023-05-03T01:50:00","2023-05-03T02:20:00","2023-05-03T02:50:00","2023-05-03T03:20:00","2023-05-03T03:50:00","2023-05-03T04:20:00","2023-05-03T04:50:00","2023-05-03T05:20:00","2023-05-03T05:50:00","2023-05-03T06:50:00","2023-05-03T07:50:00","2023-05-03T08:50:00","2023-05-03T09:20:00","2023-05-03T09:50:00","2023-05-03T10:20:00","2023-05-03T10:50:00","2023-05-03T11:20:00","2023-05-03T11:50:00","2023-05-03T12:20:00","2023-05-03T12:50:00","2023-05-03T13:20:00","2023-05-03T13:50:00","2023-05-03T14:20:00","2023-05-03T14:50:00","2023-05-03T15:20:00","2023-05-03T15:50:00","2023-05-03T16:20:00","2023-05-03T16:50:00","2023-05-03T17:20:00","2023-05-03T17:50:00","2023-05-03T18:20:00","2023-05-03T18:50:00","2023-05-03T19:20:00","2023-05-03T19:50:00","2023-05-03T20:20:00","2023-05-03T20:50:00","2023-05-03T21:20:00","2023-05-03T21:50:00","2023-05-03T22:20:00","2023-05-03T22:50:00","2023-05-03T23:20:00","2023-05-03T23:50:00","2023-05-04T00:20:00","2023-05-04T00:50:00","2023-05-04T01:20:00","2023-05-04T01:50:00","2023-05-04T02:20:00","2023-05-04T02:50:00","2023-05-04T03:20:00","2023-05-04T03:50:00","2023-05-04T04:20:00","2023-05-04T04:50:00","2023-05-04T05:20:00","2023-05-04T05:50:00","2023-05-04T06:20:00","2023-05-04T06:50:00","2023-05-04T07:20:00","2023-05-04T07:50:00","2023-05-04T08:20:00","2023-05-04T08:50:00","2023-05-04T09:20:00","2023-05-04T09:50:00","2023-05-04T10:20:00","2023-05-04T10:50:00","2023-05-04T11:20:00","2023-05-04T11:50:00","2023-05-04T12:20:00","2023-05-04T12:50:00","2023-05-04T13:20:00","2023-05-04T13:50:00","2023-05-04T14:20:00","2023-05-04T14:50:00","2023-05-04T15:20:00","2023-05-04T15:50:00","2023-05-04T16:20:00","2023-05-04T16:50:00","2023-05-04T17:20:00","2023-05-04T17:50:00","2023-05-04T18:20:00","2023-05-04T18:50:00","2023-05-04T19:20:00","2023-05-04T19:50:00","2023-05-04T20:20:00","2023-05-04T20:50:00","2023-05-04T21:20:00","2023-05-04T21:50:00","2023-05-04T22:20:00","2023-05-04T22:50:00","2023-05-04T23:20:00","2023-05-04T23:50:00","2023-05-05T00:20:00","2023-05-05T00:50:00","2023-05-05T01:20:00","2023-05-05T01:50:00","2023-05-05T02:20:00","2023-05-05T02:50:00","2023-05-05T03:20:00","2023-05-05T03:50:00","2023-05-05T04:20:00","2023-05-05T04:50:00","2023-05-05T05:50:00","2023-05-05T06:50:00","2023-05-05T07:50:00","2023-05-05T08:50:00","2023-05-05T09:02:00","2023-05-05T09:20:00","2023-05-05T09:30:00","2023-05-05T09:50:00","2023-05-05T10:20:00","2023-05-05T10:50:00","2023-05-05T11:20:00","2023-05-05T11:50:00","2023-05-05T12:20:00","2023-05-05T12:50:00","2023-05-05T13:20:00","2023-05-05T13:50:00","2023-05-05T14:20:00","2023-05-05T14:50:00","2023-05-05T15:20:00","2023-05-05T15:50:00","2023-05-05T16:20:00","2023-05-05T16:50:00","2023-05-05T17:20:00","2023-05-05T17:50:00","2023-05-05T18:20:00","2023-05-05T18:50:00","2023-05-05T19:20:00","2023-05-05T19:50:00","2023-05-05T20:20:00","2023-05-05T20:50:00","2023-05-05T21:20:00","2023-05-05T21:50:00","2023-05-05T22:20:00","2023-05-05T22:50:00","2023-05-05T23:20:00","2023-05-05T23:50:00","2023-05-06T00:20:00","2023-05-06T00:50:00","2023-05-06T01:20:00","2023-05-06T02:20:00","2023-05-06T02:50:00","2023-05-06T03:20:00","2023-05-06T03:50:00","2023-05-06T04:20:00","2023-05-06T04:50:00","2023-05-06T05:50:00","2023-05-06T06:50:00","2023-05-06T07:50:00","2023-05-06T08:50:00","2023-05-06T09:20:00","2023-05-06T09:50:00","2023-05-06T10:20:00","2023-05-06T10:50:00","2023-05-06T11:20:00","2023-05-06T11:50:00","2023-05-06T12:20:00","2023-05-06T12:50:00","2023-05-06T13:20:00","2023-05-06T13:50:00","2023-05-06T14:20:00","2023-05-06T14:50:00","2023-05-06T15:20:00","2023-05-06T15:50:00","2023-05-06T16:20:00","2023-05-06T16:50:00","2023-05-06T17:20:00","2023-05-06T17:50:00","2023-05-06T18:20:00","2023-05-06T18:50:00","2023-05-06T19:20:00","2023-05-06T19:50:00","2023-05-06T20:20:00","2023-05-06T20:50:00","2023-05-06T21:50:00","2023-05-06T22:20:00","2023-05-06T22:50:00","2023-05-06T23:20:00","2023-05-06T23:50:00","2023-05-07T00:20:00","2023-05-07T00:50:00","2023-05-07T01:20:00","2023-05-07T01:50:00","2023-05-07T02:20:00","2023-05-07T02:50:00","2023-05-07T03:20:00","2023-05-07T03:50:00","2023-05-07T04:20:00","2023-05-07T04:50:00","2023-05-07T05:20:00","2023-05-07T05:50:00","2023-05-07T06:50:00","2023-05-07T07:50:00","2023-05-07T08:50:00","2023-05-07T09:20:00","2023-05-07T09:50:00","2023-05-07T10:20:00","2023-05-07T10:50:00","2023-05-07T11:20:00","2023-05-07T11:50:00","2023-05-07T12:20:00","2023-05-07T12:50:00","2023-05-07T13:20:00","2023-05-07T13:50:00","2023-05-07T14:20:00","2023-05-07T14:50:00","2023-05-07T15:20:00","2023-05-07T15:50:00","2023-05-07T16:20:00","2023-05-07T16:50:00","2023-05-07T17:20:00","2023-05-07T17:50:00","2023-05-07T18:20:00","2023-05-07T18:50:00","2023-05-07T19:20:00","2023-05-07T19:50:00","2023-05-07T20:20:00","2023-05-07T20:50:00","2023-05-07T21:20:00","2023-05-07T21:50:00","2023-05-07T22:20:00","2023-05-07T22:50:00","2023-05-07T23:20:00","2023-05-07T23:50:00","2023-05-08T00:20:00","2023-05-08T00:50:00","2023-05-08T01:20:00","2023-05-08T01:50:00","2023-05-08T02:20:00","2023-05-08T02:50:00","2023-05-08T03:20:00","2023-05-08T03:50:00","2023-05-08T04:20:00","2023-05-08T04:50:00","2023-05-08T05:20:00","2023-05-08T05:50:00","2023-05-08T06:50:00","2023-05-08T07:20:00","2023-05-08T07:50:00","2023-05-08T08:50:00","2023-05-08T08:58:00","2023-05-08T09:07:00","2023-05-08T09:20:00","2023-05-08T09:50:00","2023-05-08T10:20:00","2023-05-08T10:38:00","2023-05-08T10:50:00","2023-05-08T11:02:00","2023-05-08T11:20:00","2023-05-08T11:50:00","2023-05-08T12:20:00","2023-05-08T12:50:00","2023-05-08T13:20:00","2023-05-08T13:50:00","2023-05-08T14:20:00","2023-05-08T14:50:00","2023-05-08T15:20:00","2023-05-08T15:50:00","2023-05-08T16:20:00","2023-05-08T16:50:00","2023-05-08T17:20:00","2023-05-08T17:50:00","2023-05-08T18:20:00","2023-05-08T18:50:00","2023-05-08T19:20:00","2023-05-08T19:50:00","2023-05-08T20:20:00","2023-05-08T20:50:00","2023-05-08T21:20:00","2023-05-08T21:50:00","2023-05-08T22:20:00","2023-05-08T22:50:00","2023-05-08T23:20:00","2023-05-08T23:50:00","2023-05-09T00:20:00","2023-05-09T00:50:00","2023-05-09T01:20:00","2023-05-09T01:50:00","2023-05-09T02:20:00","2023-05-09T02:50:00","2023-05-09T03:20:00","2023-05-09T03:50:00","2023-05-09T04:20:00","2023-05-09T04:50:00","2023-05-09T05:20:00","2023-05-09T05:50:00","2023-05-09T06:50:00","2023-05-09T07:50:00","2023-05-09T08:03:00","2023-05-09T08:50:00","2023-05-09T09:15:00","2023-05-09T09:20:00","2023-05-09T09:50:00","2023-05-09T10:02:00","2023-05-09T10:20:00","2023-05-09T10:50:00","2023-05-09T11:10:00","2023-05-09T11:20:00","2023-05-09T11:50:00","2023-05-09T12:20:00","2023-05-09T12:50:00","2023-05-09T13:20:00","2023-05-09T13:50:00","2023-05-09T14:20:00","2023-05-09T14:50:00","2023-05-09T15:20:00","2023-05-09T15:50:00","2023-05-09T16:20:00","2023-05-09T16:50:00","2023-05-09T17:20:00","2023-05-09T17:50:00","2023-05-09T18:20:00","2023-05-09T18:50:00","2023-05-09T19:20:00","2023-05-09T19:50:00","2023-05-09T20:20:00","2023-05-09T20:50:00","2023-05-09T21:20:00","2023-05-09T21:50:00","2023-05-09T22:20:00","2023-05-09T22:50:00","2023-05-09T23:20:00","2023-05-09T23:50:00","2023-05-10T00:20:00","2023-05-10T00:50:00","2023-05-10T01:20:00","2023-05-10T01:50:00","2023-05-10T02:20:00","2023-05-10T02:50:00","2023-05-10T03:20:00","2023-05-10T03:50:00","2023-05-10T04:20:00","2023-05-10T04:50:00","2023-05-10T05:20:00","2023-05-10T05:50:00","2023-05-10T06:20:00","2023-05-10T06:50:00","2023-05-10T07:20:00","2023-05-10T07:50:00","2023-05-10T08:20:00","2023-05-10T08:50:00","2023-05-10T09:20:00","2023-05-10T09:50:00","2023-05-10T10:20:00","2023-05-10T10:50:00","2023-05-10T11:20:00","2023-05-10T11:50:00","2023-05-10T12:20:00","2023-05-10T12:50:00","2023-05-10T13:20:00","2023-05-10T13:50:00","2023-05-10T14:20:00","2023-05-10T14:50:00","2023-05-10T15:20:00","2023-05-10T15:50:00","2023-05-10T16:20:00","2023-05-10T16:50:00","2023-05-10T17:20:00","2023-05-10T17:50:00","2023-05-10T18:20:00","2023-05-10T18:50:00","2023-05-10T19:20:00","2023-05-10T19:50:00","2023-05-10T20:20:00","2023-05-10T20:50:00","2023-05-10T21:20:00","2023-05-10T21:50:00","2023-05-10T22:20:00","2023-05-10T22:50:00","2023-05-10T23:20:00","2023-05-10T23:50:00","2023-05-11T00:20:00","2023-05-11T00:50:00","2023-05-11T01:20:00","2023-05-11T01:50:00","2023-05-11T02:20:00","2023-05-11T02:50:00","2023-05-11T03:20:00","2023-05-11T03:50:00","2023-05-11T04:20:00","2023-05-11T04:50:00","2023-05-11T05:50:00","2023-05-11T06:50:00","2023-05-11T07:50:00","2023-05-11T08:20:00","2023-05-11T08:50:00","2023-05-11T09:20:00","2023-05-11T09:50:00","2023-05-11T10:20:00","2023-05-11T10:50:00","2023-05-11T11:20:00","2023-05-11T11:50:00","2023-05-11T12:20:00","2023-05-11T12:50:00","2023-05-11T13:20:00","2023-05-11T13:50:00","2023-05-11T14:20:00","2023-05-11T14:50:00","2023-05-11T15:20:00","2023-05-11T15:50:00","2023-05-11T16:20:00","2023-05-11T16:50:00","2023-05-11T17:20:00","2023-05-11T17:50:00","2023-05-11T18:20:00","2023-05-11T18:50:00","2023-05-11T19:20:00","2023-05-11T19:50:00","2023-05-11T20:20:00","2023-05-11T20:50:00","2023-05-11T21:20:00","2023-05-11T21:50:00","2023-05-11T22:20:00","2023-05-11T22:50:00","2023-05-11T23:20:00","2023-05-11T23:50:00","2023-05-12T00:20:00","2023-05-12T00:50:00","2023-05-12T01:20:00","2023-05-12T01:50:00","2023-05-12T02:20:00","2023-05-12T02:50:00","2023-05-12T03:20:00","2023-05-12T03:50:00","2023-05-12T04:20:00","2023-05-12T04:50:00","2023-05-12T05:20:00","2023-05-12T05:50:00","2023-05-12T06:50:00","2023-05-12T07:50:00","2023-05-12T08:50:00","2023-05-12T09:20:00","2023-05-12T09:50:00","2023-05-12T10:20:00","2023-05-12T10:50:00","2023-05-12T11:20:00","2023-05-12T11:50:00","2023-05-12T12:20:00","2023-05-12T12:50:00","2023-05-12T13:20:00","2023-05-12T13:50:00","2023-05-12T14:20:00","2023-05-12T14:50:00","2023-05-12T15:20:00","2023-05-12T15:50:00","2023-05-12T16:20:00","2023-05-12T16:50:00","2023-05-12T17:20:00","2023-05-12T17:50:00","2023-05-12T18:20:00","2023-05-12T18:50:00","2023-05-12T19:20:00","2023-05-12T19:50:00","2023-05-12T20:20:00","2023-05-12T20:50:00","2023-05-12T21:20:00","2023-05-12T21:50:00","2023-05-12T22:20:00","2023-05-12T22:50:00","2023-05-12T23:20:00","2023-05-12T23:50:00","2023-05-13T00:20:00","2023-05-13T00:50:00","2023-05-13T01:20:00","2023-05-13T01:50:00","2023-05-13T02:20:00","2023-05-13T02:50:00","2023-05-13T03:20:00","2023-05-13T03:50:00","2023-05-13T04:20:00","2023-05-13T04:50:00","2023-05-13T05:20:00","2023-05-13T05:50:00","2023-05-13T06:50:00","2023-05-13T07:50:00","2023-05-13T08:20:00","2023-05-13T08:50:00","2023-05-13T09:20:00","2023-05-13T09:50:00","2023-05-13T10:01:00","2023-05-13T10:07:00","2023-05-13T10:20:00","2023-05-13T10:27:00","2023-05-13T10:50:00","2023-05-13T11:20:00","2023-05-13T11:50:00","2023-05-13T12:20:00","2023-05-13T12:50:00","2023-05-13T13:20:00","2023-05-13T13:50:00","2023-05-13T14:20:00","2023-05-13T14:50:00","2023-05-13T15:20:00","2023-05-13T15:50:00","2023-05-13T16:20:00","2023-05-13T16:50:00","2023-05-13T17:20:00","2023-05-13T17:50:00","2023-05-13T18:20:00","2023-05-13T18:50:00","2023-05-13T19:20:00","2023-05-13T19:50:00","2023-05-13T20:20:00","2023-05-13T20:50:00","2023-05-13T21:20:00","2023-05-13T21:50:00","2023-05-13T22:20:00","2023-05-13T22:50:00","2023-05-13T23:20:00","2023-05-13T23:50:00","2023-05-14T00:20:00","2023-05-14T00:50:00","2023-05-14T01:20:00","2023-05-14T01:50:00","2023-05-14T02:20:00","2023-05-14T02:50:00","2023-05-14T03:20:00","2023-05-14T03:50:00","2023-05-14T04:20:00","2023-05-14T04:50:00","2023-05-14T05:20:00","2023-05-14T05:50:00","2023-05-14T06:50:00","2023-05-14T07:50:00","2023-05-14T08:50:00","2023-05-14T09:20:00","2023-05-14T09:50:00","2023-05-14T10:20:00","2023-05-14T10:50:00","2023-05-14T11:20:00","2023-05-14T11:50:00","2023-05-14T12:20:00","2023-05-14T12:50:00","2023-05-14T13:20:00","2023-05-14T13:50:00","2023-05-14T14:20:00","2023-05-14T14:50:00","2023-05-14T15:20:00","2023-05-14T15:50:00","2023-05-14T16:20:00","2023-05-14T16:50:00","2023-05-14T17:20:00","2023-05-14T17:50:00","2023-05-14T18:20:00","2023-05-14T18:50:00","2023-05-14T19:20:00","2023-05-14T19:50:00","2023-05-14T20:20:00","2023-05-14T20:50:00","2023-05-14T21:20:00","2023-05-14T21:50:00","2023-05-14T22:20:00","2023-05-14T22:50:00","2023-05-14T23:20:00","2023-05-14T23:50:00","2023-05-15T00:20:00","2023-05-15T00:50:00","2023-05-15T01:20:00","2023-05-15T01:50:00","2023-05-15T02:20:00","2023-05-15T02:50:00","2023-05-15T03:20:00","2023-05-15T03:50:00","2023-05-15T04:20:00","2023-05-15T04:50:00","2023-05-15T05:20:00","2023-05-15T05:50:00","2023-05-15T06:50:00","2023-05-15T07:50:00","2023-05-15T08:50:00","2023-05-15T09:20:00","2023-05-15T09:50:00","2023-05-15T10:20:00","2023-05-15T10:50:00","2023-05-15T11:20:00","2023-05-15T11:50:00","2023-05-15T12:20:00","2023-05-15T12:50:00","2023-05-15T13:20:00","2023-05-15T13:50:00","2023-05-15T14:20:00","2023-05-15T14:50:00","2023-05-15T15:20:00","2023-05-15T15:50:00","2023-05-15T16:20:00","2023-05-15T16:50:00","2023-05-15T17:20:00","2023-05-15T17:50:00","2023-05-15T18:20:00","2023-05-15T18:50:00","2023-05-15T19:20:00","2023-05-15T19:50:00","2023-05-15T20:20:00","2023-05-15T20:50:00","2023-05-15T21:20:00","2023-05-15T21:50:00","2023-05-15T22:20:00","2023-05-15T22:50:00","2023-05-15T23:20:00","2023-05-15T23:50:00","2023-05-16T00:20:00","2023-05-16T00:50:00","2023-05-16T01:20:00","2023-05-16T01:50:00","2023-05-16T02:20:00","2023-05-16T02:50:00","2023-05-16T03:20:00","2023-05-16T03:50:00","2023-05-16T04:20:00","2023-05-16T04:50:00","2023-05-16T05:20:00","2023-05-16T05:50:00","2023-05-16T06:50:00","2023-05-16T07:50:00","2023-05-16T08:50:00","2023-05-16T09:20:00","2023-05-16T09:50:00","2023-05-16T10:20:00","2023-05-16T10:50:00","2023-05-16T11:20:00","2023-05-16T11:50:00","2023-05-16T12:20:00","2023-05-16T12:50:00","2023-05-16T13:20:00","2023-05-16T13:50:00","2023-05-16T14:20:00","2023-05-16T14:50:00","2023-05-16T15:20:00","2023-05-16T15:50:00","2023-05-16T16:20:00","2023-05-16T16:50:00","2023-05-16T17:20:00","2023-05-16T17:50:00","2023-05-16T18:20:00","2023-05-16T18:50:00","2023-05-16T19:20:00","2023-05-16T19:50:00","2023-05-16T20:20:00","2023-05-16T20:50:00","2023-05-16T21:20:00","2023-05-16T21:50:00","2023-05-16T22:20:00","2023-05-16T22:50:00","2023-05-16T23:20:00","2023-05-16T23:50:00","2023-05-17T00:20:00","2023-05-17T00:50:00","2023-05-17T01:20:00","2023-05-17T01:50:00","2023-05-17T02:20:00","2023-05-17T02:50:00","2023-05-17T03:20:00","2023-05-17T03:50:00","2023-05-17T04:20:00","2023-05-17T04:50:00","2023-05-17T05:20:00","2023-05-17T05:50:00","2023-05-17T06:50:00","2023-05-17T07:50:00","2023-05-17T08:50:00","2023-05-17T09:20:00","2023-05-17T09:50:00","2023-05-17T10:20:00","2023-05-17T10:50:00","2023-05-17T11:20:00","2023-05-17T11:50:00","2023-05-17T12:20:00","2023-05-17T12:50:00","2023-05-17T13:20:00","2023-05-17T13:50:00","2023-05-17T14:20:00","2023-05-17T14:50:00","2023-05-17T15:20:00","2023-05-17T15:50:00","2023-05-17T16:20:00","2023-05-17T16:50:00","2023-05-17T17:20:00","2023-05-17T17:50:00","2023-05-17T18:20:00","2023-05-17T18:50:00","2023-05-17T19:20:00","2023-05-17T19:50:00","2023-05-17T20:20:00","2023-05-17T20:50:00","2023-05-17T21:20:00","2023-05-17T21:50:00","2023-05-17T22:20:00","2023-05-17T22:50:00","2023-05-17T23:20:00","2023-05-17T23:50:00","2023-05-18T00:20:00","2023-05-18T00:50:00","2023-05-18T01:20:00","2023-05-18T01:50:00","2023-05-18T02:20:00","2023-05-18T02:50:00","2023-05-18T03:20:00","2023-05-18T03:50:00","2023-05-18T04:20:00","2023-05-18T04:50:00","2023-05-18T05:20:00","2023-05-18T05:50:00","2023-05-18T06:50:00","2023-05-18T07:50:00","2023-05-18T08:50:00","2023-05-18T09:20:00","2023-05-18T09:50:00","2023-05-18T10:20:00","2023-05-18T10:50:00","2023-05-18T11:20:00","2023-05-18T11:50:00","2023-05-18T12:20:00","2023-05-18T12:32:00","2023-05-18T12:50:00","2023-05-18T13:02:00","2023-05-18T13:11:00","2023-05-18T13:20:00","2023-05-18T13:50:00","2023-05-18T13:55:00","2023-05-18T13:59:00","2023-05-18T14:10:00","2023-05-18T14:20:00","2023-05-18T14:44:00","2023-05-18T14:50:00","2023-05-18T15:20:00","2023-05-18T15:50:00","2023-05-18T16:01:00","2023-05-18T16:20:00","2023-05-18T16:36:00","2023-05-18T16:50:00","2023-05-18T17:07:00","2023-05-18T17:20:00","2023-05-18T17:50:00","2023-05-18T18:20:00","2023-05-18T18:50:00","2023-05-18T19:20:00","2023-05-18T19:50:00","2023-05-18T20:20:00","2023-05-18T20:50:00","2023-05-18T21:20:00","2023-05-18T21:50:00","2023-05-18T22:20:00","2023-05-18T22:50:00","2023-05-18T23:20:00","2023-05-18T23:50:00","2023-05-19T00:20:00","2023-05-19T00:50:00","2023-05-19T01:20:00","2023-05-19T01:50:00","2023-05-19T02:20:00","2023-05-19T02:50:00","2023-05-19T03:20:00","2023-05-19T03:50:00","2023-05-19T04:20:00","2023-05-19T04:50:00","2023-05-19T05:20:00","2023-05-19T05:50:00","2023-05-19T06:50:00","2023-05-19T07:50:00","2023-05-19T08:50:00","2023-05-19T09:20:00","2023-05-19T09:50:00","2023-05-19T10:20:00","2023-05-19T10:50:00","2023-05-19T11:20:00","2023-05-19T11:50:00","2023-05-19T12:20:00","2023-05-19T12:50:00","2023-05-19T13:20:00","2023-05-19T13:50:00","2023-05-19T14:20:00","2023-05-19T14:50:00","2023-05-19T15:20:00","2023-05-19T15:50:00","2023-05-19T16:20:00","2023-05-19T16:50:00","2023-05-19T17:20:00","2023-05-19T17:50:00","2023-05-19T18:20:00","2023-05-19T18:50:00","2023-05-19T19:20:00","2023-05-19T19:50:00","2023-05-19T20:20:00","2023-05-19T20:50:00","2023-05-19T21:20:00","2023-05-19T21:50:00","2023-05-19T22:20:00","2023-05-19T22:50:00","2023-05-19T23:20:00","2023-05-19T23:50:00","2023-05-20T00:20:00","2023-05-20T00:50:00","2023-05-20T01:20:00","2023-05-20T01:50:00","2023-05-20T02:20:00","2023-05-20T02:50:00","2023-05-20T03:20:00","2023-05-20T03:50:00","2023-05-20T04:20:00","2023-05-20T04:50:00","2023-05-20T05:20:00","2023-05-20T05:50:00","2023-05-20T06:50:00","2023-05-20T07:50:00","2023-05-20T08:50:00","2023-05-20T09:20:00","2023-05-20T09:50:00","2023-05-20T10:20:00","2023-05-20T10:50:00","2023-05-20T11:20:00","2023-05-20T11:50:00","2023-05-20T12:20:00","2023-05-20T12:50:00","2023-05-20T13:20:00","2023-05-20T13:50:00","2023-05-20T14:20:00","2023-05-20T14:50:00","2023-05-20T15:20:00","2023-05-20T15:50:00","2023-05-20T16:20:00","2023-05-20T16:50:00","2023-05-20T17:20:00","2023-05-20T17:50:00","2023-05-20T18:20:00","2023-05-20T18:50:00","2023-05-20T19:20:00","2023-05-20T19:50:00","2023-05-20T20:20:00","2023-05-20T20:50:00","2023-05-20T21:20:00","2023-05-20T21:50:00","2023-05-20T22:20:00","2023-05-20T22:50:00","2023-05-20T23:20:00","2023-05-20T23:50:00","2023-05-21T00:20:00","2023-05-21T00:50:00","2023-05-21T01:20:00","2023-05-21T01:50:00","2023-05-21T02:20:00","2023-05-21T02:50:00","2023-05-21T03:20:00","2023-05-21T03:50:00","2023-05-21T04:20:00","2023-05-21T04:50:00","2023-05-21T05:20:00","2023-05-21T05:50:00","2023-05-21T06:50:00","2023-05-21T07:50:00","2023-05-21T08:50:00","2023-05-21T09:20:00","2023-05-21T09:44:00","2023-05-21T09:50:00","2023-05-21T10:09:00","2023-05-21T10:20:00","2023-05-21T10:50:00","2023-05-21T11:20:00","2023-05-21T11:50:00","2023-05-21T12:20:00","2023-05-21T12:50:00","2023-05-21T13:20:00","2023-05-21T13:50:00","2023-05-21T14:20:00","2023-05-21T14:50:00","2023-05-21T15:20:00","2023-05-21T15:41:00","2023-05-21T15:50:00","2023-05-21T16:20:00","2023-05-21T16:50:00","2023-05-21T17:20:00","2023-05-21T17:50:00","2023-05-21T18:20:00","2023-05-21T18:50:00","2023-05-21T19:20:00","2023-05-21T19:50:00","2023-05-21T20:20:00","2023-05-21T20:50:00","2023-05-21T21:20:00","2023-05-21T21:50:00","2023-05-21T22:20:00","2023-05-21T22:50:00","2023-05-21T23:20:00","2023-05-21T23:50:00","2023-05-22T00:20:00","2023-05-22T00:50:00","2023-05-22T01:20:00","2023-05-22T01:50:00","2023-05-22T02:20:00","2023-05-22T02:50:00","2023-05-22T03:20:00","2023-05-22T03:50:00","2023-05-22T04:20:00","2023-05-22T04:50:00","2023-05-22T05:20:00","2023-05-22T05:50:00","2023-05-22T06:50:00","2023-05-22T07:50:00","2023-05-22T08:50:00","2023-05-22T09:20:00","2023-05-22T09:50:00","2023-05-22T10:20:00","2023-05-22T10:50:00","2023-05-22T11:20:00","2023-05-22T11:50:00","2023-05-22T12:20:00","2023-05-22T12:50:00","2023-05-22T13:20:00","2023-05-22T13:50:00","2023-05-22T14:20:00","2023-05-22T14:50:00","2023-05-22T15:20:00","2023-05-22T15:50:00","2023-05-22T16:20:00","2023-05-22T16:50:00","2023-05-22T17:20:00","2023-05-22T17:50:00","2023-05-22T18:20:00","2023-05-22T18:50:00","2023-05-22T19:20:00","2023-05-22T19:50:00","2023-05-22T20:20:00","2023-05-22T20:50:00","2023-05-22T21:20:00","2023-05-22T21:50:00","2023-05-22T22:20:00","2023-05-22T22:50:00","2023-05-22T23:20:00","2023-05-22T23:50:00","2023-05-23T00:20:00","2023-05-23T00:50:00","2023-05-23T01:20:00","2023-05-23T01:50:00","2023-05-23T02:20:00","2023-05-23T02:50:00","2023-05-23T03:20:00","2023-05-23T03:50:00","2023-05-23T04:20:00","2023-05-23T04:50:00","2023-05-23T05:20:00","2023-05-23T05:50:00","2023-05-23T06:50:00","2023-05-23T07:50:00","2023-05-23T08:50:00","2023-05-23T09:20:00","2023-05-23T09:50:00","2023-05-23T10:20:00","2023-05-23T10:50:00","2023-05-23T11:20:00","2023-05-23T11:50:00","2023-05-23T12:20:00","2023-05-23T12:50:00","2023-05-23T13:20:00","2023-05-23T13:30:00","2023-05-23T13:37:00","2023-05-23T13:50:00","2023-05-23T14:20:00","2023-05-23T14:25:00","2023-05-23T14:50:00","2023-05-23T15:20:00","2023-05-23T15:50:00","2023-05-23T16:20:00","2023-05-23T16:50:00","2023-05-23T17:20:00","2023-05-23T17:50:00","2023-05-23T18:20:00","2023-05-23T18:50:00","2023-05-23T19:20:00","2023-05-23T19:50:00","2023-05-23T20:20:00","2023-05-23T20:50:00","2023-05-23T21:20:00","2023-05-23T21:50:00","2023-05-23T22:20:00","2023-05-23T22:50:00","2023-05-23T23:20:00","2023-05-23T23:50:00","2023-05-24T00:20:00","2023-05-24T00:50:00","2023-05-24T01:20:00","2023-05-24T01:50:00","2023-05-24T02:20:00","2023-05-24T02:50:00","2023-05-24T03:20:00","2023-05-24T03:50:00","2023-05-24T04:20:00","2023-05-24T04:50:00","2023-05-24T05:20:00","2023-05-24T05:50:00","2023-05-24T06:50:00","2023-05-24T07:50:00","2023-05-24T08:50:00","2023-05-24T09:20:00","2023-05-24T09:50:00","2023-05-24T10:20:00","2023-05-24T10:50:00","2023-05-24T11:20:00","2023-05-24T11:50:00","2023-05-24T12:20:00","2023-05-24T12:50:00","2023-05-24T13:20:00","2023-05-24T13:50:00","2023-05-24T14:20:00","2023-05-24T14:50:00","2023-05-24T15:20:00","2023-05-24T15:50:00","2023-05-24T16:20:00","2023-05-24T16:50:00","2023-05-24T17:20:00","2023-05-24T17:50:00","2023-05-24T18:20:00","2023-05-24T18:50:00","2023-05-24T19:20:00","2023-05-24T19:50:00","2023-05-24T20:20:00","2023-05-24T20:50:00","2023-05-24T21:20:00","2023-05-24T21:50:00","2023-05-24T22:20:00","2023-05-24T22:50:00","2023-05-24T23:20:00","2023-05-24T23:50:00","2023-05-25T00:20:00","2023-05-25T00:50:00","2023-05-25T01:20:00","2023-05-25T01:50:00","2023-05-25T02:20:00","2023-05-25T02:50:00","2023-05-25T03:20:00","2023-05-25T03:50:00","2023-05-25T04:20:00","2023-05-25T04:50:00","2023-05-25T05:20:00","2023-05-25T05:50:00","2023-05-25T06:50:00","2023-05-25T07:50:00","2023-05-25T08:50:00","2023-05-25T09:20:00","2023-05-25T09:50:00","2023-05-25T10:20:00","2023-05-25T10:50:00","2023-05-25T11:20:00","2023-05-25T11:50:00","2023-05-25T12:20:00","2023-05-25T12:50:00","2023-05-25T13:20:00","2023-05-25T13:50:00","2023-05-25T14:20:00","2023-05-25T14:50:00","2023-05-25T15:20:00","2023-05-25T15:50:00","2023-05-25T16:20:00","2023-05-25T16:50:00","2023-05-25T17:20:00","2023-05-25T17:50:00","2023-05-25T18:20:00","2023-05-25T18:50:00","2023-05-25T19:20:00","2023-05-25T19:50:00","2023-05-25T20:20:00","2023-05-25T20:50:00","2023-05-25T21:20:00","2023-05-25T21:50:00","2023-05-25T22:20:00","2023-05-25T22:50:00","2023-05-25T23:20:00","2023-05-25T23:50:00","2023-05-26T00:20:00","2023-05-26T00:50:00","2023-05-26T01:20:00","2023-05-26T01:50:00","2023-05-26T02:20:00","2023-05-26T02:50:00","2023-05-26T03:20:00","2023-05-26T03:50:00","2023-05-26T04:20:00","2023-05-26T04:50:00","2023-05-26T05:50:00","2023-05-26T06:50:00","2023-05-26T07:50:00","2023-05-26T08:20:00","2023-05-26T08:50:00","2023-05-26T09:20:00","2023-05-26T09:50:00","2023-05-26T10:20:00","2023-05-26T10:50:00","2023-05-26T11:20:00","2023-05-26T11:50:00","2023-05-26T12:20:00","2023-05-26T12:50:00","2023-05-26T13:20:00","2023-05-26T13:50:00","2023-05-26T14:20:00","2023-05-26T14:50:00","2023-05-26T15:20:00","2023-05-26T15:50:00","2023-05-26T16:20:00","2023-05-26T16:50:00","2023-05-26T17:20:00","2023-05-26T17:50:00","2023-05-26T18:20:00","2023-05-26T18:50:00","2023-05-26T19:20:00","2023-05-26T19:50:00","2023-05-26T20:20:00","2023-05-26T20:50:00","2023-05-26T21:20:00","2023-05-26T21:50:00","2023-05-26T22:20:00","2023-05-26T22:50:00","2023-05-26T23:20:00","2023-05-26T23:50:00","2023-05-27T00:20:00","2023-05-27T00:50:00","2023-05-27T01:20:00","2023-05-27T01:50:00","2023-05-27T02:20:00","2023-05-27T02:50:00","2023-05-27T03:20:00","2023-05-27T03:50:00","2023-05-27T04:20:00","2023-05-27T04:50:00","2023-05-27T05:20:00","2023-05-27T05:50:00","2023-05-27T06:50:00","2023-05-27T07:50:00","2023-05-27T08:50:00","2023-05-27T09:20:00","2023-05-27T09:50:00","2023-05-27T10:20:00","2023-05-27T10:50:00","2023-05-27T11:20:00","2023-05-27T11:50:00","2023-05-27T12:20:00","2023-05-27T12:50:00","2023-05-27T13:20:00","2023-05-27T13:50:00","2023-05-27T14:20:00","2023-05-27T14:50:00","2023-05-27T15:20:00","2023-05-27T15:50:00","2023-05-27T16:20:00","2023-05-27T16:50:00","2023-05-27T17:20:00","2023-05-27T17:50:00","2023-05-27T18:20:00","2023-05-27T18:50:00","2023-05-27T19:20:00","2023-05-27T19:50:00","2023-05-27T20:20:00","2023-05-27T20:50:00","2023-05-27T21:20:00","2023-05-27T21:50:00","2023-05-27T22:20:00","2023-05-27T22:50:00","2023-05-27T23:20:00","2023-05-27T23:50:00","2023-05-28T00:20:00","2023-05-28T00:50:00","2023-05-28T01:20:00","2023-05-28T01:50:00","2023-05-28T02:20:00","2023-05-28T02:50:00","2023-05-28T03:20:00","2023-05-28T03:50:00","2023-05-28T04:20:00","2023-05-28T04:50:00","2023-05-28T05:20:00","2023-05-28T05:50:00","2023-05-28T06:20:00","2023-05-28T06:50:00","2023-05-28T07:20:00","2023-05-28T07:50:00","2023-05-28T08:50:00","2023-05-28T09:20:00","2023-05-28T09:50:00","2023-05-28T10:20:00","2023-05-28T10:50:00","2023-05-28T11:20:00","2023-05-28T11:50:00","2023-05-28T12:20:00","2023-05-28T12:50:00","2023-05-28T13:20:00","2023-05-28T13:50:00","2023-05-28T14:20:00","2023-05-28T14:50:00","2023-05-28T15:20:00","2023-05-28T15:50:00","2023-05-28T16:20:00","2023-05-28T16:50:00","2023-05-28T17:20:00","2023-05-28T17:50:00","2023-05-28T18:20:00","2023-05-28T18:50:00","2023-05-28T19:20:00","2023-05-28T19:50:00","2023-05-28T20:20:00","2023-05-28T20:50:00","2023-05-28T21:20:00","2023-05-28T21:50:00","2023-05-28T22:20:00","2023-05-28T22:50:00","2023-05-28T23:20:00","2023-05-28T23:50:00","2023-05-29T00:20:00","2023-05-29T00:50:00","2023-05-29T01:20:00","2023-05-29T01:50:00","2023-05-29T02:20:00","2023-05-29T02:50:00","2023-05-29T03:20:00","2023-05-29T03:50:00","2023-05-29T04:20:00","2023-05-29T04:50:00","2023-05-29T05:20:00","2023-05-29T05:50:00","2023-05-29T06:50:00","2023-05-29T07:50:00","2023-05-29T08:50:00","2023-05-29T09:20:00","2023-05-29T09:50:00","2023-05-29T10:20:00","2023-05-29T10:50:00","2023-05-29T11:20:00","2023-05-29T11:50:00","2023-05-29T12:20:00","2023-05-29T12:50:00","2023-05-29T13:20:00","2023-05-29T13:50:00","2023-05-29T14:20:00","2023-05-29T14:50:00","2023-05-29T15:20:00","2023-05-29T15:50:00","2023-05-29T16:20:00","2023-05-29T16:50:00","2023-05-29T17:20:00","2023-05-29T17:50:00","2023-05-29T18:20:00","2023-05-29T18:50:00","2023-05-29T19:20:00","2023-05-29T19:50:00","2023-05-29T20:20:00","2023-05-29T20:50:00","2023-05-29T21:20:00","2023-05-29T21:50:00","2023-05-29T22:20:00","2023-05-29T22:50:00","2023-05-29T23:20:00","2023-05-29T23:50:00","2023-05-30T00:20:00","2023-05-30T00:50:00","2023-05-30T01:20:00","2023-05-30T01:50:00","2023-05-30T02:20:00","2023-05-30T02:50:00","2023-05-30T03:20:00","2023-05-30T03:50:00","2023-05-30T04:20:00","2023-05-30T04:50:00","2023-05-30T05:20:00","2023-05-30T05:50:00","2023-05-30T06:50:00","2023-05-30T07:50:00","2023-05-30T08:50:00","2023-05-30T09:20:00","2023-05-30T09:50:00","2023-05-30T10:20:00","2023-05-30T10:50:00","2023-05-30T11:20:00","2023-05-30T11:50:00","2023-05-30T12:20:00","2023-05-30T12:50:00","2023-05-30T13:20:00","2023-05-30T13:50:00","2023-05-30T14:20:00","2023-05-30T14:50:00","2023-05-30T15:20:00","2023-05-30T15:50:00","2023-05-30T16:20:00","2023-05-30T16:50:00","2023-05-30T17:20:00","2023-05-30T17:50:00","2023-05-30T18:20:00","2023-05-30T18:50:00","2023-05-30T19:20:00","2023-05-30T19:50:00","2023-05-30T20:20:00","2023-05-30T20:50:00","2023-05-30T21:20:00","2023-05-30T21:50:00","2023-05-30T22:20:00","2023-05-30T22:50:00","2023-05-30T23:20:00","2023-05-30T23:50:00","2023-05-31T00:20:00","2023-05-31T00:50:00","2023-05-31T01:20:00","2023-05-31T01:50:00","2023-05-31T02:20:00","2023-05-31T02:50:00","2023-05-31T03:20:00","2023-05-31T03:50:00","2023-05-31T04:20:00","2023-05-31T04:50:00","2023-05-31T05:20:00","2023-05-31T05:50:00","2023-05-31T06:50:00","2023-05-31T07:50:00","2023-05-31T08:50:00","2023-05-31T09:20:00","2023-05-31T09:50:00","2023-05-31T10:20:00","2023-05-31T10:50:00","2023-05-31T11:20:00","2023-05-31T11:50:00","2023-05-31T12:20:00","2023-05-31T12:50:00","2023-05-31T13:20:00","2023-05-31T13:50:00","2023-05-31T14:20:00","2023-05-31T14:50:00","2023-05-31T15:20:00","2023-05-31T15:50:00","2023-05-31T16:20:00","2023-05-31T16:50:00","2023-05-31T17:20:00","2023-05-31T17:50:00","2023-05-31T18:20:00","2023-05-31T18:50:00","2023-05-31T19:20:00","2023-05-31T19:50:00","2023-05-31T20:20:00","2023-05-31T20:50:00","2023-05-31T21:20:00","2023-05-31T21:50:00","2023-05-31T22:20:00","2023-05-31T22:50:00","2023-05-31T23:20:00","2023-05-31T23:50:00"],"missing":[]},{"column":"condition","type":"text","values":null,"missing":[]},{"column":"temp","type":"range","values":[13.9,15.0,16.1,17.2,17.8,18.9,20.0,21.1,22.2,22.8,23.9,25.0,26.1,27.2,27.8,28.9,30.0],"missing":[]},{"column":"humidity","type":"range","values":[0.24,0.26,0.28,0.29,0.32,0.36,0.37,0.39,0.4,0.41,0.42,0.43,0.44,0.45,0.46,0.47,0.48,0.49,0.5,0.51,0.52,0.53,0.54,0.56,0.57,0.59,0.6,0.61,0.63,0.64,0.65,0.68,0.69,0.72,0.73,0.77,0.78,0.82,0.83,0.88,0.94,1.0],"missing":[]},{"column":"wind_speed","type":"range","values":[0.0,0.4,0.9,1.3,2.2,2.7,3.1,3.6,4.0,4.5,5.4,5.8,6.3,6.7,7.2,7.6,8.0,8.9,9.4,9.8,10.3,11.2],"missing":[]},{"column":"pressure","type":"range","values":[1007.5,1008.5,1009.5,1010.5,1011.5,1012.5,1013.5,1014.6,1015.2,1016.3,1017.3,1018.3,1019.3,1020.3,1021.3,1022.4],"missing":[]},{"column":"gusts","type":"bool","values":[false,true],"missing":[]}],"profiles":[],"view":{"filter":{"and":[{"col":"condition","op":"contains","value":"rain"},{"col":"when","op":"gte","value":"2023-05-20"}]},"sort":[],"hidden":[],"group_by":null},"export":{"formats":[],"filename":"table","code":null},"view_state":{"url":true,"storage":false,"key":"gibraltar","undo":true},"details":[],"link":null,"colors":[]}</script>
</gt-table>

Each active filter appears as a small tag beneath the table, with an ✕
that removes it. The `{ }` button in the control bar opens all of the
filters as a single line of text, in the same form that `i_view()`
accepts, and editing that text changes the filters. The query language
is small, but it covers most of what one would want to ask of a table. A
query is made of conditions on columns, such as
`condition contains "rain"`, `temp >= 25`, `humidity top 10`, or
`wind_speed is null`, and these can be combined with `and`, `or`, and
`not` and grouped with parentheses. Suggestions appear while typing, and
a column's label can be typed in place of its name.

The `i_view_state()` method keeps the reader's view of the table (its
filters, sort, search, page, hidden columns, and grouping) in the page's
URL. If you change the filters above and then look at the address bar,
you will find the query there, and reloading the page or sharing the
link opens the table in the same state. With `storage=True`, the view is
also remembered for the reader's next visit, and in either case the
control bar gains undo and redo buttons. Sorting by several columns is
done with a Shift-click, which adds a column to the sort rather than
replacing it. There are keyboard shortcuts as well, which work once the
table has focus: `/` opens the search, the left and right arrow keys
move between pages, and `?` outlines each part of the table with its
name, which is a quick way to learn what the various controls do.

## Profiles, row details, and an explorer for data

Two methods make a table more informative without making it any wider.
The first, `i_cols_profile()`, draws a small plot under a column's label
that shows how its values are distributed: a histogram for numbers and
dates, and for other columns a strip whose segments are as wide as each
common value's share of the rows. The profiles are recomputed from the
rows that the current search and filters keep, so they always summarize
what is on screen. The second, `i_row_details()`, takes a function that
receives a row's values (including those of hidden columns) and returns
content to show beneath the row when it is expanded. That content can be
plain text, Markdown or HTML, or a `GT` table of its own.

In the table below, each car in `gtcars` has a sentence about its
engine, assembled from columns that the table hides. Choosing a few
makes in the `Make` filter shows the horsepower and price profiles
narrowing to match, and the arrow beside each car's name opens its
details.

```python
from great_tables import md


def engine(row):
    economy = (
        "" if row["mpg_c"] is None else f" It gets {row['mpg_c']:.0f} mpg in the city, "
        f"and {row['mpg_h']:.0f} on the highway."
    )
    return md(
        f"The **{row['trim']}** ({row['bdy_style']}, {row['drivetrain'].upper()}) makes "
        f"{row['hp']:.0f} hp at {row['hp_rpm']:,.0f} rpm, and {row['trq']:.0f} lb-ft of torque."
        f"{economy}"
    )


(
    GTI(data.pl.gtcars, rowname_col="model")
    .tab_header(title="GT cars, with row details")
    .cols_hide(
        columns=["trim", "bdy_style", "hp_rpm", "trq_rpm", "mpg_c", "mpg_h", "drivetrain", "trsmn"]
    )
    .cols_label(mfr="Make", year="Year", hp="HP", trq="Torque", ctry_origin="Country", msrp="MSRP")
    .fmt_integer(columns=["year", "hp", "trq"], use_seps=False)
    .fmt_currency(columns="msrp", decimals=0)
    .i_cols_filter(columns="mfr", type="facet")
    .i_cols_profile(columns=["hp", "msrp"])
    .i_row_details(engine)
)
```

<gt-table data-gti-bar>
<div id="hxvassenjd" style="padding-left:0px;padding-right:0px;padding-top:10px;padding-bottom:10px;overflow-x:auto;overflow-y:auto;width:auto;height:auto;">
<style>
#hxvassenjd table {
          font-family: var(--gt-font-family, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif);
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
#hxvassenjd {
  --_gt-background: var(--gt-table-background-color, var(--gt-color-background, #FFFFFF));
  --_gt-border: var(--gt-color-border, #D3D3D3);
  --_gt-border-strong: var(--gt-color-border-strong, #A8A8A8);
  --_gt-stripe: var(--gt-color-stripe, #F4F4F4);
  --_gt-text-dark: var(--gt-table-font-color, var(--gt-color-foreground, #333333));
  --_gt-text-light: var(--gt-table-font-color-light, #FFFFFF);
  --_gt-font-color-table: var(--_gt-text-dark);
  --_gt-font-color-heading: var(--_gt-text-dark);
  --_gt-font-color-column-labels: var(--_gt-text-dark);
  --_gt-font-color-row-group: var(--_gt-text-dark);
  --_gt-font-color-stub: var(--_gt-text-dark);
  --_gt-font-color-stub-row-group: var(--_gt-text-dark);
  --_gt-font-color-summary-row: var(--_gt-text-dark);
  --_gt-font-color-grand-summary-row: var(--_gt-text-dark);
  --_gt-font-color-footnotes: var(--_gt-text-dark);
  --_gt-font-color-source-notes: var(--_gt-text-dark);
  --_gt-font-color-row-striping: var(--_gt-text-dark);
}
@supports (color: light-dark(#000, #fff)) {
  #hxvassenjd {
    --_gt-background: light-dark(var(--gt-table-background-color, var(--gt-color-background, #FFFFFF)), var(--gt-table-background-color, var(--gt-color-background, #1E1E1E)));
    --_gt-border: light-dark(var(--gt-color-border, #D3D3D3), var(--gt-color-border, #4A4A4A));
    --_gt-border-strong: light-dark(var(--gt-color-border-strong, #A8A8A8), var(--gt-color-border-strong, #6E6E6E));
    --_gt-stripe: light-dark(var(--gt-color-stripe, #F4F4F4), var(--gt-color-stripe, #2A2A2A));
    --_gt-text-dark: light-dark(var(--gt-table-font-color, var(--gt-color-foreground, #333333)), var(--gt-table-font-color, #333333));
    --_gt-text-light: light-dark(var(--gt-table-font-color-light, #FFFFFF), var(--gt-table-font-color-light, var(--gt-color-foreground, #E0E0E0)));
    --_gt-font-color-table: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-heading: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-column-labels: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-grand-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-footnotes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-source-notes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-striping: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
  }
}
@layer {
  body[data-jp-theme-light="false"] #hxvassenjd,
  body.vscode-dark #hxvassenjd,
  body.vscode-high-contrast:not(.vscode-high-contrast-light) #hxvassenjd,
  body.quarto-dark #hxvassenjd,
  [data-bs-theme="dark"] #hxvassenjd,
  body.dark-theme[data-theme="dark"] #hxvassenjd {
    color-scheme: dark;
  }
  body[data-jp-theme-light="true"] #hxvassenjd,
  body.vscode-light #hxvassenjd,
  body.vscode-high-contrast-light #hxvassenjd,
  body.quarto-light #hxvassenjd,
  [data-bs-theme="light"] #hxvassenjd,
  body.light-theme[data-theme="light"] #hxvassenjd {
    color-scheme: light;
  }
}
@scope (body[data-jp-theme-light="false"], body.vscode-dark, body.vscode-high-contrast:not(.vscode-high-contrast-light), body.quarto-dark, [data-bs-theme="dark"], body.dark-theme[data-theme="dark"]) {
  #hxvassenjd {
    color-scheme: dark;
  }
}
@scope (body[data-jp-theme-light="true"], body.vscode-light, body.vscode-high-contrast-light, body.quarto-light, [data-bs-theme="light"], body.light-theme[data-theme="light"]) {
  #hxvassenjd {
    color-scheme: light;
  }
}
#hxvassenjd thead, #hxvassenjd tbody, #hxvassenjd tfoot, #hxvassenjd tr, #hxvassenjd td, #hxvassenjd th { border-style: none; }
#hxvassenjd tr { background-color: transparent; }
#hxvassenjd p { margin: 0; padding: 0; }
 #hxvassenjd .gt_table { display: table; border-collapse: collapse; line-height: normal; margin-left: var(--gt-table-margin-left, auto); margin-right: var(--gt-table-margin-right, auto); color: var(--_gt-font-color-table); font-size: var(--gt-table-font-size, var(--gt-font-size, 16px)); font-weight: var(--gt-table-font-weight, normal); font-style: var(--gt-table-font-style, normal); background-color: var(--_gt-background); width: var(--gt-table-width, auto); border-top-style: var(--gt-table-border-top-style, solid); border-top-width: var(--gt-table-border-top-width, 2px); border-top-color: var(--gt-table-border-top-color, var(--_gt-border-strong)); border-right-style: var(--gt-table-border-right-style, none); border-right-width: var(--gt-table-border-right-width, 2px); border-right-color: var(--gt-table-border-right-color, var(--_gt-border)); border-bottom-style: var(--gt-table-border-bottom-style, solid); border-bottom-width: var(--gt-table-border-bottom-width, 2px); border-bottom-color: var(--gt-table-border-bottom-color, var(--_gt-border-strong)); border-left-style: var(--gt-table-border-left-style, none); border-left-width: var(--gt-table-border-left-width, 2px); border-left-color: var(--gt-table-border-left-color, var(--_gt-border)); }
 #hxvassenjd .gt_caption { padding-top: 4px; padding-bottom: 4px; }
 #hxvassenjd .gt_title { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-title-font-size, 125%); font-weight: var(--gt-heading-title-font-weight, initial); padding-top: var(--gt-heading-padding, 4px); padding-bottom: var(--gt-heading-padding, 4px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-bottom-color: var(--_gt-background); border-bottom-width: 0; }
 #hxvassenjd .gt_subtitle { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-subtitle-font-size, 85%); font-weight: var(--gt-heading-subtitle-font-weight, initial); padding-top: calc(var(--gt-heading-padding, 4px) - 1px); padding-bottom: calc(var(--gt-heading-padding, 4px) + 1px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-top-color: var(--_gt-background); border-top-width: 0; }
 #hxvassenjd .gt_heading { background-color: var(--gt-heading-background-color, var(--_gt-background)); text-align: var(--gt-heading-align, center); border-bottom-color: var(--_gt-background); border-left-style: var(--gt-heading-border-lr-style, none); border-left-width: var(--gt-heading-border-lr-width, 1px); border-left-color: var(--gt-heading-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-heading-border-lr-style, none); border-right-width: var(--gt-heading-border-lr-width, 1px); border-right-color: var(--gt-heading-border-lr-color, var(--_gt-border)); }
 #hxvassenjd .gt_bottom_border { border-bottom-style: var(--gt-heading-border-bottom-style, solid); border-bottom-width: var(--gt-heading-border-bottom-width, 2px); border-bottom-color: var(--gt-heading-border-bottom-color, var(--_gt-border)); }
 #hxvassenjd .gt_col_headings { border-top-style: var(--gt-column-labels-border-top-style, solid); border-top-width: var(--gt-column-labels-border-top-width, 2px); border-top-color: var(--gt-column-labels-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-column-labels-border-lr-style, none); border-left-width: var(--gt-column-labels-border-lr-width, 1px); border-left-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-border-lr-style, none); border-right-width: var(--gt-column-labels-border-lr-width, 1px); border-right-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); }
 #hxvassenjd .gt_col_heading { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); border-left-style: var(--gt-column-labels-vlines-style, none); border-left-width: var(--gt-column-labels-vlines-width, 1px); border-left-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-vlines-style, none); border-right-width: var(--gt-column-labels-vlines-width, 1px); border-right-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: calc(var(--gt-column-labels-padding, 5px) + 1px); padding-left: var(--gt-column-labels-padding-horizontal, 5px); padding-right: var(--gt-column-labels-padding-horizontal, 5px); overflow-x: hidden; }
 #hxvassenjd .gt_column_spanner_outer { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); padding-top: 0; padding-bottom: 0; padding-left: 4px; padding-right: 4px; }
 #hxvassenjd .gt_column_spanner_outer:first-child { padding-left: 0; }
 #hxvassenjd .gt_column_spanner_outer:last-child { padding-right: 0; }
 #hxvassenjd .gt_column_spanner { border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: var(--gt-column-labels-padding, 5px); overflow-x: hidden; display: inline-block; width: 100%; }
 #hxvassenjd .gt_spanner_row { border-bottom-style: hidden; }
 #hxvassenjd .gt_group_heading { padding-top: var(--gt-row-group-padding, 8px); padding-bottom: var(--gt-row-group-padding, 8px); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); text-transform: var(--gt-row-group-text-transform, inherit); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-row-group-border-left-style, none); border-left-width: var(--gt-row-group-border-left-width, 1px); border-left-color: var(--gt-row-group-border-left-color, var(--_gt-border)); border-right-style: var(--gt-row-group-border-right-style, none); border-right-width: var(--gt-row-group-border-right-width, 1px); border-right-color: var(--gt-row-group-border-right-color, var(--_gt-border)); vertical-align: middle; text-align: left; }
 #hxvassenjd .gt_empty_group_heading { padding: 0.5px; color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); vertical-align: middle; }
 #hxvassenjd .gt_from_md> :first-child { margin-top: 0; }
 #hxvassenjd .gt_from_md> :last-child { margin-bottom: 0; }
 #hxvassenjd .gt_row { padding-top: var(--gt-data-row-padding, 8px); padding-bottom: var(--gt-data-row-padding, 8px); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); margin: 10px; border-top-style: var(--gt-table-body-hlines-style, solid); border-top-width: var(--gt-table-body-hlines-width, 1px); border-top-color: var(--gt-table-body-hlines-color, var(--_gt-border)); border-left-style: var(--gt-table-body-vlines-style, none); border-left-width: var(--gt-table-body-vlines-width, 1px); border-left-color: var(--gt-table-body-vlines-color, var(--_gt-border)); border-right-style: var(--gt-table-body-vlines-style, none); border-right-width: var(--gt-table-body-vlines-width, 1px); border-right-color: var(--gt-table-body-vlines-color, var(--_gt-border)); vertical-align: middle; overflow-x: hidden; }
 #hxvassenjd .gt_stub { color: var(--_gt-font-color-stub); background-color: var(--gt-stub-background-color, var(--_gt-background)); font-size: var(--gt-stub-font-size, 100%); font-weight: var(--gt-stub-font-weight, initial); text-transform: var(--gt-stub-text-transform, inherit); border-right-style: var(--gt-stub-border-style, solid); border-right-width: var(--gt-stub-border-width, 2px); border-right-color: var(--gt-stub-border-color, var(--_gt-border)); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); }
 #hxvassenjd .gt_indent_1 { text-indent: var(--gt-stub-indent-length, 5px); }
 #hxvassenjd .gt_indent_2 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 2); }
 #hxvassenjd .gt_indent_3 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 3); }
 #hxvassenjd .gt_indent_4 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 4); }
 #hxvassenjd .gt_indent_5 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 5); }
 #hxvassenjd .gt_stub_row_group { color: var(--_gt-font-color-stub-row-group); background-color: var(--gt-stub-row-group-background-color, var(--_gt-background)); font-size: var(--gt-stub-row-group-font-size, 100%); font-weight: var(--gt-stub-row-group-font-weight, initial); text-transform: var(--gt-stub-row-group-text-transform, inherit); border-right-style: var(--gt-stub-row-group-border-style, solid); border-right-width: var(--gt-stub-row-group-border-width, 2px); border-right-color: var(--gt-stub-row-group-border-color, var(--_gt-border)); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); vertical-align: top; }
 #hxvassenjd .gt_row_group_first td { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #hxvassenjd .gt_row_group_first th { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #hxvassenjd .gt_striped { color: var(--_gt-font-color-row-striping); background-color: var(--gt-row-striping-background-color, var(--_gt-stripe)); }
 #hxvassenjd .gt_table_body { border-top-style: var(--gt-table-body-border-top-style, solid); border-top-width: var(--gt-table-body-border-top-width, 2px); border-top-color: var(--gt-table-body-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-table-body-border-bottom-style, solid); border-bottom-width: var(--gt-table-body-border-bottom-width, 2px); border-bottom-color: var(--gt-table-body-border-bottom-color, var(--_gt-border)); }
 #hxvassenjd .gt_summary_row { color: var(--_gt-font-color-summary-row); background-color: var(--gt-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-summary-row-text-transform, inherit); padding-top: var(--gt-summary-row-padding, 8px); padding-bottom: var(--gt-summary-row-padding, 8px); padding-left: var(--gt-summary-row-padding-horizontal, 5px); padding-right: var(--gt-summary-row-padding-horizontal, 5px); }
 #hxvassenjd .gt_first_summary_row { border-top-style: var(--gt-summary-row-border-style, solid); border-top-width: var(--gt-summary-row-border-width, 2px); border-top-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #hxvassenjd .gt_last_summary_row_top { border-bottom-style: var(--gt-summary-row-border-style, solid); border-bottom-width: var(--gt-summary-row-border-width, 2px); border-bottom-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #hxvassenjd .gt_grand_summary_row { color: var(--_gt-font-color-grand-summary-row); background-color: var(--gt-grand-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-grand-summary-row-text-transform, inherit); padding-top: var(--gt-grand-summary-row-padding, 8px); padding-bottom: var(--gt-grand-summary-row-padding, 8px); padding-left: var(--gt-grand-summary-row-padding-horizontal, 5px); padding-right: var(--gt-grand-summary-row-padding-horizontal, 5px); }
 #hxvassenjd .gt_first_grand_summary_row_bottom { border-top-style: var(--gt-grand-summary-row-border-style, double); border-top-width: var(--gt-grand-summary-row-border-width, 6px); border-top-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #hxvassenjd .gt_last_grand_summary_row_top { border-bottom-style: var(--gt-grand-summary-row-border-style, double); border-bottom-width: var(--gt-grand-summary-row-border-width, 6px); border-bottom-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #hxvassenjd .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #hxvassenjd .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #hxvassenjd .gt_left { text-align: left; }
 #hxvassenjd .gt_center { text-align: center; }
 #hxvassenjd .gt_right { text-align: right; font-variant-numeric: tabular-nums; }
 #hxvassenjd .gt_font_normal { font-weight: normal; }
 #hxvassenjd .gt_font_bold { font-weight: bold; }
 #hxvassenjd .gt_font_italic { font-style: italic; }
 #hxvassenjd .gt_super { font-size: 65%; }
 #hxvassenjd .gt_footnotes { color: var(--_gt-font-color-footnotes); background-color: var(--gt-footnotes-background-color, var(--_gt-background)); border-bottom-style: none; border-bottom-width: 2px; border-bottom-color: #D3D3D3; border-left-style: none; border-left-width: 2px; border-left-color: #D3D3D3; border-right-style: none; border-right-width: 2px; border-right-color: #D3D3D3; }
 #hxvassenjd .gt_footnote { margin: 0px; font-size: 90%; padding-top: 4px; padding-bottom: 4px; padding-left: 5px; padding-right: 5px; }
 #hxvassenjd .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #hxvassenjd .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #hxvassenjd .gt_footnote_marks { font-size: 75%; vertical-align: 0.4em; position: initial; }
 #hxvassenjd .gt_asterisk { font-size: 100%; vertical-align: 0; }
 #hxvassenjd .gt_table a { color: inherit; font-weight: inherit; text-decoration: underline; text-underline-position: under; text-underline-offset: auto; }
</style>
<table class="gt_table" aria-labelledby="title" data-quarto-disable-processing="true" data-quarto-bootstrap="false">
<thead>
  <tr class="gt_heading">
    <td colspan="7" class="gt_heading gt_title gt_font_normal" id="title">GT cars, with row details</td>
  </tr>
<tr class="gt_col_headings">
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col"></th>
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="mfr">Make</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="year">Year</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="hp">HP</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="trq">Torque</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="ctry_origin">Country</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="msrp">MSRP</th>
</tr>
</thead>
<tbody class="gt_table_body">
  <tr>
    <th scope="row" id="stub-1" class="gt_row gt_left gt_stub">GT</th>
    <td headers="stub-1 mfr" class="gt_row gt_left">Ford</td>
    <td headers="stub-1 year" class="gt_row gt_right">2017</td>
    <td headers="stub-1 hp" class="gt_row gt_right">647</td>
    <td headers="stub-1 trq" class="gt_row gt_right">550</td>
    <td headers="stub-1 ctry_origin" class="gt_row gt_left">United States</td>
    <td headers="stub-1 msrp" class="gt_row gt_right">$447,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-2" class="gt_row gt_left gt_stub">458 Speciale</th>
    <td headers="stub-2 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-2 year" class="gt_row gt_right">2015</td>
    <td headers="stub-2 hp" class="gt_row gt_right">597</td>
    <td headers="stub-2 trq" class="gt_row gt_right">398</td>
    <td headers="stub-2 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-2 msrp" class="gt_row gt_right">$291,744</td>
  </tr>
  <tr>
    <th scope="row" id="stub-3" class="gt_row gt_left gt_stub">458 Spider</th>
    <td headers="stub-3 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-3 year" class="gt_row gt_right">2015</td>
    <td headers="stub-3 hp" class="gt_row gt_right">562</td>
    <td headers="stub-3 trq" class="gt_row gt_right">398</td>
    <td headers="stub-3 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-3 msrp" class="gt_row gt_right">$263,553</td>
  </tr>
  <tr>
    <th scope="row" id="stub-4" class="gt_row gt_left gt_stub">458 Italia</th>
    <td headers="stub-4 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-4 year" class="gt_row gt_right">2014</td>
    <td headers="stub-4 hp" class="gt_row gt_right">562</td>
    <td headers="stub-4 trq" class="gt_row gt_right">398</td>
    <td headers="stub-4 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-4 msrp" class="gt_row gt_right">$233,509</td>
  </tr>
  <tr>
    <th scope="row" id="stub-5" class="gt_row gt_left gt_stub">488 GTB</th>
    <td headers="stub-5 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-5 year" class="gt_row gt_right">2016</td>
    <td headers="stub-5 hp" class="gt_row gt_right">661</td>
    <td headers="stub-5 trq" class="gt_row gt_right">561</td>
    <td headers="stub-5 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-5 msrp" class="gt_row gt_right">$245,400</td>
  </tr>
  <tr>
    <th scope="row" id="stub-6" class="gt_row gt_left gt_stub">California</th>
    <td headers="stub-6 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-6 year" class="gt_row gt_right">2015</td>
    <td headers="stub-6 hp" class="gt_row gt_right">553</td>
    <td headers="stub-6 trq" class="gt_row gt_right">557</td>
    <td headers="stub-6 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-6 msrp" class="gt_row gt_right">$198,973</td>
  </tr>
  <tr>
    <th scope="row" id="stub-7" class="gt_row gt_left gt_stub">GTC4Lusso</th>
    <td headers="stub-7 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-7 year" class="gt_row gt_right">2017</td>
    <td headers="stub-7 hp" class="gt_row gt_right">680</td>
    <td headers="stub-7 trq" class="gt_row gt_right">514</td>
    <td headers="stub-7 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-7 msrp" class="gt_row gt_right">$298,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-8" class="gt_row gt_left gt_stub">FF</th>
    <td headers="stub-8 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-8 year" class="gt_row gt_right">2015</td>
    <td headers="stub-8 hp" class="gt_row gt_right">652</td>
    <td headers="stub-8 trq" class="gt_row gt_right">504</td>
    <td headers="stub-8 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-8 msrp" class="gt_row gt_right">$295,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-9" class="gt_row gt_left gt_stub">F12Berlinetta</th>
    <td headers="stub-9 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-9 year" class="gt_row gt_right">2015</td>
    <td headers="stub-9 hp" class="gt_row gt_right">731</td>
    <td headers="stub-9 trq" class="gt_row gt_right">509</td>
    <td headers="stub-9 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-9 msrp" class="gt_row gt_right">$319,995</td>
  </tr>
  <tr>
    <th scope="row" id="stub-10" class="gt_row gt_left gt_stub">LaFerrari</th>
    <td headers="stub-10 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-10 year" class="gt_row gt_right">2015</td>
    <td headers="stub-10 hp" class="gt_row gt_right">949</td>
    <td headers="stub-10 trq" class="gt_row gt_right">664</td>
    <td headers="stub-10 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-10 msrp" class="gt_row gt_right">$1,416,362</td>
  </tr>
  <tr>
    <th scope="row" id="stub-11" class="gt_row gt_left gt_stub">NSX</th>
    <td headers="stub-11 mfr" class="gt_row gt_left">Acura</td>
    <td headers="stub-11 year" class="gt_row gt_right">2017</td>
    <td headers="stub-11 hp" class="gt_row gt_right">573</td>
    <td headers="stub-11 trq" class="gt_row gt_right">476</td>
    <td headers="stub-11 ctry_origin" class="gt_row gt_left">Japan</td>
    <td headers="stub-11 msrp" class="gt_row gt_right">$156,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-12" class="gt_row gt_left gt_stub">GT-R</th>
    <td headers="stub-12 mfr" class="gt_row gt_left">Nissan</td>
    <td headers="stub-12 year" class="gt_row gt_right">2016</td>
    <td headers="stub-12 hp" class="gt_row gt_right">545</td>
    <td headers="stub-12 trq" class="gt_row gt_right">436</td>
    <td headers="stub-12 ctry_origin" class="gt_row gt_left">Japan</td>
    <td headers="stub-12 msrp" class="gt_row gt_right">$101,770</td>
  </tr>
  <tr>
    <th scope="row" id="stub-13" class="gt_row gt_left gt_stub">Aventador</th>
    <td headers="stub-13 mfr" class="gt_row gt_left">Lamborghini</td>
    <td headers="stub-13 year" class="gt_row gt_right">2015</td>
    <td headers="stub-13 hp" class="gt_row gt_right">700</td>
    <td headers="stub-13 trq" class="gt_row gt_right">507</td>
    <td headers="stub-13 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-13 msrp" class="gt_row gt_right">$397,500</td>
  </tr>
  <tr>
    <th scope="row" id="stub-14" class="gt_row gt_left gt_stub">Huracan</th>
    <td headers="stub-14 mfr" class="gt_row gt_left">Lamborghini</td>
    <td headers="stub-14 year" class="gt_row gt_right">2015</td>
    <td headers="stub-14 hp" class="gt_row gt_right">610</td>
    <td headers="stub-14 trq" class="gt_row gt_right">413</td>
    <td headers="stub-14 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-14 msrp" class="gt_row gt_right">$237,250</td>
  </tr>
  <tr>
    <th scope="row" id="stub-15" class="gt_row gt_left gt_stub">Gallardo</th>
    <td headers="stub-15 mfr" class="gt_row gt_left">Lamborghini</td>
    <td headers="stub-15 year" class="gt_row gt_right">2014</td>
    <td headers="stub-15 hp" class="gt_row gt_right">550</td>
    <td headers="stub-15 trq" class="gt_row gt_right">398</td>
    <td headers="stub-15 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-15 msrp" class="gt_row gt_right">$191,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-16" class="gt_row gt_left gt_stub">Continental GT</th>
    <td headers="stub-16 mfr" class="gt_row gt_left">Bentley</td>
    <td headers="stub-16 year" class="gt_row gt_right">2016</td>
    <td headers="stub-16 hp" class="gt_row gt_right">500</td>
    <td headers="stub-16 trq" class="gt_row gt_right">487</td>
    <td headers="stub-16 ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="stub-16 msrp" class="gt_row gt_right">$198,500</td>
  </tr>
  <tr>
    <th scope="row" id="stub-17" class="gt_row gt_left gt_stub">Granturismo</th>
    <td headers="stub-17 mfr" class="gt_row gt_left">Maserati</td>
    <td headers="stub-17 year" class="gt_row gt_right">2016</td>
    <td headers="stub-17 hp" class="gt_row gt_right">454</td>
    <td headers="stub-17 trq" class="gt_row gt_right">384</td>
    <td headers="stub-17 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-17 msrp" class="gt_row gt_right">$132,825</td>
  </tr>
  <tr>
    <th scope="row" id="stub-18" class="gt_row gt_left gt_stub">Quattroporte</th>
    <td headers="stub-18 mfr" class="gt_row gt_left">Maserati</td>
    <td headers="stub-18 year" class="gt_row gt_right">2016</td>
    <td headers="stub-18 hp" class="gt_row gt_right">404</td>
    <td headers="stub-18 trq" class="gt_row gt_right">406</td>
    <td headers="stub-18 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-18 msrp" class="gt_row gt_right">$99,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-19" class="gt_row gt_left gt_stub">Ghibli</th>
    <td headers="stub-19 mfr" class="gt_row gt_left">Maserati</td>
    <td headers="stub-19 year" class="gt_row gt_right">2016</td>
    <td headers="stub-19 hp" class="gt_row gt_right">345</td>
    <td headers="stub-19 trq" class="gt_row gt_right">369</td>
    <td headers="stub-19 ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="stub-19 msrp" class="gt_row gt_right">$70,600</td>
  </tr>
  <tr>
    <th scope="row" id="stub-20" class="gt_row gt_left gt_stub">6-Series</th>
    <td headers="stub-20 mfr" class="gt_row gt_left">BMW</td>
    <td headers="stub-20 year" class="gt_row gt_right">2016</td>
    <td headers="stub-20 hp" class="gt_row gt_right">315</td>
    <td headers="stub-20 trq" class="gt_row gt_right">330</td>
    <td headers="stub-20 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-20 msrp" class="gt_row gt_right">$77,300</td>
  </tr>
  <tr>
    <th scope="row" id="stub-21" class="gt_row gt_left gt_stub">i8</th>
    <td headers="stub-21 mfr" class="gt_row gt_left">BMW</td>
    <td headers="stub-21 year" class="gt_row gt_right">2016</td>
    <td headers="stub-21 hp" class="gt_row gt_right">357</td>
    <td headers="stub-21 trq" class="gt_row gt_right">420</td>
    <td headers="stub-21 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-21 msrp" class="gt_row gt_right">$140,700</td>
  </tr>
  <tr>
    <th scope="row" id="stub-22" class="gt_row gt_left gt_stub">M4</th>
    <td headers="stub-22 mfr" class="gt_row gt_left">BMW</td>
    <td headers="stub-22 year" class="gt_row gt_right">2016</td>
    <td headers="stub-22 hp" class="gt_row gt_right">425</td>
    <td headers="stub-22 trq" class="gt_row gt_right">406</td>
    <td headers="stub-22 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-22 msrp" class="gt_row gt_right">$65,700</td>
  </tr>
  <tr>
    <th scope="row" id="stub-23" class="gt_row gt_left gt_stub">M5</th>
    <td headers="stub-23 mfr" class="gt_row gt_left">BMW</td>
    <td headers="stub-23 year" class="gt_row gt_right">2016</td>
    <td headers="stub-23 hp" class="gt_row gt_right">560</td>
    <td headers="stub-23 trq" class="gt_row gt_right">500</td>
    <td headers="stub-23 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-23 msrp" class="gt_row gt_right">$94,100</td>
  </tr>
  <tr>
    <th scope="row" id="stub-24" class="gt_row gt_left gt_stub">M6</th>
    <td headers="stub-24 mfr" class="gt_row gt_left">BMW</td>
    <td headers="stub-24 year" class="gt_row gt_right">2016</td>
    <td headers="stub-24 hp" class="gt_row gt_right">560</td>
    <td headers="stub-24 trq" class="gt_row gt_right">500</td>
    <td headers="stub-24 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-24 msrp" class="gt_row gt_right">$113,400</td>
  </tr>
  <tr>
    <th scope="row" id="stub-25" class="gt_row gt_left gt_stub">DB11</th>
    <td headers="stub-25 mfr" class="gt_row gt_left">Aston Martin</td>
    <td headers="stub-25 year" class="gt_row gt_right">2017</td>
    <td headers="stub-25 hp" class="gt_row gt_right">608</td>
    <td headers="stub-25 trq" class="gt_row gt_right">516</td>
    <td headers="stub-25 ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="stub-25 msrp" class="gt_row gt_right">$211,195</td>
  </tr>
  <tr>
    <th scope="row" id="stub-26" class="gt_row gt_left gt_stub">Rapide S</th>
    <td headers="stub-26 mfr" class="gt_row gt_left">Aston Martin</td>
    <td headers="stub-26 year" class="gt_row gt_right">2016</td>
    <td headers="stub-26 hp" class="gt_row gt_right">552</td>
    <td headers="stub-26 trq" class="gt_row gt_right">465</td>
    <td headers="stub-26 ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="stub-26 msrp" class="gt_row gt_right">$205,300</td>
  </tr>
  <tr>
    <th scope="row" id="stub-27" class="gt_row gt_left gt_stub">Vanquish</th>
    <td headers="stub-27 mfr" class="gt_row gt_left">Aston Martin</td>
    <td headers="stub-27 year" class="gt_row gt_right">2016</td>
    <td headers="stub-27 hp" class="gt_row gt_right">568</td>
    <td headers="stub-27 trq" class="gt_row gt_right">465</td>
    <td headers="stub-27 ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="stub-27 msrp" class="gt_row gt_right">$287,250</td>
  </tr>
  <tr>
    <th scope="row" id="stub-28" class="gt_row gt_left gt_stub">Vantage</th>
    <td headers="stub-28 mfr" class="gt_row gt_left">Aston Martin</td>
    <td headers="stub-28 year" class="gt_row gt_right">2016</td>
    <td headers="stub-28 hp" class="gt_row gt_right">430</td>
    <td headers="stub-28 trq" class="gt_row gt_right">361</td>
    <td headers="stub-28 ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="stub-28 msrp" class="gt_row gt_right">$103,300</td>
  </tr>
  <tr>
    <th scope="row" id="stub-29" class="gt_row gt_left gt_stub">Corvette</th>
    <td headers="stub-29 mfr" class="gt_row gt_left">Chevrolet</td>
    <td headers="stub-29 year" class="gt_row gt_right">2016</td>
    <td headers="stub-29 hp" class="gt_row gt_right">650</td>
    <td headers="stub-29 trq" class="gt_row gt_right">650</td>
    <td headers="stub-29 ctry_origin" class="gt_row gt_left">United States</td>
    <td headers="stub-29 msrp" class="gt_row gt_right">$88,345</td>
  </tr>
  <tr>
    <th scope="row" id="stub-30" class="gt_row gt_left gt_stub">Viper</th>
    <td headers="stub-30 mfr" class="gt_row gt_left">Dodge</td>
    <td headers="stub-30 year" class="gt_row gt_right">2017</td>
    <td headers="stub-30 hp" class="gt_row gt_right">645</td>
    <td headers="stub-30 trq" class="gt_row gt_right">600</td>
    <td headers="stub-30 ctry_origin" class="gt_row gt_left">United States</td>
    <td headers="stub-30 msrp" class="gt_row gt_right">$95,895</td>
  </tr>
  <tr>
    <th scope="row" id="stub-31" class="gt_row gt_left gt_stub">R8</th>
    <td headers="stub-31 mfr" class="gt_row gt_left">Audi</td>
    <td headers="stub-31 year" class="gt_row gt_right">2015</td>
    <td headers="stub-31 hp" class="gt_row gt_right">430</td>
    <td headers="stub-31 trq" class="gt_row gt_right">317</td>
    <td headers="stub-31 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-31 msrp" class="gt_row gt_right">$115,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-32" class="gt_row gt_left gt_stub">RS 7</th>
    <td headers="stub-32 mfr" class="gt_row gt_left">Audi</td>
    <td headers="stub-32 year" class="gt_row gt_right">2016</td>
    <td headers="stub-32 hp" class="gt_row gt_right">560</td>
    <td headers="stub-32 trq" class="gt_row gt_right">516</td>
    <td headers="stub-32 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-32 msrp" class="gt_row gt_right">$108,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-33" class="gt_row gt_left gt_stub">S6</th>
    <td headers="stub-33 mfr" class="gt_row gt_left">Audi</td>
    <td headers="stub-33 year" class="gt_row gt_right">2016</td>
    <td headers="stub-33 hp" class="gt_row gt_right">450</td>
    <td headers="stub-33 trq" class="gt_row gt_right">406</td>
    <td headers="stub-33 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-33 msrp" class="gt_row gt_right">$70,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-34" class="gt_row gt_left gt_stub">S7</th>
    <td headers="stub-34 mfr" class="gt_row gt_left">Audi</td>
    <td headers="stub-34 year" class="gt_row gt_right">2016</td>
    <td headers="stub-34 hp" class="gt_row gt_right">450</td>
    <td headers="stub-34 trq" class="gt_row gt_right">406</td>
    <td headers="stub-34 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-34 msrp" class="gt_row gt_right">$82,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-35" class="gt_row gt_left gt_stub">S8</th>
    <td headers="stub-35 mfr" class="gt_row gt_left">Audi</td>
    <td headers="stub-35 year" class="gt_row gt_right">2016</td>
    <td headers="stub-35 hp" class="gt_row gt_right">520</td>
    <td headers="stub-35 trq" class="gt_row gt_right">481</td>
    <td headers="stub-35 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-35 msrp" class="gt_row gt_right">$114,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-36" class="gt_row gt_left gt_stub">Evora</th>
    <td headers="stub-36 mfr" class="gt_row gt_left">Lotus</td>
    <td headers="stub-36 year" class="gt_row gt_right">2017</td>
    <td headers="stub-36 hp" class="gt_row gt_right">400</td>
    <td headers="stub-36 trq" class="gt_row gt_right">302</td>
    <td headers="stub-36 ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="stub-36 msrp" class="gt_row gt_right">$91,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-37" class="gt_row gt_left gt_stub">F-Type</th>
    <td headers="stub-37 mfr" class="gt_row gt_left">Jaguar</td>
    <td headers="stub-37 year" class="gt_row gt_right">2016</td>
    <td headers="stub-37 hp" class="gt_row gt_right">340</td>
    <td headers="stub-37 trq" class="gt_row gt_right">332</td>
    <td headers="stub-37 ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="stub-37 msrp" class="gt_row gt_right">$65,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-38" class="gt_row gt_left gt_stub">AMG GT</th>
    <td headers="stub-38 mfr" class="gt_row gt_left">Mercedes-Benz</td>
    <td headers="stub-38 year" class="gt_row gt_right">2016</td>
    <td headers="stub-38 hp" class="gt_row gt_right">503</td>
    <td headers="stub-38 trq" class="gt_row gt_right">479</td>
    <td headers="stub-38 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-38 msrp" class="gt_row gt_right">$129,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-39" class="gt_row gt_left gt_stub">SL-Class</th>
    <td headers="stub-39 mfr" class="gt_row gt_left">Mercedes-Benz</td>
    <td headers="stub-39 year" class="gt_row gt_right">2016</td>
    <td headers="stub-39 hp" class="gt_row gt_right">329</td>
    <td headers="stub-39 trq" class="gt_row gt_right">354</td>
    <td headers="stub-39 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-39 msrp" class="gt_row gt_right">$85,050</td>
  </tr>
  <tr>
    <th scope="row" id="stub-40" class="gt_row gt_left gt_stub">Model S</th>
    <td headers="stub-40 mfr" class="gt_row gt_left">Tesla</td>
    <td headers="stub-40 year" class="gt_row gt_right">2017</td>
    <td headers="stub-40 hp" class="gt_row gt_right">259</td>
    <td headers="stub-40 trq" class="gt_row gt_right">243</td>
    <td headers="stub-40 ctry_origin" class="gt_row gt_left">United States</td>
    <td headers="stub-40 msrp" class="gt_row gt_right">$74,500</td>
  </tr>
  <tr>
    <th scope="row" id="stub-41" class="gt_row gt_left gt_stub">718 Boxster</th>
    <td headers="stub-41 mfr" class="gt_row gt_left">Porsche</td>
    <td headers="stub-41 year" class="gt_row gt_right">2017</td>
    <td headers="stub-41 hp" class="gt_row gt_right">300</td>
    <td headers="stub-41 trq" class="gt_row gt_right">280</td>
    <td headers="stub-41 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-41 msrp" class="gt_row gt_right">$56,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-42" class="gt_row gt_left gt_stub">718 Cayman</th>
    <td headers="stub-42 mfr" class="gt_row gt_left">Porsche</td>
    <td headers="stub-42 year" class="gt_row gt_right">2017</td>
    <td headers="stub-42 hp" class="gt_row gt_right">300</td>
    <td headers="stub-42 trq" class="gt_row gt_right">280</td>
    <td headers="stub-42 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-42 msrp" class="gt_row gt_right">$53,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-43" class="gt_row gt_left gt_stub">911</th>
    <td headers="stub-43 mfr" class="gt_row gt_left">Porsche</td>
    <td headers="stub-43 year" class="gt_row gt_right">2016</td>
    <td headers="stub-43 hp" class="gt_row gt_right">350</td>
    <td headers="stub-43 trq" class="gt_row gt_right">287</td>
    <td headers="stub-43 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-43 msrp" class="gt_row gt_right">$84,300</td>
  </tr>
  <tr>
    <th scope="row" id="stub-44" class="gt_row gt_left gt_stub">Panamera</th>
    <td headers="stub-44 mfr" class="gt_row gt_left">Porsche</td>
    <td headers="stub-44 year" class="gt_row gt_right">2016</td>
    <td headers="stub-44 hp" class="gt_row gt_right">310</td>
    <td headers="stub-44 trq" class="gt_row gt_right">295</td>
    <td headers="stub-44 ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="stub-44 msrp" class="gt_row gt_right">$78,100</td>
  </tr>
  <tr>
    <th scope="row" id="stub-45" class="gt_row gt_left gt_stub">570</th>
    <td headers="stub-45 mfr" class="gt_row gt_left">McLaren</td>
    <td headers="stub-45 year" class="gt_row gt_right">2016</td>
    <td headers="stub-45 hp" class="gt_row gt_right">570</td>
    <td headers="stub-45 trq" class="gt_row gt_right">443</td>
    <td headers="stub-45 ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="stub-45 msrp" class="gt_row gt_right">$184,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-46" class="gt_row gt_left gt_stub">Dawn</th>
    <td headers="stub-46 mfr" class="gt_row gt_left">Rolls-Royce</td>
    <td headers="stub-46 year" class="gt_row gt_right">2016</td>
    <td headers="stub-46 hp" class="gt_row gt_right">563</td>
    <td headers="stub-46 trq" class="gt_row gt_right">575</td>
    <td headers="stub-46 ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="stub-46 msrp" class="gt_row gt_right">$335,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-47" class="gt_row gt_left gt_stub">Wraith</th>
    <td headers="stub-47 mfr" class="gt_row gt_left">Rolls-Royce</td>
    <td headers="stub-47 year" class="gt_row gt_right">2016</td>
    <td headers="stub-47 hp" class="gt_row gt_right">624</td>
    <td headers="stub-47 trq" class="gt_row gt_right">590</td>
    <td headers="stub-47 ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="stub-47 msrp" class="gt_row gt_right">$304,350</td>
  </tr>
</tbody>
</table>
</div>
<template data-gti-details="0">The <strong>Base Coupe</strong> (coupe, RWD) makes 647 hp at 6,250 rpm, and 550 lb-ft of torque. It gets 11 mpg in the city, and 18 on the highway.</template>
<template data-gti-details="1">The <strong>Base Coupe</strong> (coupe, RWD) makes 597 hp at 9,000 rpm, and 398 lb-ft of torque. It gets 13 mpg in the city, and 17 on the highway.</template>
<template data-gti-details="2">The <strong>Base</strong> (convertible, RWD) makes 562 hp at 9,000 rpm, and 398 lb-ft of torque. It gets 13 mpg in the city, and 17 on the highway.</template>
<template data-gti-details="3">The <strong>Base Coupe</strong> (coupe, RWD) makes 562 hp at 9,000 rpm, and 398 lb-ft of torque. It gets 13 mpg in the city, and 17 on the highway.</template>
<template data-gti-details="4">The <strong>Base Coupe</strong> (coupe, RWD) makes 661 hp at 8,000 rpm, and 561 lb-ft of torque. It gets 15 mpg in the city, and 22 on the highway.</template>
<template data-gti-details="5">The <strong>Base Convertible</strong> (convertible, RWD) makes 553 hp at 7,500 rpm, and 557 lb-ft of torque. It gets 16 mpg in the city, and 23 on the highway.</template>
<template data-gti-details="6">The <strong>Base Coupe</strong> (coupe, AWD) makes 680 hp at 8,250 rpm, and 514 lb-ft of torque. It gets 12 mpg in the city, and 17 on the highway.</template>
<template data-gti-details="7">The <strong>Base Coupe</strong> (coupe, AWD) makes 652 hp at 8,000 rpm, and 504 lb-ft of torque. It gets 11 mpg in the city, and 16 on the highway.</template>
<template data-gti-details="8">The <strong>Base Coupe</strong> (coupe, RWD) makes 731 hp at 8,250 rpm, and 509 lb-ft of torque. It gets 11 mpg in the city, and 16 on the highway.</template>
<template data-gti-details="9">The <strong>Base Coupe</strong> (coupe, RWD) makes 949 hp at 9,000 rpm, and 664 lb-ft of torque. It gets 12 mpg in the city, and 16 on the highway.</template>
<template data-gti-details="10">The <strong>Base Coupe</strong> (coupe, AWD) makes 573 hp at 6,500 rpm, and 476 lb-ft of torque. It gets 21 mpg in the city, and 22 on the highway.</template>
<template data-gti-details="11">The <strong>Premium Coupe</strong> (coupe, AWD) makes 545 hp at 6,400 rpm, and 436 lb-ft of torque. It gets 16 mpg in the city, and 22 on the highway.</template>
<template data-gti-details="12">The <strong>LP 700-4 Coupe</strong> (coupe, AWD) makes 700 hp at 8,250 rpm, and 507 lb-ft of torque. It gets 11 mpg in the city, and 18 on the highway.</template>
<template data-gti-details="13">The <strong>LP 610-4 Coupe</strong> (coupe, RWD) makes 610 hp at 8,250 rpm, and 413 lb-ft of torque. It gets 16 mpg in the city, and 20 on the highway.</template>
<template data-gti-details="14">The <strong>LP 550-2 Coupe</strong> (coupe, RWD) makes 550 hp at 8,000 rpm, and 398 lb-ft of torque. It gets 12 mpg in the city, and 20 on the highway.</template>
<template data-gti-details="15">The <strong>V8 Coupe</strong> (coupe, AWD) makes 500 hp at 6,000 rpm, and 487 lb-ft of torque. It gets 15 mpg in the city, and 25 on the highway.</template>
<template data-gti-details="16">The <strong>Sport Coupe</strong> (coupe, RWD) makes 454 hp at 7,600 rpm, and 384 lb-ft of torque. It gets 13 mpg in the city, and 21 on the highway.</template>
<template data-gti-details="17">The <strong>S Sedan</strong> (sedan, RWD) makes 404 hp at 5,500 rpm, and 406 lb-ft of torque. It gets 16 mpg in the city, and 23 on the highway.</template>
<template data-gti-details="18">The <strong>Base Sedan</strong> (sedan, RWD) makes 345 hp at 5,250 rpm, and 369 lb-ft of torque. It gets 17 mpg in the city, and 24 on the highway.</template>
<template data-gti-details="19">The <strong>640 I Coupe</strong> (coupe, RWD) makes 315 hp at 5,800 rpm, and 330 lb-ft of torque. It gets 20 mpg in the city, and 30 on the highway.</template>
<template data-gti-details="20">The <strong>Mega World Coupe</strong> (coupe, AWD) makes 357 hp at 5,800 rpm, and 420 lb-ft of torque. It gets 28 mpg in the city, and 29 on the highway.</template>
<template data-gti-details="21">The <strong>Base Coupe</strong> (coupe, RWD) makes 425 hp at 5,500 rpm, and 406 lb-ft of torque. It gets 17 mpg in the city, and 24 on the highway.</template>
<template data-gti-details="22">The <strong>Base Sedan</strong> (sedan, RWD) makes 560 hp at 6,000 rpm, and 500 lb-ft of torque. It gets 15 mpg in the city, and 22 on the highway.</template>
<template data-gti-details="23">The <strong>Base Coupe</strong> (coupe, RWD) makes 560 hp at 6,000 rpm, and 500 lb-ft of torque. It gets 15 mpg in the city, and 22 on the highway.</template>
<template data-gti-details="24">The <strong>Base Coupe</strong> (coupe, RWD) makes 608 hp at 6,500 rpm, and 516 lb-ft of torque. It gets 15 mpg in the city, and 21 on the highway.</template>
<template data-gti-details="25">The <strong>Base Sedan</strong> (sedan, RWD) makes 552 hp at 6,650 rpm, and 465 lb-ft of torque. It gets 14 mpg in the city, and 21 on the highway.</template>
<template data-gti-details="26">The <strong>Base Coupe</strong> (coupe, RWD) makes 568 hp at 6,650 rpm, and 465 lb-ft of torque. It gets 13 mpg in the city, and 21 on the highway.</template>
<template data-gti-details="27">The <strong>V8 GT (Manual) Coupe</strong> (coupe, RWD) makes 430 hp at 7,300 rpm, and 361 lb-ft of torque. It gets 13 mpg in the city, and 19 on the highway.</template>
<template data-gti-details="28">The <strong>Z06 Coupe</strong> (coupe, RWD) makes 650 hp at 6,400 rpm, and 650 lb-ft of torque. It gets 15 mpg in the city, and 22 on the highway.</template>
<template data-gti-details="29">The <strong>GT Coupe</strong> (coupe, RWD) makes 645 hp at 5,000 rpm, and 600 lb-ft of torque. It gets 12 mpg in the city, and 19 on the highway.</template>
<template data-gti-details="30">The <strong>4.2 (Manual) Coupe</strong> (coupe, AWD) makes 430 hp at 7,900 rpm, and 317 lb-ft of torque. It gets 11 mpg in the city, and 20 on the highway.</template>
<template data-gti-details="31">The <strong>Quattro Hatchback</strong> (hatchback, AWD) makes 560 hp at 5,700 rpm, and 516 lb-ft of torque. It gets 15 mpg in the city, and 25 on the highway.</template>
<template data-gti-details="32">The <strong>Premium Plus quattro Sedan</strong> (sedan, AWD) makes 450 hp at 5,800 rpm, and 406 lb-ft of torque. It gets 18 mpg in the city, and 27 on the highway.</template>
<template data-gti-details="33">The <strong>Prestige quattro Hatchback</strong> (hatchback, AWD) makes 450 hp at 5,800 rpm, and 406 lb-ft of torque. It gets 17 mpg in the city, and 27 on the highway.</template>
<template data-gti-details="34">The <strong>Base Sedan</strong> (sedan, AWD) makes 520 hp at 5,800 rpm, and 481 lb-ft of torque. It gets 15 mpg in the city, and 25 on the highway.</template>
<template data-gti-details="35">The <strong>2+2 Coupe</strong> (coupe, RWD) makes 400 hp at 7,000 rpm, and 302 lb-ft of torque. It gets 16 mpg in the city, and 24 on the highway.</template>
<template data-gti-details="36">The <strong>Base (Manual) Coupe</strong> (coupe, RWD) makes 340 hp at 6,500 rpm, and 332 lb-ft of torque. It gets 16 mpg in the city, and 24 on the highway.</template>
<template data-gti-details="37">The <strong>S Coupe</strong> (coupe, RWD) makes 503 hp at 6,250 rpm, and 479 lb-ft of torque. It gets 16 mpg in the city, and 22 on the highway.</template>
<template data-gti-details="38">The <strong>SL400 Convertible</strong> (convertible, RWD) makes 329 hp at 5,250 rpm, and 354 lb-ft of torque. It gets 20 mpg in the city, and 27 on the highway.</template>
<template data-gti-details="39">The <strong>75D</strong> (sedan, AWD) makes 259 hp at 6,100 rpm, and 243 lb-ft of torque.</template>
<template data-gti-details="40">The <strong>Base Convertible</strong> (convertible, RWD) makes 300 hp at 6,500 rpm, and 280 lb-ft of torque. It gets 21 mpg in the city, and 28 on the highway.</template>
<template data-gti-details="41">The <strong>Base Coupe</strong> (coupe, RWD) makes 300 hp at 6,500 rpm, and 280 lb-ft of torque. It gets 20 mpg in the city, and 29 on the highway.</template>
<template data-gti-details="42">The <strong>Carrera Coupe</strong> (coupe, RWD) makes 350 hp at 7,400 rpm, and 287 lb-ft of torque. It gets 20 mpg in the city, and 28 on the highway.</template>
<template data-gti-details="43">The <strong>Base Sedan</strong> (sedan, RWD) makes 310 hp at 6,200 rpm, and 295 lb-ft of torque. It gets 18 mpg in the city, and 28 on the highway.</template>
<template data-gti-details="44">The <strong>Base Coupe</strong> (coupe, RWD) makes 570 hp at 7,500 rpm, and 443 lb-ft of torque. It gets 16 mpg in the city, and 23 on the highway.</template>
<template data-gti-details="45">The <strong>Base Convertible</strong> (convertible, RWD) makes 563 hp at 5,250 rpm, and 575 lb-ft of torque. It gets 12 mpg in the city, and 19 on the highway.</template>
<template data-gti-details="46">The <strong>Base Coupe</strong> (coupe, RWD) makes 624 hp at 5,600 rpm, and 590 lb-ft of torque. It gets 13 mpg in the city, and 21 on the highway.</template>
<script type="application/json" data-gti-spec>{"version":1,"nrows":47,"columns":[{"id":"model","role":"stub","kind":"string","align":"left","header":null,"sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"mfr","role":"data","kind":"string","align":"left","header":"mfr","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"year","role":"data","kind":"number","align":"right","header":"year","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"hp","role":"data","kind":"number","align":"right","header":"hp","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"trq","role":"data","kind":"number","align":"right","header":"trq","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"ctry_origin","role":"data","kind":"string","align":"left","header":"ctry_origin","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"msrp","role":"data","kind":"number","align":"right","header":"msrp","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null}],"query_columns":[],"spanners":[],"stub":{"columns":["model"],"groups_as_column":false},"groups":[],"body":[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46],"ranks":{"model":[20,1,2,0,3,11,22,19,18,27,32,21,10,26,23,12,25,34,24,5,46,28,29,30,14,37,42,43,13,44,35,36,38,39,40,16,17,9,41,31,6,7,8,33,4,15,45],"mfr":[8,7,7,7,7,7,7,7,7,7,0,15,10,10,10,4,12,12,12,3,3,3,3,3,1,1,1,1,5,6,2,2,2,2,2,11,9,14,14,18,16,16,16,16,13,17,17],"year":[3,1,1,0,2,1,3,1,1,1,3,2,1,1,0,2,2,2,2,2,2,2,2,2,3,2,2,2,2,3,1,2,2,2,2,3,2,2,2,3,3,3,2,2,2,2,2],"hp":[33,28,23,23,36,21,37,35,39,40,27,18,38,30,19,15,14,10,6,3,8,11,22,22,29,20,25,12,34,32,12,22,13,13,17,9,5,16,4,0,1,1,7,2,26,24,31],"trq":[29,12,12,12,31,30,27,24,26,36,19,16,25,14,12,22,11,13,10,6,15,13,23,23,28,18,18,9,35,34,5,28,13,13,21,4,7,20,8,0,1,1,2,3,17,32,33],"ctry_origin":[4,1,1,1,1,1,1,1,1,1,2,2,1,1,1,3,1,1,1,0,0,0,0,0,3,3,3,3,4,4,0,0,0,0,0,3,3,0,0,4,0,0,0,0,3,3,3],"msrp":[45,38,36,33,35,30,40,39,42,46,26,17,44,34,28,29,24,16,4,7,25,3,14,20,32,31,37,18,12,15,22,19,5,9,21,13,2,23,11,6,1,0,10,8,27,43,41]},"striping":{"stub":false,"body":false},"controls":{"sorting":true,"search":true,"resizing":true,"selection":null,"bar":true},"pagination":{"enabled":true,"page_size":10,"page_sizes":[10,25,50,100],"size_select":true,"info":true,"type":"jump"},"display":{"highlight":true,"compact":false,"wrap":"auto","monospace":false,"parts":false,"row_numbers":false,"row_start":0,"dimensions":false,"data_kind":"Polars DataFrame"},"layout":{"height":null,"responsive":"auto","stack_below":420},"filters":[{"column":"mfr","type":"facet","values":["Acura","Aston Martin","Audi","BMW","Bentley","Chevrolet","Dodge","Ferrari","Ford","Jaguar","Lamborghini","Lotus","Maserati","McLaren","Mercedes-Benz","Nissan","Porsche","Rolls-Royce","Tesla"],"missing":[]}],"profiles":[{"column":"hp","plot":"histogram","values":[259.0,300.0,310.0,315.0,329.0,340.0,345.0,350.0,357.0,400.0,404.0,425.0,430.0,450.0,454.0,500.0,503.0,520.0,545.0,550.0,552.0,553.0,560.0,562.0,563.0,568.0,570.0,573.0,597.0,608.0,610.0,624.0,645.0,647.0,650.0,652.0,661.0,680.0,700.0,731.0,949.0]},{"column":"msrp","plot":"histogram","values":[53900.0,56000.0,65000.0,65700.0,70600.0,70900.0,74500.0,77300.0,78100.0,82900.0,84300.0,85050.0,88345.0,91900.0,94100.0,95895.0,99900.0,101770.0,103300.0,108900.0,113400.0,114900.0,115900.0,129900.0,132825.0,140700.0,156000.0,184900.0,191900.0,198500.0,198973.0,205300.0,211195.0,233509.0,237250.0,245400.0,263553.0,287250.0,291744.0,295000.0,298000.0,304350.0,319995.0,335000.0,397500.0,447000.0,1416362.0]}],"view":{"filter":null,"sort":[],"hidden":[],"group_by":null},"export":{"formats":[],"filename":"table","code":null},"view_state":{"url":false,"storage":false,"key":null,"undo":false},"details":[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46],"link":null,"colors":[]}</script>
</gt-table>

A double click (or a double tap) on a profile opens a larger view of it
beneath the column's label. The larger view gives the profile's caption
in full, which a narrow column may have to shorten, and draws its plot
with axes and with the number of rows in each bar. Pointing at a bar, in
either the small profile or the larger view, shows the range of values
that it covers and how many rows fall within it.

<p style="text-align: center;"><img src="assets/gti-profiles.webp" alt="Two enlarged column profiles from the table of GT cars, each opened beneath the column labels. The horsepower view is a histogram of 47 rows, from 259 to 949, with a count axis, and the price view is a histogram from \$53,900 to \$1,416,362, in which most of the cars sit at the low end of the range."></p>

For looking through a dataset rather than presenting it,
`GTI(df, preset="explorer")` sets up a table in which every column can
be filtered, profiled, hidden, and moved, the rows are compact and one
line high in a monospaced font, and the rows can be downloaded as CSV.
The preset also turns on `i_inspect()`, which numbers the rows by their
position in the data, shows each column's data type under its label,
tints missing values, and adds a status line above the table that names
the kind of data and how many of its rows and columns remain. Here is
the `metro` dataset of Paris Métro stations, with nothing added but the
preset:

```python
metro = data.pl.metro.select(
    "name", "lines", "connect_rer", "passengers", "latitude", "longitude"
)

GTI(metro, preset="explorer")
```

<gt-table data-gti-bar data-gti-nowrap data-gti-monospace>
<div id="schhhocxth" style="padding-left:0px;padding-right:0px;padding-top:10px;padding-bottom:10px;overflow-x:auto;overflow-y:auto;width:auto;height:auto;">
<style>
#schhhocxth table {
          font-family: var(--gt-font-family, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif);
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
#schhhocxth {
  --_gt-background: var(--gt-table-background-color, var(--gt-color-background, #FFFFFF));
  --_gt-border: var(--gt-color-border, #D3D3D3);
  --_gt-border-strong: var(--gt-color-border-strong, #A8A8A8);
  --_gt-stripe: var(--gt-color-stripe, #F4F4F4);
  --_gt-text-dark: var(--gt-table-font-color, var(--gt-color-foreground, #333333));
  --_gt-text-light: var(--gt-table-font-color-light, #FFFFFF);
  --_gt-font-color-table: var(--_gt-text-dark);
  --_gt-font-color-heading: var(--_gt-text-dark);
  --_gt-font-color-column-labels: var(--_gt-text-dark);
  --_gt-font-color-row-group: var(--_gt-text-dark);
  --_gt-font-color-stub: var(--_gt-text-dark);
  --_gt-font-color-stub-row-group: var(--_gt-text-dark);
  --_gt-font-color-summary-row: var(--_gt-text-dark);
  --_gt-font-color-grand-summary-row: var(--_gt-text-dark);
  --_gt-font-color-footnotes: var(--_gt-text-dark);
  --_gt-font-color-source-notes: var(--_gt-text-dark);
  --_gt-font-color-row-striping: var(--_gt-text-dark);
  --gt-row-group-padding: 4px;
  --gt-data-row-padding: 4px;
  --gt-summary-row-padding: 4px;
  --gt-grand-summary-row-padding: 4px;
}
@supports (color: light-dark(#000, #fff)) {
  #schhhocxth {
    --_gt-background: light-dark(var(--gt-table-background-color, var(--gt-color-background, #FFFFFF)), var(--gt-table-background-color, var(--gt-color-background, #1E1E1E)));
    --_gt-border: light-dark(var(--gt-color-border, #D3D3D3), var(--gt-color-border, #4A4A4A));
    --_gt-border-strong: light-dark(var(--gt-color-border-strong, #A8A8A8), var(--gt-color-border-strong, #6E6E6E));
    --_gt-stripe: light-dark(var(--gt-color-stripe, #F4F4F4), var(--gt-color-stripe, #2A2A2A));
    --_gt-text-dark: light-dark(var(--gt-table-font-color, var(--gt-color-foreground, #333333)), var(--gt-table-font-color, #333333));
    --_gt-text-light: light-dark(var(--gt-table-font-color-light, #FFFFFF), var(--gt-table-font-color-light, var(--gt-color-foreground, #E0E0E0)));
    --_gt-font-color-table: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-heading: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-column-labels: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-grand-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-footnotes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-source-notes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-striping: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
  }
}
@layer {
  body[data-jp-theme-light="false"] #schhhocxth,
  body.vscode-dark #schhhocxth,
  body.vscode-high-contrast:not(.vscode-high-contrast-light) #schhhocxth,
  body.quarto-dark #schhhocxth,
  [data-bs-theme="dark"] #schhhocxth,
  body.dark-theme[data-theme="dark"] #schhhocxth {
    color-scheme: dark;
  }
  body[data-jp-theme-light="true"] #schhhocxth,
  body.vscode-light #schhhocxth,
  body.vscode-high-contrast-light #schhhocxth,
  body.quarto-light #schhhocxth,
  [data-bs-theme="light"] #schhhocxth,
  body.light-theme[data-theme="light"] #schhhocxth {
    color-scheme: light;
  }
}
@scope (body[data-jp-theme-light="false"], body.vscode-dark, body.vscode-high-contrast:not(.vscode-high-contrast-light), body.quarto-dark, [data-bs-theme="dark"], body.dark-theme[data-theme="dark"]) {
  #schhhocxth {
    color-scheme: dark;
  }
}
@scope (body[data-jp-theme-light="true"], body.vscode-light, body.vscode-high-contrast-light, body.quarto-light, [data-bs-theme="light"], body.light-theme[data-theme="light"]) {
  #schhhocxth {
    color-scheme: light;
  }
}
#schhhocxth thead, #schhhocxth tbody, #schhhocxth tfoot, #schhhocxth tr, #schhhocxth td, #schhhocxth th { border-style: none; }
#schhhocxth tr { background-color: transparent; }
#schhhocxth p { margin: 0; padding: 0; }
 #schhhocxth .gt_table { display: table; border-collapse: collapse; line-height: normal; margin-left: var(--gt-table-margin-left, auto); margin-right: var(--gt-table-margin-right, auto); color: var(--_gt-font-color-table); font-size: var(--gt-table-font-size, var(--gt-font-size, 16px)); font-weight: var(--gt-table-font-weight, normal); font-style: var(--gt-table-font-style, normal); background-color: var(--_gt-background); width: var(--gt-table-width, auto); border-top-style: var(--gt-table-border-top-style, solid); border-top-width: var(--gt-table-border-top-width, 2px); border-top-color: var(--gt-table-border-top-color, var(--_gt-border-strong)); border-right-style: var(--gt-table-border-right-style, none); border-right-width: var(--gt-table-border-right-width, 2px); border-right-color: var(--gt-table-border-right-color, var(--_gt-border)); border-bottom-style: var(--gt-table-border-bottom-style, solid); border-bottom-width: var(--gt-table-border-bottom-width, 2px); border-bottom-color: var(--gt-table-border-bottom-color, var(--_gt-border-strong)); border-left-style: var(--gt-table-border-left-style, none); border-left-width: var(--gt-table-border-left-width, 2px); border-left-color: var(--gt-table-border-left-color, var(--_gt-border)); }
 #schhhocxth .gt_caption { padding-top: 4px; padding-bottom: 4px; }
 #schhhocxth .gt_title { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-title-font-size, 125%); font-weight: var(--gt-heading-title-font-weight, initial); padding-top: var(--gt-heading-padding, 4px); padding-bottom: var(--gt-heading-padding, 4px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-bottom-color: var(--_gt-background); border-bottom-width: 0; }
 #schhhocxth .gt_subtitle { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-subtitle-font-size, 85%); font-weight: var(--gt-heading-subtitle-font-weight, initial); padding-top: calc(var(--gt-heading-padding, 4px) - 1px); padding-bottom: calc(var(--gt-heading-padding, 4px) + 1px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-top-color: var(--_gt-background); border-top-width: 0; }
 #schhhocxth .gt_heading { background-color: var(--gt-heading-background-color, var(--_gt-background)); text-align: var(--gt-heading-align, center); border-bottom-color: var(--_gt-background); border-left-style: var(--gt-heading-border-lr-style, none); border-left-width: var(--gt-heading-border-lr-width, 1px); border-left-color: var(--gt-heading-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-heading-border-lr-style, none); border-right-width: var(--gt-heading-border-lr-width, 1px); border-right-color: var(--gt-heading-border-lr-color, var(--_gt-border)); }
 #schhhocxth .gt_bottom_border { border-bottom-style: var(--gt-heading-border-bottom-style, solid); border-bottom-width: var(--gt-heading-border-bottom-width, 2px); border-bottom-color: var(--gt-heading-border-bottom-color, var(--_gt-border)); }
 #schhhocxth .gt_col_headings { border-top-style: var(--gt-column-labels-border-top-style, solid); border-top-width: var(--gt-column-labels-border-top-width, 2px); border-top-color: var(--gt-column-labels-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-column-labels-border-lr-style, none); border-left-width: var(--gt-column-labels-border-lr-width, 1px); border-left-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-border-lr-style, none); border-right-width: var(--gt-column-labels-border-lr-width, 1px); border-right-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); }
 #schhhocxth .gt_col_heading { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); border-left-style: var(--gt-column-labels-vlines-style, none); border-left-width: var(--gt-column-labels-vlines-width, 1px); border-left-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-vlines-style, none); border-right-width: var(--gt-column-labels-vlines-width, 1px); border-right-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: calc(var(--gt-column-labels-padding, 5px) + 1px); padding-left: var(--gt-column-labels-padding-horizontal, 5px); padding-right: var(--gt-column-labels-padding-horizontal, 5px); overflow-x: hidden; }
 #schhhocxth .gt_column_spanner_outer { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); padding-top: 0; padding-bottom: 0; padding-left: 4px; padding-right: 4px; }
 #schhhocxth .gt_column_spanner_outer:first-child { padding-left: 0; }
 #schhhocxth .gt_column_spanner_outer:last-child { padding-right: 0; }
 #schhhocxth .gt_column_spanner { border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: var(--gt-column-labels-padding, 5px); overflow-x: hidden; display: inline-block; width: 100%; }
 #schhhocxth .gt_spanner_row { border-bottom-style: hidden; }
 #schhhocxth .gt_group_heading { padding-top: var(--gt-row-group-padding, 8px); padding-bottom: var(--gt-row-group-padding, 8px); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); text-transform: var(--gt-row-group-text-transform, inherit); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-row-group-border-left-style, none); border-left-width: var(--gt-row-group-border-left-width, 1px); border-left-color: var(--gt-row-group-border-left-color, var(--_gt-border)); border-right-style: var(--gt-row-group-border-right-style, none); border-right-width: var(--gt-row-group-border-right-width, 1px); border-right-color: var(--gt-row-group-border-right-color, var(--_gt-border)); vertical-align: middle; text-align: left; }
 #schhhocxth .gt_empty_group_heading { padding: 0.5px; color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); vertical-align: middle; }
 #schhhocxth .gt_from_md> :first-child { margin-top: 0; }
 #schhhocxth .gt_from_md> :last-child { margin-bottom: 0; }
 #schhhocxth .gt_row { padding-top: var(--gt-data-row-padding, 8px); padding-bottom: var(--gt-data-row-padding, 8px); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); margin: 10px; border-top-style: var(--gt-table-body-hlines-style, solid); border-top-width: var(--gt-table-body-hlines-width, 1px); border-top-color: var(--gt-table-body-hlines-color, var(--_gt-border)); border-left-style: var(--gt-table-body-vlines-style, none); border-left-width: var(--gt-table-body-vlines-width, 1px); border-left-color: var(--gt-table-body-vlines-color, var(--_gt-border)); border-right-style: var(--gt-table-body-vlines-style, none); border-right-width: var(--gt-table-body-vlines-width, 1px); border-right-color: var(--gt-table-body-vlines-color, var(--_gt-border)); vertical-align: middle; overflow-x: hidden; }
 #schhhocxth .gt_stub { color: var(--_gt-font-color-stub); background-color: var(--gt-stub-background-color, var(--_gt-background)); font-size: var(--gt-stub-font-size, 100%); font-weight: var(--gt-stub-font-weight, initial); text-transform: var(--gt-stub-text-transform, inherit); border-right-style: var(--gt-stub-border-style, solid); border-right-width: var(--gt-stub-border-width, 2px); border-right-color: var(--gt-stub-border-color, var(--_gt-border)); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); }
 #schhhocxth .gt_indent_1 { text-indent: var(--gt-stub-indent-length, 5px); }
 #schhhocxth .gt_indent_2 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 2); }
 #schhhocxth .gt_indent_3 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 3); }
 #schhhocxth .gt_indent_4 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 4); }
 #schhhocxth .gt_indent_5 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 5); }
 #schhhocxth .gt_stub_row_group { color: var(--_gt-font-color-stub-row-group); background-color: var(--gt-stub-row-group-background-color, var(--_gt-background)); font-size: var(--gt-stub-row-group-font-size, 100%); font-weight: var(--gt-stub-row-group-font-weight, initial); text-transform: var(--gt-stub-row-group-text-transform, inherit); border-right-style: var(--gt-stub-row-group-border-style, solid); border-right-width: var(--gt-stub-row-group-border-width, 2px); border-right-color: var(--gt-stub-row-group-border-color, var(--_gt-border)); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); vertical-align: top; }
 #schhhocxth .gt_row_group_first td { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #schhhocxth .gt_row_group_first th { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #schhhocxth .gt_striped { color: var(--_gt-font-color-row-striping); background-color: var(--gt-row-striping-background-color, var(--_gt-stripe)); }
 #schhhocxth .gt_table_body { border-top-style: var(--gt-table-body-border-top-style, solid); border-top-width: var(--gt-table-body-border-top-width, 2px); border-top-color: var(--gt-table-body-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-table-body-border-bottom-style, solid); border-bottom-width: var(--gt-table-body-border-bottom-width, 2px); border-bottom-color: var(--gt-table-body-border-bottom-color, var(--_gt-border)); }
 #schhhocxth .gt_summary_row { color: var(--_gt-font-color-summary-row); background-color: var(--gt-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-summary-row-text-transform, inherit); padding-top: var(--gt-summary-row-padding, 8px); padding-bottom: var(--gt-summary-row-padding, 8px); padding-left: var(--gt-summary-row-padding-horizontal, 5px); padding-right: var(--gt-summary-row-padding-horizontal, 5px); }
 #schhhocxth .gt_first_summary_row { border-top-style: var(--gt-summary-row-border-style, solid); border-top-width: var(--gt-summary-row-border-width, 2px); border-top-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #schhhocxth .gt_last_summary_row_top { border-bottom-style: var(--gt-summary-row-border-style, solid); border-bottom-width: var(--gt-summary-row-border-width, 2px); border-bottom-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #schhhocxth .gt_grand_summary_row { color: var(--_gt-font-color-grand-summary-row); background-color: var(--gt-grand-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-grand-summary-row-text-transform, inherit); padding-top: var(--gt-grand-summary-row-padding, 8px); padding-bottom: var(--gt-grand-summary-row-padding, 8px); padding-left: var(--gt-grand-summary-row-padding-horizontal, 5px); padding-right: var(--gt-grand-summary-row-padding-horizontal, 5px); }
 #schhhocxth .gt_first_grand_summary_row_bottom { border-top-style: var(--gt-grand-summary-row-border-style, double); border-top-width: var(--gt-grand-summary-row-border-width, 6px); border-top-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #schhhocxth .gt_last_grand_summary_row_top { border-bottom-style: var(--gt-grand-summary-row-border-style, double); border-bottom-width: var(--gt-grand-summary-row-border-width, 6px); border-bottom-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #schhhocxth .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #schhhocxth .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #schhhocxth .gt_left { text-align: left; }
 #schhhocxth .gt_center { text-align: center; }
 #schhhocxth .gt_right { text-align: right; font-variant-numeric: tabular-nums; }
 #schhhocxth .gt_font_normal { font-weight: normal; }
 #schhhocxth .gt_font_bold { font-weight: bold; }
 #schhhocxth .gt_font_italic { font-style: italic; }
 #schhhocxth .gt_super { font-size: 65%; }
 #schhhocxth .gt_footnotes { color: var(--_gt-font-color-footnotes); background-color: var(--gt-footnotes-background-color, var(--_gt-background)); border-bottom-style: none; border-bottom-width: 2px; border-bottom-color: #D3D3D3; border-left-style: none; border-left-width: 2px; border-left-color: #D3D3D3; border-right-style: none; border-right-width: 2px; border-right-color: #D3D3D3; }
 #schhhocxth .gt_footnote { margin: 0px; font-size: 90%; padding-top: 4px; padding-bottom: 4px; padding-left: 5px; padding-right: 5px; }
 #schhhocxth .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #schhhocxth .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #schhhocxth .gt_footnote_marks { font-size: 75%; vertical-align: 0.4em; position: initial; }
 #schhhocxth .gt_asterisk { font-size: 100%; vertical-align: 0; }
 #schhhocxth .gt_table a { color: inherit; font-weight: inherit; text-decoration: underline; text-underline-position: under; text-underline-offset: auto; }
</style>
<table class="gt_table" data-quarto-disable-processing="true" data-quarto-bootstrap="false">
<thead>
<tr class="gt_col_headings">
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="name">name</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="lines">lines</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="connect_rer">connect_rer</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="passengers">passengers</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="latitude">latitude</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="longitude">longitude</th>
</tr>
</thead>
<tbody class="gt_table_body">
  <tr>
    <td headers="name" class="gt_row gt_left">Argentine</td>
    <td headers="lines" class="gt_row gt_left">1</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2079212</td>
    <td headers="latitude" class="gt_row gt_right">48.875278</td>
    <td headers="longitude" class="gt_row gt_right">2.29</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Bastille</td>
    <td headers="lines" class="gt_row gt_left">1, 5, 8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">8069243</td>
    <td headers="latitude" class="gt_row gt_right">48.853082</td>
    <td headers="longitude" class="gt_row gt_right">2.369077</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Bérault</td>
    <td headers="lines" class="gt_row gt_left">1</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2106827</td>
    <td headers="latitude" class="gt_row gt_right">48.845278</td>
    <td headers="longitude" class="gt_row gt_right">2.428333</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Champs-Élysées—Clemenceau</td>
    <td headers="lines" class="gt_row gt_left">1, 13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1909005</td>
    <td headers="latitude" class="gt_row gt_right">48.8675</td>
    <td headers="longitude" class="gt_row gt_right">2.3135</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Charles de Gaulle—Étoile</td>
    <td headers="lines" class="gt_row gt_left">1, 2, 6</td>
    <td headers="connect_rer" class="gt_row gt_left">A</td>
    <td headers="passengers" class="gt_row gt_right">4291663</td>
    <td headers="latitude" class="gt_row gt_right">48.873889</td>
    <td headers="longitude" class="gt_row gt_right">2.295</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Château de Vincennes</td>
    <td headers="lines" class="gt_row gt_left">1</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3617738</td>
    <td headers="latitude" class="gt_row gt_right">48.844444</td>
    <td headers="longitude" class="gt_row gt_right">2.44</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Châtelet</td>
    <td headers="lines" class="gt_row gt_left">1, 4, 7, 11, 14</td>
    <td headers="connect_rer" class="gt_row gt_left">A, B, D</td>
    <td headers="passengers" class="gt_row gt_right">8350794</td>
    <td headers="latitude" class="gt_row gt_right">48.858352</td>
    <td headers="longitude" class="gt_row gt_right">2.347324</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Concorde</td>
    <td headers="lines" class="gt_row gt_left">1, 8, 12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3401219</td>
    <td headers="latitude" class="gt_row gt_right">48.86541</td>
    <td headers="longitude" class="gt_row gt_right">2.32111</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Esplanade de La Défense</td>
    <td headers="lines" class="gt_row gt_left">1</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4708183</td>
    <td headers="latitude" class="gt_row gt_right">48.888333</td>
    <td headers="longitude" class="gt_row gt_right">2.25</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Franklin D. Roosevelt</td>
    <td headers="lines" class="gt_row gt_left">1, 9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">6173830</td>
    <td headers="latitude" class="gt_row gt_right">48.868977</td>
    <td headers="longitude" class="gt_row gt_right">2.30989</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Gare de Lyon</td>
    <td headers="lines" class="gt_row gt_left">1, 14</td>
    <td headers="connect_rer" class="gt_row gt_left">A, D</td>
    <td headers="passengers" class="gt_row gt_right">28640475</td>
    <td headers="latitude" class="gt_row gt_right">48.844722</td>
    <td headers="longitude" class="gt_row gt_right">2.373889</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">George V</td>
    <td headers="lines" class="gt_row gt_left">1</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3842260</td>
    <td headers="latitude" class="gt_row gt_right">48.871944</td>
    <td headers="longitude" class="gt_row gt_right">2.300556</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Hôtel de Ville</td>
    <td headers="lines" class="gt_row gt_left">1, 11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">7251729</td>
    <td headers="latitude" class="gt_row gt_right">48.857487</td>
    <td headers="longitude" class="gt_row gt_right">2.351525</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">La Défense</td>
    <td headers="lines" class="gt_row gt_left">1</td>
    <td headers="connect_rer" class="gt_row gt_left">A, E</td>
    <td headers="passengers" class="gt_row gt_right">9256802</td>
    <td headers="latitude" class="gt_row gt_right">48.891852</td>
    <td headers="longitude" class="gt_row gt_right">2.238539</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Les Sablons</td>
    <td headers="lines" class="gt_row gt_left">1</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3954920</td>
    <td headers="latitude" class="gt_row gt_right">48.880833</td>
    <td headers="longitude" class="gt_row gt_right">2.272222</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Louvre—Rivoli</td>
    <td headers="lines" class="gt_row gt_left">1</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1869612</td>
    <td headers="latitude" class="gt_row gt_right">48.86108</td>
    <td headers="longitude" class="gt_row gt_right">2.340283</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Nation</td>
    <td headers="lines" class="gt_row gt_left">1, 2, 6, 9</td>
    <td headers="connect_rer" class="gt_row gt_left">A</td>
    <td headers="passengers" class="gt_row gt_right">6050797</td>
    <td headers="latitude" class="gt_row gt_right">48.848333</td>
    <td headers="longitude" class="gt_row gt_right">2.395833</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Palais Royal–Musée du Louvre</td>
    <td headers="lines" class="gt_row gt_left">1, 7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4822599</td>
    <td headers="latitude" class="gt_row gt_right">48.862644</td>
    <td headers="longitude" class="gt_row gt_right">2.336578</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pont de Neuilly</td>
    <td headers="lines" class="gt_row gt_left">1</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4809503</td>
    <td headers="latitude" class="gt_row gt_right">48.885</td>
    <td headers="longitude" class="gt_row gt_right">2.259722</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de Vincennes</td>
    <td headers="lines" class="gt_row gt_left">1</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">5446602</td>
    <td headers="latitude" class="gt_row gt_right">48.847326</td>
    <td headers="longitude" class="gt_row gt_right">2.407759</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte Maillot</td>
    <td headers="lines" class="gt_row gt_left">1</td>
    <td headers="connect_rer" class="gt_row gt_left">C, E</td>
    <td headers="passengers" class="gt_row gt_right">4138301</td>
    <td headers="latitude" class="gt_row gt_right">48.878056</td>
    <td headers="longitude" class="gt_row gt_right">2.281944</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Reuilly—Diderot</td>
    <td headers="lines" class="gt_row gt_left">1, 8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4580091</td>
    <td headers="latitude" class="gt_row gt_right">48.846944</td>
    <td headers="longitude" class="gt_row gt_right">2.386389</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Mandé</td>
    <td headers="lines" class="gt_row gt_left">1</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3944640</td>
    <td headers="latitude" class="gt_row gt_right">48.846111</td>
    <td headers="longitude" class="gt_row gt_right">2.418889</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Paul</td>
    <td headers="lines" class="gt_row gt_left">1</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4295823</td>
    <td headers="latitude" class="gt_row gt_right">48.855214</td>
    <td headers="longitude" class="gt_row gt_right">2.360859</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Tuileries</td>
    <td headers="lines" class="gt_row gt_left">1</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1859552</td>
    <td headers="latitude" class="gt_row gt_right">48.864531</td>
    <td headers="longitude" class="gt_row gt_right">2.329617</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Alexandre Dumas</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2476608</td>
    <td headers="latitude" class="gt_row gt_right">48.855907</td>
    <td headers="longitude" class="gt_row gt_right">2.39479</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Anvers</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3420749</td>
    <td headers="latitude" class="gt_row gt_right">48.883007</td>
    <td headers="longitude" class="gt_row gt_right">2.344849</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Avron</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1345521</td>
    <td headers="latitude" class="gt_row gt_right">48.85194</td>
    <td headers="longitude" class="gt_row gt_right">2.397863</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Barbès—Rochechouart</td>
    <td headers="lines" class="gt_row gt_left">2, 4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">5390939</td>
    <td headers="latitude" class="gt_row gt_right">48.883611</td>
    <td headers="longitude" class="gt_row gt_right">2.350556</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Belleville</td>
    <td headers="lines" class="gt_row gt_left">2, 11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">7314438</td>
    <td headers="latitude" class="gt_row gt_right">48.872083</td>
    <td headers="longitude" class="gt_row gt_right">2.376947</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Blanche</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2167570</td>
    <td headers="latitude" class="gt_row gt_right">48.883459</td>
    <td headers="longitude" class="gt_row gt_right">2.333703</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Colonel Fabien</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3043606</td>
    <td headers="latitude" class="gt_row gt_right">48.877136</td>
    <td headers="longitude" class="gt_row gt_right">2.37116</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Courcelles</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1583429</td>
    <td headers="latitude" class="gt_row gt_right">48.879167</td>
    <td headers="longitude" class="gt_row gt_right">2.304167</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Couronnes</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2151515</td>
    <td headers="latitude" class="gt_row gt_right">48.869521</td>
    <td headers="longitude" class="gt_row gt_right">2.379861</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Jaurès</td>
    <td headers="lines" class="gt_row gt_left">2, 5, 7bis</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4055461</td>
    <td headers="latitude" class="gt_row gt_right">48.88292</td>
    <td headers="longitude" class="gt_row gt_right">2.37067</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">La Chapelle</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">B, D, E</td>
    <td headers="passengers" class="gt_row gt_right">4855531</td>
    <td headers="latitude" class="gt_row gt_right">48.884411</td>
    <td headers="longitude" class="gt_row gt_right">2.360288</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Ménilmontant</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2847264</td>
    <td headers="latitude" class="gt_row gt_right">48.866248</td>
    <td headers="longitude" class="gt_row gt_right">2.383618</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Monceau</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1148677</td>
    <td headers="latitude" class="gt_row gt_right">48.88</td>
    <td headers="longitude" class="gt_row gt_right">2.308333</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Père Lachaise</td>
    <td headers="lines" class="gt_row gt_left">2, 3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3465307</td>
    <td headers="latitude" class="gt_row gt_right">48.862921</td>
    <td headers="longitude" class="gt_row gt_right">2.387388</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Philippe Auguste</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1262653</td>
    <td headers="latitude" class="gt_row gt_right">48.858021</td>
    <td headers="longitude" class="gt_row gt_right">2.390938</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pigalle</td>
    <td headers="lines" class="gt_row gt_left">2, 12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3501831</td>
    <td headers="latitude" class="gt_row gt_right">48.882255</td>
    <td headers="longitude" class="gt_row gt_right">2.337573</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Place de Clichy</td>
    <td headers="lines" class="gt_row gt_left">2, 13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">5161932</td>
    <td headers="latitude" class="gt_row gt_right">48.883889</td>
    <td headers="longitude" class="gt_row gt_right">2.3275</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte Dauphine</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">C</td>
    <td headers="passengers" class="gt_row gt_right">2021656</td>
    <td headers="latitude" class="gt_row gt_right">48.87139</td>
    <td headers="longitude" class="gt_row gt_right">2.27667</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Rome</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1696331</td>
    <td headers="latitude" class="gt_row gt_right">48.882425</td>
    <td headers="longitude" class="gt_row gt_right">2.322052</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Stalingrad</td>
    <td headers="lines" class="gt_row gt_left">2, 5, 7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4924583</td>
    <td headers="latitude" class="gt_row gt_right">48.88429</td>
    <td headers="longitude" class="gt_row gt_right">2.36586</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Ternes</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2292256</td>
    <td headers="latitude" class="gt_row gt_right">48.877778</td>
    <td headers="longitude" class="gt_row gt_right">2.298611</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Victor Hugo</td>
    <td headers="lines" class="gt_row gt_left">2</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2801041</td>
    <td headers="latitude" class="gt_row gt_right">48.86972</td>
    <td headers="longitude" class="gt_row gt_right">2.285</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Villiers</td>
    <td headers="lines" class="gt_row gt_left">2, 3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3586376</td>
    <td headers="latitude" class="gt_row gt_right">48.88113</td>
    <td headers="longitude" class="gt_row gt_right">2.314867</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Anatole France</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2311825</td>
    <td headers="latitude" class="gt_row gt_right">48.892022</td>
    <td headers="longitude" class="gt_row gt_right">2.285536</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Arts et Métiers</td>
    <td headers="lines" class="gt_row gt_left">3, 11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2403042</td>
    <td headers="latitude" class="gt_row gt_right">48.8655</td>
    <td headers="longitude" class="gt_row gt_right">2.3561</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Bourse</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1725043</td>
    <td headers="latitude" class="gt_row gt_right">48.868738</td>
    <td headers="longitude" class="gt_row gt_right">2.34137</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Europe</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1106459</td>
    <td headers="latitude" class="gt_row gt_right">48.878821</td>
    <td headers="longitude" class="gt_row gt_right">2.32238</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Gallieni</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3899195</td>
    <td headers="latitude" class="gt_row gt_right">48.8635</td>
    <td headers="longitude" class="gt_row gt_right">2.41578</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Gambetta</td>
    <td headers="lines" class="gt_row gt_left">3, 3bis</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4796724</td>
    <td headers="latitude" class="gt_row gt_right">48.864947</td>
    <td headers="longitude" class="gt_row gt_right">2.398451</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Havre—Caumartin</td>
    <td headers="lines" class="gt_row gt_left">3, 9</td>
    <td headers="connect_rer" class="gt_row gt_left">A, E</td>
    <td headers="passengers" class="gt_row gt_right">5894982</td>
    <td headers="latitude" class="gt_row gt_right">48.873465</td>
    <td headers="longitude" class="gt_row gt_right">2.327968</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Louise Michel</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2319185</td>
    <td headers="latitude" class="gt_row gt_right">48.889273</td>
    <td headers="longitude" class="gt_row gt_right">2.288073</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Malesherbes</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1427143</td>
    <td headers="latitude" class="gt_row gt_right">48.882476</td>
    <td headers="longitude" class="gt_row gt_right">2.311002</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Opéra</td>
    <td headers="lines" class="gt_row gt_left">3, 7, 8</td>
    <td headers="connect_rer" class="gt_row gt_left">A</td>
    <td headers="passengers" class="gt_row gt_right">5193831</td>
    <td headers="latitude" class="gt_row gt_right">48.870636</td>
    <td headers="longitude" class="gt_row gt_right">2.332353</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Parmentier</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2037234</td>
    <td headers="latitude" class="gt_row gt_right">48.865299</td>
    <td headers="longitude" class="gt_row gt_right">2.374381</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pereire</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">C</td>
    <td headers="passengers" class="gt_row gt_right">3130190</td>
    <td headers="latitude" class="gt_row gt_right">48.884648</td>
    <td headers="longitude" class="gt_row gt_right">2.299211</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pont de Levallois—Bécon</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2984777</td>
    <td headers="latitude" class="gt_row gt_right">48.897313</td>
    <td headers="longitude" class="gt_row gt_right">2.280787</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de Bagnolet</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3085790</td>
    <td headers="latitude" class="gt_row gt_right">48.864565</td>
    <td headers="longitude" class="gt_row gt_right">2.407278</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de Champerret</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2101673</td>
    <td headers="latitude" class="gt_row gt_right">48.885851</td>
    <td headers="longitude" class="gt_row gt_right">2.293487</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Quatre-Septembre</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1165004</td>
    <td headers="latitude" class="gt_row gt_right">48.869574</td>
    <td headers="longitude" class="gt_row gt_right">2.336633</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Réaumur—Sébastopol</td>
    <td headers="lines" class="gt_row gt_left">3, 4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3579544</td>
    <td headers="latitude" class="gt_row gt_right">48.866111</td>
    <td headers="longitude" class="gt_row gt_right">2.3525</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">République</td>
    <td headers="lines" class="gt_row gt_left">3, 5, 8, 9, 11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">11079708</td>
    <td headers="latitude" class="gt_row gt_right">48.867503</td>
    <td headers="longitude" class="gt_row gt_right">2.363811</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Rue Saint-Maur</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2004445</td>
    <td headers="latitude" class="gt_row gt_right">48.864335</td>
    <td headers="longitude" class="gt_row gt_right">2.379448</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Lazare</td>
    <td headers="lines" class="gt_row gt_left">3, 12, 13, 14</td>
    <td headers="connect_rer" class="gt_row gt_left">E</td>
    <td headers="passengers" class="gt_row gt_right">33128384</td>
    <td headers="latitude" class="gt_row gt_right">48.87549</td>
    <td headers="longitude" class="gt_row gt_right">2.32664</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Sentier</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2222744</td>
    <td headers="latitude" class="gt_row gt_right">48.8676</td>
    <td headers="longitude" class="gt_row gt_right">2.3464</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Temple</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">891858</td>
    <td headers="latitude" class="gt_row gt_right">48.866488</td>
    <td headers="longitude" class="gt_row gt_right">2.360595</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Wagram</td>
    <td headers="lines" class="gt_row gt_left">3</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1508617</td>
    <td headers="latitude" class="gt_row gt_right">48.884057</td>
    <td headers="longitude" class="gt_row gt_right">2.303668</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pelleport</td>
    <td headers="lines" class="gt_row gt_left">3bis</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">229524</td>
    <td headers="latitude" class="gt_row gt_right">48.868671</td>
    <td headers="longitude" class="gt_row gt_right">2.401752</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte des Lilas</td>
    <td headers="lines" class="gt_row gt_left">3bis, 11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3105016</td>
    <td headers="latitude" class="gt_row gt_right">48.877183</td>
    <td headers="longitude" class="gt_row gt_right">2.406655</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Fargeau</td>
    <td headers="lines" class="gt_row gt_left">3bis</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">472258</td>
    <td headers="latitude" class="gt_row gt_right">48.872083</td>
    <td headers="longitude" class="gt_row gt_right">2.40452</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Alésia</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3098136</td>
    <td headers="latitude" class="gt_row gt_right">48.828333</td>
    <td headers="longitude" class="gt_row gt_right">2.326667</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Bagneux—Lucie Aubrac</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.8027</td>
    <td headers="longitude" class="gt_row gt_right">2.3173</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Barbara</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.8092</td>
    <td headers="longitude" class="gt_row gt_right">2.3176</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Château d&#x27;Eau</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2687103</td>
    <td headers="latitude" class="gt_row gt_right">48.872778</td>
    <td headers="longitude" class="gt_row gt_right">2.356111</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Château Rouge</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">5841122</td>
    <td headers="latitude" class="gt_row gt_right">48.886667</td>
    <td headers="longitude" class="gt_row gt_right">2.349444</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Cité</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1004657</td>
    <td headers="latitude" class="gt_row gt_right">48.855278</td>
    <td headers="longitude" class="gt_row gt_right">2.346389</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Denfert-Rochereau</td>
    <td headers="lines" class="gt_row gt_left">4, 6</td>
    <td headers="connect_rer" class="gt_row gt_left">B</td>
    <td headers="passengers" class="gt_row gt_right">2543959</td>
    <td headers="latitude" class="gt_row gt_right">48.833901</td>
    <td headers="longitude" class="gt_row gt_right">2.332728</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Étienne Marcel</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1705639</td>
    <td headers="latitude" class="gt_row gt_right">48.864167</td>
    <td headers="longitude" class="gt_row gt_right">2.350556</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Gare de l&#x27;Est</td>
    <td headers="lines" class="gt_row gt_left">4, 5, 7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">15538471</td>
    <td headers="latitude" class="gt_row gt_right">48.876111</td>
    <td headers="longitude" class="gt_row gt_right">2.358333</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Gare du Nord</td>
    <td headers="lines" class="gt_row gt_left">4, 5</td>
    <td headers="connect_rer" class="gt_row gt_left">B, D, E</td>
    <td headers="passengers" class="gt_row gt_right">34503097</td>
    <td headers="latitude" class="gt_row gt_right">48.880556</td>
    <td headers="longitude" class="gt_row gt_right">2.355</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Les Halles</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">A, B, D</td>
    <td headers="passengers" class="gt_row gt_right">10623876</td>
    <td headers="latitude" class="gt_row gt_right">48.8625</td>
    <td headers="longitude" class="gt_row gt_right">2.34611</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Mairie de Montrouge</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4316647</td>
    <td headers="latitude" class="gt_row gt_right">48.81843</td>
    <td headers="longitude" class="gt_row gt_right">2.31953</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Marcadet—Poissonniers</td>
    <td headers="lines" class="gt_row gt_left">4, 12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3982005</td>
    <td headers="latitude" class="gt_row gt_right">48.890278</td>
    <td headers="longitude" class="gt_row gt_right">2.35</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Montparnasse—Bienvenüe</td>
    <td headers="lines" class="gt_row gt_left">4, 6, 12, 13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">20407224</td>
    <td headers="latitude" class="gt_row gt_right">48.843466</td>
    <td headers="longitude" class="gt_row gt_right">2.323072</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Mouton-Duvernet</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1131403</td>
    <td headers="latitude" class="gt_row gt_right">48.832139</td>
    <td headers="longitude" class="gt_row gt_right">2.330325</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Odéon</td>
    <td headers="lines" class="gt_row gt_left">4, 10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3478491</td>
    <td headers="latitude" class="gt_row gt_right">48.851944</td>
    <td headers="longitude" class="gt_row gt_right">2.338889</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte d&#x27;Orléans</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4175817</td>
    <td headers="latitude" class="gt_row gt_right">48.823189</td>
    <td headers="longitude" class="gt_row gt_right">2.325364</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de Clignancourt</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">5611814</td>
    <td headers="latitude" class="gt_row gt_right">48.896944</td>
    <td headers="longitude" class="gt_row gt_right">2.345</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Raspail</td>
    <td headers="lines" class="gt_row gt_left">4, 6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1238357</td>
    <td headers="latitude" class="gt_row gt_right">48.839194</td>
    <td headers="longitude" class="gt_row gt_right">2.330606</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Germain-des-Prés</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2378860</td>
    <td headers="latitude" class="gt_row gt_right">48.853889</td>
    <td headers="longitude" class="gt_row gt_right">2.333333</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Michel</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">B, C</td>
    <td headers="passengers" class="gt_row gt_right">3747385</td>
    <td headers="latitude" class="gt_row gt_right">48.853611</td>
    <td headers="longitude" class="gt_row gt_right">2.343889</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Placide</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2391205</td>
    <td headers="latitude" class="gt_row gt_right">48.846844</td>
    <td headers="longitude" class="gt_row gt_right">2.326914</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Sulpice</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1571987</td>
    <td headers="latitude" class="gt_row gt_right">48.850909</td>
    <td headers="longitude" class="gt_row gt_right">2.330652</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Simplon</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2056501</td>
    <td headers="latitude" class="gt_row gt_right">48.893333</td>
    <td headers="longitude" class="gt_row gt_right">2.348333</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Strasbourg—Saint-Denis</td>
    <td headers="lines" class="gt_row gt_left">4, 8, 9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">6345770</td>
    <td headers="latitude" class="gt_row gt_right">48.869722</td>
    <td headers="longitude" class="gt_row gt_right">2.353889</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Vavin</td>
    <td headers="lines" class="gt_row gt_left">4</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1322588</td>
    <td headers="latitude" class="gt_row gt_right">48.842233</td>
    <td headers="longitude" class="gt_row gt_right">2.32895</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Bobigny—Pablo Picasso</td>
    <td headers="lines" class="gt_row gt_left">5</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">6561327</td>
    <td headers="latitude" class="gt_row gt_right">48.906538</td>
    <td headers="longitude" class="gt_row gt_right">2.449994</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Bobigny—Pantin—Raymond Queneau</td>
    <td headers="lines" class="gt_row gt_left">5</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2335465</td>
    <td headers="latitude" class="gt_row gt_right">48.895</td>
    <td headers="longitude" class="gt_row gt_right">2.425</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Bréguet—Sabin</td>
    <td headers="lines" class="gt_row gt_left">5</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1490160</td>
    <td headers="latitude" class="gt_row gt_right">48.856141</td>
    <td headers="longitude" class="gt_row gt_right">2.370209</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Campo Formio</td>
    <td headers="lines" class="gt_row gt_left">5</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1016150</td>
    <td headers="latitude" class="gt_row gt_right">48.835</td>
    <td headers="longitude" class="gt_row gt_right">2.358</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Église de Pantin</td>
    <td headers="lines" class="gt_row gt_left">5</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2832467</td>
    <td headers="latitude" class="gt_row gt_right">48.894</td>
    <td headers="longitude" class="gt_row gt_right">2.413</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Gare d&#x27;Austerlitz</td>
    <td headers="lines" class="gt_row gt_left">5, 10</td>
    <td headers="connect_rer" class="gt_row gt_left">C</td>
    <td headers="passengers" class="gt_row gt_right">6318543</td>
    <td headers="latitude" class="gt_row gt_right">48.842626</td>
    <td headers="longitude" class="gt_row gt_right">2.364971</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Hoche</td>
    <td headers="lines" class="gt_row gt_left">5</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3928404</td>
    <td headers="latitude" class="gt_row gt_right">48.891</td>
    <td headers="longitude" class="gt_row gt_right">2.403</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Jacques Bonsergent</td>
    <td headers="lines" class="gt_row gt_left">5</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1743989</td>
    <td headers="latitude" class="gt_row gt_right">48.871</td>
    <td headers="longitude" class="gt_row gt_right">2.361</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Laumière</td>
    <td headers="lines" class="gt_row gt_left">5</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3258568</td>
    <td headers="latitude" class="gt_row gt_right">48.885</td>
    <td headers="longitude" class="gt_row gt_right">2.379</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Oberkampf</td>
    <td headers="lines" class="gt_row gt_left">5, 9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3205110</td>
    <td headers="latitude" class="gt_row gt_right">48.8635</td>
    <td headers="longitude" class="gt_row gt_right">2.37025</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Ourcq</td>
    <td headers="lines" class="gt_row gt_left">5</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2862337</td>
    <td headers="latitude" class="gt_row gt_right">48.887</td>
    <td headers="longitude" class="gt_row gt_right">2.386</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Place d&#x27;Italie</td>
    <td headers="lines" class="gt_row gt_left">5, 6, 7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">7119097</td>
    <td headers="latitude" class="gt_row gt_right">48.831483</td>
    <td headers="longitude" class="gt_row gt_right">2.355692</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de Pantin</td>
    <td headers="lines" class="gt_row gt_left">5</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3374733</td>
    <td headers="latitude" class="gt_row gt_right">48.88971</td>
    <td headers="longitude" class="gt_row gt_right">2.39629</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Quai de la Rapée</td>
    <td headers="lines" class="gt_row gt_left">5</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">798728</td>
    <td headers="latitude" class="gt_row gt_right">48.846</td>
    <td headers="longitude" class="gt_row gt_right">2.366</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Richard-Lenoir</td>
    <td headers="lines" class="gt_row gt_left">5</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1544636</td>
    <td headers="latitude" class="gt_row gt_right">48.86</td>
    <td headers="longitude" class="gt_row gt_right">2.372</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Marcel</td>
    <td headers="lines" class="gt_row gt_left">5</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1666744</td>
    <td headers="latitude" class="gt_row gt_right">48.838</td>
    <td headers="longitude" class="gt_row gt_right">2.36</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Bel-Air</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1605573</td>
    <td headers="latitude" class="gt_row gt_right">48.841344</td>
    <td headers="longitude" class="gt_row gt_right">2.400912</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Bercy</td>
    <td headers="lines" class="gt_row gt_left">6, 14</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3884212</td>
    <td headers="latitude" class="gt_row gt_right">48.83993</td>
    <td headers="longitude" class="gt_row gt_right">2.380418</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Bir-Hakeim</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">C</td>
    <td headers="passengers" class="gt_row gt_right">3362908</td>
    <td headers="latitude" class="gt_row gt_right">48.853917</td>
    <td headers="longitude" class="gt_row gt_right">2.289332</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Boissière</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1224181</td>
    <td headers="latitude" class="gt_row gt_right">48.867386</td>
    <td headers="longitude" class="gt_row gt_right">2.290392</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Cambronne</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1636566</td>
    <td headers="latitude" class="gt_row gt_right">48.847537</td>
    <td headers="longitude" class="gt_row gt_right">2.302937</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Chevaleret</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2748696</td>
    <td headers="latitude" class="gt_row gt_right">48.834938</td>
    <td headers="longitude" class="gt_row gt_right">2.368082</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Corvisart</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1570331</td>
    <td headers="latitude" class="gt_row gt_right">48.829807</td>
    <td headers="longitude" class="gt_row gt_right">2.350508</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Daumesnil</td>
    <td headers="lines" class="gt_row gt_left">6, 8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3634023</td>
    <td headers="latitude" class="gt_row gt_right">48.839644</td>
    <td headers="longitude" class="gt_row gt_right">2.395792</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Dugommier</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1725412</td>
    <td headers="latitude" class="gt_row gt_right">48.83905</td>
    <td headers="longitude" class="gt_row gt_right">2.389964</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Dupleix</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2028963</td>
    <td headers="latitude" class="gt_row gt_right">48.850392</td>
    <td headers="longitude" class="gt_row gt_right">2.293611</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Edgar Quinet</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1349178</td>
    <td headers="latitude" class="gt_row gt_right">48.841048</td>
    <td headers="longitude" class="gt_row gt_right">2.325084</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Glacière</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3005750</td>
    <td headers="latitude" class="gt_row gt_right">48.83115</td>
    <td headers="longitude" class="gt_row gt_right">2.343384</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Kléber</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">724215</td>
    <td headers="latitude" class="gt_row gt_right">48.871138</td>
    <td headers="longitude" class="gt_row gt_right">2.293118</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">La Motte-Picquet—Grenelle</td>
    <td headers="lines" class="gt_row gt_left">6, 8, 10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">5117708</td>
    <td headers="latitude" class="gt_row gt_right">48.849143</td>
    <td headers="longitude" class="gt_row gt_right">2.29809</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Nationale</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1320290</td>
    <td headers="latitude" class="gt_row gt_right">48.833183</td>
    <td headers="longitude" class="gt_row gt_right">2.362718</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Passy</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2080548</td>
    <td headers="latitude" class="gt_row gt_right">48.857445</td>
    <td headers="longitude" class="gt_row gt_right">2.285779</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pasteur</td>
    <td headers="lines" class="gt_row gt_left">6, 12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3026286</td>
    <td headers="latitude" class="gt_row gt_right">48.842836</td>
    <td headers="longitude" class="gt_row gt_right">2.312681</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Picpus</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">931602</td>
    <td headers="latitude" class="gt_row gt_right">48.84515</td>
    <td headers="longitude" class="gt_row gt_right">2.400494</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Quai de la Gare</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1735465</td>
    <td headers="latitude" class="gt_row gt_right">48.837069</td>
    <td headers="longitude" class="gt_row gt_right">2.372773</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Jacques</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1407837</td>
    <td headers="latitude" class="gt_row gt_right">48.832913</td>
    <td headers="longitude" class="gt_row gt_right">2.337081</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Sèvres—Lecourbe</td>
    <td headers="lines" class="gt_row gt_left">6</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1257040</td>
    <td headers="latitude" class="gt_row gt_right">48.845634</td>
    <td headers="longitude" class="gt_row gt_right">2.309476</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Trocadéro</td>
    <td headers="lines" class="gt_row gt_left">6, 9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">5284134</td>
    <td headers="latitude" class="gt_row gt_right">48.863301</td>
    <td headers="longitude" class="gt_row gt_right">2.287061</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Aubervilliers—Pantin—Quatre Chemins</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">5616435</td>
    <td headers="latitude" class="gt_row gt_right">48.9039</td>
    <td headers="longitude" class="gt_row gt_right">2.3925</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Cadet</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1843984</td>
    <td headers="latitude" class="gt_row gt_right">48.876135</td>
    <td headers="longitude" class="gt_row gt_right">2.344876</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Censier—Daubenton</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2291843</td>
    <td headers="latitude" class="gt_row gt_right">48.840597</td>
    <td headers="longitude" class="gt_row gt_right">2.351774</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Château-Landon</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1140353</td>
    <td headers="latitude" class="gt_row gt_right">48.87846</td>
    <td headers="longitude" class="gt_row gt_right">2.362071</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Chaussée d&#x27;Antin—La Fayette</td>
    <td headers="lines" class="gt_row gt_left">7, 9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4251916</td>
    <td headers="latitude" class="gt_row gt_right">48.87307</td>
    <td headers="longitude" class="gt_row gt_right">2.33393</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Corentin Cariou</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1697076</td>
    <td headers="latitude" class="gt_row gt_right">48.89434</td>
    <td headers="longitude" class="gt_row gt_right">2.381745</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Crimée</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3543952</td>
    <td headers="latitude" class="gt_row gt_right">48.89158</td>
    <td headers="longitude" class="gt_row gt_right">2.37707</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Fort d&#x27;Aubervilliers</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3103518</td>
    <td headers="latitude" class="gt_row gt_right">48.91424</td>
    <td headers="longitude" class="gt_row gt_right">2.403785</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Jussieu</td>
    <td headers="lines" class="gt_row gt_left">7, 10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2889642</td>
    <td headers="latitude" class="gt_row gt_right">48.846052</td>
    <td headers="longitude" class="gt_row gt_right">2.355738</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">La Courneuve—8 Mai 1945</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4924444</td>
    <td headers="latitude" class="gt_row gt_right">48.920777</td>
    <td headers="longitude" class="gt_row gt_right">2.410668</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Le Kremlin—Bicêtre</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2925325</td>
    <td headers="latitude" class="gt_row gt_right">48.810388</td>
    <td headers="longitude" class="gt_row gt_right">2.361849</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Le Peletier</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1677832</td>
    <td headers="latitude" class="gt_row gt_right">48.87472</td>
    <td headers="longitude" class="gt_row gt_right">2.33955</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Les Gobelins</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2365942</td>
    <td headers="latitude" class="gt_row gt_right">48.8364</td>
    <td headers="longitude" class="gt_row gt_right">2.35225</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Louis Blanc</td>
    <td headers="lines" class="gt_row gt_left">7, 7bis</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1548029</td>
    <td headers="latitude" class="gt_row gt_right">48.881137</td>
    <td headers="longitude" class="gt_row gt_right">2.364839</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Mairie d&#x27;Ivry</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2042071</td>
    <td headers="latitude" class="gt_row gt_right">48.81112</td>
    <td headers="longitude" class="gt_row gt_right">2.38339</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Maison Blanche</td>
    <td headers="lines" class="gt_row gt_left">7, 14</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1203631</td>
    <td headers="latitude" class="gt_row gt_right">48.822155</td>
    <td headers="longitude" class="gt_row gt_right">2.358531</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pierre et Marie Curie</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1100552</td>
    <td headers="latitude" class="gt_row gt_right">48.81592</td>
    <td headers="longitude" class="gt_row gt_right">2.37789</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Place Monge</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1837996</td>
    <td headers="latitude" class="gt_row gt_right">48.84359</td>
    <td headers="longitude" class="gt_row gt_right">2.352279</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Poissonnière</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2306725</td>
    <td headers="latitude" class="gt_row gt_right">48.87708</td>
    <td headers="longitude" class="gt_row gt_right">2.34845</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pont Marie</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1101482</td>
    <td headers="latitude" class="gt_row gt_right">48.85329</td>
    <td headers="longitude" class="gt_row gt_right">2.35762</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pont Neuf</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1188930</td>
    <td headers="latitude" class="gt_row gt_right">48.85868</td>
    <td headers="longitude" class="gt_row gt_right">2.34149</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte d&#x27;Italie</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1507152</td>
    <td headers="latitude" class="gt_row gt_right">48.819196</td>
    <td headers="longitude" class="gt_row gt_right">2.360805</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte d&#x27;Ivry</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1282199</td>
    <td headers="latitude" class="gt_row gt_right">48.82096</td>
    <td headers="longitude" class="gt_row gt_right">2.37044</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de Choisy</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1592144</td>
    <td headers="latitude" class="gt_row gt_right">48.82032</td>
    <td headers="longitude" class="gt_row gt_right">2.36529</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de la Villette</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2706288</td>
    <td headers="latitude" class="gt_row gt_right">48.89709</td>
    <td headers="longitude" class="gt_row gt_right">2.38588</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pyramides</td>
    <td headers="lines" class="gt_row gt_left">7, 14</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3962698</td>
    <td headers="latitude" class="gt_row gt_right">48.86587</td>
    <td headers="longitude" class="gt_row gt_right">2.33467</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Riquet</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1588438</td>
    <td headers="latitude" class="gt_row gt_right">48.88788</td>
    <td headers="longitude" class="gt_row gt_right">2.373578</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Sully—Morland</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1124169</td>
    <td headers="latitude" class="gt_row gt_right">48.851425</td>
    <td headers="longitude" class="gt_row gt_right">2.361894</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Tolbiac</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2287918</td>
    <td headers="latitude" class="gt_row gt_right">48.826665</td>
    <td headers="longitude" class="gt_row gt_right">2.357678</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Villejuif—Léo Lagrange</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1952627</td>
    <td headers="latitude" class="gt_row gt_right">48.803768</td>
    <td headers="longitude" class="gt_row gt_right">2.363927</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Villejuif—Louis Aragon</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">5218070</td>
    <td headers="latitude" class="gt_row gt_right">48.787175</td>
    <td headers="longitude" class="gt_row gt_right">2.367564</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Villejuif—Paul Vaillant-Couturier</td>
    <td headers="lines" class="gt_row gt_left">7</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1764879</td>
    <td headers="latitude" class="gt_row gt_right">48.795991</td>
    <td headers="longitude" class="gt_row gt_right">2.368248</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Bolivar</td>
    <td headers="lines" class="gt_row gt_left">7bis</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">367598</td>
    <td headers="latitude" class="gt_row gt_right">48.880502</td>
    <td headers="longitude" class="gt_row gt_right">2.374922</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Botzaris</td>
    <td headers="lines" class="gt_row gt_left">7bis</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">669323</td>
    <td headers="latitude" class="gt_row gt_right">48.879552</td>
    <td headers="longitude" class="gt_row gt_right">2.38804</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Buttes Chaumont</td>
    <td headers="lines" class="gt_row gt_left">7bis</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">358301</td>
    <td headers="latitude" class="gt_row gt_right">48.8785</td>
    <td headers="longitude" class="gt_row gt_right">2.381772</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Danube</td>
    <td headers="lines" class="gt_row gt_left">7bis</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">400157</td>
    <td headers="latitude" class="gt_row gt_right">48.881808</td>
    <td headers="longitude" class="gt_row gt_right">2.394201</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Place des Fêtes</td>
    <td headers="lines" class="gt_row gt_left">7bis, 11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2318764</td>
    <td headers="latitude" class="gt_row gt_right">48.87684</td>
    <td headers="longitude" class="gt_row gt_right">2.39296</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pré-Saint-Gervais</td>
    <td headers="lines" class="gt_row gt_left">7bis</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">282626</td>
    <td headers="latitude" class="gt_row gt_right">48.88025</td>
    <td headers="longitude" class="gt_row gt_right">2.39891</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Balard</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3236801</td>
    <td headers="latitude" class="gt_row gt_right">48.83597</td>
    <td headers="longitude" class="gt_row gt_right">2.278212</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Bonne Nouvelle</td>
    <td headers="lines" class="gt_row gt_left">8, 9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2806227</td>
    <td headers="latitude" class="gt_row gt_right">48.870639</td>
    <td headers="longitude" class="gt_row gt_right">2.348875</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Boucicaut</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2288055</td>
    <td headers="latitude" class="gt_row gt_right">48.840578</td>
    <td headers="longitude" class="gt_row gt_right">2.286621</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Charenton—Écoles</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2164023</td>
    <td headers="latitude" class="gt_row gt_right">48.82149</td>
    <td headers="longitude" class="gt_row gt_right">2.41386</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Chemin Vert</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1018958</td>
    <td headers="latitude" class="gt_row gt_right">48.856778</td>
    <td headers="longitude" class="gt_row gt_right">2.368348</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Commerce</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2212666</td>
    <td headers="latitude" class="gt_row gt_right">48.845093</td>
    <td headers="longitude" class="gt_row gt_right">2.294215</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Créteil—L&#x27;Échat</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1660120</td>
    <td headers="latitude" class="gt_row gt_right">48.795963</td>
    <td headers="longitude" class="gt_row gt_right">2.449356</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Créteil—Préfecture</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3330602</td>
    <td headers="latitude" class="gt_row gt_right">48.779772</td>
    <td headers="longitude" class="gt_row gt_right">2.459317</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Créteil—Université</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2496595</td>
    <td headers="latitude" class="gt_row gt_right">48.789754</td>
    <td headers="longitude" class="gt_row gt_right">2.450785</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">École Militaire</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2805976</td>
    <td headers="latitude" class="gt_row gt_right">48.85511</td>
    <td headers="longitude" class="gt_row gt_right">2.306737</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">École Vétérinaire de Maisons-Alfort</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2269487</td>
    <td headers="latitude" class="gt_row gt_right">48.81519</td>
    <td headers="longitude" class="gt_row gt_right">2.421882</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Faidherbe—Chaligny</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2190416</td>
    <td headers="latitude" class="gt_row gt_right">48.850158</td>
    <td headers="longitude" class="gt_row gt_right">2.383398</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Félix Faure</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1161978</td>
    <td headers="latitude" class="gt_row gt_right">48.842351</td>
    <td headers="longitude" class="gt_row gt_right">2.291004</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Filles du Calvaire</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1093673</td>
    <td headers="latitude" class="gt_row gt_right">48.864167</td>
    <td headers="longitude" class="gt_row gt_right">2.366111</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Grands Boulevards</td>
    <td headers="lines" class="gt_row gt_left">8, 9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3737316</td>
    <td headers="latitude" class="gt_row gt_right">48.871426</td>
    <td headers="longitude" class="gt_row gt_right">2.344342</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Invalides</td>
    <td headers="lines" class="gt_row gt_left">8, 13</td>
    <td headers="connect_rer" class="gt_row gt_left">C</td>
    <td headers="passengers" class="gt_row gt_right">3482080</td>
    <td headers="latitude" class="gt_row gt_right">48.86299</td>
    <td headers="longitude" class="gt_row gt_right">2.31333</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">La Tour-Maubourg</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1361723</td>
    <td headers="latitude" class="gt_row gt_right">48.857667</td>
    <td headers="longitude" class="gt_row gt_right">2.310399</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Ledru-Rollin</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2570283</td>
    <td headers="latitude" class="gt_row gt_right">48.851529</td>
    <td headers="longitude" class="gt_row gt_right">2.37516</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Liberté</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1704609</td>
    <td headers="latitude" class="gt_row gt_right">48.825882</td>
    <td headers="longitude" class="gt_row gt_right">2.407022</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Lourmel</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1696432</td>
    <td headers="latitude" class="gt_row gt_right">48.838604</td>
    <td headers="longitude" class="gt_row gt_right">2.281817</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Madeleine</td>
    <td headers="lines" class="gt_row gt_left">8, 12, 14</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">5330928</td>
    <td headers="latitude" class="gt_row gt_right">48.86977</td>
    <td headers="longitude" class="gt_row gt_right">2.3244</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Maisons-Alfort—Les Juilliottes</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1297495</td>
    <td headers="latitude" class="gt_row gt_right">48.802567</td>
    <td headers="longitude" class="gt_row gt_right">2.446432</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Maisons-Alfort—Stade</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1702479</td>
    <td headers="latitude" class="gt_row gt_right">48.808681</td>
    <td headers="longitude" class="gt_row gt_right">2.436073</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Michel Bizot</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1403416</td>
    <td headers="latitude" class="gt_row gt_right">48.837485</td>
    <td headers="longitude" class="gt_row gt_right">2.401234</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Montgallet</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1108395</td>
    <td headers="latitude" class="gt_row gt_right">48.844276</td>
    <td headers="longitude" class="gt_row gt_right">2.389974</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pointe du Lac</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2114438</td>
    <td headers="latitude" class="gt_row gt_right">48.76889</td>
    <td headers="longitude" class="gt_row gt_right">2.46472</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de Charenton</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1529778</td>
    <td headers="latitude" class="gt_row gt_right">48.83278</td>
    <td headers="longitude" class="gt_row gt_right">2.4004</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte Dorée</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1918182</td>
    <td headers="latitude" class="gt_row gt_right">48.835481</td>
    <td headers="longitude" class="gt_row gt_right">2.4061</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Richelieu—Drouot</td>
    <td headers="lines" class="gt_row gt_left">8, 9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2994510</td>
    <td headers="latitude" class="gt_row gt_right">48.871987</td>
    <td headers="longitude" class="gt_row gt_right">2.338741</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Sébastien—Froissart</td>
    <td headers="lines" class="gt_row gt_left">8</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1151192</td>
    <td headers="latitude" class="gt_row gt_right">48.86048</td>
    <td headers="longitude" class="gt_row gt_right">2.367358</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Alma—Marceau</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2564842</td>
    <td headers="latitude" class="gt_row gt_right">48.864904</td>
    <td headers="longitude" class="gt_row gt_right">2.300234</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Billancourt</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1967532</td>
    <td headers="latitude" class="gt_row gt_right">48.83209</td>
    <td headers="longitude" class="gt_row gt_right">2.238177</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Buzenval</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1448855</td>
    <td headers="latitude" class="gt_row gt_right">48.851976</td>
    <td headers="longitude" class="gt_row gt_right">2.402045</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Charonne</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2705320</td>
    <td headers="latitude" class="gt_row gt_right">48.855103</td>
    <td headers="longitude" class="gt_row gt_right">2.384639</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Croix de Chavaux</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3729545</td>
    <td headers="latitude" class="gt_row gt_right">48.858055</td>
    <td headers="longitude" class="gt_row gt_right">2.435764</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Exelmans</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1607223</td>
    <td headers="latitude" class="gt_row gt_right">48.842405</td>
    <td headers="longitude" class="gt_row gt_right">2.259549</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Iéna</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1646925</td>
    <td headers="latitude" class="gt_row gt_right">48.864466</td>
    <td headers="longitude" class="gt_row gt_right">2.29338</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Jasmin</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1418238</td>
    <td headers="latitude" class="gt_row gt_right">48.851898</td>
    <td headers="longitude" class="gt_row gt_right">2.267856</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">La Muette</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">C</td>
    <td headers="passengers" class="gt_row gt_right">3010370</td>
    <td headers="latitude" class="gt_row gt_right">48.857718</td>
    <td headers="longitude" class="gt_row gt_right">2.273719</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Mairie de Montreuil</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">6158487</td>
    <td headers="latitude" class="gt_row gt_right">48.862283</td>
    <td headers="longitude" class="gt_row gt_right">2.441847</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Maraîchers</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1994064</td>
    <td headers="latitude" class="gt_row gt_right">48.852851</td>
    <td headers="longitude" class="gt_row gt_right">2.40699</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Marcel Sembat</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3874792</td>
    <td headers="latitude" class="gt_row gt_right">48.83367</td>
    <td headers="longitude" class="gt_row gt_right">2.243579</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Michel-Ange—Auteuil</td>
    <td headers="lines" class="gt_row gt_left">9, 10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1512050</td>
    <td headers="latitude" class="gt_row gt_right">48.8475</td>
    <td headers="longitude" class="gt_row gt_right">2.263611</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Michel-Ange—Molitor</td>
    <td headers="lines" class="gt_row gt_left">9, 10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1420552</td>
    <td headers="latitude" class="gt_row gt_right">48.84496</td>
    <td headers="longitude" class="gt_row gt_right">2.261194</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Miromesnil</td>
    <td headers="lines" class="gt_row gt_left">9, 13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3647255</td>
    <td headers="latitude" class="gt_row gt_right">48.87367</td>
    <td headers="longitude" class="gt_row gt_right">2.31446</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pont de Sèvres</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3430203</td>
    <td headers="latitude" class="gt_row gt_right">48.829747</td>
    <td headers="longitude" class="gt_row gt_right">2.231035</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de Montreuil</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3067413</td>
    <td headers="latitude" class="gt_row gt_right">48.853792</td>
    <td headers="longitude" class="gt_row gt_right">2.412245</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de Saint-Cloud</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3485946</td>
    <td headers="latitude" class="gt_row gt_right">48.838082</td>
    <td headers="longitude" class="gt_row gt_right">2.256956</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Ranelagh</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1779206</td>
    <td headers="latitude" class="gt_row gt_right">48.85502</td>
    <td headers="longitude" class="gt_row gt_right">2.269634</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Robespierre</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2986308</td>
    <td headers="latitude" class="gt_row gt_right">48.855683</td>
    <td headers="longitude" class="gt_row gt_right">2.423678</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Rue de la Pompe</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2449458</td>
    <td headers="latitude" class="gt_row gt_right">48.863912</td>
    <td headers="longitude" class="gt_row gt_right">2.279052</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Rue des Boulets</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1832442</td>
    <td headers="latitude" class="gt_row gt_right">48.851811</td>
    <td headers="longitude" class="gt_row gt_right">2.390151</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Ambroise</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2158466</td>
    <td headers="latitude" class="gt_row gt_right">48.861295</td>
    <td headers="longitude" class="gt_row gt_right">2.374211</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Augustin</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1934106</td>
    <td headers="latitude" class="gt_row gt_right">48.874441</td>
    <td headers="longitude" class="gt_row gt_right">2.322133</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Philippe du Roule</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1935004</td>
    <td headers="latitude" class="gt_row gt_right">48.871941</td>
    <td headers="longitude" class="gt_row gt_right">2.310036</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Voltaire</td>
    <td headers="lines" class="gt_row gt_left">9</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3454006</td>
    <td headers="latitude" class="gt_row gt_right">48.857803</td>
    <td headers="longitude" class="gt_row gt_right">2.380106</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Avenue Émile Zola</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1041233</td>
    <td headers="latitude" class="gt_row gt_right">48.846977</td>
    <td headers="longitude" class="gt_row gt_right">2.294512</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Boulogne—Jean Jaurès</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2700354</td>
    <td headers="latitude" class="gt_row gt_right">48.842278</td>
    <td headers="longitude" class="gt_row gt_right">2.238877</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Boulogne—Pont de Saint-Cloud</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2182738</td>
    <td headers="latitude" class="gt_row gt_right">48.840684</td>
    <td headers="longitude" class="gt_row gt_right">2.228331</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Cardinal Lemoine</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1121854</td>
    <td headers="latitude" class="gt_row gt_right">48.847139</td>
    <td headers="longitude" class="gt_row gt_right">2.351203</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Chardon Lagache</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">482053</td>
    <td headers="latitude" class="gt_row gt_right">48.845138</td>
    <td headers="longitude" class="gt_row gt_right">2.266214</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Charles Michels</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3079569</td>
    <td headers="latitude" class="gt_row gt_right">48.846591</td>
    <td headers="longitude" class="gt_row gt_right">2.286942</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Cluny—La Sorbonne</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">B, C</td>
    <td headers="passengers" class="gt_row gt_right">1261818</td>
    <td headers="latitude" class="gt_row gt_right">48.851019</td>
    <td headers="longitude" class="gt_row gt_right">2.344583</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Duroc</td>
    <td headers="lines" class="gt_row gt_left">10, 13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2645064</td>
    <td headers="latitude" class="gt_row gt_right">48.846829</td>
    <td headers="longitude" class="gt_row gt_right">2.316479</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Église d&#x27;Auteuil</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">124941</td>
    <td headers="latitude" class="gt_row gt_right">48.847169</td>
    <td headers="longitude" class="gt_row gt_right">2.26902</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Javel—André Citroën</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">C</td>
    <td headers="passengers" class="gt_row gt_right">1589561</td>
    <td headers="latitude" class="gt_row gt_right">48.846165</td>
    <td headers="longitude" class="gt_row gt_right">2.278716</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Mabillon</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1195051</td>
    <td headers="latitude" class="gt_row gt_right">48.852775</td>
    <td headers="longitude" class="gt_row gt_right">2.335322</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Maubert—Mutualité</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1280387</td>
    <td headers="latitude" class="gt_row gt_right">48.850193</td>
    <td headers="longitude" class="gt_row gt_right">2.347936</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Mirabeau</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1001302</td>
    <td headers="latitude" class="gt_row gt_right">48.8469</td>
    <td headers="longitude" class="gt_row gt_right">2.2721</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte d&#x27;Auteuil</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">375748</td>
    <td headers="latitude" class="gt_row gt_right">48.848025</td>
    <td headers="longitude" class="gt_row gt_right">2.25875</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Ségur</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1100151</td>
    <td headers="latitude" class="gt_row gt_right">48.847434</td>
    <td headers="longitude" class="gt_row gt_right">2.306853</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Sèvres—Babylone</td>
    <td headers="lines" class="gt_row gt_left">10, 12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3392504</td>
    <td headers="latitude" class="gt_row gt_right">48.85151</td>
    <td headers="longitude" class="gt_row gt_right">2.326655</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Vaneau</td>
    <td headers="lines" class="gt_row gt_left">10</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">725826</td>
    <td headers="latitude" class="gt_row gt_right">48.848947</td>
    <td headers="longitude" class="gt_row gt_right">2.321557</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Côteaux Beauclair</td>
    <td headers="lines" class="gt_row gt_left">11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.882319</td>
    <td headers="longitude" class="gt_row gt_right">2.467539</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">La Dhuys</td>
    <td headers="lines" class="gt_row gt_left">11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.877536</td>
    <td headers="longitude" class="gt_row gt_right">2.4651</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Montreuil-Hôpital</td>
    <td headers="lines" class="gt_row gt_left">11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.8783</td>
    <td headers="longitude" class="gt_row gt_right">2.454617</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Romainville—Carnot</td>
    <td headers="lines" class="gt_row gt_left">11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.883253</td>
    <td headers="longitude" class="gt_row gt_right">2.440822</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Rosny-Bois Perrier</td>
    <td headers="lines" class="gt_row gt_left">11</td>
    <td headers="connect_rer" class="gt_row gt_left">E</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.88264</td>
    <td headers="longitude" class="gt_row gt_right">2.4815</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Serge Gainsbourg</td>
    <td headers="lines" class="gt_row gt_left">11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.881258</td>
    <td headers="longitude" class="gt_row gt_right">2.427228</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Goncourt</td>
    <td headers="lines" class="gt_row gt_left">11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2199170</td>
    <td headers="latitude" class="gt_row gt_right">48.869831</td>
    <td headers="longitude" class="gt_row gt_right">2.370687</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Jourdain</td>
    <td headers="lines" class="gt_row gt_left">11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1881321</td>
    <td headers="latitude" class="gt_row gt_right">48.8752</td>
    <td headers="longitude" class="gt_row gt_right">2.389508</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Mairie des Lilas</td>
    <td headers="lines" class="gt_row gt_left">11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2894622</td>
    <td headers="latitude" class="gt_row gt_right">48.879788</td>
    <td headers="longitude" class="gt_row gt_right">2.416289</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pyrénées</td>
    <td headers="lines" class="gt_row gt_left">11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2288587</td>
    <td headers="latitude" class="gt_row gt_right">48.873875</td>
    <td headers="longitude" class="gt_row gt_right">2.385259</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Rambuteau</td>
    <td headers="lines" class="gt_row gt_left">11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2127291</td>
    <td headers="latitude" class="gt_row gt_right">48.86119</td>
    <td headers="longitude" class="gt_row gt_right">2.35343</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Télégraphe</td>
    <td headers="lines" class="gt_row gt_left">11</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1636898</td>
    <td headers="latitude" class="gt_row gt_right">48.875463</td>
    <td headers="longitude" class="gt_row gt_right">2.398434</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Abbesses</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1513884</td>
    <td headers="latitude" class="gt_row gt_right">48.884849</td>
    <td headers="longitude" class="gt_row gt_right">2.338688</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Aimé Césaire</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.908317</td>
    <td headers="longitude" class="gt_row gt_right">2.37802</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Assemblée Nationale</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">611512</td>
    <td headers="latitude" class="gt_row gt_right">48.860655</td>
    <td headers="longitude" class="gt_row gt_right">2.32113</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Convention</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3734750</td>
    <td headers="latitude" class="gt_row gt_right">48.837419</td>
    <td headers="longitude" class="gt_row gt_right">2.296795</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Corentin Celton</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2504682</td>
    <td headers="latitude" class="gt_row gt_right">48.826833</td>
    <td headers="longitude" class="gt_row gt_right">2.278985</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Falguière</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">650291</td>
    <td headers="latitude" class="gt_row gt_right">48.844566</td>
    <td headers="longitude" class="gt_row gt_right">2.318287</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Front Populaire</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1948542</td>
    <td headers="latitude" class="gt_row gt_right">48.9068</td>
    <td headers="longitude" class="gt_row gt_right">2.366</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Jules Joffrin</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2854819</td>
    <td headers="latitude" class="gt_row gt_right">48.892437</td>
    <td headers="longitude" class="gt_row gt_right">2.344782</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Lamarck—Caulaincourt</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1875717</td>
    <td headers="latitude" class="gt_row gt_right">48.889139</td>
    <td headers="longitude" class="gt_row gt_right">2.338159</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Mairie d&#x27;Aubervilliers</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.913829</td>
    <td headers="longitude" class="gt_row gt_right">2.380651</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Mairie d&#x27;Issy</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2874138</td>
    <td headers="latitude" class="gt_row gt_right">48.824152</td>
    <td headers="longitude" class="gt_row gt_right">2.273434</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Marx Dormoy</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2425928</td>
    <td headers="latitude" class="gt_row gt_right">48.891213</td>
    <td headers="longitude" class="gt_row gt_right">2.359909</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Notre-Dame-de-Lorette</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1893828</td>
    <td headers="latitude" class="gt_row gt_right">48.87604</td>
    <td headers="longitude" class="gt_row gt_right">2.337341</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Notre-Dame-des-Champs</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1487256</td>
    <td headers="latitude" class="gt_row gt_right">48.844568</td>
    <td headers="longitude" class="gt_row gt_right">2.328788</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de la Chapelle</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1866281</td>
    <td headers="latitude" class="gt_row gt_right">48.897274</td>
    <td headers="longitude" class="gt_row gt_right">2.359191</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de Versailles</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3268157</td>
    <td headers="latitude" class="gt_row gt_right">48.832328</td>
    <td headers="longitude" class="gt_row gt_right">2.287841</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Rennes</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">861334</td>
    <td headers="latitude" class="gt_row gt_right">48.848193</td>
    <td headers="longitude" class="gt_row gt_right">2.327763</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Rue du Bac</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1423364</td>
    <td headers="latitude" class="gt_row gt_right">48.85569</td>
    <td headers="longitude" class="gt_row gt_right">2.325607</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Georges</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1258381</td>
    <td headers="latitude" class="gt_row gt_right">48.878449</td>
    <td headers="longitude" class="gt_row gt_right">2.337382</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Solférino</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1269143</td>
    <td headers="latitude" class="gt_row gt_right">48.858249</td>
    <td headers="longitude" class="gt_row gt_right">2.323225</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Trinité—d&#x27;Estienne d&#x27;Orves</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1051982</td>
    <td headers="latitude" class="gt_row gt_right">48.876302</td>
    <td headers="longitude" class="gt_row gt_right">2.333197</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Vaugirard</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2482886</td>
    <td headers="latitude" class="gt_row gt_right">48.839649</td>
    <td headers="longitude" class="gt_row gt_right">2.301491</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Volontaires</td>
    <td headers="lines" class="gt_row gt_left">12</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1734848</td>
    <td headers="latitude" class="gt_row gt_right">48.841343</td>
    <td headers="longitude" class="gt_row gt_right">2.307504</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Basilique de Saint-Denis</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3991395</td>
    <td headers="latitude" class="gt_row gt_right">48.93806</td>
    <td headers="longitude" class="gt_row gt_right">2.36083</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Brochant</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1543298</td>
    <td headers="latitude" class="gt_row gt_right">48.890833</td>
    <td headers="longitude" class="gt_row gt_right">2.319722</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Carrefour Pleyel</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1535528</td>
    <td headers="latitude" class="gt_row gt_right">48.92</td>
    <td headers="longitude" class="gt_row gt_right">2.34389</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Châtillon—Montrouge</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">5034012</td>
    <td headers="latitude" class="gt_row gt_right">48.810539</td>
    <td headers="longitude" class="gt_row gt_right">2.301826</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Gabriel Péri</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3790573</td>
    <td headers="latitude" class="gt_row gt_right">48.916667</td>
    <td headers="longitude" class="gt_row gt_right">2.294444</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Gaîté</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1644148</td>
    <td headers="latitude" class="gt_row gt_right">48.838654</td>
    <td headers="longitude" class="gt_row gt_right">2.322637</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Garibaldi</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1965002</td>
    <td headers="latitude" class="gt_row gt_right">48.90639</td>
    <td headers="longitude" class="gt_row gt_right">2.33194</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Guy Môquet</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2205313</td>
    <td headers="latitude" class="gt_row gt_right">48.892222</td>
    <td headers="longitude" class="gt_row gt_right">2.327222</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">La Fourche</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1829271</td>
    <td headers="latitude" class="gt_row gt_right">48.886944</td>
    <td headers="longitude" class="gt_row gt_right">2.325833</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Les Agnettes</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1890356</td>
    <td headers="latitude" class="gt_row gt_right">48.923056</td>
    <td headers="longitude" class="gt_row gt_right">2.285833</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Les Courtilles</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2802689</td>
    <td headers="latitude" class="gt_row gt_right">48.930556</td>
    <td headers="longitude" class="gt_row gt_right">2.283889</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Liège</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1143956</td>
    <td headers="latitude" class="gt_row gt_right">48.879722</td>
    <td headers="longitude" class="gt_row gt_right">2.326944</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Mairie de Clichy</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4043071</td>
    <td headers="latitude" class="gt_row gt_right">48.903056</td>
    <td headers="longitude" class="gt_row gt_right">2.306111</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Mairie de Saint-Ouen</td>
    <td headers="lines" class="gt_row gt_left">13, 14</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4830810</td>
    <td headers="latitude" class="gt_row gt_right">48.91167</td>
    <td headers="longitude" class="gt_row gt_right">2.33389</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Malakoff—Plateau de Vanves</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2242320</td>
    <td headers="latitude" class="gt_row gt_right">48.82284</td>
    <td headers="longitude" class="gt_row gt_right">2.29834</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Malakoff—Rue Étienne Dolet</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1450451</td>
    <td headers="latitude" class="gt_row gt_right">48.8147</td>
    <td headers="longitude" class="gt_row gt_right">2.2973</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pernety</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2173567</td>
    <td headers="latitude" class="gt_row gt_right">48.83421</td>
    <td headers="longitude" class="gt_row gt_right">2.31851</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Plaisance</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3521753</td>
    <td headers="latitude" class="gt_row gt_right">48.831553</td>
    <td headers="longitude" class="gt_row gt_right">2.313741</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de Clichy</td>
    <td headers="lines" class="gt_row gt_left">13, 14</td>
    <td headers="connect_rer" class="gt_row gt_left">C</td>
    <td headers="passengers" class="gt_row gt_right">5278497</td>
    <td headers="latitude" class="gt_row gt_right">48.893889</td>
    <td headers="longitude" class="gt_row gt_right">2.314444</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de Saint-Ouen</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2710638</td>
    <td headers="latitude" class="gt_row gt_right">48.896667</td>
    <td headers="longitude" class="gt_row gt_right">2.328611</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Porte de Vanves</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3395358</td>
    <td headers="latitude" class="gt_row gt_right">48.82794</td>
    <td headers="longitude" class="gt_row gt_right">2.30588</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Denis—Porte de Paris</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3355836</td>
    <td headers="latitude" class="gt_row gt_right">48.93028</td>
    <td headers="longitude" class="gt_row gt_right">2.35778</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Denis—Université</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">3569990</td>
    <td headers="latitude" class="gt_row gt_right">48.94583</td>
    <td headers="longitude" class="gt_row gt_right">2.36361</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-François-Xavier</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">1213378</td>
    <td headers="latitude" class="gt_row gt_right">48.851951</td>
    <td headers="longitude" class="gt_row gt_right">2.314475</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Varenne</td>
    <td headers="lines" class="gt_row gt_left">13</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">782697</td>
    <td headers="latitude" class="gt_row gt_right">48.856238</td>
    <td headers="longitude" class="gt_row gt_right">2.314921</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Aéroport d&#x27;Orly</td>
    <td headers="lines" class="gt_row gt_left">14</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.728083</td>
    <td headers="longitude" class="gt_row gt_right">2.362591</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Bibliothèque François Mitterrand</td>
    <td headers="lines" class="gt_row gt_left">14</td>
    <td headers="connect_rer" class="gt_row gt_left">C</td>
    <td headers="passengers" class="gt_row gt_right">11104474</td>
    <td headers="latitude" class="gt_row gt_right">48.829822</td>
    <td headers="longitude" class="gt_row gt_right">2.376781</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Chevilly-Larue</td>
    <td headers="lines" class="gt_row gt_left">14</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.75955</td>
    <td headers="longitude" class="gt_row gt_right">2.366485</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Cour Saint-Émilion</td>
    <td headers="lines" class="gt_row gt_left">14</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">2985122</td>
    <td headers="latitude" class="gt_row gt_right">48.834</td>
    <td headers="longitude" class="gt_row gt_right">2.386</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Hôpital Bicêtre</td>
    <td headers="lines" class="gt_row gt_left">14</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.80981</td>
    <td headers="longitude" class="gt_row gt_right">2.34975</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">L&#x27;Haÿ-les-Roses</td>
    <td headers="lines" class="gt_row gt_left">14</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.775314</td>
    <td headers="longitude" class="gt_row gt_right">2.354365</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Olympiades</td>
    <td headers="lines" class="gt_row gt_left">14</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">5214595</td>
    <td headers="latitude" class="gt_row gt_right">48.827222</td>
    <td headers="longitude" class="gt_row gt_right">2.368333</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Pont Cardinet</td>
    <td headers="lines" class="gt_row gt_left">14</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">4168538</td>
    <td headers="latitude" class="gt_row gt_right">48.889481</td>
    <td headers="longitude" class="gt_row gt_right">2.315206</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Denis—Pleyel</td>
    <td headers="lines" class="gt_row gt_left">14</td>
    <td headers="connect_rer" class="gt_row gt_left">D</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.917469</td>
    <td headers="longitude" class="gt_row gt_right">2.346545</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Saint-Ouen</td>
    <td headers="lines" class="gt_row gt_left">14</td>
    <td headers="connect_rer" class="gt_row gt_left">C</td>
    <td headers="passengers" class="gt_row gt_right">3420852</td>
    <td headers="latitude" class="gt_row gt_right">48.904497</td>
    <td headers="longitude" class="gt_row gt_right">2.321806</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Thiais—Orly</td>
    <td headers="lines" class="gt_row gt_left">14</td>
    <td headers="connect_rer" class="gt_row gt_left">C</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.746979</td>
    <td headers="longitude" class="gt_row gt_right">2.37284</td>
  </tr>
  <tr>
    <td headers="name" class="gt_row gt_left">Villejuif—Gustave Roussy</td>
    <td headers="lines" class="gt_row gt_left">14</td>
    <td headers="connect_rer" class="gt_row gt_left">None</td>
    <td headers="passengers" class="gt_row gt_right">None</td>
    <td headers="latitude" class="gt_row gt_right">48.793055</td>
    <td headers="longitude" class="gt_row gt_right">2.349365</td>
  </tr>
</tbody>
</table>
</div>
<script type="application/json" data-gti-spec>{"version":1,"nrows":321,"columns":[{"id":"name","role":"data","kind":"string","align":"left","header":"name","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":true,"reorderable":true,"groupable":false,"priority":null,"dtype":"str","missing":[]},{"id":"lines","role":"data","kind":"string","align":"left","header":"lines","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":true,"reorderable":true,"groupable":false,"priority":null,"dtype":"str","missing":[]},{"id":"connect_rer","role":"data","kind":"string","align":"left","header":"connect_rer","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":true,"reorderable":true,"groupable":false,"priority":null,"dtype":"str","missing":[0,1,2,3,5,7,8,9,11,12,14,15,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,55,56,58,60,61,62,63,64,65,66,68,69,70,71,72,73,74,75,76,77,78,79,81,82,85,86,87,88,89,90,91,92,93,95,96,97,98,99,100,101,102,103,104,106,107,108,109,110,111,112,113,114,115,116,117,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,239,240,242,243,244,245,246,247,248,249,250,251,252,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,303,304,305,306,307,308,309,311,312,313,314,315,316,320]},{"id":"passengers","role":"data","kind":"number","align":"right","header":"passengers","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":true,"reorderable":true,"groupable":false,"priority":null,"dtype":"i64","missing":[75,76,249,250,251,252,253,254,262,270,309,311,313,314,317,319,320]},{"id":"latitude","role":"data","kind":"number","align":"right","header":"latitude","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":true,"reorderable":true,"groupable":false,"priority":null,"dtype":"f64","missing":[]},{"id":"longitude","role":"data","kind":"number","align":"right","header":"longitude","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":true,"reorderable":true,"groupable":false,"priority":null,"dtype":"f64","missing":[]}],"query_columns":[],"spanners":[],"stub":{"columns":[],"groups_as_column":false},"groups":[],"body":[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320],"ranks":{"name":[7,19,41,48,52,60,62,68,89,96,103,108,116,131,145,151,184,193,215,236,219,251,276,280,301,2,6,12,17,21,26,66,74,75,121,128,183,178,243,200,203,206,217,257,289,296,307,312,5,8,36,90,100,101,113,149,167,191,194,198,214,224,225,246,263,264,259,275,285,295,315,197,239,270,4,14,16,59,58,64,84,320,104,105,144,159,169,180,182,189,223,229,249,273,278,282,283,287,290,306,27,28,38,44,319,102,114,119,137,188,192,205,231,245,252,277,20,22,25,29,43,56,72,83,85,86,88,109,126,133,185,195,196,201,244,274,293,300,10,42,47,61,54,70,76,95,125,129,138,139,143,148,156,162,202,204,210,212,213,221,222,227,238,241,254,291,298,310,309,311,30,32,39,82,207,240,15,31,33,50,55,67,78,79,80,316,317,92,98,94,111,117,135,140,146,150,153,163,164,173,179,209,226,218,253,284,3,24,40,53,77,91,118,120,134,158,168,170,174,175,177,216,230,232,248,255,260,261,265,266,281,314,11,34,35,45,49,51,65,87,318,122,152,172,176,220,294,292,303,81,130,181,256,258,286,110,123,161,242,247,302,0,1,9,69,71,93,97,124,136,154,155,171,186,187,237,235,250,262,272,288,299,305,313,18,37,46,63,99,107,106,112,132,141,142,147,157,160,165,166,199,208,228,233,234,268,269,271,304,13,23,57,73,115,127,190,211,267,279,297,308],"lines":[0,7,0,2,4,0,6,10,0,11,3,0,1,0,0,0,5,8,0,0,0,9,0,0,0,20,20,20,25,21,20,20,20,20,27,20,20,20,24,20,22,23,20,20,26,20,20,24,28,29,28,28,28,31,35,28,28,34,28,28,28,28,28,28,32,33,28,30,28,28,28,36,37,36,38,38,38,38,38,38,43,38,42,41,38,38,40,44,38,39,38,38,43,38,38,38,38,38,45,38,46,46,46,46,46,47,46,46,46,49,46,48,46,46,46,46,50,52,50,50,50,50,50,53,50,50,50,50,50,54,50,50,51,50,50,50,50,55,56,56,56,56,60,56,56,56,57,56,56,56,56,59,56,58,56,56,56,56,56,56,56,56,56,58,56,56,56,56,56,56,61,61,61,61,62,61,63,66,63,63,63,63,63,63,63,63,63,63,63,63,66,65,63,63,63,63,64,63,63,63,63,63,63,63,66,63,67,67,67,67,67,67,67,67,67,67,67,67,68,68,69,67,67,67,67,67,67,67,67,67,67,67,12,12,12,12,12,12,12,14,12,12,12,12,12,12,12,13,12,15,15,15,15,15,15,15,15,15,15,15,15,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,16,17,17,17,17,17,17,17,17,17,17,17,17,17,18,17,17,17,17,18,17,17,17,17,17,17,19,19,19,19,19,19,19,19,19,19,19,19],"connect_rer":[null,null,null,null,0,null,1,null,null,null,2,null,null,3,null,null,0,null,null,null,8,null,null,null,null,null,null,null,null,null,null,null,null,null,null,6,null,null,null,null,null,null,7,null,null,null,null,null,null,null,null,null,null,null,3,null,null,0,null,7,null,null,null,null,null,null,null,10,null,null,null,null,null,null,null,null,null,null,null,null,4,null,null,6,1,null,null,null,null,null,null,null,null,null,5,null,null,null,null,null,null,null,null,null,null,7,null,null,null,null,null,null,null,null,null,null,null,null,7,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,7,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,7,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,5,null,null,7,null,null,null,null,null,null,null,null,null,null,null,10,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,null,7,null,null,null,null,null,null,null,7,null,null,null,null,null,null,9,7,7,null],"passengers":[132,293,135,117,257,233,294,218,261,286,301,241,291,295,247,112,284,264,263,279,253,260,246,258,110,167,219,56,278,292,141,200,80,138,252,266,186,36,223,49,227,271,127,93,268,155,181,232,157,164,99,29,244,262,283,159,64,272,129,207,193,203,134,39,231,297,126,302,148,17,70,1,206,7,204,null,null,175,282,20,171,98,299,303,296,259,249,300,33,224,255,280,45,162,239,163,79,131,288,55,289,160,68,21,185,287,245,103,210,208,188,290,215,15,76,91,84,243,214,44,86,180,78,234,100,128,57,197,12,270,54,133,199,18,102,60,46,276,281,109,154,34,256,95,229,205,190,267,192,92,161,77,130,42,27,108,156,28,40,69,52,83,178,248,81,32,151,122,274,104,4,11,3,6,158,2,209,184,152,140,22,147,90,212,169,183,150,144,38,25,238,225,58,173,97,94,277,53,96,59,30,136,73,118,196,37,172,124,65,177,236,85,89,61,198,285,125,242,71,62,235,221,201,226,105,195,166,107,139,119,120,222,23,176,143,31,8,202,48,174,0,82,41,51,19,5,26,216,13,null,null,null,null,null,null,145,114,191,153,137,87,72,null,9,237,170,10,121,187,113,null,189,165,116,67,111,211,16,63,47,50,24,168,101,250,75,74,269,240,88,123,146,106,115,182,35,251,265,149,66,142,228,275,179,217,213,230,43,14,null,298,null,194,null,null,273,254,null,220,null,null],"latitude":[220,133,94,189,216,86,158,182,274,194,89,208,151,284,247,163,114,168,268,108,233,104,98,142,177,146,258,127,261,210,260,229,239,195,257,265,186,243,169,155,252,262,205,254,264,232,197,248,285,183,193,238,172,180,213,276,255,201,181,266,297,178,269,196,185,190,175,222,191,187,263,192,230,210,37,12,15,211,270,143,51,174,224,246,167,23,279,83,45,128,30,294,67,137,135,102,120,288,198,77,302,292,147,55,290,81,281,203,268,172,272,42,278,96,160,62,76,70,138,188,111,54,39,68,66,119,74,41,204,116,49,150,82,93,59,48,95,171,299,225,72,236,212,291,283,307,97,311,17,218,58,249,19,28,22,84,228,134,159,24,26,25,295,184,273,122,33,13,6,10,245,240,237,251,227,244,57,202,71,27,149,91,9,5,7,141,21,117,79,174,206,170,152,124,32,64,199,11,14,61,85,3,47,56,209,161,179,44,130,140,156,80,176,126,153,166,132,50,110,90,214,38,136,63,139,144,173,125,165,217,207,154,105,78,73,106,92,100,121,101,107,99,131,118,103,112,109,123,115,253,231,234,259,256,250,200,219,242,215,164,221,267,304,162,60,34,87,303,287,275,306,31,282,223,88,296,46,113,145,235,157,226,69,75,315,280,310,18,308,65,301,286,271,312,314,241,298,305,29,20,53,43,289,293,36,313,316,129,148,0,40,2,52,16,4,35,277,309,300,1,8],"longitude":[40,221,302,77,50,305,160,92,6,71,232,58,172,3,18,144,270,133,10,290,28,257,297,198,119,268,153,272,170,238,128,227,63,244,225,194,252,69,258,264,138,113,21,96,211,55,30,82,31,183,145,98,295,274,115,38,74,124,234,56,26,289,45,134,176,206,243,107,158,195,62,280,286,284,109,86,87,184,166,157,125,170,189,180,156,90,168,100,120,142,104,155,121,127,148,110,122,162,178,118,310,300,222,188,293,209,282,199,242,223,256,181,271,212,228,193,278,246,39,41,61,217,169,269,261,46,103,147,43,53,204,32,75,277,229,135,70,36,265,154,173,202,130,248,239,283,182,291,200,143,174,208,250,190,240,175,163,185,146,196,224,210,255,131,231,201,186,207,216,218,235,259,249,267,266,275,22,164,34,294,220,47,309,313,311,66,298,251,42,213,150,76,73,236,288,27,102,308,304,279,262,314,276,285,141,215,57,2,281,253,303,9,44,14,20,307,287,5,12,11,80,1,292,7,16,299,25,263,233,97,72,245,49,4,0,171,13,35,151,85,15,23,132,161,17,8,67,108,94,316,315,312,306,317,301,226,260,296,254,177,273,140,241,93,51,24,88,212,152,139,247,19,192,136,117,191,37,114,105,137,101,126,59,68,197,91,149,60,48,99,123,112,106,33,29,111,65,129,54,52,89,78,79,116,64,187,205,81,83,203,237,214,256,167,179,219,84,159,95,230,165]},"striping":{"stub":false,"body":false},"controls":{"sorting":true,"search":true,"resizing":true,"selection":null,"bar":true},"pagination":{"enabled":true,"page_size":10,"page_sizes":[10,25,50,100],"size_select":true,"info":true,"type":"jump"},"display":{"highlight":true,"compact":true,"wrap":false,"monospace":true,"parts":false,"row_numbers":true,"row_start":0,"dimensions":true,"data_kind":"Polars DataFrame"},"layout":{"height":null,"responsive":"auto","stack_below":420},"filters":[{"column":"name","type":"text","values":null,"missing":[]},{"column":"lines","type":"text","values":null,"missing":[]},{"column":"connect_rer","type":"facet","values":["A","A, B, D","A, D","A, E","B","B, C","B, D, E","C","C, E","D","E"],"missing":[0,1,2,3,5,7,8,9,11,12,14,15,17,18,19,21,22,23,24,25,26,27,28,29,30,31,32,33,34,36,37,38,39,40,41,43,44,45,46,47,48,49,50,51,52,53,55,56,58,60,61,62,63,64,65,66,68,69,70,71,72,73,74,75,76,77,78,79,81,82,85,86,87,88,89,90,91,92,93,95,96,97,98,99,100,101,102,103,104,106,107,108,109,110,111,112,113,114,115,116,117,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,239,240,242,243,244,245,246,247,248,249,250,251,252,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,303,304,305,306,307,308,309,311,312,313,314,315,316,320]},{"column":"passengers","type":"range","values":[124941,229524,282626,358301,367598,375748,400157,472258,482053,611512,650291,669323,724215,725826,782697,798728,861334,891858,931602,1001302,1004657,1016150,1018958,1041233,1051982,1093673,1100151,1100552,1101482,1106459,1108395,1121854,1124169,1131403,1140353,1143956,1148677,1151192,1161978,1165004,1188930,1195051,1203631,1213378,1224181,1238357,1257040,1258381,1261818,1262653,1269143,1280387,1282199,1297495,1320290,1322588,1345521,1349178,1361723,1403416,1407837,1418238,1420552,1423364,1427143,1448855,1450451,1487256,1490160,1507152,1508617,1512050,1513884,1529778,1535528,1543298,1544636,1548029,1570331,1571987,1583429,1588438,1589561,1592144,1605573,1607223,1636566,1636898,1644148,1646925,1660120,1666744,1677832,1696331,1696432,1697076,1702479,1704609,1705639,1725043,1725412,1734848,1735465,1743989,1764879,1779206,1829271,1832442,1837996,1843984,1859552,1866281,1869612,1875717,1881321,1890356,1893828,1909005,1918182,1934106,1935004,1948542,1952627,1965002,1967532,1994064,2004445,2021656,2028963,2037234,2042071,2056501,2079212,2080548,2101673,2106827,2114438,2127291,2151515,2158466,2164023,2167570,2173567,2182738,2190416,2199170,2205313,2212666,2222744,2242320,2269487,2287918,2288055,2288587,2291843,2292256,2306725,2311825,2318764,2319185,2335465,2365942,2378860,2391205,2403042,2425928,2449458,2476608,2482886,2496595,2504682,2543959,2564842,2570283,2645064,2687103,2700354,2705320,2706288,2710638,2748696,2801041,2802689,2805976,2806227,2832467,2847264,2854819,2862337,2874138,2889642,2894622,2925325,2984777,2985122,2986308,2994510,3005750,3010370,3026286,3043606,3067413,3079569,3085790,3098136,3103518,3105016,3130190,3205110,3236801,3258568,3268157,3330602,3355836,3362908,3374733,3392504,3395358,3401219,3420749,3420852,3430203,3454006,3465307,3478491,3482080,3485946,3501831,3521753,3543952,3569990,3579544,3586376,3617738,3634023,3647255,3729545,3734750,3737316,3747385,3790573,3842260,3874792,3884212,3899195,3928404,3944640,3954920,3962698,3982005,3991395,4043071,4055461,4138301,4168538,4175817,4251916,4291663,4295823,4316647,4580091,4708183,4796724,4809503,4822599,4830810,4855531,4924444,4924583,5034012,5117708,5161932,5193831,5214595,5218070,5278497,5284134,5330928,5390939,5446602,5611814,5616435,5841122,5894982,6050797,6158487,6173830,6318543,6345770,6561327,7119097,7251729,7314438,8069243,8350794,9256802,10623876,11079708,11104474,15538471,20407224,28640475,33128384,34503097],"missing":[75,76,249,250,251,252,253,254,262,270,309,311,313,314,317,319,320]},{"column":"latitude","type":"range","values":[48.728083,48.746979,48.75955,48.76889,48.775314,48.779772,48.787175,48.789754,48.793055,48.795963,48.795991,48.802567,48.8027,48.803768,48.808681,48.8092,48.80981,48.810388,48.810539,48.81112,48.8147,48.81519,48.81592,48.81843,48.819196,48.82032,48.82096,48.82149,48.822155,48.82284,48.823189,48.824152,48.825882,48.826665,48.826833,48.827222,48.82794,48.828333,48.829747,48.829807,48.829822,48.83115,48.831483,48.831553,48.83209,48.832139,48.832328,48.83278,48.832913,48.833183,48.83367,48.833901,48.834,48.83421,48.834938,48.835,48.835481,48.83597,48.8364,48.837069,48.837419,48.837485,48.838,48.838082,48.838604,48.838654,48.83905,48.839194,48.839644,48.839649,48.83993,48.840578,48.840597,48.840684,48.841048,48.841343,48.841344,48.842233,48.842278,48.842351,48.842405,48.842626,48.842836,48.843466,48.84359,48.844276,48.844444,48.844566,48.844568,48.844722,48.84496,48.845093,48.845138,48.84515,48.845278,48.845634,48.846,48.846052,48.846111,48.846165,48.846591,48.846829,48.846844,48.8469,48.846944,48.846977,48.847139,48.847169,48.847326,48.847434,48.8475,48.847537,48.848025,48.848193,48.848333,48.848947,48.849143,48.850158,48.850193,48.850392,48.850909,48.851019,48.851425,48.85151,48.851529,48.851811,48.851898,48.85194,48.851944,48.851951,48.851976,48.852775,48.852851,48.853082,48.85329,48.853611,48.853792,48.853889,48.853917,48.85502,48.855103,48.85511,48.855214,48.855278,48.855683,48.85569,48.855907,48.856141,48.856238,48.856778,48.857445,48.857487,48.857667,48.857718,48.857803,48.858021,48.858055,48.858249,48.858352,48.85868,48.86,48.86048,48.860655,48.86108,48.86119,48.861295,48.862283,48.8625,48.862644,48.862921,48.86299,48.863301,48.8635,48.863912,48.864167,48.864335,48.864466,48.864531,48.864565,48.864904,48.864947,48.865299,48.86541,48.8655,48.86587,48.866111,48.866248,48.866488,48.867386,48.8675,48.867503,48.8676,48.868671,48.868738,48.868977,48.869521,48.869574,48.86972,48.869722,48.86977,48.869831,48.870636,48.870639,48.871,48.871138,48.87139,48.871426,48.871941,48.871944,48.871987,48.872083,48.872778,48.87307,48.873465,48.87367,48.873875,48.873889,48.874441,48.87472,48.8752,48.875278,48.875463,48.87549,48.87604,48.876111,48.876135,48.876302,48.87684,48.87708,48.877136,48.877183,48.877536,48.877778,48.878056,48.8783,48.878449,48.87846,48.8785,48.878821,48.879167,48.879552,48.879722,48.879788,48.88,48.88025,48.880502,48.880556,48.880833,48.88113,48.881137,48.881258,48.881808,48.882255,48.882319,48.882425,48.882476,48.88264,48.88292,48.883007,48.883253,48.883459,48.883611,48.883889,48.884057,48.88429,48.884411,48.884648,48.884849,48.885,48.885851,48.886667,48.886944,48.887,48.88788,48.888333,48.889139,48.889273,48.889481,48.88971,48.890278,48.890833,48.891,48.891213,48.89158,48.891852,48.892022,48.892222,48.892437,48.893333,48.893889,48.894,48.89434,48.895,48.896667,48.896944,48.89709,48.897274,48.897313,48.903056,48.9039,48.904497,48.90639,48.906538,48.9068,48.908317,48.91167,48.913829,48.91424,48.916667,48.917469,48.92,48.920777,48.923056,48.93028,48.930556,48.93806,48.94583],"missing":[]},{"column":"longitude","type":"range","values":[2.228331,2.231035,2.238177,2.238539,2.238877,2.243579,2.25,2.256956,2.25875,2.259549,2.259722,2.261194,2.263611,2.266214,2.267856,2.26902,2.269634,2.2721,2.272222,2.273434,2.273719,2.27667,2.278212,2.278716,2.278985,2.279052,2.280787,2.281817,2.281944,2.283889,2.285,2.285536,2.285779,2.285833,2.286621,2.286942,2.287061,2.287841,2.288073,2.289332,2.29,2.290392,2.291004,2.293118,2.29338,2.293487,2.293611,2.294215,2.294444,2.294512,2.295,2.296795,2.2973,2.29809,2.29834,2.298611,2.299211,2.300234,2.300556,2.301491,2.301826,2.302937,2.303668,2.304167,2.30588,2.306111,2.306737,2.306853,2.307504,2.308333,2.309476,2.30989,2.310036,2.310399,2.311002,2.312681,2.31333,2.3135,2.313741,2.314444,2.31446,2.314475,2.314867,2.314921,2.315206,2.316479,2.3173,2.3176,2.318287,2.31851,2.31953,2.319722,2.32111,2.32113,2.321557,2.321806,2.322052,2.322133,2.32238,2.322637,2.323072,2.323225,2.3244,2.325084,2.325364,2.325607,2.325833,2.32664,2.326655,2.326667,2.326914,2.326944,2.327222,2.3275,2.327763,2.327968,2.328611,2.328788,2.32895,2.329617,2.330325,2.330606,2.330652,2.33194,2.332353,2.332728,2.333197,2.333333,2.333703,2.33389,2.33393,2.33467,2.335322,2.336578,2.336633,2.337081,2.337341,2.337382,2.337573,2.338159,2.338688,2.338741,2.338889,2.33955,2.340283,2.34137,2.34149,2.343384,2.343889,2.34389,2.344342,2.344583,2.344782,2.344849,2.344876,2.345,2.34611,2.346389,2.3464,2.346545,2.347324,2.347936,2.348333,2.34845,2.348875,2.349365,2.349444,2.34975,2.35,2.350508,2.350556,2.351203,2.351525,2.351774,2.35225,2.352279,2.3525,2.35343,2.353889,2.354365,2.355,2.355692,2.355738,2.3561,2.356111,2.35762,2.357678,2.35778,2.358,2.358333,2.358531,2.359191,2.359909,2.36,2.360288,2.360595,2.360805,2.36083,2.360859,2.361,2.361849,2.361894,2.362071,2.362591,2.362718,2.36361,2.363811,2.363927,2.364839,2.364971,2.36529,2.36586,2.366,2.366111,2.366485,2.367358,2.367564,2.368082,2.368248,2.368333,2.368348,2.369077,2.370209,2.37025,2.37044,2.37067,2.370687,2.37116,2.372,2.372773,2.37284,2.373578,2.373889,2.374211,2.374381,2.374922,2.37516,2.376781,2.376947,2.37707,2.37789,2.37802,2.379,2.379448,2.379861,2.380106,2.380418,2.380651,2.381745,2.381772,2.38339,2.383398,2.383618,2.384639,2.385259,2.38588,2.386,2.386389,2.387388,2.38804,2.389508,2.389964,2.389974,2.390151,2.390938,2.3925,2.39296,2.394201,2.39479,2.395792,2.395833,2.39629,2.397863,2.398434,2.398451,2.39891,2.4004,2.400494,2.400912,2.401234,2.401752,2.402045,2.403,2.403785,2.40452,2.4061,2.406655,2.40699,2.407022,2.407278,2.407759,2.410668,2.412245,2.413,2.41386,2.41578,2.416289,2.418889,2.421882,2.423678,2.425,2.427228,2.428333,2.435764,2.436073,2.44,2.440822,2.441847,2.446432,2.449356,2.449994,2.450785,2.454617,2.459317,2.46472,2.4651,2.467539,2.4815],"missing":[]}],"profiles":[{"column":"name","plot":"top","values":null},{"column":"lines","plot":"top","values":null},{"column":"connect_rer","plot":"top","values":null},{"column":"passengers","plot":"histogram","values":null},{"column":"latitude","plot":"histogram","values":null},{"column":"longitude","plot":"histogram","values":null}],"view":{"filter":null,"sort":[],"hidden":[],"group_by":null},"export":{"formats":["csv"],"filename":"table","code":null},"view_state":{"url":false,"storage":false,"key":null,"undo":false},"details":[],"link":null,"colors":[]}</script>
</gt-table>

A preset only sets the starting point, and any of the `i_*()` methods
can be applied afterward to change it. The data types are always given
with the names that Polars uses, so a table made from a Pandas DataFrame
or a PyArrow table describes its columns in the same way.

## Grouped rows and linked tables

With `groupable=True` in `i_cols_controls()`, readers can group the rows
by any of the chosen columns, from a Group rows button in the control
bar. Each group gets a heading with its value and its number of rows,
and the rows are sorted within each group. The `group_by=` argument of
`i_view()` sets the grouping that the table starts with, which here is
the country of origin. In a paged table, a group that runs over several
pages repeats its heading on each page. This one shows all of its rows
in a scrolling area instead (with `i_pagination(False)` and
`i_scroll(500)`), and each group's heading stays in view while its rows
scroll past. The same `i_cols_controls()` method also decides which
columns can be sorted, searched, resized, hidden, or reordered.

```python
by_country = data.pl.gtcars.select("mfr", "model", "ctry_origin", "year", "hp", "msrp")

(
    GTI(by_country)
    .tab_header(title="GT cars, grouped by country")
    .cols_label(
        mfr="Make", model="Model", ctry_origin="Country", year="Year", hp="HP", msrp="MSRP"
    )
    .fmt_integer(columns=["year", "hp"], use_seps=False)
    .fmt_currency(columns="msrp", decimals=0)
    .i_cols_controls(columns=["mfr", "ctry_origin"], groupable=True)
    .i_view(sort="-hp", group_by="ctry_origin")
    .i_pagination(False)
    .i_scroll(500)
)
```

<gt-table data-gti-bar data-gti-scroll style="--gt-i-height: 500px">
<div id="quxzvrbcwj" style="padding-left:0px;padding-right:0px;padding-top:10px;padding-bottom:10px;overflow-x:auto;overflow-y:auto;width:auto;height:auto;">
<style>
#quxzvrbcwj table {
          font-family: var(--gt-font-family, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif);
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
#quxzvrbcwj {
  --_gt-background: var(--gt-table-background-color, var(--gt-color-background, #FFFFFF));
  --_gt-border: var(--gt-color-border, #D3D3D3);
  --_gt-border-strong: var(--gt-color-border-strong, #A8A8A8);
  --_gt-stripe: var(--gt-color-stripe, #F4F4F4);
  --_gt-text-dark: var(--gt-table-font-color, var(--gt-color-foreground, #333333));
  --_gt-text-light: var(--gt-table-font-color-light, #FFFFFF);
  --_gt-font-color-table: var(--_gt-text-dark);
  --_gt-font-color-heading: var(--_gt-text-dark);
  --_gt-font-color-column-labels: var(--_gt-text-dark);
  --_gt-font-color-row-group: var(--_gt-text-dark);
  --_gt-font-color-stub: var(--_gt-text-dark);
  --_gt-font-color-stub-row-group: var(--_gt-text-dark);
  --_gt-font-color-summary-row: var(--_gt-text-dark);
  --_gt-font-color-grand-summary-row: var(--_gt-text-dark);
  --_gt-font-color-footnotes: var(--_gt-text-dark);
  --_gt-font-color-source-notes: var(--_gt-text-dark);
  --_gt-font-color-row-striping: var(--_gt-text-dark);
}
@supports (color: light-dark(#000, #fff)) {
  #quxzvrbcwj {
    --_gt-background: light-dark(var(--gt-table-background-color, var(--gt-color-background, #FFFFFF)), var(--gt-table-background-color, var(--gt-color-background, #1E1E1E)));
    --_gt-border: light-dark(var(--gt-color-border, #D3D3D3), var(--gt-color-border, #4A4A4A));
    --_gt-border-strong: light-dark(var(--gt-color-border-strong, #A8A8A8), var(--gt-color-border-strong, #6E6E6E));
    --_gt-stripe: light-dark(var(--gt-color-stripe, #F4F4F4), var(--gt-color-stripe, #2A2A2A));
    --_gt-text-dark: light-dark(var(--gt-table-font-color, var(--gt-color-foreground, #333333)), var(--gt-table-font-color, #333333));
    --_gt-text-light: light-dark(var(--gt-table-font-color-light, #FFFFFF), var(--gt-table-font-color-light, var(--gt-color-foreground, #E0E0E0)));
    --_gt-font-color-table: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-heading: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-column-labels: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-grand-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-footnotes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-source-notes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-striping: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
  }
}
@layer {
  body[data-jp-theme-light="false"] #quxzvrbcwj,
  body.vscode-dark #quxzvrbcwj,
  body.vscode-high-contrast:not(.vscode-high-contrast-light) #quxzvrbcwj,
  body.quarto-dark #quxzvrbcwj,
  [data-bs-theme="dark"] #quxzvrbcwj,
  body.dark-theme[data-theme="dark"] #quxzvrbcwj {
    color-scheme: dark;
  }
  body[data-jp-theme-light="true"] #quxzvrbcwj,
  body.vscode-light #quxzvrbcwj,
  body.vscode-high-contrast-light #quxzvrbcwj,
  body.quarto-light #quxzvrbcwj,
  [data-bs-theme="light"] #quxzvrbcwj,
  body.light-theme[data-theme="light"] #quxzvrbcwj {
    color-scheme: light;
  }
}
@scope (body[data-jp-theme-light="false"], body.vscode-dark, body.vscode-high-contrast:not(.vscode-high-contrast-light), body.quarto-dark, [data-bs-theme="dark"], body.dark-theme[data-theme="dark"]) {
  #quxzvrbcwj {
    color-scheme: dark;
  }
}
@scope (body[data-jp-theme-light="true"], body.vscode-light, body.vscode-high-contrast-light, body.quarto-light, [data-bs-theme="light"], body.light-theme[data-theme="light"]) {
  #quxzvrbcwj {
    color-scheme: light;
  }
}
#quxzvrbcwj thead, #quxzvrbcwj tbody, #quxzvrbcwj tfoot, #quxzvrbcwj tr, #quxzvrbcwj td, #quxzvrbcwj th { border-style: none; }
#quxzvrbcwj tr { background-color: transparent; }
#quxzvrbcwj p { margin: 0; padding: 0; }
 #quxzvrbcwj .gt_table { display: table; border-collapse: collapse; line-height: normal; margin-left: var(--gt-table-margin-left, auto); margin-right: var(--gt-table-margin-right, auto); color: var(--_gt-font-color-table); font-size: var(--gt-table-font-size, var(--gt-font-size, 16px)); font-weight: var(--gt-table-font-weight, normal); font-style: var(--gt-table-font-style, normal); background-color: var(--_gt-background); width: var(--gt-table-width, auto); border-top-style: var(--gt-table-border-top-style, solid); border-top-width: var(--gt-table-border-top-width, 2px); border-top-color: var(--gt-table-border-top-color, var(--_gt-border-strong)); border-right-style: var(--gt-table-border-right-style, none); border-right-width: var(--gt-table-border-right-width, 2px); border-right-color: var(--gt-table-border-right-color, var(--_gt-border)); border-bottom-style: var(--gt-table-border-bottom-style, solid); border-bottom-width: var(--gt-table-border-bottom-width, 2px); border-bottom-color: var(--gt-table-border-bottom-color, var(--_gt-border-strong)); border-left-style: var(--gt-table-border-left-style, none); border-left-width: var(--gt-table-border-left-width, 2px); border-left-color: var(--gt-table-border-left-color, var(--_gt-border)); }
 #quxzvrbcwj .gt_caption { padding-top: 4px; padding-bottom: 4px; }
 #quxzvrbcwj .gt_title { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-title-font-size, 125%); font-weight: var(--gt-heading-title-font-weight, initial); padding-top: var(--gt-heading-padding, 4px); padding-bottom: var(--gt-heading-padding, 4px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-bottom-color: var(--_gt-background); border-bottom-width: 0; }
 #quxzvrbcwj .gt_subtitle { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-subtitle-font-size, 85%); font-weight: var(--gt-heading-subtitle-font-weight, initial); padding-top: calc(var(--gt-heading-padding, 4px) - 1px); padding-bottom: calc(var(--gt-heading-padding, 4px) + 1px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-top-color: var(--_gt-background); border-top-width: 0; }
 #quxzvrbcwj .gt_heading { background-color: var(--gt-heading-background-color, var(--_gt-background)); text-align: var(--gt-heading-align, center); border-bottom-color: var(--_gt-background); border-left-style: var(--gt-heading-border-lr-style, none); border-left-width: var(--gt-heading-border-lr-width, 1px); border-left-color: var(--gt-heading-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-heading-border-lr-style, none); border-right-width: var(--gt-heading-border-lr-width, 1px); border-right-color: var(--gt-heading-border-lr-color, var(--_gt-border)); }
 #quxzvrbcwj .gt_bottom_border { border-bottom-style: var(--gt-heading-border-bottom-style, solid); border-bottom-width: var(--gt-heading-border-bottom-width, 2px); border-bottom-color: var(--gt-heading-border-bottom-color, var(--_gt-border)); }
 #quxzvrbcwj .gt_col_headings { border-top-style: var(--gt-column-labels-border-top-style, solid); border-top-width: var(--gt-column-labels-border-top-width, 2px); border-top-color: var(--gt-column-labels-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-column-labels-border-lr-style, none); border-left-width: var(--gt-column-labels-border-lr-width, 1px); border-left-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-border-lr-style, none); border-right-width: var(--gt-column-labels-border-lr-width, 1px); border-right-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); }
 #quxzvrbcwj .gt_col_heading { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); border-left-style: var(--gt-column-labels-vlines-style, none); border-left-width: var(--gt-column-labels-vlines-width, 1px); border-left-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-vlines-style, none); border-right-width: var(--gt-column-labels-vlines-width, 1px); border-right-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: calc(var(--gt-column-labels-padding, 5px) + 1px); padding-left: var(--gt-column-labels-padding-horizontal, 5px); padding-right: var(--gt-column-labels-padding-horizontal, 5px); overflow-x: hidden; }
 #quxzvrbcwj .gt_column_spanner_outer { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); padding-top: 0; padding-bottom: 0; padding-left: 4px; padding-right: 4px; }
 #quxzvrbcwj .gt_column_spanner_outer:first-child { padding-left: 0; }
 #quxzvrbcwj .gt_column_spanner_outer:last-child { padding-right: 0; }
 #quxzvrbcwj .gt_column_spanner { border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: var(--gt-column-labels-padding, 5px); overflow-x: hidden; display: inline-block; width: 100%; }
 #quxzvrbcwj .gt_spanner_row { border-bottom-style: hidden; }
 #quxzvrbcwj .gt_group_heading { padding-top: var(--gt-row-group-padding, 8px); padding-bottom: var(--gt-row-group-padding, 8px); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); text-transform: var(--gt-row-group-text-transform, inherit); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-row-group-border-left-style, none); border-left-width: var(--gt-row-group-border-left-width, 1px); border-left-color: var(--gt-row-group-border-left-color, var(--_gt-border)); border-right-style: var(--gt-row-group-border-right-style, none); border-right-width: var(--gt-row-group-border-right-width, 1px); border-right-color: var(--gt-row-group-border-right-color, var(--_gt-border)); vertical-align: middle; text-align: left; }
 #quxzvrbcwj .gt_empty_group_heading { padding: 0.5px; color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); vertical-align: middle; }
 #quxzvrbcwj .gt_from_md> :first-child { margin-top: 0; }
 #quxzvrbcwj .gt_from_md> :last-child { margin-bottom: 0; }
 #quxzvrbcwj .gt_row { padding-top: var(--gt-data-row-padding, 8px); padding-bottom: var(--gt-data-row-padding, 8px); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); margin: 10px; border-top-style: var(--gt-table-body-hlines-style, solid); border-top-width: var(--gt-table-body-hlines-width, 1px); border-top-color: var(--gt-table-body-hlines-color, var(--_gt-border)); border-left-style: var(--gt-table-body-vlines-style, none); border-left-width: var(--gt-table-body-vlines-width, 1px); border-left-color: var(--gt-table-body-vlines-color, var(--_gt-border)); border-right-style: var(--gt-table-body-vlines-style, none); border-right-width: var(--gt-table-body-vlines-width, 1px); border-right-color: var(--gt-table-body-vlines-color, var(--_gt-border)); vertical-align: middle; overflow-x: hidden; }
 #quxzvrbcwj .gt_stub { color: var(--_gt-font-color-stub); background-color: var(--gt-stub-background-color, var(--_gt-background)); font-size: var(--gt-stub-font-size, 100%); font-weight: var(--gt-stub-font-weight, initial); text-transform: var(--gt-stub-text-transform, inherit); border-right-style: var(--gt-stub-border-style, solid); border-right-width: var(--gt-stub-border-width, 2px); border-right-color: var(--gt-stub-border-color, var(--_gt-border)); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); }
 #quxzvrbcwj .gt_indent_1 { text-indent: var(--gt-stub-indent-length, 5px); }
 #quxzvrbcwj .gt_indent_2 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 2); }
 #quxzvrbcwj .gt_indent_3 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 3); }
 #quxzvrbcwj .gt_indent_4 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 4); }
 #quxzvrbcwj .gt_indent_5 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 5); }
 #quxzvrbcwj .gt_stub_row_group { color: var(--_gt-font-color-stub-row-group); background-color: var(--gt-stub-row-group-background-color, var(--_gt-background)); font-size: var(--gt-stub-row-group-font-size, 100%); font-weight: var(--gt-stub-row-group-font-weight, initial); text-transform: var(--gt-stub-row-group-text-transform, inherit); border-right-style: var(--gt-stub-row-group-border-style, solid); border-right-width: var(--gt-stub-row-group-border-width, 2px); border-right-color: var(--gt-stub-row-group-border-color, var(--_gt-border)); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); vertical-align: top; }
 #quxzvrbcwj .gt_row_group_first td { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #quxzvrbcwj .gt_row_group_first th { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #quxzvrbcwj .gt_striped { color: var(--_gt-font-color-row-striping); background-color: var(--gt-row-striping-background-color, var(--_gt-stripe)); }
 #quxzvrbcwj .gt_table_body { border-top-style: var(--gt-table-body-border-top-style, solid); border-top-width: var(--gt-table-body-border-top-width, 2px); border-top-color: var(--gt-table-body-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-table-body-border-bottom-style, solid); border-bottom-width: var(--gt-table-body-border-bottom-width, 2px); border-bottom-color: var(--gt-table-body-border-bottom-color, var(--_gt-border)); }
 #quxzvrbcwj .gt_summary_row { color: var(--_gt-font-color-summary-row); background-color: var(--gt-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-summary-row-text-transform, inherit); padding-top: var(--gt-summary-row-padding, 8px); padding-bottom: var(--gt-summary-row-padding, 8px); padding-left: var(--gt-summary-row-padding-horizontal, 5px); padding-right: var(--gt-summary-row-padding-horizontal, 5px); }
 #quxzvrbcwj .gt_first_summary_row { border-top-style: var(--gt-summary-row-border-style, solid); border-top-width: var(--gt-summary-row-border-width, 2px); border-top-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #quxzvrbcwj .gt_last_summary_row_top { border-bottom-style: var(--gt-summary-row-border-style, solid); border-bottom-width: var(--gt-summary-row-border-width, 2px); border-bottom-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #quxzvrbcwj .gt_grand_summary_row { color: var(--_gt-font-color-grand-summary-row); background-color: var(--gt-grand-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-grand-summary-row-text-transform, inherit); padding-top: var(--gt-grand-summary-row-padding, 8px); padding-bottom: var(--gt-grand-summary-row-padding, 8px); padding-left: var(--gt-grand-summary-row-padding-horizontal, 5px); padding-right: var(--gt-grand-summary-row-padding-horizontal, 5px); }
 #quxzvrbcwj .gt_first_grand_summary_row_bottom { border-top-style: var(--gt-grand-summary-row-border-style, double); border-top-width: var(--gt-grand-summary-row-border-width, 6px); border-top-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #quxzvrbcwj .gt_last_grand_summary_row_top { border-bottom-style: var(--gt-grand-summary-row-border-style, double); border-bottom-width: var(--gt-grand-summary-row-border-width, 6px); border-bottom-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #quxzvrbcwj .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #quxzvrbcwj .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #quxzvrbcwj .gt_left { text-align: left; }
 #quxzvrbcwj .gt_center { text-align: center; }
 #quxzvrbcwj .gt_right { text-align: right; font-variant-numeric: tabular-nums; }
 #quxzvrbcwj .gt_font_normal { font-weight: normal; }
 #quxzvrbcwj .gt_font_bold { font-weight: bold; }
 #quxzvrbcwj .gt_font_italic { font-style: italic; }
 #quxzvrbcwj .gt_super { font-size: 65%; }
 #quxzvrbcwj .gt_footnotes { color: var(--_gt-font-color-footnotes); background-color: var(--gt-footnotes-background-color, var(--_gt-background)); border-bottom-style: none; border-bottom-width: 2px; border-bottom-color: #D3D3D3; border-left-style: none; border-left-width: 2px; border-left-color: #D3D3D3; border-right-style: none; border-right-width: 2px; border-right-color: #D3D3D3; }
 #quxzvrbcwj .gt_footnote { margin: 0px; font-size: 90%; padding-top: 4px; padding-bottom: 4px; padding-left: 5px; padding-right: 5px; }
 #quxzvrbcwj .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #quxzvrbcwj .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #quxzvrbcwj .gt_footnote_marks { font-size: 75%; vertical-align: 0.4em; position: initial; }
 #quxzvrbcwj .gt_asterisk { font-size: 100%; vertical-align: 0; }
 #quxzvrbcwj .gt_table a { color: inherit; font-weight: inherit; text-decoration: underline; text-underline-position: under; text-underline-offset: auto; }
</style>
<table class="gt_table" aria-labelledby="title" data-quarto-disable-processing="true" data-quarto-bootstrap="false">
<thead>
  <tr class="gt_heading">
    <td colspan="6" class="gt_heading gt_title gt_font_normal" id="title">GT cars, grouped by country</td>
  </tr>
<tr class="gt_col_headings">
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="mfr">Make</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="model">Model</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="ctry_origin">Country</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="year">Year</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="hp">HP</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="msrp">MSRP</th>
</tr>
</thead>
<tbody class="gt_table_body">
  <tr>
    <td headers="mfr" class="gt_row gt_left">Ford</td>
    <td headers="model" class="gt_row gt_left">GT</td>
    <td headers="ctry_origin" class="gt_row gt_left">United States</td>
    <td headers="year" class="gt_row gt_right">2017</td>
    <td headers="hp" class="gt_row gt_right">647</td>
    <td headers="msrp" class="gt_row gt_right">$447,000</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="model" class="gt_row gt_left">458 Speciale</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2015</td>
    <td headers="hp" class="gt_row gt_right">597</td>
    <td headers="msrp" class="gt_row gt_right">$291,744</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="model" class="gt_row gt_left">458 Spider</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2015</td>
    <td headers="hp" class="gt_row gt_right">562</td>
    <td headers="msrp" class="gt_row gt_right">$263,553</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="model" class="gt_row gt_left">458 Italia</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2014</td>
    <td headers="hp" class="gt_row gt_right">562</td>
    <td headers="msrp" class="gt_row gt_right">$233,509</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="model" class="gt_row gt_left">488 GTB</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">661</td>
    <td headers="msrp" class="gt_row gt_right">$245,400</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="model" class="gt_row gt_left">California</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2015</td>
    <td headers="hp" class="gt_row gt_right">553</td>
    <td headers="msrp" class="gt_row gt_right">$198,973</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="model" class="gt_row gt_left">GTC4Lusso</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2017</td>
    <td headers="hp" class="gt_row gt_right">680</td>
    <td headers="msrp" class="gt_row gt_right">$298,000</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="model" class="gt_row gt_left">FF</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2015</td>
    <td headers="hp" class="gt_row gt_right">652</td>
    <td headers="msrp" class="gt_row gt_right">$295,000</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="model" class="gt_row gt_left">F12Berlinetta</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2015</td>
    <td headers="hp" class="gt_row gt_right">731</td>
    <td headers="msrp" class="gt_row gt_right">$319,995</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="model" class="gt_row gt_left">LaFerrari</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2015</td>
    <td headers="hp" class="gt_row gt_right">949</td>
    <td headers="msrp" class="gt_row gt_right">$1,416,362</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Acura</td>
    <td headers="model" class="gt_row gt_left">NSX</td>
    <td headers="ctry_origin" class="gt_row gt_left">Japan</td>
    <td headers="year" class="gt_row gt_right">2017</td>
    <td headers="hp" class="gt_row gt_right">573</td>
    <td headers="msrp" class="gt_row gt_right">$156,000</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Nissan</td>
    <td headers="model" class="gt_row gt_left">GT-R</td>
    <td headers="ctry_origin" class="gt_row gt_left">Japan</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">545</td>
    <td headers="msrp" class="gt_row gt_right">$101,770</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Lamborghini</td>
    <td headers="model" class="gt_row gt_left">Aventador</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2015</td>
    <td headers="hp" class="gt_row gt_right">700</td>
    <td headers="msrp" class="gt_row gt_right">$397,500</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Lamborghini</td>
    <td headers="model" class="gt_row gt_left">Huracan</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2015</td>
    <td headers="hp" class="gt_row gt_right">610</td>
    <td headers="msrp" class="gt_row gt_right">$237,250</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Lamborghini</td>
    <td headers="model" class="gt_row gt_left">Gallardo</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2014</td>
    <td headers="hp" class="gt_row gt_right">550</td>
    <td headers="msrp" class="gt_row gt_right">$191,900</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Bentley</td>
    <td headers="model" class="gt_row gt_left">Continental GT</td>
    <td headers="ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">500</td>
    <td headers="msrp" class="gt_row gt_right">$198,500</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Maserati</td>
    <td headers="model" class="gt_row gt_left">Granturismo</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">454</td>
    <td headers="msrp" class="gt_row gt_right">$132,825</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Maserati</td>
    <td headers="model" class="gt_row gt_left">Quattroporte</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">404</td>
    <td headers="msrp" class="gt_row gt_right">$99,900</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Maserati</td>
    <td headers="model" class="gt_row gt_left">Ghibli</td>
    <td headers="ctry_origin" class="gt_row gt_left">Italy</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">345</td>
    <td headers="msrp" class="gt_row gt_right">$70,600</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">BMW</td>
    <td headers="model" class="gt_row gt_left">6-Series</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">315</td>
    <td headers="msrp" class="gt_row gt_right">$77,300</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">BMW</td>
    <td headers="model" class="gt_row gt_left">i8</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">357</td>
    <td headers="msrp" class="gt_row gt_right">$140,700</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">BMW</td>
    <td headers="model" class="gt_row gt_left">M4</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">425</td>
    <td headers="msrp" class="gt_row gt_right">$65,700</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">BMW</td>
    <td headers="model" class="gt_row gt_left">M5</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">560</td>
    <td headers="msrp" class="gt_row gt_right">$94,100</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">BMW</td>
    <td headers="model" class="gt_row gt_left">M6</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">560</td>
    <td headers="msrp" class="gt_row gt_right">$113,400</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Aston Martin</td>
    <td headers="model" class="gt_row gt_left">DB11</td>
    <td headers="ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="year" class="gt_row gt_right">2017</td>
    <td headers="hp" class="gt_row gt_right">608</td>
    <td headers="msrp" class="gt_row gt_right">$211,195</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Aston Martin</td>
    <td headers="model" class="gt_row gt_left">Rapide S</td>
    <td headers="ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">552</td>
    <td headers="msrp" class="gt_row gt_right">$205,300</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Aston Martin</td>
    <td headers="model" class="gt_row gt_left">Vanquish</td>
    <td headers="ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">568</td>
    <td headers="msrp" class="gt_row gt_right">$287,250</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Aston Martin</td>
    <td headers="model" class="gt_row gt_left">Vantage</td>
    <td headers="ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">430</td>
    <td headers="msrp" class="gt_row gt_right">$103,300</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Chevrolet</td>
    <td headers="model" class="gt_row gt_left">Corvette</td>
    <td headers="ctry_origin" class="gt_row gt_left">United States</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">650</td>
    <td headers="msrp" class="gt_row gt_right">$88,345</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Dodge</td>
    <td headers="model" class="gt_row gt_left">Viper</td>
    <td headers="ctry_origin" class="gt_row gt_left">United States</td>
    <td headers="year" class="gt_row gt_right">2017</td>
    <td headers="hp" class="gt_row gt_right">645</td>
    <td headers="msrp" class="gt_row gt_right">$95,895</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Audi</td>
    <td headers="model" class="gt_row gt_left">R8</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2015</td>
    <td headers="hp" class="gt_row gt_right">430</td>
    <td headers="msrp" class="gt_row gt_right">$115,900</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Audi</td>
    <td headers="model" class="gt_row gt_left">RS 7</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">560</td>
    <td headers="msrp" class="gt_row gt_right">$108,900</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Audi</td>
    <td headers="model" class="gt_row gt_left">S6</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">450</td>
    <td headers="msrp" class="gt_row gt_right">$70,900</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Audi</td>
    <td headers="model" class="gt_row gt_left">S7</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">450</td>
    <td headers="msrp" class="gt_row gt_right">$82,900</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Audi</td>
    <td headers="model" class="gt_row gt_left">S8</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">520</td>
    <td headers="msrp" class="gt_row gt_right">$114,900</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Lotus</td>
    <td headers="model" class="gt_row gt_left">Evora</td>
    <td headers="ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="year" class="gt_row gt_right">2017</td>
    <td headers="hp" class="gt_row gt_right">400</td>
    <td headers="msrp" class="gt_row gt_right">$91,900</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Jaguar</td>
    <td headers="model" class="gt_row gt_left">F-Type</td>
    <td headers="ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">340</td>
    <td headers="msrp" class="gt_row gt_right">$65,000</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Mercedes-Benz</td>
    <td headers="model" class="gt_row gt_left">AMG GT</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">503</td>
    <td headers="msrp" class="gt_row gt_right">$129,900</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Mercedes-Benz</td>
    <td headers="model" class="gt_row gt_left">SL-Class</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">329</td>
    <td headers="msrp" class="gt_row gt_right">$85,050</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Tesla</td>
    <td headers="model" class="gt_row gt_left">Model S</td>
    <td headers="ctry_origin" class="gt_row gt_left">United States</td>
    <td headers="year" class="gt_row gt_right">2017</td>
    <td headers="hp" class="gt_row gt_right">259</td>
    <td headers="msrp" class="gt_row gt_right">$74,500</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Porsche</td>
    <td headers="model" class="gt_row gt_left">718 Boxster</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2017</td>
    <td headers="hp" class="gt_row gt_right">300</td>
    <td headers="msrp" class="gt_row gt_right">$56,000</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Porsche</td>
    <td headers="model" class="gt_row gt_left">718 Cayman</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2017</td>
    <td headers="hp" class="gt_row gt_right">300</td>
    <td headers="msrp" class="gt_row gt_right">$53,900</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Porsche</td>
    <td headers="model" class="gt_row gt_left">911</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">350</td>
    <td headers="msrp" class="gt_row gt_right">$84,300</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Porsche</td>
    <td headers="model" class="gt_row gt_left">Panamera</td>
    <td headers="ctry_origin" class="gt_row gt_left">Germany</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">310</td>
    <td headers="msrp" class="gt_row gt_right">$78,100</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">McLaren</td>
    <td headers="model" class="gt_row gt_left">570</td>
    <td headers="ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">570</td>
    <td headers="msrp" class="gt_row gt_right">$184,900</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Rolls-Royce</td>
    <td headers="model" class="gt_row gt_left">Dawn</td>
    <td headers="ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">563</td>
    <td headers="msrp" class="gt_row gt_right">$335,000</td>
  </tr>
  <tr>
    <td headers="mfr" class="gt_row gt_left">Rolls-Royce</td>
    <td headers="model" class="gt_row gt_left">Wraith</td>
    <td headers="ctry_origin" class="gt_row gt_left">United Kingdom</td>
    <td headers="year" class="gt_row gt_right">2016</td>
    <td headers="hp" class="gt_row gt_right">624</td>
    <td headers="msrp" class="gt_row gt_right">$304,350</td>
  </tr>
</tbody>
</table>
</div>
<script type="application/json" data-gti-spec>{"version":1,"nrows":47,"columns":[{"id":"mfr","role":"data","kind":"string","align":"left","header":"mfr","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":true,"priority":null,"dtype":null,"missing":null},{"id":"model","role":"data","kind":"string","align":"left","header":"model","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"ctry_origin","role":"data","kind":"string","align":"left","header":"ctry_origin","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":true,"priority":null,"dtype":null,"missing":null},{"id":"year","role":"data","kind":"number","align":"right","header":"year","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"hp","role":"data","kind":"number","align":"right","header":"hp","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"msrp","role":"data","kind":"number","align":"right","header":"msrp","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null}],"query_columns":[],"spanners":[],"stub":{"columns":[],"groups_as_column":false},"groups":[],"body":[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46],"ranks":{"mfr":[8,7,7,7,7,7,7,7,7,7,0,15,10,10,10,4,12,12,12,3,3,3,3,3,1,1,1,1,5,6,2,2,2,2,2,11,9,14,14,18,16,16,16,16,13,17,17],"model":[20,1,2,0,3,11,22,19,18,27,32,21,10,26,23,12,25,34,24,5,46,28,29,30,14,37,42,43,13,44,35,36,38,39,40,16,17,9,41,31,6,7,8,33,4,15,45],"ctry_origin":[4,1,1,1,1,1,1,1,1,1,2,2,1,1,1,3,1,1,1,0,0,0,0,0,3,3,3,3,4,4,0,0,0,0,0,3,3,0,0,4,0,0,0,0,3,3,3],"year":[3,1,1,0,2,1,3,1,1,1,3,2,1,1,0,2,2,2,2,2,2,2,2,2,3,2,2,2,2,3,1,2,2,2,2,3,2,2,2,3,3,3,2,2,2,2,2],"hp":[33,28,23,23,36,21,37,35,39,40,27,18,38,30,19,15,14,10,6,3,8,11,22,22,29,20,25,12,34,32,12,22,13,13,17,9,5,16,4,0,1,1,7,2,26,24,31],"msrp":[45,38,36,33,35,30,40,39,42,46,26,17,44,34,28,29,24,16,4,7,25,3,14,20,32,31,37,18,12,15,22,19,5,9,21,13,2,23,11,6,1,0,10,8,27,43,41]},"striping":{"stub":false,"body":false},"controls":{"sorting":true,"search":true,"resizing":true,"selection":null,"bar":true},"pagination":{"enabled":false,"page_size":10,"page_sizes":[10,25,50,100],"size_select":true,"info":true,"type":"jump"},"display":{"highlight":true,"compact":false,"wrap":"auto","monospace":false,"parts":false,"row_numbers":false,"row_start":0,"dimensions":false,"data_kind":"Polars DataFrame"},"layout":{"height":"500px","responsive":"auto","stack_below":420},"filters":[],"profiles":[],"view":{"filter":null,"sort":[{"column":"hp","descending":true}],"hidden":[],"group_by":"ctry_origin"},"export":{"formats":[],"filename":"table","code":null},"view_state":{"url":false,"storage":false,"key":null,"undo":false},"details":[],"link":null,"colors":[]}</script>
</gt-table>

The `i_link()` method connects tables on the same page. Tables that
share a link name filter one another by a column they have in common, so
that the rows selected in one table restrict the others to the rows with
matching values. Selecting one or two makes in the first table below
limits the second table to their cars, and a tag in the second table's
control bar names the selection. All of this happens in the browser with
no server involved, so it works in a Quarto document or in a static page
such as this one.

```python
makes = (
    data.pl.gtcars
    .group_by("mfr")
    .agg(pl.len().alias("models"), pl.col("hp").max().alias("top_hp"))
    .sort(pl.col("mfr").str.to_lowercase())
)

(
    GTI(makes, rowname_col="mfr")
    .tab_header(title="Makes")
    .cols_label(models="Models", top_hp="Top HP")
    .fmt_integer(columns="top_hp", use_seps=False)
    .i_selection("multiple")
    .i_pagination(page_size=5)
    .i_link("gtcars", on="mfr")
)
```

<gt-table data-gti-bar>
<div id="pktygvvowk" style="padding-left:0px;padding-right:0px;padding-top:10px;padding-bottom:10px;overflow-x:auto;overflow-y:auto;width:auto;height:auto;">
<style>
#pktygvvowk table {
          font-family: var(--gt-font-family, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif);
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
#pktygvvowk {
  --_gt-background: var(--gt-table-background-color, var(--gt-color-background, #FFFFFF));
  --_gt-border: var(--gt-color-border, #D3D3D3);
  --_gt-border-strong: var(--gt-color-border-strong, #A8A8A8);
  --_gt-stripe: var(--gt-color-stripe, #F4F4F4);
  --_gt-text-dark: var(--gt-table-font-color, var(--gt-color-foreground, #333333));
  --_gt-text-light: var(--gt-table-font-color-light, #FFFFFF);
  --_gt-font-color-table: var(--_gt-text-dark);
  --_gt-font-color-heading: var(--_gt-text-dark);
  --_gt-font-color-column-labels: var(--_gt-text-dark);
  --_gt-font-color-row-group: var(--_gt-text-dark);
  --_gt-font-color-stub: var(--_gt-text-dark);
  --_gt-font-color-stub-row-group: var(--_gt-text-dark);
  --_gt-font-color-summary-row: var(--_gt-text-dark);
  --_gt-font-color-grand-summary-row: var(--_gt-text-dark);
  --_gt-font-color-footnotes: var(--_gt-text-dark);
  --_gt-font-color-source-notes: var(--_gt-text-dark);
  --_gt-font-color-row-striping: var(--_gt-text-dark);
}
@supports (color: light-dark(#000, #fff)) {
  #pktygvvowk {
    --_gt-background: light-dark(var(--gt-table-background-color, var(--gt-color-background, #FFFFFF)), var(--gt-table-background-color, var(--gt-color-background, #1E1E1E)));
    --_gt-border: light-dark(var(--gt-color-border, #D3D3D3), var(--gt-color-border, #4A4A4A));
    --_gt-border-strong: light-dark(var(--gt-color-border-strong, #A8A8A8), var(--gt-color-border-strong, #6E6E6E));
    --_gt-stripe: light-dark(var(--gt-color-stripe, #F4F4F4), var(--gt-color-stripe, #2A2A2A));
    --_gt-text-dark: light-dark(var(--gt-table-font-color, var(--gt-color-foreground, #333333)), var(--gt-table-font-color, #333333));
    --_gt-text-light: light-dark(var(--gt-table-font-color-light, #FFFFFF), var(--gt-table-font-color-light, var(--gt-color-foreground, #E0E0E0)));
    --_gt-font-color-table: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-heading: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-column-labels: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-grand-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-footnotes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-source-notes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-striping: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
  }
}
@layer {
  body[data-jp-theme-light="false"] #pktygvvowk,
  body.vscode-dark #pktygvvowk,
  body.vscode-high-contrast:not(.vscode-high-contrast-light) #pktygvvowk,
  body.quarto-dark #pktygvvowk,
  [data-bs-theme="dark"] #pktygvvowk,
  body.dark-theme[data-theme="dark"] #pktygvvowk {
    color-scheme: dark;
  }
  body[data-jp-theme-light="true"] #pktygvvowk,
  body.vscode-light #pktygvvowk,
  body.vscode-high-contrast-light #pktygvvowk,
  body.quarto-light #pktygvvowk,
  [data-bs-theme="light"] #pktygvvowk,
  body.light-theme[data-theme="light"] #pktygvvowk {
    color-scheme: light;
  }
}
@scope (body[data-jp-theme-light="false"], body.vscode-dark, body.vscode-high-contrast:not(.vscode-high-contrast-light), body.quarto-dark, [data-bs-theme="dark"], body.dark-theme[data-theme="dark"]) {
  #pktygvvowk {
    color-scheme: dark;
  }
}
@scope (body[data-jp-theme-light="true"], body.vscode-light, body.vscode-high-contrast-light, body.quarto-light, [data-bs-theme="light"], body.light-theme[data-theme="light"]) {
  #pktygvvowk {
    color-scheme: light;
  }
}
#pktygvvowk thead, #pktygvvowk tbody, #pktygvvowk tfoot, #pktygvvowk tr, #pktygvvowk td, #pktygvvowk th { border-style: none; }
#pktygvvowk tr { background-color: transparent; }
#pktygvvowk p { margin: 0; padding: 0; }
 #pktygvvowk .gt_table { display: table; border-collapse: collapse; line-height: normal; margin-left: var(--gt-table-margin-left, auto); margin-right: var(--gt-table-margin-right, auto); color: var(--_gt-font-color-table); font-size: var(--gt-table-font-size, var(--gt-font-size, 16px)); font-weight: var(--gt-table-font-weight, normal); font-style: var(--gt-table-font-style, normal); background-color: var(--_gt-background); width: var(--gt-table-width, auto); border-top-style: var(--gt-table-border-top-style, solid); border-top-width: var(--gt-table-border-top-width, 2px); border-top-color: var(--gt-table-border-top-color, var(--_gt-border-strong)); border-right-style: var(--gt-table-border-right-style, none); border-right-width: var(--gt-table-border-right-width, 2px); border-right-color: var(--gt-table-border-right-color, var(--_gt-border)); border-bottom-style: var(--gt-table-border-bottom-style, solid); border-bottom-width: var(--gt-table-border-bottom-width, 2px); border-bottom-color: var(--gt-table-border-bottom-color, var(--_gt-border-strong)); border-left-style: var(--gt-table-border-left-style, none); border-left-width: var(--gt-table-border-left-width, 2px); border-left-color: var(--gt-table-border-left-color, var(--_gt-border)); }
 #pktygvvowk .gt_caption { padding-top: 4px; padding-bottom: 4px; }
 #pktygvvowk .gt_title { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-title-font-size, 125%); font-weight: var(--gt-heading-title-font-weight, initial); padding-top: var(--gt-heading-padding, 4px); padding-bottom: var(--gt-heading-padding, 4px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-bottom-color: var(--_gt-background); border-bottom-width: 0; }
 #pktygvvowk .gt_subtitle { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-subtitle-font-size, 85%); font-weight: var(--gt-heading-subtitle-font-weight, initial); padding-top: calc(var(--gt-heading-padding, 4px) - 1px); padding-bottom: calc(var(--gt-heading-padding, 4px) + 1px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-top-color: var(--_gt-background); border-top-width: 0; }
 #pktygvvowk .gt_heading { background-color: var(--gt-heading-background-color, var(--_gt-background)); text-align: var(--gt-heading-align, center); border-bottom-color: var(--_gt-background); border-left-style: var(--gt-heading-border-lr-style, none); border-left-width: var(--gt-heading-border-lr-width, 1px); border-left-color: var(--gt-heading-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-heading-border-lr-style, none); border-right-width: var(--gt-heading-border-lr-width, 1px); border-right-color: var(--gt-heading-border-lr-color, var(--_gt-border)); }
 #pktygvvowk .gt_bottom_border { border-bottom-style: var(--gt-heading-border-bottom-style, solid); border-bottom-width: var(--gt-heading-border-bottom-width, 2px); border-bottom-color: var(--gt-heading-border-bottom-color, var(--_gt-border)); }
 #pktygvvowk .gt_col_headings { border-top-style: var(--gt-column-labels-border-top-style, solid); border-top-width: var(--gt-column-labels-border-top-width, 2px); border-top-color: var(--gt-column-labels-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-column-labels-border-lr-style, none); border-left-width: var(--gt-column-labels-border-lr-width, 1px); border-left-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-border-lr-style, none); border-right-width: var(--gt-column-labels-border-lr-width, 1px); border-right-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); }
 #pktygvvowk .gt_col_heading { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); border-left-style: var(--gt-column-labels-vlines-style, none); border-left-width: var(--gt-column-labels-vlines-width, 1px); border-left-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-vlines-style, none); border-right-width: var(--gt-column-labels-vlines-width, 1px); border-right-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: calc(var(--gt-column-labels-padding, 5px) + 1px); padding-left: var(--gt-column-labels-padding-horizontal, 5px); padding-right: var(--gt-column-labels-padding-horizontal, 5px); overflow-x: hidden; }
 #pktygvvowk .gt_column_spanner_outer { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); padding-top: 0; padding-bottom: 0; padding-left: 4px; padding-right: 4px; }
 #pktygvvowk .gt_column_spanner_outer:first-child { padding-left: 0; }
 #pktygvvowk .gt_column_spanner_outer:last-child { padding-right: 0; }
 #pktygvvowk .gt_column_spanner { border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: var(--gt-column-labels-padding, 5px); overflow-x: hidden; display: inline-block; width: 100%; }
 #pktygvvowk .gt_spanner_row { border-bottom-style: hidden; }
 #pktygvvowk .gt_group_heading { padding-top: var(--gt-row-group-padding, 8px); padding-bottom: var(--gt-row-group-padding, 8px); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); text-transform: var(--gt-row-group-text-transform, inherit); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-row-group-border-left-style, none); border-left-width: var(--gt-row-group-border-left-width, 1px); border-left-color: var(--gt-row-group-border-left-color, var(--_gt-border)); border-right-style: var(--gt-row-group-border-right-style, none); border-right-width: var(--gt-row-group-border-right-width, 1px); border-right-color: var(--gt-row-group-border-right-color, var(--_gt-border)); vertical-align: middle; text-align: left; }
 #pktygvvowk .gt_empty_group_heading { padding: 0.5px; color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); vertical-align: middle; }
 #pktygvvowk .gt_from_md> :first-child { margin-top: 0; }
 #pktygvvowk .gt_from_md> :last-child { margin-bottom: 0; }
 #pktygvvowk .gt_row { padding-top: var(--gt-data-row-padding, 8px); padding-bottom: var(--gt-data-row-padding, 8px); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); margin: 10px; border-top-style: var(--gt-table-body-hlines-style, solid); border-top-width: var(--gt-table-body-hlines-width, 1px); border-top-color: var(--gt-table-body-hlines-color, var(--_gt-border)); border-left-style: var(--gt-table-body-vlines-style, none); border-left-width: var(--gt-table-body-vlines-width, 1px); border-left-color: var(--gt-table-body-vlines-color, var(--_gt-border)); border-right-style: var(--gt-table-body-vlines-style, none); border-right-width: var(--gt-table-body-vlines-width, 1px); border-right-color: var(--gt-table-body-vlines-color, var(--_gt-border)); vertical-align: middle; overflow-x: hidden; }
 #pktygvvowk .gt_stub { color: var(--_gt-font-color-stub); background-color: var(--gt-stub-background-color, var(--_gt-background)); font-size: var(--gt-stub-font-size, 100%); font-weight: var(--gt-stub-font-weight, initial); text-transform: var(--gt-stub-text-transform, inherit); border-right-style: var(--gt-stub-border-style, solid); border-right-width: var(--gt-stub-border-width, 2px); border-right-color: var(--gt-stub-border-color, var(--_gt-border)); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); }
 #pktygvvowk .gt_indent_1 { text-indent: var(--gt-stub-indent-length, 5px); }
 #pktygvvowk .gt_indent_2 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 2); }
 #pktygvvowk .gt_indent_3 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 3); }
 #pktygvvowk .gt_indent_4 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 4); }
 #pktygvvowk .gt_indent_5 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 5); }
 #pktygvvowk .gt_stub_row_group { color: var(--_gt-font-color-stub-row-group); background-color: var(--gt-stub-row-group-background-color, var(--_gt-background)); font-size: var(--gt-stub-row-group-font-size, 100%); font-weight: var(--gt-stub-row-group-font-weight, initial); text-transform: var(--gt-stub-row-group-text-transform, inherit); border-right-style: var(--gt-stub-row-group-border-style, solid); border-right-width: var(--gt-stub-row-group-border-width, 2px); border-right-color: var(--gt-stub-row-group-border-color, var(--_gt-border)); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); vertical-align: top; }
 #pktygvvowk .gt_row_group_first td { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #pktygvvowk .gt_row_group_first th { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #pktygvvowk .gt_striped { color: var(--_gt-font-color-row-striping); background-color: var(--gt-row-striping-background-color, var(--_gt-stripe)); }
 #pktygvvowk .gt_table_body { border-top-style: var(--gt-table-body-border-top-style, solid); border-top-width: var(--gt-table-body-border-top-width, 2px); border-top-color: var(--gt-table-body-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-table-body-border-bottom-style, solid); border-bottom-width: var(--gt-table-body-border-bottom-width, 2px); border-bottom-color: var(--gt-table-body-border-bottom-color, var(--_gt-border)); }
 #pktygvvowk .gt_summary_row { color: var(--_gt-font-color-summary-row); background-color: var(--gt-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-summary-row-text-transform, inherit); padding-top: var(--gt-summary-row-padding, 8px); padding-bottom: var(--gt-summary-row-padding, 8px); padding-left: var(--gt-summary-row-padding-horizontal, 5px); padding-right: var(--gt-summary-row-padding-horizontal, 5px); }
 #pktygvvowk .gt_first_summary_row { border-top-style: var(--gt-summary-row-border-style, solid); border-top-width: var(--gt-summary-row-border-width, 2px); border-top-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #pktygvvowk .gt_last_summary_row_top { border-bottom-style: var(--gt-summary-row-border-style, solid); border-bottom-width: var(--gt-summary-row-border-width, 2px); border-bottom-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #pktygvvowk .gt_grand_summary_row { color: var(--_gt-font-color-grand-summary-row); background-color: var(--gt-grand-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-grand-summary-row-text-transform, inherit); padding-top: var(--gt-grand-summary-row-padding, 8px); padding-bottom: var(--gt-grand-summary-row-padding, 8px); padding-left: var(--gt-grand-summary-row-padding-horizontal, 5px); padding-right: var(--gt-grand-summary-row-padding-horizontal, 5px); }
 #pktygvvowk .gt_first_grand_summary_row_bottom { border-top-style: var(--gt-grand-summary-row-border-style, double); border-top-width: var(--gt-grand-summary-row-border-width, 6px); border-top-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #pktygvvowk .gt_last_grand_summary_row_top { border-bottom-style: var(--gt-grand-summary-row-border-style, double); border-bottom-width: var(--gt-grand-summary-row-border-width, 6px); border-bottom-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #pktygvvowk .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #pktygvvowk .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #pktygvvowk .gt_left { text-align: left; }
 #pktygvvowk .gt_center { text-align: center; }
 #pktygvvowk .gt_right { text-align: right; font-variant-numeric: tabular-nums; }
 #pktygvvowk .gt_font_normal { font-weight: normal; }
 #pktygvvowk .gt_font_bold { font-weight: bold; }
 #pktygvvowk .gt_font_italic { font-style: italic; }
 #pktygvvowk .gt_super { font-size: 65%; }
 #pktygvvowk .gt_footnotes { color: var(--_gt-font-color-footnotes); background-color: var(--gt-footnotes-background-color, var(--_gt-background)); border-bottom-style: none; border-bottom-width: 2px; border-bottom-color: #D3D3D3; border-left-style: none; border-left-width: 2px; border-left-color: #D3D3D3; border-right-style: none; border-right-width: 2px; border-right-color: #D3D3D3; }
 #pktygvvowk .gt_footnote { margin: 0px; font-size: 90%; padding-top: 4px; padding-bottom: 4px; padding-left: 5px; padding-right: 5px; }
 #pktygvvowk .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #pktygvvowk .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #pktygvvowk .gt_footnote_marks { font-size: 75%; vertical-align: 0.4em; position: initial; }
 #pktygvvowk .gt_asterisk { font-size: 100%; vertical-align: 0; }
 #pktygvvowk .gt_table a { color: inherit; font-weight: inherit; text-decoration: underline; text-underline-position: under; text-underline-offset: auto; }
</style>
<table class="gt_table" aria-labelledby="title" data-quarto-disable-processing="true" data-quarto-bootstrap="false">
<thead>
  <tr class="gt_heading">
    <td colspan="3" class="gt_heading gt_title gt_font_normal" id="title">Makes</td>
  </tr>
<tr class="gt_col_headings">
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col"></th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="models">Models</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="top_hp">Top HP</th>
</tr>
</thead>
<tbody class="gt_table_body">
  <tr>
    <th scope="row" id="stub-1" class="gt_row gt_left gt_stub">Acura</th>
    <td headers="stub-1 models" class="gt_row gt_right">1</td>
    <td headers="stub-1 top_hp" class="gt_row gt_right">573</td>
  </tr>
  <tr>
    <th scope="row" id="stub-2" class="gt_row gt_left gt_stub">Aston Martin</th>
    <td headers="stub-2 models" class="gt_row gt_right">4</td>
    <td headers="stub-2 top_hp" class="gt_row gt_right">608</td>
  </tr>
  <tr>
    <th scope="row" id="stub-3" class="gt_row gt_left gt_stub">Audi</th>
    <td headers="stub-3 models" class="gt_row gt_right">5</td>
    <td headers="stub-3 top_hp" class="gt_row gt_right">560</td>
  </tr>
  <tr>
    <th scope="row" id="stub-4" class="gt_row gt_left gt_stub">Bentley</th>
    <td headers="stub-4 models" class="gt_row gt_right">1</td>
    <td headers="stub-4 top_hp" class="gt_row gt_right">500</td>
  </tr>
  <tr>
    <th scope="row" id="stub-5" class="gt_row gt_left gt_stub">BMW</th>
    <td headers="stub-5 models" class="gt_row gt_right">5</td>
    <td headers="stub-5 top_hp" class="gt_row gt_right">560</td>
  </tr>
  <tr>
    <th scope="row" id="stub-6" class="gt_row gt_left gt_stub">Chevrolet</th>
    <td headers="stub-6 models" class="gt_row gt_right">1</td>
    <td headers="stub-6 top_hp" class="gt_row gt_right">650</td>
  </tr>
  <tr>
    <th scope="row" id="stub-7" class="gt_row gt_left gt_stub">Dodge</th>
    <td headers="stub-7 models" class="gt_row gt_right">1</td>
    <td headers="stub-7 top_hp" class="gt_row gt_right">645</td>
  </tr>
  <tr>
    <th scope="row" id="stub-8" class="gt_row gt_left gt_stub">Ferrari</th>
    <td headers="stub-8 models" class="gt_row gt_right">9</td>
    <td headers="stub-8 top_hp" class="gt_row gt_right">949</td>
  </tr>
  <tr>
    <th scope="row" id="stub-9" class="gt_row gt_left gt_stub">Ford</th>
    <td headers="stub-9 models" class="gt_row gt_right">1</td>
    <td headers="stub-9 top_hp" class="gt_row gt_right">647</td>
  </tr>
  <tr>
    <th scope="row" id="stub-10" class="gt_row gt_left gt_stub">Jaguar</th>
    <td headers="stub-10 models" class="gt_row gt_right">1</td>
    <td headers="stub-10 top_hp" class="gt_row gt_right">340</td>
  </tr>
  <tr>
    <th scope="row" id="stub-11" class="gt_row gt_left gt_stub">Lamborghini</th>
    <td headers="stub-11 models" class="gt_row gt_right">3</td>
    <td headers="stub-11 top_hp" class="gt_row gt_right">700</td>
  </tr>
  <tr>
    <th scope="row" id="stub-12" class="gt_row gt_left gt_stub">Lotus</th>
    <td headers="stub-12 models" class="gt_row gt_right">1</td>
    <td headers="stub-12 top_hp" class="gt_row gt_right">400</td>
  </tr>
  <tr>
    <th scope="row" id="stub-13" class="gt_row gt_left gt_stub">Maserati</th>
    <td headers="stub-13 models" class="gt_row gt_right">3</td>
    <td headers="stub-13 top_hp" class="gt_row gt_right">454</td>
  </tr>
  <tr>
    <th scope="row" id="stub-14" class="gt_row gt_left gt_stub">McLaren</th>
    <td headers="stub-14 models" class="gt_row gt_right">1</td>
    <td headers="stub-14 top_hp" class="gt_row gt_right">570</td>
  </tr>
  <tr>
    <th scope="row" id="stub-15" class="gt_row gt_left gt_stub">Mercedes-Benz</th>
    <td headers="stub-15 models" class="gt_row gt_right">2</td>
    <td headers="stub-15 top_hp" class="gt_row gt_right">503</td>
  </tr>
  <tr>
    <th scope="row" id="stub-16" class="gt_row gt_left gt_stub">Nissan</th>
    <td headers="stub-16 models" class="gt_row gt_right">1</td>
    <td headers="stub-16 top_hp" class="gt_row gt_right">545</td>
  </tr>
  <tr>
    <th scope="row" id="stub-17" class="gt_row gt_left gt_stub">Porsche</th>
    <td headers="stub-17 models" class="gt_row gt_right">4</td>
    <td headers="stub-17 top_hp" class="gt_row gt_right">350</td>
  </tr>
  <tr>
    <th scope="row" id="stub-18" class="gt_row gt_left gt_stub">Rolls-Royce</th>
    <td headers="stub-18 models" class="gt_row gt_right">2</td>
    <td headers="stub-18 top_hp" class="gt_row gt_right">624</td>
  </tr>
  <tr>
    <th scope="row" id="stub-19" class="gt_row gt_left gt_stub">Tesla</th>
    <td headers="stub-19 models" class="gt_row gt_right">1</td>
    <td headers="stub-19 top_hp" class="gt_row gt_right">259</td>
  </tr>
</tbody>
</table>
</div>
<script type="application/json" data-gti-spec>{"version":1,"nrows":19,"columns":[{"id":"mfr","role":"stub","kind":"string","align":"left","header":null,"sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"models","role":"data","kind":"number","align":"right","header":"models","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"top_hp","role":"data","kind":"number","align":"right","header":"top_hp","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null}],"query_columns":[],"spanners":[],"stub":{"columns":["mfr"],"groups_as_column":false},"groups":[],"body":[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18],"ranks":{"mfr":[0,1,2,4,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18],"models":[0,3,4,0,4,0,0,5,0,0,2,0,2,0,1,0,3,1,0],"top_hp":[10,11,8,5,8,15,13,17,14,1,16,3,4,9,6,7,2,12,0]},"striping":{"stub":false,"body":false},"controls":{"sorting":true,"search":true,"resizing":true,"selection":"multiple","bar":true},"pagination":{"enabled":true,"page_size":5,"page_sizes":[10,25,50,100],"size_select":true,"info":true,"type":"jump"},"display":{"highlight":true,"compact":false,"wrap":"auto","monospace":false,"parts":false,"row_numbers":false,"row_start":0,"dimensions":false,"data_kind":"Polars DataFrame"},"layout":{"height":null,"responsive":"auto","stack_below":420},"filters":[],"profiles":[],"view":{"filter":null,"sort":[],"hidden":[],"group_by":null},"export":{"formats":[],"filename":"table","code":null},"view_state":{"url":false,"storage":false,"key":null,"undo":false},"details":[],"link":{"group":"gtcars","on":"mfr","name":"Makes","label":"mfr","keys":["Acura","Aston Martin","Audi","Bentley","BMW","Chevrolet","Dodge","Ferrari","Ford","Jaguar","Lamborghini","Lotus","Maserati","McLaren","Mercedes-Benz","Nissan","Porsche","Rolls-Royce","Tesla"]},"colors":[]}</script>
</gt-table>

```python
(
    GTI(data.pl.gtcars.select("mfr", "model", "year", "hp", "msrp"), rowname_col="model")
    .tab_header(title="Cars")
    .cols_label(mfr="Make", year="Year", hp="HP", msrp="MSRP")
    .fmt_integer(columns=["year", "hp"], use_seps=False)
    .fmt_currency(columns="msrp", decimals=0)
    .i_link("gtcars", on="mfr")
)
```

<gt-table data-gti-bar>
<div id="dbvhfmiovf" style="padding-left:0px;padding-right:0px;padding-top:10px;padding-bottom:10px;overflow-x:auto;overflow-y:auto;width:auto;height:auto;">
<style>
#dbvhfmiovf table {
          font-family: var(--gt-font-family, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif);
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
#dbvhfmiovf {
  --_gt-background: var(--gt-table-background-color, var(--gt-color-background, #FFFFFF));
  --_gt-border: var(--gt-color-border, #D3D3D3);
  --_gt-border-strong: var(--gt-color-border-strong, #A8A8A8);
  --_gt-stripe: var(--gt-color-stripe, #F4F4F4);
  --_gt-text-dark: var(--gt-table-font-color, var(--gt-color-foreground, #333333));
  --_gt-text-light: var(--gt-table-font-color-light, #FFFFFF);
  --_gt-font-color-table: var(--_gt-text-dark);
  --_gt-font-color-heading: var(--_gt-text-dark);
  --_gt-font-color-column-labels: var(--_gt-text-dark);
  --_gt-font-color-row-group: var(--_gt-text-dark);
  --_gt-font-color-stub: var(--_gt-text-dark);
  --_gt-font-color-stub-row-group: var(--_gt-text-dark);
  --_gt-font-color-summary-row: var(--_gt-text-dark);
  --_gt-font-color-grand-summary-row: var(--_gt-text-dark);
  --_gt-font-color-footnotes: var(--_gt-text-dark);
  --_gt-font-color-source-notes: var(--_gt-text-dark);
  --_gt-font-color-row-striping: var(--_gt-text-dark);
}
@supports (color: light-dark(#000, #fff)) {
  #dbvhfmiovf {
    --_gt-background: light-dark(var(--gt-table-background-color, var(--gt-color-background, #FFFFFF)), var(--gt-table-background-color, var(--gt-color-background, #1E1E1E)));
    --_gt-border: light-dark(var(--gt-color-border, #D3D3D3), var(--gt-color-border, #4A4A4A));
    --_gt-border-strong: light-dark(var(--gt-color-border-strong, #A8A8A8), var(--gt-color-border-strong, #6E6E6E));
    --_gt-stripe: light-dark(var(--gt-color-stripe, #F4F4F4), var(--gt-color-stripe, #2A2A2A));
    --_gt-text-dark: light-dark(var(--gt-table-font-color, var(--gt-color-foreground, #333333)), var(--gt-table-font-color, #333333));
    --_gt-text-light: light-dark(var(--gt-table-font-color-light, #FFFFFF), var(--gt-table-font-color-light, var(--gt-color-foreground, #E0E0E0)));
    --_gt-font-color-table: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-heading: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-column-labels: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-grand-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-footnotes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-source-notes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-striping: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
  }
}
@layer {
  body[data-jp-theme-light="false"] #dbvhfmiovf,
  body.vscode-dark #dbvhfmiovf,
  body.vscode-high-contrast:not(.vscode-high-contrast-light) #dbvhfmiovf,
  body.quarto-dark #dbvhfmiovf,
  [data-bs-theme="dark"] #dbvhfmiovf,
  body.dark-theme[data-theme="dark"] #dbvhfmiovf {
    color-scheme: dark;
  }
  body[data-jp-theme-light="true"] #dbvhfmiovf,
  body.vscode-light #dbvhfmiovf,
  body.vscode-high-contrast-light #dbvhfmiovf,
  body.quarto-light #dbvhfmiovf,
  [data-bs-theme="light"] #dbvhfmiovf,
  body.light-theme[data-theme="light"] #dbvhfmiovf {
    color-scheme: light;
  }
}
@scope (body[data-jp-theme-light="false"], body.vscode-dark, body.vscode-high-contrast:not(.vscode-high-contrast-light), body.quarto-dark, [data-bs-theme="dark"], body.dark-theme[data-theme="dark"]) {
  #dbvhfmiovf {
    color-scheme: dark;
  }
}
@scope (body[data-jp-theme-light="true"], body.vscode-light, body.vscode-high-contrast-light, body.quarto-light, [data-bs-theme="light"], body.light-theme[data-theme="light"]) {
  #dbvhfmiovf {
    color-scheme: light;
  }
}
#dbvhfmiovf thead, #dbvhfmiovf tbody, #dbvhfmiovf tfoot, #dbvhfmiovf tr, #dbvhfmiovf td, #dbvhfmiovf th { border-style: none; }
#dbvhfmiovf tr { background-color: transparent; }
#dbvhfmiovf p { margin: 0; padding: 0; }
 #dbvhfmiovf .gt_table { display: table; border-collapse: collapse; line-height: normal; margin-left: var(--gt-table-margin-left, auto); margin-right: var(--gt-table-margin-right, auto); color: var(--_gt-font-color-table); font-size: var(--gt-table-font-size, var(--gt-font-size, 16px)); font-weight: var(--gt-table-font-weight, normal); font-style: var(--gt-table-font-style, normal); background-color: var(--_gt-background); width: var(--gt-table-width, auto); border-top-style: var(--gt-table-border-top-style, solid); border-top-width: var(--gt-table-border-top-width, 2px); border-top-color: var(--gt-table-border-top-color, var(--_gt-border-strong)); border-right-style: var(--gt-table-border-right-style, none); border-right-width: var(--gt-table-border-right-width, 2px); border-right-color: var(--gt-table-border-right-color, var(--_gt-border)); border-bottom-style: var(--gt-table-border-bottom-style, solid); border-bottom-width: var(--gt-table-border-bottom-width, 2px); border-bottom-color: var(--gt-table-border-bottom-color, var(--_gt-border-strong)); border-left-style: var(--gt-table-border-left-style, none); border-left-width: var(--gt-table-border-left-width, 2px); border-left-color: var(--gt-table-border-left-color, var(--_gt-border)); }
 #dbvhfmiovf .gt_caption { padding-top: 4px; padding-bottom: 4px; }
 #dbvhfmiovf .gt_title { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-title-font-size, 125%); font-weight: var(--gt-heading-title-font-weight, initial); padding-top: var(--gt-heading-padding, 4px); padding-bottom: var(--gt-heading-padding, 4px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-bottom-color: var(--_gt-background); border-bottom-width: 0; }
 #dbvhfmiovf .gt_subtitle { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-subtitle-font-size, 85%); font-weight: var(--gt-heading-subtitle-font-weight, initial); padding-top: calc(var(--gt-heading-padding, 4px) - 1px); padding-bottom: calc(var(--gt-heading-padding, 4px) + 1px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-top-color: var(--_gt-background); border-top-width: 0; }
 #dbvhfmiovf .gt_heading { background-color: var(--gt-heading-background-color, var(--_gt-background)); text-align: var(--gt-heading-align, center); border-bottom-color: var(--_gt-background); border-left-style: var(--gt-heading-border-lr-style, none); border-left-width: var(--gt-heading-border-lr-width, 1px); border-left-color: var(--gt-heading-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-heading-border-lr-style, none); border-right-width: var(--gt-heading-border-lr-width, 1px); border-right-color: var(--gt-heading-border-lr-color, var(--_gt-border)); }
 #dbvhfmiovf .gt_bottom_border { border-bottom-style: var(--gt-heading-border-bottom-style, solid); border-bottom-width: var(--gt-heading-border-bottom-width, 2px); border-bottom-color: var(--gt-heading-border-bottom-color, var(--_gt-border)); }
 #dbvhfmiovf .gt_col_headings { border-top-style: var(--gt-column-labels-border-top-style, solid); border-top-width: var(--gt-column-labels-border-top-width, 2px); border-top-color: var(--gt-column-labels-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-column-labels-border-lr-style, none); border-left-width: var(--gt-column-labels-border-lr-width, 1px); border-left-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-border-lr-style, none); border-right-width: var(--gt-column-labels-border-lr-width, 1px); border-right-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); }
 #dbvhfmiovf .gt_col_heading { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); border-left-style: var(--gt-column-labels-vlines-style, none); border-left-width: var(--gt-column-labels-vlines-width, 1px); border-left-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-vlines-style, none); border-right-width: var(--gt-column-labels-vlines-width, 1px); border-right-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: calc(var(--gt-column-labels-padding, 5px) + 1px); padding-left: var(--gt-column-labels-padding-horizontal, 5px); padding-right: var(--gt-column-labels-padding-horizontal, 5px); overflow-x: hidden; }
 #dbvhfmiovf .gt_column_spanner_outer { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); padding-top: 0; padding-bottom: 0; padding-left: 4px; padding-right: 4px; }
 #dbvhfmiovf .gt_column_spanner_outer:first-child { padding-left: 0; }
 #dbvhfmiovf .gt_column_spanner_outer:last-child { padding-right: 0; }
 #dbvhfmiovf .gt_column_spanner { border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: var(--gt-column-labels-padding, 5px); overflow-x: hidden; display: inline-block; width: 100%; }
 #dbvhfmiovf .gt_spanner_row { border-bottom-style: hidden; }
 #dbvhfmiovf .gt_group_heading { padding-top: var(--gt-row-group-padding, 8px); padding-bottom: var(--gt-row-group-padding, 8px); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); text-transform: var(--gt-row-group-text-transform, inherit); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-row-group-border-left-style, none); border-left-width: var(--gt-row-group-border-left-width, 1px); border-left-color: var(--gt-row-group-border-left-color, var(--_gt-border)); border-right-style: var(--gt-row-group-border-right-style, none); border-right-width: var(--gt-row-group-border-right-width, 1px); border-right-color: var(--gt-row-group-border-right-color, var(--_gt-border)); vertical-align: middle; text-align: left; }
 #dbvhfmiovf .gt_empty_group_heading { padding: 0.5px; color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); vertical-align: middle; }
 #dbvhfmiovf .gt_from_md> :first-child { margin-top: 0; }
 #dbvhfmiovf .gt_from_md> :last-child { margin-bottom: 0; }
 #dbvhfmiovf .gt_row { padding-top: var(--gt-data-row-padding, 8px); padding-bottom: var(--gt-data-row-padding, 8px); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); margin: 10px; border-top-style: var(--gt-table-body-hlines-style, solid); border-top-width: var(--gt-table-body-hlines-width, 1px); border-top-color: var(--gt-table-body-hlines-color, var(--_gt-border)); border-left-style: var(--gt-table-body-vlines-style, none); border-left-width: var(--gt-table-body-vlines-width, 1px); border-left-color: var(--gt-table-body-vlines-color, var(--_gt-border)); border-right-style: var(--gt-table-body-vlines-style, none); border-right-width: var(--gt-table-body-vlines-width, 1px); border-right-color: var(--gt-table-body-vlines-color, var(--_gt-border)); vertical-align: middle; overflow-x: hidden; }
 #dbvhfmiovf .gt_stub { color: var(--_gt-font-color-stub); background-color: var(--gt-stub-background-color, var(--_gt-background)); font-size: var(--gt-stub-font-size, 100%); font-weight: var(--gt-stub-font-weight, initial); text-transform: var(--gt-stub-text-transform, inherit); border-right-style: var(--gt-stub-border-style, solid); border-right-width: var(--gt-stub-border-width, 2px); border-right-color: var(--gt-stub-border-color, var(--_gt-border)); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); }
 #dbvhfmiovf .gt_indent_1 { text-indent: var(--gt-stub-indent-length, 5px); }
 #dbvhfmiovf .gt_indent_2 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 2); }
 #dbvhfmiovf .gt_indent_3 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 3); }
 #dbvhfmiovf .gt_indent_4 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 4); }
 #dbvhfmiovf .gt_indent_5 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 5); }
 #dbvhfmiovf .gt_stub_row_group { color: var(--_gt-font-color-stub-row-group); background-color: var(--gt-stub-row-group-background-color, var(--_gt-background)); font-size: var(--gt-stub-row-group-font-size, 100%); font-weight: var(--gt-stub-row-group-font-weight, initial); text-transform: var(--gt-stub-row-group-text-transform, inherit); border-right-style: var(--gt-stub-row-group-border-style, solid); border-right-width: var(--gt-stub-row-group-border-width, 2px); border-right-color: var(--gt-stub-row-group-border-color, var(--_gt-border)); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); vertical-align: top; }
 #dbvhfmiovf .gt_row_group_first td { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #dbvhfmiovf .gt_row_group_first th { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #dbvhfmiovf .gt_striped { color: var(--_gt-font-color-row-striping); background-color: var(--gt-row-striping-background-color, var(--_gt-stripe)); }
 #dbvhfmiovf .gt_table_body { border-top-style: var(--gt-table-body-border-top-style, solid); border-top-width: var(--gt-table-body-border-top-width, 2px); border-top-color: var(--gt-table-body-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-table-body-border-bottom-style, solid); border-bottom-width: var(--gt-table-body-border-bottom-width, 2px); border-bottom-color: var(--gt-table-body-border-bottom-color, var(--_gt-border)); }
 #dbvhfmiovf .gt_summary_row { color: var(--_gt-font-color-summary-row); background-color: var(--gt-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-summary-row-text-transform, inherit); padding-top: var(--gt-summary-row-padding, 8px); padding-bottom: var(--gt-summary-row-padding, 8px); padding-left: var(--gt-summary-row-padding-horizontal, 5px); padding-right: var(--gt-summary-row-padding-horizontal, 5px); }
 #dbvhfmiovf .gt_first_summary_row { border-top-style: var(--gt-summary-row-border-style, solid); border-top-width: var(--gt-summary-row-border-width, 2px); border-top-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #dbvhfmiovf .gt_last_summary_row_top { border-bottom-style: var(--gt-summary-row-border-style, solid); border-bottom-width: var(--gt-summary-row-border-width, 2px); border-bottom-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #dbvhfmiovf .gt_grand_summary_row { color: var(--_gt-font-color-grand-summary-row); background-color: var(--gt-grand-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-grand-summary-row-text-transform, inherit); padding-top: var(--gt-grand-summary-row-padding, 8px); padding-bottom: var(--gt-grand-summary-row-padding, 8px); padding-left: var(--gt-grand-summary-row-padding-horizontal, 5px); padding-right: var(--gt-grand-summary-row-padding-horizontal, 5px); }
 #dbvhfmiovf .gt_first_grand_summary_row_bottom { border-top-style: var(--gt-grand-summary-row-border-style, double); border-top-width: var(--gt-grand-summary-row-border-width, 6px); border-top-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #dbvhfmiovf .gt_last_grand_summary_row_top { border-bottom-style: var(--gt-grand-summary-row-border-style, double); border-bottom-width: var(--gt-grand-summary-row-border-width, 6px); border-bottom-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #dbvhfmiovf .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #dbvhfmiovf .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #dbvhfmiovf .gt_left { text-align: left; }
 #dbvhfmiovf .gt_center { text-align: center; }
 #dbvhfmiovf .gt_right { text-align: right; font-variant-numeric: tabular-nums; }
 #dbvhfmiovf .gt_font_normal { font-weight: normal; }
 #dbvhfmiovf .gt_font_bold { font-weight: bold; }
 #dbvhfmiovf .gt_font_italic { font-style: italic; }
 #dbvhfmiovf .gt_super { font-size: 65%; }
 #dbvhfmiovf .gt_footnotes { color: var(--_gt-font-color-footnotes); background-color: var(--gt-footnotes-background-color, var(--_gt-background)); border-bottom-style: none; border-bottom-width: 2px; border-bottom-color: #D3D3D3; border-left-style: none; border-left-width: 2px; border-left-color: #D3D3D3; border-right-style: none; border-right-width: 2px; border-right-color: #D3D3D3; }
 #dbvhfmiovf .gt_footnote { margin: 0px; font-size: 90%; padding-top: 4px; padding-bottom: 4px; padding-left: 5px; padding-right: 5px; }
 #dbvhfmiovf .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #dbvhfmiovf .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #dbvhfmiovf .gt_footnote_marks { font-size: 75%; vertical-align: 0.4em; position: initial; }
 #dbvhfmiovf .gt_asterisk { font-size: 100%; vertical-align: 0; }
 #dbvhfmiovf .gt_table a { color: inherit; font-weight: inherit; text-decoration: underline; text-underline-position: under; text-underline-offset: auto; }
</style>
<table class="gt_table" aria-labelledby="title" data-quarto-disable-processing="true" data-quarto-bootstrap="false">
<thead>
  <tr class="gt_heading">
    <td colspan="5" class="gt_heading gt_title gt_font_normal" id="title">Cars</td>
  </tr>
<tr class="gt_col_headings">
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col"></th>
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="mfr">Make</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="year">Year</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="hp">HP</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="msrp">MSRP</th>
</tr>
</thead>
<tbody class="gt_table_body">
  <tr>
    <th scope="row" id="stub-1" class="gt_row gt_left gt_stub">GT</th>
    <td headers="stub-1 mfr" class="gt_row gt_left">Ford</td>
    <td headers="stub-1 year" class="gt_row gt_right">2017</td>
    <td headers="stub-1 hp" class="gt_row gt_right">647</td>
    <td headers="stub-1 msrp" class="gt_row gt_right">$447,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-2" class="gt_row gt_left gt_stub">458 Speciale</th>
    <td headers="stub-2 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-2 year" class="gt_row gt_right">2015</td>
    <td headers="stub-2 hp" class="gt_row gt_right">597</td>
    <td headers="stub-2 msrp" class="gt_row gt_right">$291,744</td>
  </tr>
  <tr>
    <th scope="row" id="stub-3" class="gt_row gt_left gt_stub">458 Spider</th>
    <td headers="stub-3 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-3 year" class="gt_row gt_right">2015</td>
    <td headers="stub-3 hp" class="gt_row gt_right">562</td>
    <td headers="stub-3 msrp" class="gt_row gt_right">$263,553</td>
  </tr>
  <tr>
    <th scope="row" id="stub-4" class="gt_row gt_left gt_stub">458 Italia</th>
    <td headers="stub-4 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-4 year" class="gt_row gt_right">2014</td>
    <td headers="stub-4 hp" class="gt_row gt_right">562</td>
    <td headers="stub-4 msrp" class="gt_row gt_right">$233,509</td>
  </tr>
  <tr>
    <th scope="row" id="stub-5" class="gt_row gt_left gt_stub">488 GTB</th>
    <td headers="stub-5 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-5 year" class="gt_row gt_right">2016</td>
    <td headers="stub-5 hp" class="gt_row gt_right">661</td>
    <td headers="stub-5 msrp" class="gt_row gt_right">$245,400</td>
  </tr>
  <tr>
    <th scope="row" id="stub-6" class="gt_row gt_left gt_stub">California</th>
    <td headers="stub-6 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-6 year" class="gt_row gt_right">2015</td>
    <td headers="stub-6 hp" class="gt_row gt_right">553</td>
    <td headers="stub-6 msrp" class="gt_row gt_right">$198,973</td>
  </tr>
  <tr>
    <th scope="row" id="stub-7" class="gt_row gt_left gt_stub">GTC4Lusso</th>
    <td headers="stub-7 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-7 year" class="gt_row gt_right">2017</td>
    <td headers="stub-7 hp" class="gt_row gt_right">680</td>
    <td headers="stub-7 msrp" class="gt_row gt_right">$298,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-8" class="gt_row gt_left gt_stub">FF</th>
    <td headers="stub-8 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-8 year" class="gt_row gt_right">2015</td>
    <td headers="stub-8 hp" class="gt_row gt_right">652</td>
    <td headers="stub-8 msrp" class="gt_row gt_right">$295,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-9" class="gt_row gt_left gt_stub">F12Berlinetta</th>
    <td headers="stub-9 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-9 year" class="gt_row gt_right">2015</td>
    <td headers="stub-9 hp" class="gt_row gt_right">731</td>
    <td headers="stub-9 msrp" class="gt_row gt_right">$319,995</td>
  </tr>
  <tr>
    <th scope="row" id="stub-10" class="gt_row gt_left gt_stub">LaFerrari</th>
    <td headers="stub-10 mfr" class="gt_row gt_left">Ferrari</td>
    <td headers="stub-10 year" class="gt_row gt_right">2015</td>
    <td headers="stub-10 hp" class="gt_row gt_right">949</td>
    <td headers="stub-10 msrp" class="gt_row gt_right">$1,416,362</td>
  </tr>
  <tr>
    <th scope="row" id="stub-11" class="gt_row gt_left gt_stub">NSX</th>
    <td headers="stub-11 mfr" class="gt_row gt_left">Acura</td>
    <td headers="stub-11 year" class="gt_row gt_right">2017</td>
    <td headers="stub-11 hp" class="gt_row gt_right">573</td>
    <td headers="stub-11 msrp" class="gt_row gt_right">$156,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-12" class="gt_row gt_left gt_stub">GT-R</th>
    <td headers="stub-12 mfr" class="gt_row gt_left">Nissan</td>
    <td headers="stub-12 year" class="gt_row gt_right">2016</td>
    <td headers="stub-12 hp" class="gt_row gt_right">545</td>
    <td headers="stub-12 msrp" class="gt_row gt_right">$101,770</td>
  </tr>
  <tr>
    <th scope="row" id="stub-13" class="gt_row gt_left gt_stub">Aventador</th>
    <td headers="stub-13 mfr" class="gt_row gt_left">Lamborghini</td>
    <td headers="stub-13 year" class="gt_row gt_right">2015</td>
    <td headers="stub-13 hp" class="gt_row gt_right">700</td>
    <td headers="stub-13 msrp" class="gt_row gt_right">$397,500</td>
  </tr>
  <tr>
    <th scope="row" id="stub-14" class="gt_row gt_left gt_stub">Huracan</th>
    <td headers="stub-14 mfr" class="gt_row gt_left">Lamborghini</td>
    <td headers="stub-14 year" class="gt_row gt_right">2015</td>
    <td headers="stub-14 hp" class="gt_row gt_right">610</td>
    <td headers="stub-14 msrp" class="gt_row gt_right">$237,250</td>
  </tr>
  <tr>
    <th scope="row" id="stub-15" class="gt_row gt_left gt_stub">Gallardo</th>
    <td headers="stub-15 mfr" class="gt_row gt_left">Lamborghini</td>
    <td headers="stub-15 year" class="gt_row gt_right">2014</td>
    <td headers="stub-15 hp" class="gt_row gt_right">550</td>
    <td headers="stub-15 msrp" class="gt_row gt_right">$191,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-16" class="gt_row gt_left gt_stub">Continental GT</th>
    <td headers="stub-16 mfr" class="gt_row gt_left">Bentley</td>
    <td headers="stub-16 year" class="gt_row gt_right">2016</td>
    <td headers="stub-16 hp" class="gt_row gt_right">500</td>
    <td headers="stub-16 msrp" class="gt_row gt_right">$198,500</td>
  </tr>
  <tr>
    <th scope="row" id="stub-17" class="gt_row gt_left gt_stub">Granturismo</th>
    <td headers="stub-17 mfr" class="gt_row gt_left">Maserati</td>
    <td headers="stub-17 year" class="gt_row gt_right">2016</td>
    <td headers="stub-17 hp" class="gt_row gt_right">454</td>
    <td headers="stub-17 msrp" class="gt_row gt_right">$132,825</td>
  </tr>
  <tr>
    <th scope="row" id="stub-18" class="gt_row gt_left gt_stub">Quattroporte</th>
    <td headers="stub-18 mfr" class="gt_row gt_left">Maserati</td>
    <td headers="stub-18 year" class="gt_row gt_right">2016</td>
    <td headers="stub-18 hp" class="gt_row gt_right">404</td>
    <td headers="stub-18 msrp" class="gt_row gt_right">$99,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-19" class="gt_row gt_left gt_stub">Ghibli</th>
    <td headers="stub-19 mfr" class="gt_row gt_left">Maserati</td>
    <td headers="stub-19 year" class="gt_row gt_right">2016</td>
    <td headers="stub-19 hp" class="gt_row gt_right">345</td>
    <td headers="stub-19 msrp" class="gt_row gt_right">$70,600</td>
  </tr>
  <tr>
    <th scope="row" id="stub-20" class="gt_row gt_left gt_stub">6-Series</th>
    <td headers="stub-20 mfr" class="gt_row gt_left">BMW</td>
    <td headers="stub-20 year" class="gt_row gt_right">2016</td>
    <td headers="stub-20 hp" class="gt_row gt_right">315</td>
    <td headers="stub-20 msrp" class="gt_row gt_right">$77,300</td>
  </tr>
  <tr>
    <th scope="row" id="stub-21" class="gt_row gt_left gt_stub">i8</th>
    <td headers="stub-21 mfr" class="gt_row gt_left">BMW</td>
    <td headers="stub-21 year" class="gt_row gt_right">2016</td>
    <td headers="stub-21 hp" class="gt_row gt_right">357</td>
    <td headers="stub-21 msrp" class="gt_row gt_right">$140,700</td>
  </tr>
  <tr>
    <th scope="row" id="stub-22" class="gt_row gt_left gt_stub">M4</th>
    <td headers="stub-22 mfr" class="gt_row gt_left">BMW</td>
    <td headers="stub-22 year" class="gt_row gt_right">2016</td>
    <td headers="stub-22 hp" class="gt_row gt_right">425</td>
    <td headers="stub-22 msrp" class="gt_row gt_right">$65,700</td>
  </tr>
  <tr>
    <th scope="row" id="stub-23" class="gt_row gt_left gt_stub">M5</th>
    <td headers="stub-23 mfr" class="gt_row gt_left">BMW</td>
    <td headers="stub-23 year" class="gt_row gt_right">2016</td>
    <td headers="stub-23 hp" class="gt_row gt_right">560</td>
    <td headers="stub-23 msrp" class="gt_row gt_right">$94,100</td>
  </tr>
  <tr>
    <th scope="row" id="stub-24" class="gt_row gt_left gt_stub">M6</th>
    <td headers="stub-24 mfr" class="gt_row gt_left">BMW</td>
    <td headers="stub-24 year" class="gt_row gt_right">2016</td>
    <td headers="stub-24 hp" class="gt_row gt_right">560</td>
    <td headers="stub-24 msrp" class="gt_row gt_right">$113,400</td>
  </tr>
  <tr>
    <th scope="row" id="stub-25" class="gt_row gt_left gt_stub">DB11</th>
    <td headers="stub-25 mfr" class="gt_row gt_left">Aston Martin</td>
    <td headers="stub-25 year" class="gt_row gt_right">2017</td>
    <td headers="stub-25 hp" class="gt_row gt_right">608</td>
    <td headers="stub-25 msrp" class="gt_row gt_right">$211,195</td>
  </tr>
  <tr>
    <th scope="row" id="stub-26" class="gt_row gt_left gt_stub">Rapide S</th>
    <td headers="stub-26 mfr" class="gt_row gt_left">Aston Martin</td>
    <td headers="stub-26 year" class="gt_row gt_right">2016</td>
    <td headers="stub-26 hp" class="gt_row gt_right">552</td>
    <td headers="stub-26 msrp" class="gt_row gt_right">$205,300</td>
  </tr>
  <tr>
    <th scope="row" id="stub-27" class="gt_row gt_left gt_stub">Vanquish</th>
    <td headers="stub-27 mfr" class="gt_row gt_left">Aston Martin</td>
    <td headers="stub-27 year" class="gt_row gt_right">2016</td>
    <td headers="stub-27 hp" class="gt_row gt_right">568</td>
    <td headers="stub-27 msrp" class="gt_row gt_right">$287,250</td>
  </tr>
  <tr>
    <th scope="row" id="stub-28" class="gt_row gt_left gt_stub">Vantage</th>
    <td headers="stub-28 mfr" class="gt_row gt_left">Aston Martin</td>
    <td headers="stub-28 year" class="gt_row gt_right">2016</td>
    <td headers="stub-28 hp" class="gt_row gt_right">430</td>
    <td headers="stub-28 msrp" class="gt_row gt_right">$103,300</td>
  </tr>
  <tr>
    <th scope="row" id="stub-29" class="gt_row gt_left gt_stub">Corvette</th>
    <td headers="stub-29 mfr" class="gt_row gt_left">Chevrolet</td>
    <td headers="stub-29 year" class="gt_row gt_right">2016</td>
    <td headers="stub-29 hp" class="gt_row gt_right">650</td>
    <td headers="stub-29 msrp" class="gt_row gt_right">$88,345</td>
  </tr>
  <tr>
    <th scope="row" id="stub-30" class="gt_row gt_left gt_stub">Viper</th>
    <td headers="stub-30 mfr" class="gt_row gt_left">Dodge</td>
    <td headers="stub-30 year" class="gt_row gt_right">2017</td>
    <td headers="stub-30 hp" class="gt_row gt_right">645</td>
    <td headers="stub-30 msrp" class="gt_row gt_right">$95,895</td>
  </tr>
  <tr>
    <th scope="row" id="stub-31" class="gt_row gt_left gt_stub">R8</th>
    <td headers="stub-31 mfr" class="gt_row gt_left">Audi</td>
    <td headers="stub-31 year" class="gt_row gt_right">2015</td>
    <td headers="stub-31 hp" class="gt_row gt_right">430</td>
    <td headers="stub-31 msrp" class="gt_row gt_right">$115,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-32" class="gt_row gt_left gt_stub">RS 7</th>
    <td headers="stub-32 mfr" class="gt_row gt_left">Audi</td>
    <td headers="stub-32 year" class="gt_row gt_right">2016</td>
    <td headers="stub-32 hp" class="gt_row gt_right">560</td>
    <td headers="stub-32 msrp" class="gt_row gt_right">$108,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-33" class="gt_row gt_left gt_stub">S6</th>
    <td headers="stub-33 mfr" class="gt_row gt_left">Audi</td>
    <td headers="stub-33 year" class="gt_row gt_right">2016</td>
    <td headers="stub-33 hp" class="gt_row gt_right">450</td>
    <td headers="stub-33 msrp" class="gt_row gt_right">$70,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-34" class="gt_row gt_left gt_stub">S7</th>
    <td headers="stub-34 mfr" class="gt_row gt_left">Audi</td>
    <td headers="stub-34 year" class="gt_row gt_right">2016</td>
    <td headers="stub-34 hp" class="gt_row gt_right">450</td>
    <td headers="stub-34 msrp" class="gt_row gt_right">$82,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-35" class="gt_row gt_left gt_stub">S8</th>
    <td headers="stub-35 mfr" class="gt_row gt_left">Audi</td>
    <td headers="stub-35 year" class="gt_row gt_right">2016</td>
    <td headers="stub-35 hp" class="gt_row gt_right">520</td>
    <td headers="stub-35 msrp" class="gt_row gt_right">$114,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-36" class="gt_row gt_left gt_stub">Evora</th>
    <td headers="stub-36 mfr" class="gt_row gt_left">Lotus</td>
    <td headers="stub-36 year" class="gt_row gt_right">2017</td>
    <td headers="stub-36 hp" class="gt_row gt_right">400</td>
    <td headers="stub-36 msrp" class="gt_row gt_right">$91,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-37" class="gt_row gt_left gt_stub">F-Type</th>
    <td headers="stub-37 mfr" class="gt_row gt_left">Jaguar</td>
    <td headers="stub-37 year" class="gt_row gt_right">2016</td>
    <td headers="stub-37 hp" class="gt_row gt_right">340</td>
    <td headers="stub-37 msrp" class="gt_row gt_right">$65,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-38" class="gt_row gt_left gt_stub">AMG GT</th>
    <td headers="stub-38 mfr" class="gt_row gt_left">Mercedes-Benz</td>
    <td headers="stub-38 year" class="gt_row gt_right">2016</td>
    <td headers="stub-38 hp" class="gt_row gt_right">503</td>
    <td headers="stub-38 msrp" class="gt_row gt_right">$129,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-39" class="gt_row gt_left gt_stub">SL-Class</th>
    <td headers="stub-39 mfr" class="gt_row gt_left">Mercedes-Benz</td>
    <td headers="stub-39 year" class="gt_row gt_right">2016</td>
    <td headers="stub-39 hp" class="gt_row gt_right">329</td>
    <td headers="stub-39 msrp" class="gt_row gt_right">$85,050</td>
  </tr>
  <tr>
    <th scope="row" id="stub-40" class="gt_row gt_left gt_stub">Model S</th>
    <td headers="stub-40 mfr" class="gt_row gt_left">Tesla</td>
    <td headers="stub-40 year" class="gt_row gt_right">2017</td>
    <td headers="stub-40 hp" class="gt_row gt_right">259</td>
    <td headers="stub-40 msrp" class="gt_row gt_right">$74,500</td>
  </tr>
  <tr>
    <th scope="row" id="stub-41" class="gt_row gt_left gt_stub">718 Boxster</th>
    <td headers="stub-41 mfr" class="gt_row gt_left">Porsche</td>
    <td headers="stub-41 year" class="gt_row gt_right">2017</td>
    <td headers="stub-41 hp" class="gt_row gt_right">300</td>
    <td headers="stub-41 msrp" class="gt_row gt_right">$56,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-42" class="gt_row gt_left gt_stub">718 Cayman</th>
    <td headers="stub-42 mfr" class="gt_row gt_left">Porsche</td>
    <td headers="stub-42 year" class="gt_row gt_right">2017</td>
    <td headers="stub-42 hp" class="gt_row gt_right">300</td>
    <td headers="stub-42 msrp" class="gt_row gt_right">$53,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-43" class="gt_row gt_left gt_stub">911</th>
    <td headers="stub-43 mfr" class="gt_row gt_left">Porsche</td>
    <td headers="stub-43 year" class="gt_row gt_right">2016</td>
    <td headers="stub-43 hp" class="gt_row gt_right">350</td>
    <td headers="stub-43 msrp" class="gt_row gt_right">$84,300</td>
  </tr>
  <tr>
    <th scope="row" id="stub-44" class="gt_row gt_left gt_stub">Panamera</th>
    <td headers="stub-44 mfr" class="gt_row gt_left">Porsche</td>
    <td headers="stub-44 year" class="gt_row gt_right">2016</td>
    <td headers="stub-44 hp" class="gt_row gt_right">310</td>
    <td headers="stub-44 msrp" class="gt_row gt_right">$78,100</td>
  </tr>
  <tr>
    <th scope="row" id="stub-45" class="gt_row gt_left gt_stub">570</th>
    <td headers="stub-45 mfr" class="gt_row gt_left">McLaren</td>
    <td headers="stub-45 year" class="gt_row gt_right">2016</td>
    <td headers="stub-45 hp" class="gt_row gt_right">570</td>
    <td headers="stub-45 msrp" class="gt_row gt_right">$184,900</td>
  </tr>
  <tr>
    <th scope="row" id="stub-46" class="gt_row gt_left gt_stub">Dawn</th>
    <td headers="stub-46 mfr" class="gt_row gt_left">Rolls-Royce</td>
    <td headers="stub-46 year" class="gt_row gt_right">2016</td>
    <td headers="stub-46 hp" class="gt_row gt_right">563</td>
    <td headers="stub-46 msrp" class="gt_row gt_right">$335,000</td>
  </tr>
  <tr>
    <th scope="row" id="stub-47" class="gt_row gt_left gt_stub">Wraith</th>
    <td headers="stub-47 mfr" class="gt_row gt_left">Rolls-Royce</td>
    <td headers="stub-47 year" class="gt_row gt_right">2016</td>
    <td headers="stub-47 hp" class="gt_row gt_right">624</td>
    <td headers="stub-47 msrp" class="gt_row gt_right">$304,350</td>
  </tr>
</tbody>
</table>
</div>
<script type="application/json" data-gti-spec>{"version":1,"nrows":47,"columns":[{"id":"model","role":"stub","kind":"string","align":"left","header":null,"sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"mfr","role":"data","kind":"string","align":"left","header":"mfr","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"year","role":"data","kind":"number","align":"right","header":"year","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"hp","role":"data","kind":"number","align":"right","header":"hp","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null},{"id":"msrp","role":"data","kind":"number","align":"right","header":"msrp","sortable":true,"searchable":true,"resizable":true,"pin":null,"hideable":false,"reorderable":false,"groupable":false,"priority":null,"dtype":null,"missing":null}],"query_columns":[],"spanners":[],"stub":{"columns":["model"],"groups_as_column":false},"groups":[],"body":[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46],"ranks":{"model":[20,1,2,0,3,11,22,19,18,27,32,21,10,26,23,12,25,34,24,5,46,28,29,30,14,37,42,43,13,44,35,36,38,39,40,16,17,9,41,31,6,7,8,33,4,15,45],"mfr":[8,7,7,7,7,7,7,7,7,7,0,15,10,10,10,4,12,12,12,3,3,3,3,3,1,1,1,1,5,6,2,2,2,2,2,11,9,14,14,18,16,16,16,16,13,17,17],"year":[3,1,1,0,2,1,3,1,1,1,3,2,1,1,0,2,2,2,2,2,2,2,2,2,3,2,2,2,2,3,1,2,2,2,2,3,2,2,2,3,3,3,2,2,2,2,2],"hp":[33,28,23,23,36,21,37,35,39,40,27,18,38,30,19,15,14,10,6,3,8,11,22,22,29,20,25,12,34,32,12,22,13,13,17,9,5,16,4,0,1,1,7,2,26,24,31],"msrp":[45,38,36,33,35,30,40,39,42,46,26,17,44,34,28,29,24,16,4,7,25,3,14,20,32,31,37,18,12,15,22,19,5,9,21,13,2,23,11,6,1,0,10,8,27,43,41]},"striping":{"stub":false,"body":false},"controls":{"sorting":true,"search":true,"resizing":true,"selection":null,"bar":true},"pagination":{"enabled":true,"page_size":10,"page_sizes":[10,25,50,100],"size_select":true,"info":true,"type":"jump"},"display":{"highlight":true,"compact":false,"wrap":"auto","monospace":false,"parts":false,"row_numbers":false,"row_start":0,"dimensions":false,"data_kind":"Polars DataFrame"},"layout":{"height":null,"responsive":"auto","stack_below":420},"filters":[],"profiles":[],"view":{"filter":null,"sort":[],"hidden":[],"group_by":null},"export":{"formats":[],"filename":"table","code":null},"view_state":{"url":false,"storage":false,"key":null,"undo":false},"details":[],"link":{"group":"gtcars","on":"mfr","name":"Cars","label":"Make","keys":["Ford","Ferrari","Ferrari","Ferrari","Ferrari","Ferrari","Ferrari","Ferrari","Ferrari","Ferrari","Acura","Nissan","Lamborghini","Lamborghini","Lamborghini","Bentley","Maserati","Maserati","Maserati","BMW","BMW","BMW","BMW","BMW","Aston Martin","Aston Martin","Aston Martin","Aston Martin","Chevrolet","Dodge","Audi","Audi","Audi","Audi","Audi","Lotus","Jaguar","Mercedes-Benz","Mercedes-Benz","Tesla","Porsche","Porsche","Porsche","Porsche","McLaren","Rolls-Royce","Rolls-Royce"]},"colors":[]}</script>
</gt-table>

## `GTI` in notebooks and apps

Everything shown so far takes place in the browser, without Python. A
`GTI` table can also report what readers do with it back to Python, and
be changed from Python in return. In a Jupyter notebook, `i_as_widget()`
turns the table into a widget whose view and selection can be read and
set from other cells (this needs the `great_tables[widget]` extra).

```python
widget = (
    GTI(data.pl.gtcars.select("mfr", "model", "year", "hp", "msrp"))
    .i_cols_filter(columns="mfr", type="facet")
    .i_selection("multiple")
    .i_as_widget()
)

widget
```

In a later cell, `widget.view(selected=True)` returns the selected rows
as a DataFrame of the same library as the input data, and
`widget.query`, `widget.search`, and `widget.sort` hold the current
filters, search, and sort. Assigning to any of these (with
`widget.sort = "-hp"`, for instance) changes the table as it is
displayed, and `widget.on_change()` takes a function to run whenever a
reader changes the table.

The same two-way connection is available in the main Python app
frameworks. In Shiny, a table rendered with `render_gt()` exposes its
view, its rows, and its selection as inputs named after the output, and
`update_gti()` changes them from the server:

```python
from shiny import App, reactive, render, ui
from great_tables import GTI, data
from great_tables.shiny import output_gt, render_gt, update_gti

app_ui = ui.page_fluid(
    ui.input_action_button("fastest", "Fastest first"),
    output_gt("cars"),
    ui.output_text("chosen"),
)


def server(input, output, session):
    @render_gt
    def cars():
        return (
            GTI(data.pl.gtcars.select("mfr", "model", "year", "hp", "msrp"))
            .i_cols_filter(columns="mfr", type="facet")
            .i_selection("multiple")
        )

    @render.text
    def chosen():
        return f"{len(input.cars_selection())} of {len(input.cars_rows())} cars selected"

    @reactive.effect
    @reactive.event(input.fastest)
    def _():
        update_gti("cars", sort="-hp", selection=[])


app = App(app_ui, server)
```

Streamlit has `st_gti()`, Panel has `GTIPane`, Solara has the `GTITable`
component, and marimo has `mo_gti()`, and each of these follows the
usual habits of its framework, so that a reader's filters and selection
reach the app in the same way as any other input. For web apps built
with Flask, Django, or FastHTML, the `great_tables.web` module has
helpers for placing interactive tables in a page, and this post was put
together with the same helpers.

## Large tables and performance

A `GTI` table written to a page carries all of its rows with it, so that
it can be sorted, searched, and filtered in the browser without a
server. For a large paged table, only the first page is written out in
full, and the rest of the rows are stored in a compact form that the
browser turns into rows as they are needed. The first page therefore
appears right away, and the browser never has to lay out more than a
page of rows at a time, which keeps a large table quick to load (the
Cannes and Gibraltar tables above are both stored this way). To put some
numbers to this, we wrote the two largest datasets bundled with the
package, `sp500` and `pizzaplace`, to pages as `GTI` tables and as
static `GT` tables, and loaded each page in Chrome on a laptop and on a
simulated mid-range phone.

<div id="tklpjpttbc" style="padding-left:0px;padding-right:0px;padding-top:10px;padding-bottom:10px;overflow-x:auto;overflow-y:auto;width:auto;height:auto;">
<style>
#tklpjpttbc table {
          font-family: var(--gt-font-family, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif);
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
#tklpjpttbc {
  --_gt-background: var(--gt-table-background-color, var(--gt-color-background, #FFFFFF));
  --_gt-border: var(--gt-color-border, #D3D3D3);
  --_gt-border-strong: var(--gt-color-border-strong, #A8A8A8);
  --_gt-stripe: var(--gt-color-stripe, #F4F4F4);
  --_gt-text-dark: var(--gt-table-font-color, var(--gt-color-foreground, #333333));
  --_gt-text-light: var(--gt-table-font-color-light, #FFFFFF);
  --_gt-font-color-table: var(--_gt-text-dark);
  --_gt-font-color-heading: var(--_gt-text-dark);
  --_gt-font-color-column-labels: var(--_gt-text-dark);
  --_gt-font-color-row-group: var(--_gt-text-dark);
  --_gt-font-color-stub: var(--_gt-text-dark);
  --_gt-font-color-stub-row-group: var(--_gt-text-dark);
  --_gt-font-color-summary-row: var(--_gt-text-dark);
  --_gt-font-color-grand-summary-row: var(--_gt-text-dark);
  --_gt-font-color-footnotes: var(--_gt-text-dark);
  --_gt-font-color-source-notes: var(--_gt-text-dark);
  --_gt-font-color-row-striping: var(--_gt-text-dark);
}
@supports (color: light-dark(#000, #fff)) {
  #tklpjpttbc {
    --_gt-background: light-dark(var(--gt-table-background-color, var(--gt-color-background, #FFFFFF)), var(--gt-table-background-color, var(--gt-color-background, #1E1E1E)));
    --_gt-border: light-dark(var(--gt-color-border, #D3D3D3), var(--gt-color-border, #4A4A4A));
    --_gt-border-strong: light-dark(var(--gt-color-border-strong, #A8A8A8), var(--gt-color-border-strong, #6E6E6E));
    --_gt-stripe: light-dark(var(--gt-color-stripe, #F4F4F4), var(--gt-color-stripe, #2A2A2A));
    --_gt-text-dark: light-dark(var(--gt-table-font-color, var(--gt-color-foreground, #333333)), var(--gt-table-font-color, #333333));
    --_gt-text-light: light-dark(var(--gt-table-font-color-light, #FFFFFF), var(--gt-table-font-color-light, var(--gt-color-foreground, #E0E0E0)));
    --_gt-font-color-table: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-heading: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-column-labels: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-grand-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-footnotes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-source-notes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-striping: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
  }
}
@layer {
  body[data-jp-theme-light="false"] #tklpjpttbc,
  body.vscode-dark #tklpjpttbc,
  body.vscode-high-contrast:not(.vscode-high-contrast-light) #tklpjpttbc,
  body.quarto-dark #tklpjpttbc,
  [data-bs-theme="dark"] #tklpjpttbc,
  body.dark-theme[data-theme="dark"] #tklpjpttbc {
    color-scheme: dark;
  }
  body[data-jp-theme-light="true"] #tklpjpttbc,
  body.vscode-light #tklpjpttbc,
  body.vscode-high-contrast-light #tklpjpttbc,
  body.quarto-light #tklpjpttbc,
  [data-bs-theme="light"] #tklpjpttbc,
  body.light-theme[data-theme="light"] #tklpjpttbc {
    color-scheme: light;
  }
}
@scope (body[data-jp-theme-light="false"], body.vscode-dark, body.vscode-high-contrast:not(.vscode-high-contrast-light), body.quarto-dark, [data-bs-theme="dark"], body.dark-theme[data-theme="dark"]) {
  #tklpjpttbc {
    color-scheme: dark;
  }
}
@scope (body[data-jp-theme-light="true"], body.vscode-light, body.vscode-high-contrast-light, body.quarto-light, [data-bs-theme="light"], body.light-theme[data-theme="light"]) {
  #tklpjpttbc {
    color-scheme: light;
  }
}
#tklpjpttbc thead, #tklpjpttbc tbody, #tklpjpttbc tfoot, #tklpjpttbc tr, #tklpjpttbc td, #tklpjpttbc th { border-style: none; }
#tklpjpttbc tr { background-color: transparent; }
#tklpjpttbc p { margin: 0; padding: 0; }
 #tklpjpttbc .gt_table { display: table; border-collapse: collapse; line-height: normal; margin-left: var(--gt-table-margin-left, auto); margin-right: var(--gt-table-margin-right, auto); color: var(--_gt-font-color-table); font-size: var(--gt-table-font-size, var(--gt-font-size, 16px)); font-weight: var(--gt-table-font-weight, normal); font-style: var(--gt-table-font-style, normal); background-color: var(--_gt-background); width: var(--gt-table-width, auto); border-top-style: var(--gt-table-border-top-style, solid); border-top-width: var(--gt-table-border-top-width, 2px); border-top-color: var(--gt-table-border-top-color, var(--_gt-border-strong)); border-right-style: var(--gt-table-border-right-style, none); border-right-width: var(--gt-table-border-right-width, 2px); border-right-color: var(--gt-table-border-right-color, var(--_gt-border)); border-bottom-style: var(--gt-table-border-bottom-style, solid); border-bottom-width: var(--gt-table-border-bottom-width, 2px); border-bottom-color: var(--gt-table-border-bottom-color, var(--_gt-border-strong)); border-left-style: var(--gt-table-border-left-style, none); border-left-width: var(--gt-table-border-left-width, 2px); border-left-color: var(--gt-table-border-left-color, var(--_gt-border)); }
 #tklpjpttbc .gt_caption { padding-top: 4px; padding-bottom: 4px; }
 #tklpjpttbc .gt_title { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-title-font-size, 125%); font-weight: var(--gt-heading-title-font-weight, initial); padding-top: var(--gt-heading-padding, 4px); padding-bottom: var(--gt-heading-padding, 4px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-bottom-color: var(--_gt-background); border-bottom-width: 0; }
 #tklpjpttbc .gt_subtitle { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-subtitle-font-size, 85%); font-weight: var(--gt-heading-subtitle-font-weight, initial); padding-top: calc(var(--gt-heading-padding, 4px) - 1px); padding-bottom: calc(var(--gt-heading-padding, 4px) + 1px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-top-color: var(--_gt-background); border-top-width: 0; }
 #tklpjpttbc .gt_heading { background-color: var(--gt-heading-background-color, var(--_gt-background)); text-align: var(--gt-heading-align, center); border-bottom-color: var(--_gt-background); border-left-style: var(--gt-heading-border-lr-style, none); border-left-width: var(--gt-heading-border-lr-width, 1px); border-left-color: var(--gt-heading-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-heading-border-lr-style, none); border-right-width: var(--gt-heading-border-lr-width, 1px); border-right-color: var(--gt-heading-border-lr-color, var(--_gt-border)); }
 #tklpjpttbc .gt_bottom_border { border-bottom-style: var(--gt-heading-border-bottom-style, solid); border-bottom-width: var(--gt-heading-border-bottom-width, 2px); border-bottom-color: var(--gt-heading-border-bottom-color, var(--_gt-border)); }
 #tklpjpttbc .gt_col_headings { border-top-style: var(--gt-column-labels-border-top-style, solid); border-top-width: var(--gt-column-labels-border-top-width, 2px); border-top-color: var(--gt-column-labels-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-column-labels-border-lr-style, none); border-left-width: var(--gt-column-labels-border-lr-width, 1px); border-left-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-border-lr-style, none); border-right-width: var(--gt-column-labels-border-lr-width, 1px); border-right-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); }
 #tklpjpttbc .gt_col_heading { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); border-left-style: var(--gt-column-labels-vlines-style, none); border-left-width: var(--gt-column-labels-vlines-width, 1px); border-left-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-vlines-style, none); border-right-width: var(--gt-column-labels-vlines-width, 1px); border-right-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: calc(var(--gt-column-labels-padding, 5px) + 1px); padding-left: var(--gt-column-labels-padding-horizontal, 5px); padding-right: var(--gt-column-labels-padding-horizontal, 5px); overflow-x: hidden; }
 #tklpjpttbc .gt_column_spanner_outer { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); padding-top: 0; padding-bottom: 0; padding-left: 4px; padding-right: 4px; }
 #tklpjpttbc .gt_column_spanner_outer:first-child { padding-left: 0; }
 #tklpjpttbc .gt_column_spanner_outer:last-child { padding-right: 0; }
 #tklpjpttbc .gt_column_spanner { border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: var(--gt-column-labels-padding, 5px); overflow-x: hidden; display: inline-block; width: 100%; }
 #tklpjpttbc .gt_spanner_row { border-bottom-style: hidden; }
 #tklpjpttbc .gt_group_heading { padding-top: var(--gt-row-group-padding, 8px); padding-bottom: var(--gt-row-group-padding, 8px); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); text-transform: var(--gt-row-group-text-transform, inherit); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-row-group-border-left-style, none); border-left-width: var(--gt-row-group-border-left-width, 1px); border-left-color: var(--gt-row-group-border-left-color, var(--_gt-border)); border-right-style: var(--gt-row-group-border-right-style, none); border-right-width: var(--gt-row-group-border-right-width, 1px); border-right-color: var(--gt-row-group-border-right-color, var(--_gt-border)); vertical-align: middle; text-align: left; }
 #tklpjpttbc .gt_empty_group_heading { padding: 0.5px; color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); vertical-align: middle; }
 #tklpjpttbc .gt_from_md> :first-child { margin-top: 0; }
 #tklpjpttbc .gt_from_md> :last-child { margin-bottom: 0; }
 #tklpjpttbc .gt_row { padding-top: var(--gt-data-row-padding, 8px); padding-bottom: var(--gt-data-row-padding, 8px); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); margin: 10px; border-top-style: var(--gt-table-body-hlines-style, solid); border-top-width: var(--gt-table-body-hlines-width, 1px); border-top-color: var(--gt-table-body-hlines-color, var(--_gt-border)); border-left-style: var(--gt-table-body-vlines-style, none); border-left-width: var(--gt-table-body-vlines-width, 1px); border-left-color: var(--gt-table-body-vlines-color, var(--_gt-border)); border-right-style: var(--gt-table-body-vlines-style, none); border-right-width: var(--gt-table-body-vlines-width, 1px); border-right-color: var(--gt-table-body-vlines-color, var(--_gt-border)); vertical-align: middle; overflow-x: hidden; }
 #tklpjpttbc .gt_stub { color: var(--_gt-font-color-stub); background-color: var(--gt-stub-background-color, var(--_gt-background)); font-size: var(--gt-stub-font-size, 100%); font-weight: var(--gt-stub-font-weight, initial); text-transform: var(--gt-stub-text-transform, inherit); border-right-style: var(--gt-stub-border-style, solid); border-right-width: var(--gt-stub-border-width, 2px); border-right-color: var(--gt-stub-border-color, var(--_gt-border)); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); }
 #tklpjpttbc .gt_indent_1 { text-indent: var(--gt-stub-indent-length, 5px); }
 #tklpjpttbc .gt_indent_2 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 2); }
 #tklpjpttbc .gt_indent_3 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 3); }
 #tklpjpttbc .gt_indent_4 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 4); }
 #tklpjpttbc .gt_indent_5 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 5); }
 #tklpjpttbc .gt_stub_row_group { color: var(--_gt-font-color-stub-row-group); background-color: var(--gt-stub-row-group-background-color, var(--_gt-background)); font-size: var(--gt-stub-row-group-font-size, 100%); font-weight: var(--gt-stub-row-group-font-weight, initial); text-transform: var(--gt-stub-row-group-text-transform, inherit); border-right-style: var(--gt-stub-row-group-border-style, solid); border-right-width: var(--gt-stub-row-group-border-width, 2px); border-right-color: var(--gt-stub-row-group-border-color, var(--_gt-border)); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); vertical-align: top; }
 #tklpjpttbc .gt_row_group_first td { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #tklpjpttbc .gt_row_group_first th { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #tklpjpttbc .gt_striped { color: var(--_gt-font-color-row-striping); background-color: var(--gt-row-striping-background-color, var(--_gt-stripe)); }
 #tklpjpttbc .gt_table_body { border-top-style: var(--gt-table-body-border-top-style, solid); border-top-width: var(--gt-table-body-border-top-width, 2px); border-top-color: var(--gt-table-body-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-table-body-border-bottom-style, solid); border-bottom-width: var(--gt-table-body-border-bottom-width, 2px); border-bottom-color: var(--gt-table-body-border-bottom-color, var(--_gt-border)); }
 #tklpjpttbc .gt_summary_row { color: var(--_gt-font-color-summary-row); background-color: var(--gt-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-summary-row-text-transform, inherit); padding-top: var(--gt-summary-row-padding, 8px); padding-bottom: var(--gt-summary-row-padding, 8px); padding-left: var(--gt-summary-row-padding-horizontal, 5px); padding-right: var(--gt-summary-row-padding-horizontal, 5px); }
 #tklpjpttbc .gt_first_summary_row { border-top-style: var(--gt-summary-row-border-style, solid); border-top-width: var(--gt-summary-row-border-width, 2px); border-top-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #tklpjpttbc .gt_last_summary_row_top { border-bottom-style: var(--gt-summary-row-border-style, solid); border-bottom-width: var(--gt-summary-row-border-width, 2px); border-bottom-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #tklpjpttbc .gt_grand_summary_row { color: var(--_gt-font-color-grand-summary-row); background-color: var(--gt-grand-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-grand-summary-row-text-transform, inherit); padding-top: var(--gt-grand-summary-row-padding, 8px); padding-bottom: var(--gt-grand-summary-row-padding, 8px); padding-left: var(--gt-grand-summary-row-padding-horizontal, 5px); padding-right: var(--gt-grand-summary-row-padding-horizontal, 5px); }
 #tklpjpttbc .gt_first_grand_summary_row_bottom { border-top-style: var(--gt-grand-summary-row-border-style, double); border-top-width: var(--gt-grand-summary-row-border-width, 6px); border-top-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #tklpjpttbc .gt_last_grand_summary_row_top { border-bottom-style: var(--gt-grand-summary-row-border-style, double); border-bottom-width: var(--gt-grand-summary-row-border-width, 6px); border-bottom-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #tklpjpttbc .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #tklpjpttbc .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #tklpjpttbc .gt_left { text-align: left; }
 #tklpjpttbc .gt_center { text-align: center; }
 #tklpjpttbc .gt_right { text-align: right; font-variant-numeric: tabular-nums; }
 #tklpjpttbc .gt_font_normal { font-weight: normal; }
 #tklpjpttbc .gt_font_bold { font-weight: bold; }
 #tklpjpttbc .gt_font_italic { font-style: italic; }
 #tklpjpttbc .gt_super { font-size: 65%; }
 #tklpjpttbc .gt_footnotes { color: var(--_gt-font-color-footnotes); background-color: var(--gt-footnotes-background-color, var(--_gt-background)); border-bottom-style: none; border-bottom-width: 2px; border-bottom-color: #D3D3D3; border-left-style: none; border-left-width: 2px; border-left-color: #D3D3D3; border-right-style: none; border-right-width: 2px; border-right-color: #D3D3D3; }
 #tklpjpttbc .gt_footnote { margin: 0px; font-size: 90%; padding-top: 4px; padding-bottom: 4px; padding-left: 5px; padding-right: 5px; }
 #tklpjpttbc .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #tklpjpttbc .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #tklpjpttbc .gt_footnote_marks { font-size: 75%; vertical-align: 0.4em; position: initial; }
 #tklpjpttbc .gt_asterisk { font-size: 100%; vertical-align: 0; }
 #tklpjpttbc .gt_table a { color: inherit; font-weight: inherit; text-decoration: underline; text-underline-position: under; text-underline-offset: auto; }
</style>
<table class="gt_table" aria-labelledby="title" aria-describedby="subtitle" data-quarto-disable-processing="true" data-quarto-bootstrap="false">
<thead>
  <tr class="gt_heading">
    <td colspan="4" class="gt_heading gt_title gt_font_normal" id="title">Two large tables in the browser</td>
  </tr>
  <tr class="gt_heading">
    <td colspan="4" class="gt_heading gt_subtitle gt_font_normal gt_bottom_border" id="subtitle">GTI and static GT tables of the same rows</td>
  </tr>
<tr class="gt_col_headings gt_spanner_row">
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="2" colspan="1" scope="col"></th>
  <th class="gt_center gt_columns_top_border gt_column_spanner_outer" rowspan="1" colspan="2" scope="colgroup" id="Time-until-ready">
    <span class="gt_column_spanner">Time until ready</span>
  </th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="2" colspan="1" scope="col" id="memory">Memory (MB)</th>
</tr>
<tr class="gt_col_headings">
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="laptop">Laptop (ms)</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="phone">Phone (ms)</th>
</tr>
</thead>
<tbody class="gt_table_body">
  <tr class="gt_group_heading_row">
    <th class="gt_group_heading" colspan="4" scope="colgroup" id="sp500-19-121-rows">sp500, 19,121 rows</th>
  </tr>
  <tr>
    <th scope="row" id="stub-1" class="gt_row gt_left gt_stub">GTI</th>
    <td headers="sp500-19-121-rows stub-1 Time-until-ready laptop" class="gt_row gt_right">142</td>
    <td headers="sp500-19-121-rows stub-1 Time-until-ready phone" class="gt_row gt_right">565</td>
    <td headers="sp500-19-121-rows stub-1 memory" class="gt_row gt_right">29.4</td>
  </tr>
  <tr>
    <th scope="row" id="stub-2" class="gt_row gt_left gt_stub">Static GT</th>
    <td headers="sp500-19-121-rows stub-2 Time-until-ready laptop" class="gt_row gt_right">1,196</td>
    <td headers="sp500-19-121-rows stub-2 Time-until-ready phone" class="gt_row gt_right">4,072</td>
    <td headers="sp500-19-121-rows stub-2 memory" class="gt_row gt_right">35.9</td>
  </tr>
  <tr class="gt_group_heading_row">
    <th class="gt_group_heading" colspan="4" scope="colgroup" id="pizzaplace-49-574-rows">pizzaplace, 49,574 rows</th>
  </tr>
  <tr>
    <th scope="row" id="stub-3" class="gt_row gt_left gt_stub">GTI</th>
    <td headers="pizzaplace-49-574-rows stub-3 Time-until-ready laptop" class="gt_row gt_right">111</td>
    <td headers="pizzaplace-49-574-rows stub-3 Time-until-ready phone" class="gt_row gt_right">431</td>
    <td headers="pizzaplace-49-574-rows stub-3 memory" class="gt_row gt_right">13.9</td>
  </tr>
  <tr>
    <th scope="row" id="stub-4" class="gt_row gt_left gt_stub">Static GT</th>
    <td headers="pizzaplace-49-574-rows stub-4 Time-until-ready laptop" class="gt_row gt_right">5,152</td>
    <td headers="pizzaplace-49-574-rows stub-4 Time-until-ready phone" class="gt_row gt_right">22,198</td>
    <td headers="pizzaplace-49-574-rows stub-4 memory" class="gt_row gt_right">92.4</td>
  </tr>
</tbody>
<tfoot><tr class="gt_sourcenotes"><td class="gt_sourcenote" colspan="4"><span class="gt_from_md">Medians of five loads in Chrome on an Apple M3 Pro laptop. The phone figures come from the same laptop, with a phone-sized window and the processor slowed four times.</span></td></tr></tfoot>
</table>
</div>

Both `GTI` tables were ready to sort and search in under 150
milliseconds on the laptop and in under 600 milliseconds on the phone.
The static `pizzaplace` table, which has no interactive features at all,
took over five seconds to finish loading on the laptop and over twenty
on the phone, and it held nearly seven times as much memory. Once
loaded, sorting all 49,574 rows of `pizzaplace` by price took 23
milliseconds on the laptop and 40 on the phone, and searches and changes
of page also finished in a fraction of a second. The documentation's
page for
[`pizzaplace`](https://posit-dev.github.io/great-tables/reference/data.pizzaplace.html)
shows all of its rows in a single `GTI` table, for anyone who would like
to try one firsthand.

For data that is too large to send to the browser, the rows can stay on
the server. A table shown as a widget in a Jupyter notebook, or in a
marimo, Shiny, Streamlit, Panel, or Solara app, can keep its rows in
Python, where they are searched, filtered, and sorted, and the browser
receives only the page being shown.

A `GTI` table can also be made from a Polars LazyFrame, a DuckDB
relation, or an Ibis table, so the data need not be in memory at all: in
a notebook or an app, each sort, filter, or change of page becomes a
query, and only the rows being shown are fetched. And a large table
saved as a web page of its own can keep most of its rows in a separate
file beside the page (with `i_scale(rows="asset")`), which keeps the
page small and lets the browser reuse the file on a later visit.

## Themes and automatic dark mode

Version `1.3.0` adds a way to define a table's look once and reuse it.
The new `Theme` class holds a handful of basic settings (colors for the
background, the text, the borders, the row stripes, and accents, along
with a font and a font size), and it accepts any option of
`tab_options()` alongside them. A theme needs only the values that
differ from the defaults, and `opt_theme()` applies it to a table. To
see one at work, we'll use a summary of the `pizzaplace` dataset: the
revenue from each type of pizza in each quarter of 2015, with a spanner
over the quarters, a colored total column, and a grand summary row.

```python
from functools import partial

from great_tables import loc, style, vals

sales = (
    data.pl.pizzaplace
    .with_columns(quarter=pl.format("Q{}", pl.col("date").str.to_date().dt.quarter()))
    .pivot(on="quarter", index="type", values="price", aggregate_function="sum", sort_columns=True)
    .with_columns(type=pl.col("type").str.to_titlecase(), total=pl.sum_horizontal("^Q.$"))
    .sort("total", descending=True)
)

pizza_tbl = (
    GT(sales, rowname_col="type")
    .tab_header(title="Pizza sales in 2015", subtitle="Revenue by type of pizza and quarter")
    .tab_stubhead(label="Type")
    .tab_spanner(label="Quarter", columns=["Q1", "Q2", "Q3", "Q4"])
    .cols_label(Q1="Jan–Mar", Q2="Apr–Jun", Q3="Jul–Sep", Q4="Oct–Dec", total="Total")
    .fmt_currency(decimals=0)
    .data_color(columns="total", palette=["#FFF5EB", "#FD8D3C"])
    .grand_summary_rows(
        fns={"All types": pl.col("Q1", "Q2", "Q3", "Q4", "total").sum()},
        fmt=partial(vals.fmt_currency, decimals=0),
    )
    .tab_style(style=style.text(weight="bold"), locations=loc.column_labels(columns="total"))
    .tab_source_note("Source: the pizzaplace dataset of Great Tables.")
)

pizza_tbl
```

<div id="tpesxsnrnt" style="padding-left:0px;padding-right:0px;padding-top:10px;padding-bottom:10px;overflow-x:auto;overflow-y:auto;width:auto;height:auto;">
<style>
#tpesxsnrnt table {
          font-family: var(--gt-font-family, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif);
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
#tpesxsnrnt {
  --_gt-background: var(--gt-table-background-color, var(--gt-color-background, #FFFFFF));
  --_gt-border: var(--gt-color-border, #D3D3D3);
  --_gt-border-strong: var(--gt-color-border-strong, #A8A8A8);
  --_gt-stripe: var(--gt-color-stripe, #F4F4F4);
  --_gt-text-dark: var(--gt-table-font-color, var(--gt-color-foreground, #333333));
  --_gt-text-light: var(--gt-table-font-color-light, #FFFFFF);
  --_gt-font-color-table: var(--_gt-text-dark);
  --_gt-font-color-heading: var(--_gt-text-dark);
  --_gt-font-color-column-labels: var(--_gt-text-dark);
  --_gt-font-color-row-group: var(--_gt-text-dark);
  --_gt-font-color-stub: var(--_gt-text-dark);
  --_gt-font-color-stub-row-group: var(--_gt-text-dark);
  --_gt-font-color-summary-row: var(--_gt-text-dark);
  --_gt-font-color-grand-summary-row: var(--_gt-text-dark);
  --_gt-font-color-footnotes: var(--_gt-text-dark);
  --_gt-font-color-source-notes: var(--_gt-text-dark);
  --_gt-font-color-row-striping: var(--_gt-text-dark);
}
@supports (color: light-dark(#000, #fff)) {
  #tpesxsnrnt {
    --_gt-background: light-dark(var(--gt-table-background-color, var(--gt-color-background, #FFFFFF)), var(--gt-table-background-color, var(--gt-color-background, #1E1E1E)));
    --_gt-border: light-dark(var(--gt-color-border, #D3D3D3), var(--gt-color-border, #4A4A4A));
    --_gt-border-strong: light-dark(var(--gt-color-border-strong, #A8A8A8), var(--gt-color-border-strong, #6E6E6E));
    --_gt-stripe: light-dark(var(--gt-color-stripe, #F4F4F4), var(--gt-color-stripe, #2A2A2A));
    --_gt-text-dark: light-dark(var(--gt-table-font-color, var(--gt-color-foreground, #333333)), var(--gt-table-font-color, #333333));
    --_gt-text-light: light-dark(var(--gt-table-font-color-light, #FFFFFF), var(--gt-table-font-color-light, var(--gt-color-foreground, #E0E0E0)));
    --_gt-font-color-table: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-heading: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-column-labels: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-grand-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-footnotes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-source-notes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-striping: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
  }
}
@layer {
  body[data-jp-theme-light="false"] #tpesxsnrnt,
  body.vscode-dark #tpesxsnrnt,
  body.vscode-high-contrast:not(.vscode-high-contrast-light) #tpesxsnrnt,
  body.quarto-dark #tpesxsnrnt,
  [data-bs-theme="dark"] #tpesxsnrnt,
  body.dark-theme[data-theme="dark"] #tpesxsnrnt {
    color-scheme: dark;
  }
  body[data-jp-theme-light="true"] #tpesxsnrnt,
  body.vscode-light #tpesxsnrnt,
  body.vscode-high-contrast-light #tpesxsnrnt,
  body.quarto-light #tpesxsnrnt,
  [data-bs-theme="light"] #tpesxsnrnt,
  body.light-theme[data-theme="light"] #tpesxsnrnt {
    color-scheme: light;
  }
}
@scope (body[data-jp-theme-light="false"], body.vscode-dark, body.vscode-high-contrast:not(.vscode-high-contrast-light), body.quarto-dark, [data-bs-theme="dark"], body.dark-theme[data-theme="dark"]) {
  #tpesxsnrnt {
    color-scheme: dark;
  }
}
@scope (body[data-jp-theme-light="true"], body.vscode-light, body.vscode-high-contrast-light, body.quarto-light, [data-bs-theme="light"], body.light-theme[data-theme="light"]) {
  #tpesxsnrnt {
    color-scheme: light;
  }
}
#tpesxsnrnt thead, #tpesxsnrnt tbody, #tpesxsnrnt tfoot, #tpesxsnrnt tr, #tpesxsnrnt td, #tpesxsnrnt th { border-style: none; }
#tpesxsnrnt tr { background-color: transparent; }
#tpesxsnrnt p { margin: 0; padding: 0; }
 #tpesxsnrnt .gt_table { display: table; border-collapse: collapse; line-height: normal; margin-left: var(--gt-table-margin-left, auto); margin-right: var(--gt-table-margin-right, auto); color: var(--_gt-font-color-table); font-size: var(--gt-table-font-size, var(--gt-font-size, 16px)); font-weight: var(--gt-table-font-weight, normal); font-style: var(--gt-table-font-style, normal); background-color: var(--_gt-background); width: var(--gt-table-width, auto); border-top-style: var(--gt-table-border-top-style, solid); border-top-width: var(--gt-table-border-top-width, 2px); border-top-color: var(--gt-table-border-top-color, var(--_gt-border-strong)); border-right-style: var(--gt-table-border-right-style, none); border-right-width: var(--gt-table-border-right-width, 2px); border-right-color: var(--gt-table-border-right-color, var(--_gt-border)); border-bottom-style: var(--gt-table-border-bottom-style, solid); border-bottom-width: var(--gt-table-border-bottom-width, 2px); border-bottom-color: var(--gt-table-border-bottom-color, var(--_gt-border-strong)); border-left-style: var(--gt-table-border-left-style, none); border-left-width: var(--gt-table-border-left-width, 2px); border-left-color: var(--gt-table-border-left-color, var(--_gt-border)); }
 #tpesxsnrnt .gt_caption { padding-top: 4px; padding-bottom: 4px; }
 #tpesxsnrnt .gt_title { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-title-font-size, 125%); font-weight: var(--gt-heading-title-font-weight, initial); padding-top: var(--gt-heading-padding, 4px); padding-bottom: var(--gt-heading-padding, 4px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-bottom-color: var(--_gt-background); border-bottom-width: 0; }
 #tpesxsnrnt .gt_subtitle { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-subtitle-font-size, 85%); font-weight: var(--gt-heading-subtitle-font-weight, initial); padding-top: calc(var(--gt-heading-padding, 4px) - 1px); padding-bottom: calc(var(--gt-heading-padding, 4px) + 1px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-top-color: var(--_gt-background); border-top-width: 0; }
 #tpesxsnrnt .gt_heading { background-color: var(--gt-heading-background-color, var(--_gt-background)); text-align: var(--gt-heading-align, center); border-bottom-color: var(--_gt-background); border-left-style: var(--gt-heading-border-lr-style, none); border-left-width: var(--gt-heading-border-lr-width, 1px); border-left-color: var(--gt-heading-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-heading-border-lr-style, none); border-right-width: var(--gt-heading-border-lr-width, 1px); border-right-color: var(--gt-heading-border-lr-color, var(--_gt-border)); }
 #tpesxsnrnt .gt_bottom_border { border-bottom-style: var(--gt-heading-border-bottom-style, solid); border-bottom-width: var(--gt-heading-border-bottom-width, 2px); border-bottom-color: var(--gt-heading-border-bottom-color, var(--_gt-border)); }
 #tpesxsnrnt .gt_col_headings { border-top-style: var(--gt-column-labels-border-top-style, solid); border-top-width: var(--gt-column-labels-border-top-width, 2px); border-top-color: var(--gt-column-labels-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-column-labels-border-lr-style, none); border-left-width: var(--gt-column-labels-border-lr-width, 1px); border-left-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-border-lr-style, none); border-right-width: var(--gt-column-labels-border-lr-width, 1px); border-right-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); }
 #tpesxsnrnt .gt_col_heading { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); border-left-style: var(--gt-column-labels-vlines-style, none); border-left-width: var(--gt-column-labels-vlines-width, 1px); border-left-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-vlines-style, none); border-right-width: var(--gt-column-labels-vlines-width, 1px); border-right-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: calc(var(--gt-column-labels-padding, 5px) + 1px); padding-left: var(--gt-column-labels-padding-horizontal, 5px); padding-right: var(--gt-column-labels-padding-horizontal, 5px); overflow-x: hidden; }
 #tpesxsnrnt .gt_column_spanner_outer { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); padding-top: 0; padding-bottom: 0; padding-left: 4px; padding-right: 4px; }
 #tpesxsnrnt .gt_column_spanner_outer:first-child { padding-left: 0; }
 #tpesxsnrnt .gt_column_spanner_outer:last-child { padding-right: 0; }
 #tpesxsnrnt .gt_column_spanner { border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: var(--gt-column-labels-padding, 5px); overflow-x: hidden; display: inline-block; width: 100%; }
 #tpesxsnrnt .gt_spanner_row { border-bottom-style: hidden; }
 #tpesxsnrnt .gt_group_heading { padding-top: var(--gt-row-group-padding, 8px); padding-bottom: var(--gt-row-group-padding, 8px); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); text-transform: var(--gt-row-group-text-transform, inherit); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-row-group-border-left-style, none); border-left-width: var(--gt-row-group-border-left-width, 1px); border-left-color: var(--gt-row-group-border-left-color, var(--_gt-border)); border-right-style: var(--gt-row-group-border-right-style, none); border-right-width: var(--gt-row-group-border-right-width, 1px); border-right-color: var(--gt-row-group-border-right-color, var(--_gt-border)); vertical-align: middle; text-align: left; }
 #tpesxsnrnt .gt_empty_group_heading { padding: 0.5px; color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); vertical-align: middle; }
 #tpesxsnrnt .gt_from_md> :first-child { margin-top: 0; }
 #tpesxsnrnt .gt_from_md> :last-child { margin-bottom: 0; }
 #tpesxsnrnt .gt_row { padding-top: var(--gt-data-row-padding, 8px); padding-bottom: var(--gt-data-row-padding, 8px); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); margin: 10px; border-top-style: var(--gt-table-body-hlines-style, solid); border-top-width: var(--gt-table-body-hlines-width, 1px); border-top-color: var(--gt-table-body-hlines-color, var(--_gt-border)); border-left-style: var(--gt-table-body-vlines-style, none); border-left-width: var(--gt-table-body-vlines-width, 1px); border-left-color: var(--gt-table-body-vlines-color, var(--_gt-border)); border-right-style: var(--gt-table-body-vlines-style, none); border-right-width: var(--gt-table-body-vlines-width, 1px); border-right-color: var(--gt-table-body-vlines-color, var(--_gt-border)); vertical-align: middle; overflow-x: hidden; }
 #tpesxsnrnt .gt_stub { color: var(--_gt-font-color-stub); background-color: var(--gt-stub-background-color, var(--_gt-background)); font-size: var(--gt-stub-font-size, 100%); font-weight: var(--gt-stub-font-weight, initial); text-transform: var(--gt-stub-text-transform, inherit); border-right-style: var(--gt-stub-border-style, solid); border-right-width: var(--gt-stub-border-width, 2px); border-right-color: var(--gt-stub-border-color, var(--_gt-border)); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); }
 #tpesxsnrnt .gt_indent_1 { text-indent: var(--gt-stub-indent-length, 5px); }
 #tpesxsnrnt .gt_indent_2 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 2); }
 #tpesxsnrnt .gt_indent_3 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 3); }
 #tpesxsnrnt .gt_indent_4 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 4); }
 #tpesxsnrnt .gt_indent_5 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 5); }
 #tpesxsnrnt .gt_stub_row_group { color: var(--_gt-font-color-stub-row-group); background-color: var(--gt-stub-row-group-background-color, var(--_gt-background)); font-size: var(--gt-stub-row-group-font-size, 100%); font-weight: var(--gt-stub-row-group-font-weight, initial); text-transform: var(--gt-stub-row-group-text-transform, inherit); border-right-style: var(--gt-stub-row-group-border-style, solid); border-right-width: var(--gt-stub-row-group-border-width, 2px); border-right-color: var(--gt-stub-row-group-border-color, var(--_gt-border)); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); vertical-align: top; }
 #tpesxsnrnt .gt_row_group_first td { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #tpesxsnrnt .gt_row_group_first th { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #tpesxsnrnt .gt_striped { color: var(--_gt-font-color-row-striping); background-color: var(--gt-row-striping-background-color, var(--_gt-stripe)); }
 #tpesxsnrnt .gt_table_body { border-top-style: var(--gt-table-body-border-top-style, solid); border-top-width: var(--gt-table-body-border-top-width, 2px); border-top-color: var(--gt-table-body-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-table-body-border-bottom-style, solid); border-bottom-width: var(--gt-table-body-border-bottom-width, 2px); border-bottom-color: var(--gt-table-body-border-bottom-color, var(--_gt-border)); }
 #tpesxsnrnt .gt_summary_row { color: var(--_gt-font-color-summary-row); background-color: var(--gt-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-summary-row-text-transform, inherit); padding-top: var(--gt-summary-row-padding, 8px); padding-bottom: var(--gt-summary-row-padding, 8px); padding-left: var(--gt-summary-row-padding-horizontal, 5px); padding-right: var(--gt-summary-row-padding-horizontal, 5px); }
 #tpesxsnrnt .gt_first_summary_row { border-top-style: var(--gt-summary-row-border-style, solid); border-top-width: var(--gt-summary-row-border-width, 2px); border-top-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #tpesxsnrnt .gt_last_summary_row_top { border-bottom-style: var(--gt-summary-row-border-style, solid); border-bottom-width: var(--gt-summary-row-border-width, 2px); border-bottom-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #tpesxsnrnt .gt_grand_summary_row { color: var(--_gt-font-color-grand-summary-row); background-color: var(--gt-grand-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-grand-summary-row-text-transform, inherit); padding-top: var(--gt-grand-summary-row-padding, 8px); padding-bottom: var(--gt-grand-summary-row-padding, 8px); padding-left: var(--gt-grand-summary-row-padding-horizontal, 5px); padding-right: var(--gt-grand-summary-row-padding-horizontal, 5px); }
 #tpesxsnrnt .gt_first_grand_summary_row_bottom { border-top-style: var(--gt-grand-summary-row-border-style, double); border-top-width: var(--gt-grand-summary-row-border-width, 6px); border-top-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #tpesxsnrnt .gt_last_grand_summary_row_top { border-bottom-style: var(--gt-grand-summary-row-border-style, double); border-bottom-width: var(--gt-grand-summary-row-border-width, 6px); border-bottom-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #tpesxsnrnt .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #tpesxsnrnt .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #tpesxsnrnt .gt_left { text-align: left; }
 #tpesxsnrnt .gt_center { text-align: center; }
 #tpesxsnrnt .gt_right { text-align: right; font-variant-numeric: tabular-nums; }
 #tpesxsnrnt .gt_font_normal { font-weight: normal; }
 #tpesxsnrnt .gt_font_bold { font-weight: bold; }
 #tpesxsnrnt .gt_font_italic { font-style: italic; }
 #tpesxsnrnt .gt_super { font-size: 65%; }
 #tpesxsnrnt .gt_footnotes { color: var(--_gt-font-color-footnotes); background-color: var(--gt-footnotes-background-color, var(--_gt-background)); border-bottom-style: none; border-bottom-width: 2px; border-bottom-color: #D3D3D3; border-left-style: none; border-left-width: 2px; border-left-color: #D3D3D3; border-right-style: none; border-right-width: 2px; border-right-color: #D3D3D3; }
 #tpesxsnrnt .gt_footnote { margin: 0px; font-size: 90%; padding-top: 4px; padding-bottom: 4px; padding-left: 5px; padding-right: 5px; }
 #tpesxsnrnt .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #tpesxsnrnt .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #tpesxsnrnt .gt_footnote_marks { font-size: 75%; vertical-align: 0.4em; position: initial; }
 #tpesxsnrnt .gt_asterisk { font-size: 100%; vertical-align: 0; }
 #tpesxsnrnt .gt_table a { color: inherit; font-weight: inherit; text-decoration: underline; text-underline-position: under; text-underline-offset: auto; }
</style>
<table class="gt_table" aria-labelledby="title" aria-describedby="subtitle" data-quarto-disable-processing="true" data-quarto-bootstrap="false">
<thead>
  <tr class="gt_heading">
    <td colspan="6" class="gt_heading gt_title gt_font_normal" id="title">Pizza sales in 2015</td>
  </tr>
  <tr class="gt_heading">
    <td colspan="6" class="gt_heading gt_subtitle gt_font_normal gt_bottom_border" id="subtitle">Revenue by type of pizza and quarter</td>
  </tr>
<tr class="gt_col_headings gt_spanner_row">
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="2" colspan="1" scope="col" id="Type">Type</th>
  <th class="gt_center gt_columns_top_border gt_column_spanner_outer" rowspan="1" colspan="4" scope="colgroup" id="Quarter">
    <span class="gt_column_spanner">Quarter</span>
  </th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="2" colspan="1" style="font-weight: bold;" scope="col" id="total">Total</th>
</tr>
<tr class="gt_col_headings">
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="Q1">Jan–Mar</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="Q2">Apr–Jun</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="Q3">Jul–Sep</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="Q4">Oct–Dec</th>
</tr>
</thead>
<tbody class="gt_table_body">
  <tr>
    <th scope="row" id="stub-1" class="gt_row gt_left gt_stub">Classic</th>
    <td headers="stub-1 Quarter Q1" class="gt_row gt_right">$54,072</td>
    <td headers="stub-1 Quarter Q2" class="gt_row gt_right">$56,276</td>
    <td headers="stub-1 Quarter Q3" class="gt_row gt_right">$56,308</td>
    <td headers="stub-1 Quarter Q4" class="gt_row gt_right">$53,397</td>
    <td style="color: #000000; background-color: #fd8d3c;" headers="stub-1 total" class="gt_row gt_right">$220,053</td>
  </tr>
  <tr>
    <th scope="row" id="stub-2" class="gt_row gt_left gt_stub">Supreme</th>
    <td headers="stub-2 Quarter Q1" class="gt_row gt_right">$51,968</td>
    <td headers="stub-2 Quarter Q2" class="gt_row gt_right">$54,056</td>
    <td headers="stub-2 Quarter Q3" class="gt_row gt_right">$50,606</td>
    <td headers="stub-2 Quarter Q4" class="gt_row gt_right">$51,566</td>
    <td style="color: #000000; background-color: #ffbc8b;" headers="stub-2 total" class="gt_row gt_right">$208,197</td>
  </tr>
  <tr>
    <th scope="row" id="stub-3" class="gt_row gt_left gt_stub">Chicken</th>
    <td headers="stub-3 Quarter Q1" class="gt_row gt_right">$49,282</td>
    <td headers="stub-3 Quarter Q2" class="gt_row gt_right">$49,312</td>
    <td headers="stub-3 Quarter Q3" class="gt_row gt_right">$49,394</td>
    <td headers="stub-3 Quarter Q4" class="gt_row gt_right">$47,932</td>
    <td style="color: #000000; background-color: #ffecdc;" headers="stub-3 total" class="gt_row gt_right">$195,920</td>
  </tr>
  <tr>
    <th scope="row" id="stub-4" class="gt_row gt_left gt_stub">Veggie</th>
    <td headers="stub-4 Quarter Q1" class="gt_row gt_right">$50,027</td>
    <td headers="stub-4 Quarter Q2" class="gt_row gt_right">$48,726</td>
    <td headers="stub-4 Quarter Q3" class="gt_row gt_right">$48,709</td>
    <td headers="stub-4 Quarter Q4" class="gt_row gt_right">$46,229</td>
    <td style="color: #000000; background-color: #fff5eb;" headers="stub-4 total" class="gt_row gt_right">$193,690</td>
  </tr>
  <tr>
    <th scope="row" id="grand-summary-All-types" class="gt_first_grand_summary_row_bottom gt_row gt_left gt_stub gt_grand_summary_row">All types</th>
    <td headers="grand-summary-All-types Quarter Q1" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$205,350</td>
    <td headers="grand-summary-All-types Quarter Q2" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$208,370</td>
    <td headers="grand-summary-All-types Quarter Q3" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$205,016</td>
    <td headers="grand-summary-All-types Quarter Q4" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$199,124</td>
    <td headers="grand-summary-All-types total" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$817,860</td>
  </tr>
</tbody>
<tfoot><tr class="gt_sourcenotes"><td class="gt_sourcenote" colspan="6"><span class="gt_from_md">Source: the pizzaplace dataset of Great Tables.</span></td></tr></tfoot>
</table>
</div>

The theme below sets a different border color, a serif font, bold column
labels, and tighter rows. Its `dark=` argument takes a second `Theme`
that holds the colors to use in dark mode.

```python
from great_tables import Theme

slate = Theme(
    border="#9AA5B1",
    font="Georgia",
    column_labels_font_weight="bold",
    data_row_padding="5px",
    dark=Theme(background="#16202A", border="#3A4A5A"),
)

pizza_tbl.opt_theme(slate)
```

<div id="acollmughr" style="padding-left:0px;padding-right:0px;padding-top:10px;padding-bottom:10px;overflow-x:auto;overflow-y:auto;width:auto;height:auto;">
<style>
#acollmughr table {
          font-family: var(--gt-font-family, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif);
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
#acollmughr {
  --_gt-background: var(--gt-table-background-color, var(--gt-color-background, #FFFFFF));
  --_gt-border: var(--gt-color-border, #D3D3D3);
  --_gt-border-strong: var(--gt-color-border-strong, #A8A8A8);
  --_gt-stripe: var(--gt-color-stripe, #F4F4F4);
  --_gt-text-dark: var(--gt-table-font-color, var(--gt-color-foreground, #333333));
  --_gt-text-light: var(--gt-table-font-color-light, #FFFFFF);
  --_gt-font-color-table: var(--_gt-text-dark);
  --_gt-font-color-heading: var(--_gt-text-dark);
  --_gt-font-color-column-labels: var(--_gt-text-dark);
  --_gt-font-color-row-group: var(--_gt-text-dark);
  --_gt-font-color-stub: var(--_gt-text-dark);
  --_gt-font-color-stub-row-group: var(--_gt-text-dark);
  --_gt-font-color-summary-row: var(--_gt-text-dark);
  --_gt-font-color-grand-summary-row: var(--_gt-text-dark);
  --_gt-font-color-footnotes: var(--_gt-text-dark);
  --_gt-font-color-source-notes: var(--_gt-text-dark);
  --_gt-font-color-row-striping: var(--_gt-text-dark);
  --gt-color-border: #9AA5B1;
  --gt-font-family: Georgia, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif;
  --gt-column-labels-font-weight: bold;
  --gt-data-row-padding: 5px;
}
@supports (color: light-dark(#000, #fff)) {
  #acollmughr {
    --_gt-background: light-dark(var(--gt-table-background-color, var(--gt-color-background, #FFFFFF)), var(--gt-table-background-color, #16202A));
    --_gt-border: light-dark(var(--gt-color-border, #D3D3D3), #3A4A5A);
    --_gt-border-strong: light-dark(var(--gt-color-border-strong, #A8A8A8), var(--gt-color-border-strong, #6E6E6E));
    --_gt-stripe: light-dark(var(--gt-color-stripe, #F4F4F4), var(--gt-color-stripe, #2A2A2A));
    --_gt-text-dark: light-dark(var(--gt-table-font-color, var(--gt-color-foreground, #333333)), var(--gt-table-font-color, #333333));
    --_gt-text-light: light-dark(var(--gt-table-font-color-light, #FFFFFF), var(--gt-table-font-color-light, var(--gt-color-foreground, #FFFFFF)));
    --_gt-font-color-table: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-heading: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-column-labels: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-grand-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-footnotes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-source-notes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-striping: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
  }
}
@layer {
  body[data-jp-theme-light="false"] #acollmughr,
  body.vscode-dark #acollmughr,
  body.vscode-high-contrast:not(.vscode-high-contrast-light) #acollmughr,
  body.quarto-dark #acollmughr,
  [data-bs-theme="dark"] #acollmughr,
  body.dark-theme[data-theme="dark"] #acollmughr {
    color-scheme: dark;
  }
  body[data-jp-theme-light="true"] #acollmughr,
  body.vscode-light #acollmughr,
  body.vscode-high-contrast-light #acollmughr,
  body.quarto-light #acollmughr,
  [data-bs-theme="light"] #acollmughr,
  body.light-theme[data-theme="light"] #acollmughr {
    color-scheme: light;
  }
}
@scope (body[data-jp-theme-light="false"], body.vscode-dark, body.vscode-high-contrast:not(.vscode-high-contrast-light), body.quarto-dark, [data-bs-theme="dark"], body.dark-theme[data-theme="dark"]) {
  #acollmughr {
    color-scheme: dark;
  }
}
@scope (body[data-jp-theme-light="true"], body.vscode-light, body.vscode-high-contrast-light, body.quarto-light, [data-bs-theme="light"], body.light-theme[data-theme="light"]) {
  #acollmughr {
    color-scheme: light;
  }
}
#acollmughr thead, #acollmughr tbody, #acollmughr tfoot, #acollmughr tr, #acollmughr td, #acollmughr th { border-style: none; }
#acollmughr tr { background-color: transparent; }
#acollmughr p { margin: 0; padding: 0; }
 #acollmughr .gt_table { display: table; border-collapse: collapse; line-height: normal; margin-left: var(--gt-table-margin-left, auto); margin-right: var(--gt-table-margin-right, auto); color: var(--_gt-font-color-table); font-size: var(--gt-table-font-size, var(--gt-font-size, 16px)); font-weight: var(--gt-table-font-weight, normal); font-style: var(--gt-table-font-style, normal); background-color: var(--_gt-background); width: var(--gt-table-width, auto); border-top-style: var(--gt-table-border-top-style, solid); border-top-width: var(--gt-table-border-top-width, 2px); border-top-color: var(--gt-table-border-top-color, var(--_gt-border-strong)); border-right-style: var(--gt-table-border-right-style, none); border-right-width: var(--gt-table-border-right-width, 2px); border-right-color: var(--gt-table-border-right-color, var(--_gt-border)); border-bottom-style: var(--gt-table-border-bottom-style, solid); border-bottom-width: var(--gt-table-border-bottom-width, 2px); border-bottom-color: var(--gt-table-border-bottom-color, var(--_gt-border-strong)); border-left-style: var(--gt-table-border-left-style, none); border-left-width: var(--gt-table-border-left-width, 2px); border-left-color: var(--gt-table-border-left-color, var(--_gt-border)); }
 #acollmughr .gt_caption { padding-top: 4px; padding-bottom: 4px; }
 #acollmughr .gt_title { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-title-font-size, 125%); font-weight: var(--gt-heading-title-font-weight, initial); padding-top: var(--gt-heading-padding, 4px); padding-bottom: var(--gt-heading-padding, 4px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-bottom-color: var(--_gt-background); border-bottom-width: 0; }
 #acollmughr .gt_subtitle { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-subtitle-font-size, 85%); font-weight: var(--gt-heading-subtitle-font-weight, initial); padding-top: calc(var(--gt-heading-padding, 4px) - 1px); padding-bottom: calc(var(--gt-heading-padding, 4px) + 1px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-top-color: var(--_gt-background); border-top-width: 0; }
 #acollmughr .gt_heading { background-color: var(--gt-heading-background-color, var(--_gt-background)); text-align: var(--gt-heading-align, center); border-bottom-color: var(--_gt-background); border-left-style: var(--gt-heading-border-lr-style, none); border-left-width: var(--gt-heading-border-lr-width, 1px); border-left-color: var(--gt-heading-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-heading-border-lr-style, none); border-right-width: var(--gt-heading-border-lr-width, 1px); border-right-color: var(--gt-heading-border-lr-color, var(--_gt-border)); }
 #acollmughr .gt_bottom_border { border-bottom-style: var(--gt-heading-border-bottom-style, solid); border-bottom-width: var(--gt-heading-border-bottom-width, 2px); border-bottom-color: var(--gt-heading-border-bottom-color, var(--_gt-border)); }
 #acollmughr .gt_col_headings { border-top-style: var(--gt-column-labels-border-top-style, solid); border-top-width: var(--gt-column-labels-border-top-width, 2px); border-top-color: var(--gt-column-labels-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-column-labels-border-lr-style, none); border-left-width: var(--gt-column-labels-border-lr-width, 1px); border-left-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-border-lr-style, none); border-right-width: var(--gt-column-labels-border-lr-width, 1px); border-right-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); }
 #acollmughr .gt_col_heading { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); border-left-style: var(--gt-column-labels-vlines-style, none); border-left-width: var(--gt-column-labels-vlines-width, 1px); border-left-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-vlines-style, none); border-right-width: var(--gt-column-labels-vlines-width, 1px); border-right-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: calc(var(--gt-column-labels-padding, 5px) + 1px); padding-left: var(--gt-column-labels-padding-horizontal, 5px); padding-right: var(--gt-column-labels-padding-horizontal, 5px); overflow-x: hidden; }
 #acollmughr .gt_column_spanner_outer { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); padding-top: 0; padding-bottom: 0; padding-left: 4px; padding-right: 4px; }
 #acollmughr .gt_column_spanner_outer:first-child { padding-left: 0; }
 #acollmughr .gt_column_spanner_outer:last-child { padding-right: 0; }
 #acollmughr .gt_column_spanner { border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: var(--gt-column-labels-padding, 5px); overflow-x: hidden; display: inline-block; width: 100%; }
 #acollmughr .gt_spanner_row { border-bottom-style: hidden; }
 #acollmughr .gt_group_heading { padding-top: var(--gt-row-group-padding, 8px); padding-bottom: var(--gt-row-group-padding, 8px); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); text-transform: var(--gt-row-group-text-transform, inherit); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-row-group-border-left-style, none); border-left-width: var(--gt-row-group-border-left-width, 1px); border-left-color: var(--gt-row-group-border-left-color, var(--_gt-border)); border-right-style: var(--gt-row-group-border-right-style, none); border-right-width: var(--gt-row-group-border-right-width, 1px); border-right-color: var(--gt-row-group-border-right-color, var(--_gt-border)); vertical-align: middle; text-align: left; }
 #acollmughr .gt_empty_group_heading { padding: 0.5px; color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); vertical-align: middle; }
 #acollmughr .gt_from_md> :first-child { margin-top: 0; }
 #acollmughr .gt_from_md> :last-child { margin-bottom: 0; }
 #acollmughr .gt_row { padding-top: var(--gt-data-row-padding, 8px); padding-bottom: var(--gt-data-row-padding, 8px); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); margin: 10px; border-top-style: var(--gt-table-body-hlines-style, solid); border-top-width: var(--gt-table-body-hlines-width, 1px); border-top-color: var(--gt-table-body-hlines-color, var(--_gt-border)); border-left-style: var(--gt-table-body-vlines-style, none); border-left-width: var(--gt-table-body-vlines-width, 1px); border-left-color: var(--gt-table-body-vlines-color, var(--_gt-border)); border-right-style: var(--gt-table-body-vlines-style, none); border-right-width: var(--gt-table-body-vlines-width, 1px); border-right-color: var(--gt-table-body-vlines-color, var(--_gt-border)); vertical-align: middle; overflow-x: hidden; }
 #acollmughr .gt_stub { color: var(--_gt-font-color-stub); background-color: var(--gt-stub-background-color, var(--_gt-background)); font-size: var(--gt-stub-font-size, 100%); font-weight: var(--gt-stub-font-weight, initial); text-transform: var(--gt-stub-text-transform, inherit); border-right-style: var(--gt-stub-border-style, solid); border-right-width: var(--gt-stub-border-width, 2px); border-right-color: var(--gt-stub-border-color, var(--_gt-border)); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); }
 #acollmughr .gt_indent_1 { text-indent: var(--gt-stub-indent-length, 5px); }
 #acollmughr .gt_indent_2 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 2); }
 #acollmughr .gt_indent_3 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 3); }
 #acollmughr .gt_indent_4 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 4); }
 #acollmughr .gt_indent_5 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 5); }
 #acollmughr .gt_stub_row_group { color: var(--_gt-font-color-stub-row-group); background-color: var(--gt-stub-row-group-background-color, var(--_gt-background)); font-size: var(--gt-stub-row-group-font-size, 100%); font-weight: var(--gt-stub-row-group-font-weight, initial); text-transform: var(--gt-stub-row-group-text-transform, inherit); border-right-style: var(--gt-stub-row-group-border-style, solid); border-right-width: var(--gt-stub-row-group-border-width, 2px); border-right-color: var(--gt-stub-row-group-border-color, var(--_gt-border)); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); vertical-align: top; }
 #acollmughr .gt_row_group_first td { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #acollmughr .gt_row_group_first th { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #acollmughr .gt_striped { color: var(--_gt-font-color-row-striping); background-color: var(--gt-row-striping-background-color, var(--_gt-stripe)); }
 #acollmughr .gt_table_body { border-top-style: var(--gt-table-body-border-top-style, solid); border-top-width: var(--gt-table-body-border-top-width, 2px); border-top-color: var(--gt-table-body-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-table-body-border-bottom-style, solid); border-bottom-width: var(--gt-table-body-border-bottom-width, 2px); border-bottom-color: var(--gt-table-body-border-bottom-color, var(--_gt-border)); }
 #acollmughr .gt_summary_row { color: var(--_gt-font-color-summary-row); background-color: var(--gt-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-summary-row-text-transform, inherit); padding-top: var(--gt-summary-row-padding, 8px); padding-bottom: var(--gt-summary-row-padding, 8px); padding-left: var(--gt-summary-row-padding-horizontal, 5px); padding-right: var(--gt-summary-row-padding-horizontal, 5px); }
 #acollmughr .gt_first_summary_row { border-top-style: var(--gt-summary-row-border-style, solid); border-top-width: var(--gt-summary-row-border-width, 2px); border-top-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #acollmughr .gt_last_summary_row_top { border-bottom-style: var(--gt-summary-row-border-style, solid); border-bottom-width: var(--gt-summary-row-border-width, 2px); border-bottom-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #acollmughr .gt_grand_summary_row { color: var(--_gt-font-color-grand-summary-row); background-color: var(--gt-grand-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-grand-summary-row-text-transform, inherit); padding-top: var(--gt-grand-summary-row-padding, 8px); padding-bottom: var(--gt-grand-summary-row-padding, 8px); padding-left: var(--gt-grand-summary-row-padding-horizontal, 5px); padding-right: var(--gt-grand-summary-row-padding-horizontal, 5px); }
 #acollmughr .gt_first_grand_summary_row_bottom { border-top-style: var(--gt-grand-summary-row-border-style, double); border-top-width: var(--gt-grand-summary-row-border-width, 6px); border-top-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #acollmughr .gt_last_grand_summary_row_top { border-bottom-style: var(--gt-grand-summary-row-border-style, double); border-bottom-width: var(--gt-grand-summary-row-border-width, 6px); border-bottom-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #acollmughr .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #acollmughr .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #acollmughr .gt_left { text-align: left; }
 #acollmughr .gt_center { text-align: center; }
 #acollmughr .gt_right { text-align: right; font-variant-numeric: tabular-nums; }
 #acollmughr .gt_font_normal { font-weight: normal; }
 #acollmughr .gt_font_bold { font-weight: bold; }
 #acollmughr .gt_font_italic { font-style: italic; }
 #acollmughr .gt_super { font-size: 65%; }
 #acollmughr .gt_footnotes { color: var(--_gt-font-color-footnotes); background-color: var(--gt-footnotes-background-color, var(--_gt-background)); border-bottom-style: none; border-bottom-width: 2px; border-bottom-color: #D3D3D3; border-left-style: none; border-left-width: 2px; border-left-color: #D3D3D3; border-right-style: none; border-right-width: 2px; border-right-color: #D3D3D3; }
 #acollmughr .gt_footnote { margin: 0px; font-size: 90%; padding-top: 4px; padding-bottom: 4px; padding-left: 5px; padding-right: 5px; }
 #acollmughr .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #acollmughr .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #acollmughr .gt_footnote_marks { font-size: 75%; vertical-align: 0.4em; position: initial; }
 #acollmughr .gt_asterisk { font-size: 100%; vertical-align: 0; }
 #acollmughr .gt_table a { color: inherit; font-weight: inherit; text-decoration: underline; text-underline-position: under; text-underline-offset: auto; }
</style>
<table class="gt_table" aria-labelledby="title" aria-describedby="subtitle" data-quarto-disable-processing="true" data-quarto-bootstrap="false">
<thead>
  <tr class="gt_heading">
    <td colspan="6" class="gt_heading gt_title gt_font_normal" id="title">Pizza sales in 2015</td>
  </tr>
  <tr class="gt_heading">
    <td colspan="6" class="gt_heading gt_subtitle gt_font_normal gt_bottom_border" id="subtitle">Revenue by type of pizza and quarter</td>
  </tr>
<tr class="gt_col_headings gt_spanner_row">
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="2" colspan="1" scope="col" id="Type">Type</th>
  <th class="gt_center gt_columns_top_border gt_column_spanner_outer" rowspan="1" colspan="4" scope="colgroup" id="Quarter">
    <span class="gt_column_spanner">Quarter</span>
  </th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="2" colspan="1" style="font-weight: bold;" scope="col" id="total">Total</th>
</tr>
<tr class="gt_col_headings">
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="Q1">Jan–Mar</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="Q2">Apr–Jun</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="Q3">Jul–Sep</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="Q4">Oct–Dec</th>
</tr>
</thead>
<tbody class="gt_table_body">
  <tr>
    <th scope="row" id="stub-1" class="gt_row gt_left gt_stub">Classic</th>
    <td headers="stub-1 Quarter Q1" class="gt_row gt_right">$54,072</td>
    <td headers="stub-1 Quarter Q2" class="gt_row gt_right">$56,276</td>
    <td headers="stub-1 Quarter Q3" class="gt_row gt_right">$56,308</td>
    <td headers="stub-1 Quarter Q4" class="gt_row gt_right">$53,397</td>
    <td style="color: #000000; background-color: #fd8d3c;" headers="stub-1 total" class="gt_row gt_right">$220,053</td>
  </tr>
  <tr>
    <th scope="row" id="stub-2" class="gt_row gt_left gt_stub">Supreme</th>
    <td headers="stub-2 Quarter Q1" class="gt_row gt_right">$51,968</td>
    <td headers="stub-2 Quarter Q2" class="gt_row gt_right">$54,056</td>
    <td headers="stub-2 Quarter Q3" class="gt_row gt_right">$50,606</td>
    <td headers="stub-2 Quarter Q4" class="gt_row gt_right">$51,566</td>
    <td style="color: #000000; background-color: #ffbc8b;" headers="stub-2 total" class="gt_row gt_right">$208,197</td>
  </tr>
  <tr>
    <th scope="row" id="stub-3" class="gt_row gt_left gt_stub">Chicken</th>
    <td headers="stub-3 Quarter Q1" class="gt_row gt_right">$49,282</td>
    <td headers="stub-3 Quarter Q2" class="gt_row gt_right">$49,312</td>
    <td headers="stub-3 Quarter Q3" class="gt_row gt_right">$49,394</td>
    <td headers="stub-3 Quarter Q4" class="gt_row gt_right">$47,932</td>
    <td style="color: #000000; background-color: #ffecdc;" headers="stub-3 total" class="gt_row gt_right">$195,920</td>
  </tr>
  <tr>
    <th scope="row" id="stub-4" class="gt_row gt_left gt_stub">Veggie</th>
    <td headers="stub-4 Quarter Q1" class="gt_row gt_right">$50,027</td>
    <td headers="stub-4 Quarter Q2" class="gt_row gt_right">$48,726</td>
    <td headers="stub-4 Quarter Q3" class="gt_row gt_right">$48,709</td>
    <td headers="stub-4 Quarter Q4" class="gt_row gt_right">$46,229</td>
    <td style="color: #000000; background-color: #fff5eb;" headers="stub-4 total" class="gt_row gt_right">$193,690</td>
  </tr>
  <tr>
    <th scope="row" id="grand-summary-All-types" class="gt_first_grand_summary_row_bottom gt_row gt_left gt_stub gt_grand_summary_row">All types</th>
    <td headers="grand-summary-All-types Quarter Q1" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$205,350</td>
    <td headers="grand-summary-All-types Quarter Q2" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$208,370</td>
    <td headers="grand-summary-All-types Quarter Q3" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$205,016</td>
    <td headers="grand-summary-All-types Quarter Q4" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$199,124</td>
    <td headers="grand-summary-All-types total" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$817,860</td>
  </tr>
</tbody>
<tfoot><tr class="gt_sourcenotes"><td class="gt_sourcenote" colspan="6"><span class="gt_from_md">Source: the pizzaplace dataset of Great Tables.</span></td></tr></tfoot>
</table>
</div>

Every table, themed or not, is in `"auto"` mode by default. Such a table
is light, and it turns dark when the page around it is dark. Great
Tables recognizes the dark modes of JupyterLab, Jupyter Notebook, VS
Code, Quarto, and marimo, along with the usual ways in which a web page
declares that it is dark. This blog has no dark mode, so the tables here
stay light even if your system is set to dark mode. The `mode=` argument
of `opt_theme()` pins a table to `"light"` or `"dark"`, and in dark mode
the same table takes the colors from the theme's `dark=` argument:

```python
pizza_tbl.opt_theme(slate, mode="dark")
```

<div id="gymqjantpw" style="padding-left:0px;padding-right:0px;padding-top:10px;padding-bottom:10px;overflow-x:auto;overflow-y:auto;width:auto;height:auto;">
<style>
#gymqjantpw table {
          font-family: var(--gt-font-family, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif);
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
#gymqjantpw {
  color-scheme: dark;
  --_gt-background: var(--gt-table-background-color, var(--gt-color-background, #1E1E1E));
  --_gt-border: var(--gt-color-border, #4A4A4A);
  --_gt-border-strong: var(--gt-color-border-strong, #6E6E6E);
  --_gt-stripe: var(--gt-color-stripe, #2A2A2A);
  --_gt-text-dark: var(--gt-table-font-color, #333333);
  --_gt-text-light: var(--gt-table-font-color-light, var(--gt-color-foreground, #FFFFFF));
  --_gt-font-color-table: var(--_gt-text-light);
  --_gt-font-color-heading: var(--_gt-text-light);
  --_gt-font-color-column-labels: var(--_gt-text-light);
  --_gt-font-color-row-group: var(--_gt-text-light);
  --_gt-font-color-stub: var(--_gt-text-light);
  --_gt-font-color-stub-row-group: var(--_gt-text-light);
  --_gt-font-color-summary-row: var(--_gt-text-light);
  --_gt-font-color-grand-summary-row: var(--_gt-text-light);
  --_gt-font-color-footnotes: var(--_gt-text-light);
  --_gt-font-color-source-notes: var(--_gt-text-light);
  --_gt-font-color-row-striping: var(--_gt-text-light);
  --gt-color-border: #3A4A5A;
  --gt-font-family: Georgia, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif;
  --gt-column-labels-font-weight: bold;
  --gt-data-row-padding: 5px;
  --gt-color-background: #16202A;
}
#gymqjantpw thead, #gymqjantpw tbody, #gymqjantpw tfoot, #gymqjantpw tr, #gymqjantpw td, #gymqjantpw th { border-style: none; }
#gymqjantpw tr { background-color: transparent; }
#gymqjantpw p { margin: 0; padding: 0; }
 #gymqjantpw .gt_table { display: table; border-collapse: collapse; line-height: normal; margin-left: var(--gt-table-margin-left, auto); margin-right: var(--gt-table-margin-right, auto); color: var(--_gt-font-color-table); font-size: var(--gt-table-font-size, var(--gt-font-size, 16px)); font-weight: var(--gt-table-font-weight, normal); font-style: var(--gt-table-font-style, normal); background-color: var(--_gt-background); width: var(--gt-table-width, auto); border-top-style: var(--gt-table-border-top-style, solid); border-top-width: var(--gt-table-border-top-width, 2px); border-top-color: var(--gt-table-border-top-color, var(--_gt-border-strong)); border-right-style: var(--gt-table-border-right-style, none); border-right-width: var(--gt-table-border-right-width, 2px); border-right-color: var(--gt-table-border-right-color, var(--_gt-border)); border-bottom-style: var(--gt-table-border-bottom-style, solid); border-bottom-width: var(--gt-table-border-bottom-width, 2px); border-bottom-color: var(--gt-table-border-bottom-color, var(--_gt-border-strong)); border-left-style: var(--gt-table-border-left-style, none); border-left-width: var(--gt-table-border-left-width, 2px); border-left-color: var(--gt-table-border-left-color, var(--_gt-border)); }
 #gymqjantpw .gt_caption { padding-top: 4px; padding-bottom: 4px; }
 #gymqjantpw .gt_title { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-title-font-size, 125%); font-weight: var(--gt-heading-title-font-weight, initial); padding-top: var(--gt-heading-padding, 4px); padding-bottom: var(--gt-heading-padding, 4px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-bottom-color: var(--_gt-background); border-bottom-width: 0; }
 #gymqjantpw .gt_subtitle { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-subtitle-font-size, 85%); font-weight: var(--gt-heading-subtitle-font-weight, initial); padding-top: calc(var(--gt-heading-padding, 4px) - 1px); padding-bottom: calc(var(--gt-heading-padding, 4px) + 1px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-top-color: var(--_gt-background); border-top-width: 0; }
 #gymqjantpw .gt_heading { background-color: var(--gt-heading-background-color, var(--_gt-background)); text-align: var(--gt-heading-align, center); border-bottom-color: var(--_gt-background); border-left-style: var(--gt-heading-border-lr-style, none); border-left-width: var(--gt-heading-border-lr-width, 1px); border-left-color: var(--gt-heading-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-heading-border-lr-style, none); border-right-width: var(--gt-heading-border-lr-width, 1px); border-right-color: var(--gt-heading-border-lr-color, var(--_gt-border)); }
 #gymqjantpw .gt_bottom_border { border-bottom-style: var(--gt-heading-border-bottom-style, solid); border-bottom-width: var(--gt-heading-border-bottom-width, 2px); border-bottom-color: var(--gt-heading-border-bottom-color, var(--_gt-border)); }
 #gymqjantpw .gt_col_headings { border-top-style: var(--gt-column-labels-border-top-style, solid); border-top-width: var(--gt-column-labels-border-top-width, 2px); border-top-color: var(--gt-column-labels-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-column-labels-border-lr-style, none); border-left-width: var(--gt-column-labels-border-lr-width, 1px); border-left-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-border-lr-style, none); border-right-width: var(--gt-column-labels-border-lr-width, 1px); border-right-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); }
 #gymqjantpw .gt_col_heading { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); border-left-style: var(--gt-column-labels-vlines-style, none); border-left-width: var(--gt-column-labels-vlines-width, 1px); border-left-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-vlines-style, none); border-right-width: var(--gt-column-labels-vlines-width, 1px); border-right-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: calc(var(--gt-column-labels-padding, 5px) + 1px); padding-left: var(--gt-column-labels-padding-horizontal, 5px); padding-right: var(--gt-column-labels-padding-horizontal, 5px); overflow-x: hidden; }
 #gymqjantpw .gt_column_spanner_outer { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); padding-top: 0; padding-bottom: 0; padding-left: 4px; padding-right: 4px; }
 #gymqjantpw .gt_column_spanner_outer:first-child { padding-left: 0; }
 #gymqjantpw .gt_column_spanner_outer:last-child { padding-right: 0; }
 #gymqjantpw .gt_column_spanner { border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: var(--gt-column-labels-padding, 5px); overflow-x: hidden; display: inline-block; width: 100%; }
 #gymqjantpw .gt_spanner_row { border-bottom-style: hidden; }
 #gymqjantpw .gt_group_heading { padding-top: var(--gt-row-group-padding, 8px); padding-bottom: var(--gt-row-group-padding, 8px); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); text-transform: var(--gt-row-group-text-transform, inherit); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-row-group-border-left-style, none); border-left-width: var(--gt-row-group-border-left-width, 1px); border-left-color: var(--gt-row-group-border-left-color, var(--_gt-border)); border-right-style: var(--gt-row-group-border-right-style, none); border-right-width: var(--gt-row-group-border-right-width, 1px); border-right-color: var(--gt-row-group-border-right-color, var(--_gt-border)); vertical-align: middle; text-align: left; }
 #gymqjantpw .gt_empty_group_heading { padding: 0.5px; color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); vertical-align: middle; }
 #gymqjantpw .gt_from_md> :first-child { margin-top: 0; }
 #gymqjantpw .gt_from_md> :last-child { margin-bottom: 0; }
 #gymqjantpw .gt_row { padding-top: var(--gt-data-row-padding, 8px); padding-bottom: var(--gt-data-row-padding, 8px); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); margin: 10px; border-top-style: var(--gt-table-body-hlines-style, solid); border-top-width: var(--gt-table-body-hlines-width, 1px); border-top-color: var(--gt-table-body-hlines-color, var(--_gt-border)); border-left-style: var(--gt-table-body-vlines-style, none); border-left-width: var(--gt-table-body-vlines-width, 1px); border-left-color: var(--gt-table-body-vlines-color, var(--_gt-border)); border-right-style: var(--gt-table-body-vlines-style, none); border-right-width: var(--gt-table-body-vlines-width, 1px); border-right-color: var(--gt-table-body-vlines-color, var(--_gt-border)); vertical-align: middle; overflow-x: hidden; }
 #gymqjantpw .gt_stub { color: var(--_gt-font-color-stub); background-color: var(--gt-stub-background-color, var(--_gt-background)); font-size: var(--gt-stub-font-size, 100%); font-weight: var(--gt-stub-font-weight, initial); text-transform: var(--gt-stub-text-transform, inherit); border-right-style: var(--gt-stub-border-style, solid); border-right-width: var(--gt-stub-border-width, 2px); border-right-color: var(--gt-stub-border-color, var(--_gt-border)); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); }
 #gymqjantpw .gt_indent_1 { text-indent: var(--gt-stub-indent-length, 5px); }
 #gymqjantpw .gt_indent_2 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 2); }
 #gymqjantpw .gt_indent_3 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 3); }
 #gymqjantpw .gt_indent_4 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 4); }
 #gymqjantpw .gt_indent_5 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 5); }
 #gymqjantpw .gt_stub_row_group { color: var(--_gt-font-color-stub-row-group); background-color: var(--gt-stub-row-group-background-color, var(--_gt-background)); font-size: var(--gt-stub-row-group-font-size, 100%); font-weight: var(--gt-stub-row-group-font-weight, initial); text-transform: var(--gt-stub-row-group-text-transform, inherit); border-right-style: var(--gt-stub-row-group-border-style, solid); border-right-width: var(--gt-stub-row-group-border-width, 2px); border-right-color: var(--gt-stub-row-group-border-color, var(--_gt-border)); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); vertical-align: top; }
 #gymqjantpw .gt_row_group_first td { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #gymqjantpw .gt_row_group_first th { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #gymqjantpw .gt_striped { color: var(--_gt-font-color-row-striping); background-color: var(--gt-row-striping-background-color, var(--_gt-stripe)); }
 #gymqjantpw .gt_table_body { border-top-style: var(--gt-table-body-border-top-style, solid); border-top-width: var(--gt-table-body-border-top-width, 2px); border-top-color: var(--gt-table-body-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-table-body-border-bottom-style, solid); border-bottom-width: var(--gt-table-body-border-bottom-width, 2px); border-bottom-color: var(--gt-table-body-border-bottom-color, var(--_gt-border)); }
 #gymqjantpw .gt_summary_row { color: var(--_gt-font-color-summary-row); background-color: var(--gt-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-summary-row-text-transform, inherit); padding-top: var(--gt-summary-row-padding, 8px); padding-bottom: var(--gt-summary-row-padding, 8px); padding-left: var(--gt-summary-row-padding-horizontal, 5px); padding-right: var(--gt-summary-row-padding-horizontal, 5px); }
 #gymqjantpw .gt_first_summary_row { border-top-style: var(--gt-summary-row-border-style, solid); border-top-width: var(--gt-summary-row-border-width, 2px); border-top-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #gymqjantpw .gt_last_summary_row_top { border-bottom-style: var(--gt-summary-row-border-style, solid); border-bottom-width: var(--gt-summary-row-border-width, 2px); border-bottom-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #gymqjantpw .gt_grand_summary_row { color: var(--_gt-font-color-grand-summary-row); background-color: var(--gt-grand-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-grand-summary-row-text-transform, inherit); padding-top: var(--gt-grand-summary-row-padding, 8px); padding-bottom: var(--gt-grand-summary-row-padding, 8px); padding-left: var(--gt-grand-summary-row-padding-horizontal, 5px); padding-right: var(--gt-grand-summary-row-padding-horizontal, 5px); }
 #gymqjantpw .gt_first_grand_summary_row_bottom { border-top-style: var(--gt-grand-summary-row-border-style, double); border-top-width: var(--gt-grand-summary-row-border-width, 6px); border-top-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #gymqjantpw .gt_last_grand_summary_row_top { border-bottom-style: var(--gt-grand-summary-row-border-style, double); border-bottom-width: var(--gt-grand-summary-row-border-width, 6px); border-bottom-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #gymqjantpw .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #gymqjantpw .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #gymqjantpw .gt_left { text-align: left; }
 #gymqjantpw .gt_center { text-align: center; }
 #gymqjantpw .gt_right { text-align: right; font-variant-numeric: tabular-nums; }
 #gymqjantpw .gt_font_normal { font-weight: normal; }
 #gymqjantpw .gt_font_bold { font-weight: bold; }
 #gymqjantpw .gt_font_italic { font-style: italic; }
 #gymqjantpw .gt_super { font-size: 65%; }
 #gymqjantpw .gt_footnotes { color: var(--_gt-font-color-footnotes); background-color: var(--gt-footnotes-background-color, var(--_gt-background)); border-bottom-style: none; border-bottom-width: 2px; border-bottom-color: #D3D3D3; border-left-style: none; border-left-width: 2px; border-left-color: #D3D3D3; border-right-style: none; border-right-width: 2px; border-right-color: #D3D3D3; }
 #gymqjantpw .gt_footnote { margin: 0px; font-size: 90%; padding-top: 4px; padding-bottom: 4px; padding-left: 5px; padding-right: 5px; }
 #gymqjantpw .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #gymqjantpw .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #gymqjantpw .gt_footnote_marks { font-size: 75%; vertical-align: 0.4em; position: initial; }
 #gymqjantpw .gt_asterisk { font-size: 100%; vertical-align: 0; }
 #gymqjantpw .gt_table a { color: inherit; font-weight: inherit; text-decoration: underline; text-underline-position: under; text-underline-offset: auto; }
</style>
<table class="gt_table" aria-labelledby="title" aria-describedby="subtitle" data-quarto-disable-processing="true" data-quarto-bootstrap="false">
<thead>
  <tr class="gt_heading">
    <td colspan="6" class="gt_heading gt_title gt_font_normal" id="title">Pizza sales in 2015</td>
  </tr>
  <tr class="gt_heading">
    <td colspan="6" class="gt_heading gt_subtitle gt_font_normal gt_bottom_border" id="subtitle">Revenue by type of pizza and quarter</td>
  </tr>
<tr class="gt_col_headings gt_spanner_row">
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="2" colspan="1" scope="col" id="Type">Type</th>
  <th class="gt_center gt_columns_top_border gt_column_spanner_outer" rowspan="1" colspan="4" scope="colgroup" id="Quarter">
    <span class="gt_column_spanner">Quarter</span>
  </th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="2" colspan="1" style="font-weight: bold;" scope="col" id="total">Total</th>
</tr>
<tr class="gt_col_headings">
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="Q1">Jan–Mar</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="Q2">Apr–Jun</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="Q3">Jul–Sep</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="Q4">Oct–Dec</th>
</tr>
</thead>
<tbody class="gt_table_body">
  <tr>
    <th scope="row" id="stub-1" class="gt_row gt_left gt_stub">Classic</th>
    <td headers="stub-1 Quarter Q1" class="gt_row gt_right">$54,072</td>
    <td headers="stub-1 Quarter Q2" class="gt_row gt_right">$56,276</td>
    <td headers="stub-1 Quarter Q3" class="gt_row gt_right">$56,308</td>
    <td headers="stub-1 Quarter Q4" class="gt_row gt_right">$53,397</td>
    <td style="color: #000000; background-color: #fd8d3c;" headers="stub-1 total" class="gt_row gt_right">$220,053</td>
  </tr>
  <tr>
    <th scope="row" id="stub-2" class="gt_row gt_left gt_stub">Supreme</th>
    <td headers="stub-2 Quarter Q1" class="gt_row gt_right">$51,968</td>
    <td headers="stub-2 Quarter Q2" class="gt_row gt_right">$54,056</td>
    <td headers="stub-2 Quarter Q3" class="gt_row gt_right">$50,606</td>
    <td headers="stub-2 Quarter Q4" class="gt_row gt_right">$51,566</td>
    <td style="color: #000000; background-color: #ffbc8b;" headers="stub-2 total" class="gt_row gt_right">$208,197</td>
  </tr>
  <tr>
    <th scope="row" id="stub-3" class="gt_row gt_left gt_stub">Chicken</th>
    <td headers="stub-3 Quarter Q1" class="gt_row gt_right">$49,282</td>
    <td headers="stub-3 Quarter Q2" class="gt_row gt_right">$49,312</td>
    <td headers="stub-3 Quarter Q3" class="gt_row gt_right">$49,394</td>
    <td headers="stub-3 Quarter Q4" class="gt_row gt_right">$47,932</td>
    <td style="color: #000000; background-color: #ffecdc;" headers="stub-3 total" class="gt_row gt_right">$195,920</td>
  </tr>
  <tr>
    <th scope="row" id="stub-4" class="gt_row gt_left gt_stub">Veggie</th>
    <td headers="stub-4 Quarter Q1" class="gt_row gt_right">$50,027</td>
    <td headers="stub-4 Quarter Q2" class="gt_row gt_right">$48,726</td>
    <td headers="stub-4 Quarter Q3" class="gt_row gt_right">$48,709</td>
    <td headers="stub-4 Quarter Q4" class="gt_row gt_right">$46,229</td>
    <td style="color: #000000; background-color: #fff5eb;" headers="stub-4 total" class="gt_row gt_right">$193,690</td>
  </tr>
  <tr>
    <th scope="row" id="grand-summary-All-types" class="gt_first_grand_summary_row_bottom gt_row gt_left gt_stub gt_grand_summary_row">All types</th>
    <td headers="grand-summary-All-types Quarter Q1" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$205,350</td>
    <td headers="grand-summary-All-types Quarter Q2" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$208,370</td>
    <td headers="grand-summary-All-types Quarter Q3" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$205,016</td>
    <td headers="grand-summary-All-types Quarter Q4" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$199,124</td>
    <td headers="grand-summary-All-types total" class="gt_first_grand_summary_row_bottom gt_row gt_right gt_grand_summary_row">$817,860</td>
  </tr>
</tbody>
<tfoot><tr class="gt_sourcenotes"><td class="gt_sourcenote" colspan="6"><span class="gt_from_md">Source: the pizzaplace dataset of Great Tables.</span></td></tr></tfoot>
</table>
</div>

Colors given in `dark=` replace the light ones in dark mode only, while
the rest of the theme (its font, padding, and font weights) carries over
unchanged. Colors that were set directly on cells are kept as given in
both modes, which is why the orange fills of the total column look the
same in both of the tables above. Border colors that carry over from the
light theme are adjusted as well, so that they stay visible against the
dark background.

People that describe their colors and fonts in a
[brand.yml](https://posit-dev.github.io/brand-yml/) file can build a
theme from it with `Theme.from_brand("_brand.yml")` (this needs the
`great_tables[brand]` extra). A second file, given with `dark=`, can
supply the colors for dark mode. For those who publish tables on a
website of their own, each table option is also available as a CSS
variable, so that the site's stylesheet can restyle all of its tables at
once. And on a page with many tables, `opt_shared_css()` lets the tables
share a single copy of the styles they have in common, rather than each
carrying its own.

## Six new file formats for `gtsave()`

The `gtsave()` method has long produced images and PDFs by rendering a
table's HTML in a web browser. As of `v1.2.0`, it can also write Word
(`.docx`), Excel (`.xlsx`), PowerPoint (`.pptx`), RTF, Typst (`.typ`),
and SVG files. These are produced by
[gridwell](https://rich-iannone.github.io/gridwell/), a separate package
that draws the same table in the terms of each format, as far as each
format allows. The result in each case is a native table of that format,
such as an editable table in Word or PowerPoint, or cells that hold
numbers (and not text) in Excel. Gridwell is installed with an extra:

```bash
pip install "great_tables[gridwell]"
```

The file extension selects the format, so the pizza sales table from the
previous section can be written to all six like this:

```python
pizza_tbl.gtsave("pizza_sales.docx")  # Word
pizza_tbl.gtsave("pizza_sales.xlsx")  # Excel
pizza_tbl.gtsave("pizza_sales.pptx")  # PowerPoint
pizza_tbl.gtsave("pizza_sales.typ")   # Typst
pizza_tbl.gtsave("pizza_sales.svg")   # SVG
pizza_tbl.gtsave("pizza_sales.rtf")   # RTF
```

<p style="text-align: center;"><img src="assets/gtsave-formats.webp" alt="The pizza sales table saved in six file formats. A panel of code with the six gtsave() calls is followed by the table as it appears in Word, Excel, PowerPoint, Typst, and SVG, each version showing the same title, the spanner over the quarters, the orange-shaded total column, and the grand summary row."></p>

The title, the spanner, the colored totals, and the grand summary row
all carry over, though each format renders them with its own typography
and conventions (in Excel, for instance, the title and subtitle occupy
rows of their own above the table). None of these formats has a notion
of light or dark mode, so the files are always written with the light
colors, while theme values that a format can express, such as border
colors, still apply. The [Exporting and
Saving](https://posit-dev.github.io/great-tables/user-guide/exporting-and-saving.html)
page of the User Guide has each of the six pizza sales files available
for download.

## Box plots, locale-aware dates, and other additions

The `fmt_nanoplot()` method gained a third plot type in `v1.2.0`. With
`plot_type="boxplot"`, each row's values are drawn as a box with
whiskers, and all of the rows share one scale so that the boxes can be
compared with each other directly. Hovering over a box shows its
statistics. The table below uses the `sp500` dataset to summarize each
year's daily returns from 2016 through 2025, next to the index's closing
value on the last trading day of the year.

```python
sp500_years = (
    data.pl.sp500
    .with_columns(pl.col("date").str.to_date())
    .sort("date")
    .with_columns(ret=pl.col("close").pct_change() * 100, year=pl.col("date").dt.year())
    .filter(pl.col("year") >= 2016)
    .group_by("year")
    .agg(pl.col("ret").drop_nulls(), pl.col("close").last())
    .sort("year")
)

(
    GT(sp500_years, rowname_col="year")
    .tab_header(title="S&P 500 daily returns", subtitle="2016 to 2025")
    .cols_label(ret="Daily returns (%)", close="Year-end close")
    .fmt_nanoplot(columns="ret", plot_type="boxplot")
    .fmt_number(columns="close", decimals=0)
)
```

<div id="flldbtpnwk" style="padding-left:0px;padding-right:0px;padding-top:10px;padding-bottom:10px;overflow-x:auto;overflow-y:auto;width:auto;height:auto;">
<style>
#flldbtpnwk table {
          font-family: var(--gt-font-family, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif);
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
#flldbtpnwk {
  --_gt-background: var(--gt-table-background-color, var(--gt-color-background, #FFFFFF));
  --_gt-border: var(--gt-color-border, #D3D3D3);
  --_gt-border-strong: var(--gt-color-border-strong, #A8A8A8);
  --_gt-stripe: var(--gt-color-stripe, #F4F4F4);
  --_gt-text-dark: var(--gt-table-font-color, var(--gt-color-foreground, #333333));
  --_gt-text-light: var(--gt-table-font-color-light, #FFFFFF);
  --_gt-font-color-table: var(--_gt-text-dark);
  --_gt-font-color-heading: var(--_gt-text-dark);
  --_gt-font-color-column-labels: var(--_gt-text-dark);
  --_gt-font-color-row-group: var(--_gt-text-dark);
  --_gt-font-color-stub: var(--_gt-text-dark);
  --_gt-font-color-stub-row-group: var(--_gt-text-dark);
  --_gt-font-color-summary-row: var(--_gt-text-dark);
  --_gt-font-color-grand-summary-row: var(--_gt-text-dark);
  --_gt-font-color-footnotes: var(--_gt-text-dark);
  --_gt-font-color-source-notes: var(--_gt-text-dark);
  --_gt-font-color-row-striping: var(--_gt-text-dark);
}
@supports (color: light-dark(#000, #fff)) {
  #flldbtpnwk {
    --_gt-background: light-dark(var(--gt-table-background-color, var(--gt-color-background, #FFFFFF)), var(--gt-table-background-color, var(--gt-color-background, #1E1E1E)));
    --_gt-border: light-dark(var(--gt-color-border, #D3D3D3), var(--gt-color-border, #4A4A4A));
    --_gt-border-strong: light-dark(var(--gt-color-border-strong, #A8A8A8), var(--gt-color-border-strong, #6E6E6E));
    --_gt-stripe: light-dark(var(--gt-color-stripe, #F4F4F4), var(--gt-color-stripe, #2A2A2A));
    --_gt-text-dark: light-dark(var(--gt-table-font-color, var(--gt-color-foreground, #333333)), var(--gt-table-font-color, #333333));
    --_gt-text-light: light-dark(var(--gt-table-font-color-light, #FFFFFF), var(--gt-table-font-color-light, var(--gt-color-foreground, #E0E0E0)));
    --_gt-font-color-table: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-heading: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-column-labels: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-grand-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-footnotes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-source-notes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-striping: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
  }
}
@layer {
  body[data-jp-theme-light="false"] #flldbtpnwk,
  body.vscode-dark #flldbtpnwk,
  body.vscode-high-contrast:not(.vscode-high-contrast-light) #flldbtpnwk,
  body.quarto-dark #flldbtpnwk,
  [data-bs-theme="dark"] #flldbtpnwk,
  body.dark-theme[data-theme="dark"] #flldbtpnwk {
    color-scheme: dark;
  }
  body[data-jp-theme-light="true"] #flldbtpnwk,
  body.vscode-light #flldbtpnwk,
  body.vscode-high-contrast-light #flldbtpnwk,
  body.quarto-light #flldbtpnwk,
  [data-bs-theme="light"] #flldbtpnwk,
  body.light-theme[data-theme="light"] #flldbtpnwk {
    color-scheme: light;
  }
}
@scope (body[data-jp-theme-light="false"], body.vscode-dark, body.vscode-high-contrast:not(.vscode-high-contrast-light), body.quarto-dark, [data-bs-theme="dark"], body.dark-theme[data-theme="dark"]) {
  #flldbtpnwk {
    color-scheme: dark;
  }
}
@scope (body[data-jp-theme-light="true"], body.vscode-light, body.vscode-high-contrast-light, body.quarto-light, [data-bs-theme="light"], body.light-theme[data-theme="light"]) {
  #flldbtpnwk {
    color-scheme: light;
  }
}
#flldbtpnwk thead, #flldbtpnwk tbody, #flldbtpnwk tfoot, #flldbtpnwk tr, #flldbtpnwk td, #flldbtpnwk th { border-style: none; }
#flldbtpnwk tr { background-color: transparent; }
#flldbtpnwk p { margin: 0; padding: 0; }
 #flldbtpnwk .gt_table { display: table; border-collapse: collapse; line-height: normal; margin-left: var(--gt-table-margin-left, auto); margin-right: var(--gt-table-margin-right, auto); color: var(--_gt-font-color-table); font-size: var(--gt-table-font-size, var(--gt-font-size, 16px)); font-weight: var(--gt-table-font-weight, normal); font-style: var(--gt-table-font-style, normal); background-color: var(--_gt-background); width: var(--gt-table-width, auto); border-top-style: var(--gt-table-border-top-style, solid); border-top-width: var(--gt-table-border-top-width, 2px); border-top-color: var(--gt-table-border-top-color, var(--_gt-border-strong)); border-right-style: var(--gt-table-border-right-style, none); border-right-width: var(--gt-table-border-right-width, 2px); border-right-color: var(--gt-table-border-right-color, var(--_gt-border)); border-bottom-style: var(--gt-table-border-bottom-style, solid); border-bottom-width: var(--gt-table-border-bottom-width, 2px); border-bottom-color: var(--gt-table-border-bottom-color, var(--_gt-border-strong)); border-left-style: var(--gt-table-border-left-style, none); border-left-width: var(--gt-table-border-left-width, 2px); border-left-color: var(--gt-table-border-left-color, var(--_gt-border)); }
 #flldbtpnwk .gt_caption { padding-top: 4px; padding-bottom: 4px; }
 #flldbtpnwk .gt_title { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-title-font-size, 125%); font-weight: var(--gt-heading-title-font-weight, initial); padding-top: var(--gt-heading-padding, 4px); padding-bottom: var(--gt-heading-padding, 4px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-bottom-color: var(--_gt-background); border-bottom-width: 0; }
 #flldbtpnwk .gt_subtitle { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-subtitle-font-size, 85%); font-weight: var(--gt-heading-subtitle-font-weight, initial); padding-top: calc(var(--gt-heading-padding, 4px) - 1px); padding-bottom: calc(var(--gt-heading-padding, 4px) + 1px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-top-color: var(--_gt-background); border-top-width: 0; }
 #flldbtpnwk .gt_heading { background-color: var(--gt-heading-background-color, var(--_gt-background)); text-align: var(--gt-heading-align, center); border-bottom-color: var(--_gt-background); border-left-style: var(--gt-heading-border-lr-style, none); border-left-width: var(--gt-heading-border-lr-width, 1px); border-left-color: var(--gt-heading-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-heading-border-lr-style, none); border-right-width: var(--gt-heading-border-lr-width, 1px); border-right-color: var(--gt-heading-border-lr-color, var(--_gt-border)); }
 #flldbtpnwk .gt_bottom_border { border-bottom-style: var(--gt-heading-border-bottom-style, solid); border-bottom-width: var(--gt-heading-border-bottom-width, 2px); border-bottom-color: var(--gt-heading-border-bottom-color, var(--_gt-border)); }
 #flldbtpnwk .gt_col_headings { border-top-style: var(--gt-column-labels-border-top-style, solid); border-top-width: var(--gt-column-labels-border-top-width, 2px); border-top-color: var(--gt-column-labels-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-column-labels-border-lr-style, none); border-left-width: var(--gt-column-labels-border-lr-width, 1px); border-left-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-border-lr-style, none); border-right-width: var(--gt-column-labels-border-lr-width, 1px); border-right-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); }
 #flldbtpnwk .gt_col_heading { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); border-left-style: var(--gt-column-labels-vlines-style, none); border-left-width: var(--gt-column-labels-vlines-width, 1px); border-left-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-vlines-style, none); border-right-width: var(--gt-column-labels-vlines-width, 1px); border-right-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: calc(var(--gt-column-labels-padding, 5px) + 1px); padding-left: var(--gt-column-labels-padding-horizontal, 5px); padding-right: var(--gt-column-labels-padding-horizontal, 5px); overflow-x: hidden; }
 #flldbtpnwk .gt_column_spanner_outer { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); padding-top: 0; padding-bottom: 0; padding-left: 4px; padding-right: 4px; }
 #flldbtpnwk .gt_column_spanner_outer:first-child { padding-left: 0; }
 #flldbtpnwk .gt_column_spanner_outer:last-child { padding-right: 0; }
 #flldbtpnwk .gt_column_spanner { border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: var(--gt-column-labels-padding, 5px); overflow-x: hidden; display: inline-block; width: 100%; }
 #flldbtpnwk .gt_spanner_row { border-bottom-style: hidden; }
 #flldbtpnwk .gt_group_heading { padding-top: var(--gt-row-group-padding, 8px); padding-bottom: var(--gt-row-group-padding, 8px); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); text-transform: var(--gt-row-group-text-transform, inherit); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-row-group-border-left-style, none); border-left-width: var(--gt-row-group-border-left-width, 1px); border-left-color: var(--gt-row-group-border-left-color, var(--_gt-border)); border-right-style: var(--gt-row-group-border-right-style, none); border-right-width: var(--gt-row-group-border-right-width, 1px); border-right-color: var(--gt-row-group-border-right-color, var(--_gt-border)); vertical-align: middle; text-align: left; }
 #flldbtpnwk .gt_empty_group_heading { padding: 0.5px; color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); vertical-align: middle; }
 #flldbtpnwk .gt_from_md> :first-child { margin-top: 0; }
 #flldbtpnwk .gt_from_md> :last-child { margin-bottom: 0; }
 #flldbtpnwk .gt_row { padding-top: var(--gt-data-row-padding, 8px); padding-bottom: var(--gt-data-row-padding, 8px); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); margin: 10px; border-top-style: var(--gt-table-body-hlines-style, solid); border-top-width: var(--gt-table-body-hlines-width, 1px); border-top-color: var(--gt-table-body-hlines-color, var(--_gt-border)); border-left-style: var(--gt-table-body-vlines-style, none); border-left-width: var(--gt-table-body-vlines-width, 1px); border-left-color: var(--gt-table-body-vlines-color, var(--_gt-border)); border-right-style: var(--gt-table-body-vlines-style, none); border-right-width: var(--gt-table-body-vlines-width, 1px); border-right-color: var(--gt-table-body-vlines-color, var(--_gt-border)); vertical-align: middle; overflow-x: hidden; }
 #flldbtpnwk .gt_stub { color: var(--_gt-font-color-stub); background-color: var(--gt-stub-background-color, var(--_gt-background)); font-size: var(--gt-stub-font-size, 100%); font-weight: var(--gt-stub-font-weight, initial); text-transform: var(--gt-stub-text-transform, inherit); border-right-style: var(--gt-stub-border-style, solid); border-right-width: var(--gt-stub-border-width, 2px); border-right-color: var(--gt-stub-border-color, var(--_gt-border)); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); }
 #flldbtpnwk .gt_indent_1 { text-indent: var(--gt-stub-indent-length, 5px); }
 #flldbtpnwk .gt_indent_2 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 2); }
 #flldbtpnwk .gt_indent_3 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 3); }
 #flldbtpnwk .gt_indent_4 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 4); }
 #flldbtpnwk .gt_indent_5 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 5); }
 #flldbtpnwk .gt_stub_row_group { color: var(--_gt-font-color-stub-row-group); background-color: var(--gt-stub-row-group-background-color, var(--_gt-background)); font-size: var(--gt-stub-row-group-font-size, 100%); font-weight: var(--gt-stub-row-group-font-weight, initial); text-transform: var(--gt-stub-row-group-text-transform, inherit); border-right-style: var(--gt-stub-row-group-border-style, solid); border-right-width: var(--gt-stub-row-group-border-width, 2px); border-right-color: var(--gt-stub-row-group-border-color, var(--_gt-border)); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); vertical-align: top; }
 #flldbtpnwk .gt_row_group_first td { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #flldbtpnwk .gt_row_group_first th { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #flldbtpnwk .gt_striped { color: var(--_gt-font-color-row-striping); background-color: var(--gt-row-striping-background-color, var(--_gt-stripe)); }
 #flldbtpnwk .gt_table_body { border-top-style: var(--gt-table-body-border-top-style, solid); border-top-width: var(--gt-table-body-border-top-width, 2px); border-top-color: var(--gt-table-body-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-table-body-border-bottom-style, solid); border-bottom-width: var(--gt-table-body-border-bottom-width, 2px); border-bottom-color: var(--gt-table-body-border-bottom-color, var(--_gt-border)); }
 #flldbtpnwk .gt_summary_row { color: var(--_gt-font-color-summary-row); background-color: var(--gt-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-summary-row-text-transform, inherit); padding-top: var(--gt-summary-row-padding, 8px); padding-bottom: var(--gt-summary-row-padding, 8px); padding-left: var(--gt-summary-row-padding-horizontal, 5px); padding-right: var(--gt-summary-row-padding-horizontal, 5px); }
 #flldbtpnwk .gt_first_summary_row { border-top-style: var(--gt-summary-row-border-style, solid); border-top-width: var(--gt-summary-row-border-width, 2px); border-top-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #flldbtpnwk .gt_last_summary_row_top { border-bottom-style: var(--gt-summary-row-border-style, solid); border-bottom-width: var(--gt-summary-row-border-width, 2px); border-bottom-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #flldbtpnwk .gt_grand_summary_row { color: var(--_gt-font-color-grand-summary-row); background-color: var(--gt-grand-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-grand-summary-row-text-transform, inherit); padding-top: var(--gt-grand-summary-row-padding, 8px); padding-bottom: var(--gt-grand-summary-row-padding, 8px); padding-left: var(--gt-grand-summary-row-padding-horizontal, 5px); padding-right: var(--gt-grand-summary-row-padding-horizontal, 5px); }
 #flldbtpnwk .gt_first_grand_summary_row_bottom { border-top-style: var(--gt-grand-summary-row-border-style, double); border-top-width: var(--gt-grand-summary-row-border-width, 6px); border-top-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #flldbtpnwk .gt_last_grand_summary_row_top { border-bottom-style: var(--gt-grand-summary-row-border-style, double); border-bottom-width: var(--gt-grand-summary-row-border-width, 6px); border-bottom-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #flldbtpnwk .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #flldbtpnwk .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #flldbtpnwk .gt_left { text-align: left; }
 #flldbtpnwk .gt_center { text-align: center; }
 #flldbtpnwk .gt_right { text-align: right; font-variant-numeric: tabular-nums; }
 #flldbtpnwk .gt_font_normal { font-weight: normal; }
 #flldbtpnwk .gt_font_bold { font-weight: bold; }
 #flldbtpnwk .gt_font_italic { font-style: italic; }
 #flldbtpnwk .gt_super { font-size: 65%; }
 #flldbtpnwk .gt_footnotes { color: var(--_gt-font-color-footnotes); background-color: var(--gt-footnotes-background-color, var(--_gt-background)); border-bottom-style: none; border-bottom-width: 2px; border-bottom-color: #D3D3D3; border-left-style: none; border-left-width: 2px; border-left-color: #D3D3D3; border-right-style: none; border-right-width: 2px; border-right-color: #D3D3D3; }
 #flldbtpnwk .gt_footnote { margin: 0px; font-size: 90%; padding-top: 4px; padding-bottom: 4px; padding-left: 5px; padding-right: 5px; }
 #flldbtpnwk .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #flldbtpnwk .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #flldbtpnwk .gt_footnote_marks { font-size: 75%; vertical-align: 0.4em; position: initial; }
 #flldbtpnwk .gt_asterisk { font-size: 100%; vertical-align: 0; }
 #flldbtpnwk .gt_table a { color: inherit; font-weight: inherit; text-decoration: underline; text-underline-position: under; text-underline-offset: auto; }
</style>
<table class="gt_table" aria-labelledby="title" aria-describedby="subtitle" data-quarto-disable-processing="true" data-quarto-bootstrap="false">
<thead>
  <tr class="gt_heading">
    <td colspan="3" class="gt_heading gt_title gt_font_normal" id="title">S&amp;P 500 daily returns</td>
  </tr>
  <tr class="gt_heading">
    <td colspan="3" class="gt_heading gt_subtitle gt_font_normal gt_bottom_border" id="subtitle">2016 to 2025</td>
  </tr>
<tr class="gt_col_headings">
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col"></th>
  <th class="gt_col_heading gt_columns_bottom_border gt_center" rowspan="1" colspan="1" scope="col" id="ret">Daily returns (%)</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_right" rowspan="1" colspan="1" scope="col" id="close">Year-end close</th>
</tr>
</thead>
<tbody class="gt_table_body">
  <tr>
    <th scope="row" id="stub-1" class="gt_row gt_left gt_stub">2016</th>
    <td headers="stub-1 ret" class="gt_row gt_center"><div><svg class="gt-nanoplot-823267d1" role="img" aria-label="Box plot of 252 values: median 0.020, quartiles −0.30 and 0.45, whiskers from −1.42 to 1.53, 22 outliers" viewBox="0 0 600 130" style="height: 2em; margin-left: auto; margin-right: auto; font-size: inherit; overflow: visible; vertical-align: middle; position:relative;"><defs><pattern id="ret-0-area_pattern_4054a389" width="8" height="8" patternUnits="userSpaceOnUse"><path class="pattern-line" d="M 0,8 l 8,-8 M -1,1 l 4,-4 M 6,10 l 4,-4" stroke="#FF0000" stroke-width="1.5" stroke-linecap="round" shape-rendering="geometricPrecision"></path></pattern></defs><style> .gt-nanoplot-823267d1 text { font-family: ui-monospace, 'Cascadia Code', 'Source Code Pro', Menlo, Consolas, 'DejaVu Sans Mono', monospace; stroke-width: 0.15em; paint-order: stroke; stroke-linejoin: round; cursor: default; } .gt-nanoplot-823267d1 .vert-line:hover rect { fill: #911EB4; fill-opacity: 40%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .vert-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .horizontal-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .ref-line:hover rect { stroke: #FFFFFF60; } .gt-nanoplot-823267d1 .ref-line:hover line { stroke: #FF0000; } .gt-nanoplot-823267d1 .ref-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .y-axis-line:hover rect { fill: #EDEDED; fill-opacity: 60%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .y-axis-line:hover text { stroke: white; stroke-width: 0.20em; fill: #1A1C1F; } .gt-nanoplot-823267d1 .boxplot-line:hover text { stroke: white; fill: #212427; } </style><line x1="294.94702508883563" y1="65.0" x2="377.0159868529307" y2="65.0" stroke="#3290CC" stroke-width="4"></line><rect x="326.0948694194718" y="35.0" width="20.822577366627" height="60" stroke="#3290CC" stroke-width="4" fill="white"></rect><line x1="294.94702508883563" y1="50.0" x2="294.94702508883563" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="377.0159868529307" y1="50.0" x2="377.0159868529307" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="335.01502958101986" y1="35.0" x2="335.01502958101986" y2="95.0" stroke="#3290CC" stroke-width="4"></line><circle cx="291.73820937789094" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="268.30496905458034" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="264.77445050624954" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="381.04192365318687" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="274.1692938521748" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="391.05449069064736" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="290.80548226482017" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="403.5474624084815" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="282.1397027688431" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="282.87034492093835" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="388.91767176200693" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="380.54169048144337" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="380.44037873857235" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="401.0597125667131" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="380.2034762476398" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="234.20340618083154" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="283.9442107829129" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="384.03994421448493" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="381.9815945862032" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="266.01205252812264" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="293.0584177341962" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="396.4682148642384" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><g class="boxplot-line"><rect x="0" y="35.0" width="600" height="60" stroke="transparent" stroke-width="12" fill="transparent"></rect><text x="284.94702508883563" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−1.42</text><text x="320.0948694194718" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−0.30</text><text x="335.01502958101986" y="27.5" fill="transparent" stroke="transparent" font-size="30px" text-anchor="middle">0.020</text><text x="352.9174467860988" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">0.45</text><text x="387.0159868529307" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">1.53</text></g></svg></div></td>
    <td headers="stub-1 close" class="gt_row gt_right">2,239</td>
  </tr>
  <tr>
    <th scope="row" id="stub-2" class="gt_row gt_left gt_stub">2017</th>
    <td headers="stub-2 ret" class="gt_row gt_center"><div><svg class="gt-nanoplot-823267d1" role="img" aria-label="Box plot of 251 values: median 0.056, quartiles −0.12 and 0.25, whiskers from −0.68 to 0.80, 23 outliers" viewBox="0 0 600 130" style="height: 2em; margin-left: auto; margin-right: auto; font-size: inherit; overflow: visible; vertical-align: middle; position:relative;"><defs><pattern id="ret-1-area_pattern_4054a389" width="8" height="8" patternUnits="userSpaceOnUse"><path class="pattern-line" d="M 0,8 l 8,-8 M -1,1 l 4,-4 M 6,10 l 4,-4" stroke="#FF0000" stroke-width="1.5" stroke-linecap="round" shape-rendering="geometricPrecision"></path></pattern></defs><style> .gt-nanoplot-823267d1 text { font-family: ui-monospace, 'Cascadia Code', 'Source Code Pro', Menlo, Consolas, 'DejaVu Sans Mono', monospace; stroke-width: 0.15em; paint-order: stroke; stroke-linejoin: round; cursor: default; } .gt-nanoplot-823267d1 .vert-line:hover rect { fill: #911EB4; fill-opacity: 40%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .vert-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .horizontal-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .ref-line:hover rect { stroke: #FFFFFF60; } .gt-nanoplot-823267d1 .ref-line:hover line { stroke: #FF0000; } .gt-nanoplot-823267d1 .ref-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .y-axis-line:hover rect { fill: #EDEDED; fill-opacity: 60%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .y-axis-line:hover text { stroke: white; stroke-width: 0.20em; fill: #1A1C1F; } .gt-nanoplot-823267d1 .boxplot-line:hover text { stroke: white; fill: #212427; } </style><line x1="315.4292461805103" y1="65.0" x2="356.84630907927095" y2="65.0" stroke="#3290CC" stroke-width="4"></line><rect x="330.9742523538511" y="35.0" width="10.363937686132772" height="60" stroke="#3290CC" stroke-width="4" fill="white"></rect><line x1="315.4292461805103" y1="50.0" x2="315.4292461805103" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="356.84630907927095" y1="50.0" x2="356.84630907927095" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="336.0088657326729" y1="35.0" x2="336.0088657326729" y2="95.0" stroke="#3290CC" stroke-width="4"></line><circle cx="358.13147594634864" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="372.60801763083265" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="357.81933571877255" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="299.81953866305736" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="358.48520159860107" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="364.6995829346091" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="283.7161691564224" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="357.7426393014804" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="311.9179809936944" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="359.02861614769074" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="310.4468105843253" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="308.3012065518173" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="294.05262212567675" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="362.4771828231011" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="291.3664082130558" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="362.18983536640604" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="313.3748867056221" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="364.6974159343188" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="356.9773824963217" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="357.32073634349405" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="361.9323122554365" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="357.3064445376938" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="359.4927791190238" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><g class="boxplot-line"><rect x="0" y="35.0" width="600" height="60" stroke="transparent" stroke-width="12" fill="transparent"></rect><text x="305.4292461805103" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−0.68</text><text x="324.9742523538511" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−0.12</text><text x="336.0088657326729" y="27.5" fill="transparent" stroke="transparent" font-size="30px" text-anchor="middle">0.056</text><text x="347.3381900399839" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">0.25</text><text x="366.84630907927095" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">0.80</text></g></svg></div></td>
    <td headers="stub-2 close" class="gt_row gt_right">2,674</td>
  </tr>
  <tr>
    <th scope="row" id="stub-3" class="gt_row gt_left gt_stub">2018</th>
    <td headers="stub-3 ret" class="gt_row gt_center"><div><svg class="gt-nanoplot-823267d1" role="img" aria-label="Box plot of 251 values: median 0.037, quartiles −0.47 and 0.55, whiskers from −1.97 to 1.86, 20 outliers" viewBox="0 0 600 130" style="height: 2em; margin-left: auto; margin-right: auto; font-size: inherit; overflow: visible; vertical-align: middle; position:relative;"><defs><pattern id="ret-2-area_pattern_4054a389" width="8" height="8" patternUnits="userSpaceOnUse"><path class="pattern-line" d="M 0,8 l 8,-8 M -1,1 l 4,-4 M 6,10 l 4,-4" stroke="#FF0000" stroke-width="1.5" stroke-linecap="round" shape-rendering="geometricPrecision"></path></pattern></defs><style> .gt-nanoplot-823267d1 text { font-family: ui-monospace, 'Cascadia Code', 'Source Code Pro', Menlo, Consolas, 'DejaVu Sans Mono', monospace; stroke-width: 0.15em; paint-order: stroke; stroke-linejoin: round; cursor: default; } .gt-nanoplot-823267d1 .vert-line:hover rect { fill: #911EB4; fill-opacity: 40%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .vert-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .horizontal-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .ref-line:hover rect { stroke: #FFFFFF60; } .gt-nanoplot-823267d1 .ref-line:hover line { stroke: #FF0000; } .gt-nanoplot-823267d1 .ref-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .y-axis-line:hover rect { fill: #EDEDED; fill-opacity: 60%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .y-axis-line:hover text { stroke: white; stroke-width: 0.20em; fill: #1A1C1F; } .gt-nanoplot-823267d1 .boxplot-line:hover text { stroke: white; fill: #212427; } </style><line x1="279.465107128912" y1="65.0" x2="386.4256313062302" y2="65.0" stroke="#3290CC" stroke-width="4"></line><rect x="321.3619434925742" y="35.0" width="28.462377600238142" height="60" stroke="#3290CC" stroke-width="4" fill="white"></rect><line x1="279.465107128912" y1="50.0" x2="279.465107128912" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="386.4256313062302" y1="50.0" x2="386.4256313062302" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="335.4896427746137" y1="35.0" x2="335.4896427746137" y2="95.0" stroke="#3290CC" stroke-width="4"></line><circle cx="275.2592121726992" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="220.08374160390414" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="229.69188962172365" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="264.22354801133895" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="275.9336841961774" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="410.23701126372174" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="272.10881762390943" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="273.2730389002363" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="242.730845776375" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="277.0328747963473" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="394.4366921987275" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="248.3118991956226" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="393.6363940643252" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="398.56247380818996" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="244.124449486023" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="269.36627858028845" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="276.4732913077028" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="276.99038830810485" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="258.78334841220226" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="472.8521853883742" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><g class="boxplot-line"><rect x="0" y="35.0" width="600" height="60" stroke="transparent" stroke-width="12" fill="transparent"></rect><text x="269.465107128912" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−1.97</text><text x="315.3619434925742" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−0.47</text><text x="335.4896427746137" y="27.5" fill="transparent" stroke="transparent" font-size="30px" text-anchor="middle">0.037</text><text x="355.82432109281234" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">0.55</text><text x="396.4256313062302" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">1.86</text></g></svg></div></td>
    <td headers="stub-3 close" class="gt_row gt_right">2,507</td>
  </tr>
  <tr>
    <th scope="row" id="stub-4" class="gt_row gt_left gt_stub">2019</th>
    <td headers="stub-4 ret" class="gt_row gt_center"><div><svg class="gt-nanoplot-823267d1" role="img" aria-label="Box plot of 252 values: median 0.10, quartiles −0.25 and 0.59, whiskers from −1.42 to 1.55, 12 outliers" viewBox="0 0 600 130" style="height: 2em; margin-left: auto; margin-right: auto; font-size: inherit; overflow: visible; vertical-align: middle; position:relative;"><defs><pattern id="ret-3-area_pattern_4054a389" width="8" height="8" patternUnits="userSpaceOnUse"><path class="pattern-line" d="M 0,8 l 8,-8 M -1,1 l 4,-4 M 6,10 l 4,-4" stroke="#FF0000" stroke-width="1.5" stroke-linecap="round" shape-rendering="geometricPrecision"></path></pattern></defs><style> .gt-nanoplot-823267d1 text { font-family: ui-monospace, 'Cascadia Code', 'Source Code Pro', Menlo, Consolas, 'DejaVu Sans Mono', monospace; stroke-width: 0.15em; paint-order: stroke; stroke-linejoin: round; cursor: default; } .gt-nanoplot-823267d1 .vert-line:hover rect { fill: #911EB4; fill-opacity: 40%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .vert-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .horizontal-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .ref-line:hover rect { stroke: #FFFFFF60; } .gt-nanoplot-823267d1 .ref-line:hover line { stroke: #FF0000; } .gt-nanoplot-823267d1 .ref-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .y-axis-line:hover rect { fill: #EDEDED; fill-opacity: 60%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .y-axis-line:hover text { stroke: white; stroke-width: 0.20em; fill: #1A1C1F; } .gt-nanoplot-823267d1 .boxplot-line:hover text { stroke: white; fill: #212427; } </style><line x1="294.9375660943374" y1="65.0" x2="377.8417564998577" y2="65.0" stroke="#3290CC" stroke-width="4"></line><rect x="327.56436277305767" y="35.0" width="23.385254480170374" height="60" stroke="#3290CC" stroke-width="4" fill="white"></rect><line x1="294.9375660943374" y1="50.0" x2="294.9375660943374" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="377.8417564998577" y1="50.0" x2="377.8417564998577" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="337.32117375384377" y1="35.0" x2="337.32117375384377" y2="95.0" stroke="#3290CC" stroke-width="4"></line><circle cx="265.35709253379144" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="430.2704255817809" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="281.4939464830393" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="288.36709861647427" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="267.1045435192304" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="394.26014406888055" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="251.34440013012622" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="386.8086635068666" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="252.6980294247467" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="262.0370821531974" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="284.4836648763496" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="291.02080239781316" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><g class="boxplot-line"><rect x="0" y="35.0" width="600" height="60" stroke="transparent" stroke-width="12" fill="transparent"></rect><text x="284.9375660943374" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−1.42</text><text x="321.56436277305767" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−0.25</text><text x="337.32117375384377" y="27.5" fill="transparent" stroke="transparent" font-size="30px" text-anchor="middle">0.10</text><text x="356.94961725322804" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">0.59</text><text x="387.8417564998577" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">1.55</text></g></svg></div></td>
    <td headers="stub-4 close" class="gt_row gt_right">3,231</td>
  </tr>
  <tr>
    <th scope="row" id="stub-5" class="gt_row gt_left gt_stub">2020</th>
    <td headers="stub-5 ret" class="gt_row gt_center"><div><svg class="gt-nanoplot-823267d1" role="img" aria-label="Box plot of 253 values: median 0.24, quartiles −0.62 and 1.00, whiskers from −3.03 to 3.41, 23 outliers" viewBox="0 0 600 130" style="height: 2em; margin-left: auto; margin-right: auto; font-size: inherit; overflow: visible; vertical-align: middle; position:relative;"><defs><pattern id="ret-4-area_pattern_4054a389" width="8" height="8" patternUnits="userSpaceOnUse"><path class="pattern-line" d="M 0,8 l 8,-8 M -1,1 l 4,-4 M 6,10 l 4,-4" stroke="#FF0000" stroke-width="1.5" stroke-linecap="round" shape-rendering="geometricPrecision"></path></pattern></defs><style> .gt-nanoplot-823267d1 text { font-family: ui-monospace, 'Cascadia Code', 'Source Code Pro', Menlo, Consolas, 'DejaVu Sans Mono', monospace; stroke-width: 0.15em; paint-order: stroke; stroke-linejoin: round; cursor: default; } .gt-nanoplot-823267d1 .vert-line:hover rect { fill: #911EB4; fill-opacity: 40%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .vert-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .horizontal-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .ref-line:hover rect { stroke: #FFFFFF60; } .gt-nanoplot-823267d1 .ref-line:hover line { stroke: #FF0000; } .gt-nanoplot-823267d1 .ref-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .y-axis-line:hover rect { fill: #EDEDED; fill-opacity: 60%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .y-axis-line:hover text { stroke: white; stroke-width: 0.20em; fill: #1A1C1F; } .gt-nanoplot-823267d1 .boxplot-line:hover text { stroke: white; fill: #212427; } </style><line x1="249.94291676493464" y1="65.0" x2="429.4911597965978" y2="65.0" stroke="#3290CC" stroke-width="4"></line><rect x="317.17143738659877" y="35.0" width="45.30565296532649" height="60" stroke="#3290CC" stroke-width="4" fill="white"></rect><line x1="249.94291676493464" y1="50.0" x2="249.94291676493464" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="429.4911597965978" y1="50.0" x2="429.4911597965978" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="341.1368170876668" y1="35.0" x2="341.1368170876668" y2="95.0" stroke="#3290CC" stroke-width="4"></line><circle cx="240.91857438254232" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="211.1979233625832" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="462.93228904604194" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="452.2251249401601" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="239.77865496636028" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="122.43348879542674" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="472.30110613971834" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="198.06679851018114" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="69.0097606608854" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="593.6296718258708" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="0.0" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="501.7675281540816" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="189.7996983692975" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="213.44093132463854" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="596.299077195456" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="508.63096272786544" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="240.4337377979017" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="211.25600817435284" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="530.7259044436704" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="248.84114533477756" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="169.94807305835758" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="236.41926421228155" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="235.96703949776418" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><g class="boxplot-line"><rect x="0" y="35.0" width="600" height="60" stroke="transparent" stroke-width="12" fill="transparent"></rect><text x="239.94291676493464" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−3.03</text><text x="311.17143738659877" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−0.62</text><text x="341.1368170876668" y="27.5" fill="transparent" stroke="transparent" font-size="30px" text-anchor="middle">0.24</text><text x="368.47709035192526" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">1.00</text><text x="439.4911597965978" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">3.41</text></g></svg></div></td>
    <td headers="stub-5 close" class="gt_row gt_right">3,756</td>
  </tr>
  <tr>
    <th scope="row" id="stub-6" class="gt_row gt_left gt_stub">2021</th>
    <td headers="stub-6 ret" class="gt_row gt_center"><div><svg class="gt-nanoplot-823267d1" role="img" aria-label="Box plot of 252 values: median 0.13, quartiles −0.33 and 0.61, whiskers from −1.70 to 1.95, 9 outliers" viewBox="0 0 600 130" style="height: 2em; margin-left: auto; margin-right: auto; font-size: inherit; overflow: visible; vertical-align: middle; position:relative;"><defs><pattern id="ret-5-area_pattern_4054a389" width="8" height="8" patternUnits="userSpaceOnUse"><path class="pattern-line" d="M 0,8 l 8,-8 M -1,1 l 4,-4 M 6,10 l 4,-4" stroke="#FF0000" stroke-width="1.5" stroke-linecap="round" shape-rendering="geometricPrecision"></path></pattern></defs><style> .gt-nanoplot-823267d1 text { font-family: ui-monospace, 'Cascadia Code', 'Source Code Pro', Menlo, Consolas, 'DejaVu Sans Mono', monospace; stroke-width: 0.15em; paint-order: stroke; stroke-linejoin: round; cursor: default; } .gt-nanoplot-823267d1 .vert-line:hover rect { fill: #911EB4; fill-opacity: 40%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .vert-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .horizontal-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .ref-line:hover rect { stroke: #FFFFFF60; } .gt-nanoplot-823267d1 .ref-line:hover line { stroke: #FF0000; } .gt-nanoplot-823267d1 .ref-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .y-axis-line:hover rect { fill: #EDEDED; fill-opacity: 60%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .y-axis-line:hover text { stroke: white; stroke-width: 0.20em; fill: #1A1C1F; } .gt-nanoplot-823267d1 .boxplot-line:hover text { stroke: white; fill: #212427; } </style><line x1="287.06765713980093" y1="65.0" x2="388.8561080173993" y2="65.0" stroke="#3290CC" stroke-width="4"></line><rect x="325.2502134273771" y="35.0" width="26.161357602306055" height="60" stroke="#3290CC" stroke-width="4" fill="white"></rect><line x1="287.06765713980093" y1="50.0" x2="287.06765713980093" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="388.8561080173993" y1="50.0" x2="388.8561080173993" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="338.08085880727924" y1="35.0" x2="338.08085880727924" y2="95.0" stroke="#3290CC" stroke-width="4"></line><circle cx="262.7863233916802" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="280.5535027760841" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="266.1327019045856" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="400.84197208078075" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="274.5870216561754" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="277.6158328442881" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="271.02760707672456" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="281.5307490504354" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="392.23611002681776" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><g class="boxplot-line"><rect x="0" y="35.0" width="600" height="60" stroke="transparent" stroke-width="12" fill="transparent"></rect><text x="277.06765713980093" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−1.70</text><text x="319.2502134273771" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−0.33</text><text x="338.08085880727924" y="27.5" fill="transparent" stroke="transparent" font-size="30px" text-anchor="middle">0.13</text><text x="357.41157102968316" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">0.61</text><text x="398.8561080173993" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">1.95</text></g></svg></div></td>
    <td headers="stub-6 close" class="gt_row gt_right">4,766</td>
  </tr>
  <tr>
    <th scope="row" id="stub-7" class="gt_row gt_left gt_stub">2022</th>
    <td headers="stub-7 ret" class="gt_row gt_center"><div><svg class="gt-nanoplot-823267d1" role="img" aria-label="Box plot of 251 values: median −0.16, quartiles −0.99 and 0.95, whiskers from −3.88 to 3.09, 3 outliers" viewBox="0 0 600 130" style="height: 2em; margin-left: auto; margin-right: auto; font-size: inherit; overflow: visible; vertical-align: middle; position:relative;"><defs><pattern id="ret-6-area_pattern_4054a389" width="8" height="8" patternUnits="userSpaceOnUse"><path class="pattern-line" d="M 0,8 l 8,-8 M -1,1 l 4,-4 M 6,10 l 4,-4" stroke="#FF0000" stroke-width="1.5" stroke-linecap="round" shape-rendering="geometricPrecision"></path></pattern></defs><style> .gt-nanoplot-823267d1 text { font-family: ui-monospace, 'Cascadia Code', 'Source Code Pro', Menlo, Consolas, 'DejaVu Sans Mono', monospace; stroke-width: 0.15em; paint-order: stroke; stroke-linejoin: round; cursor: default; } .gt-nanoplot-823267d1 .vert-line:hover rect { fill: #911EB4; fill-opacity: 40%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .vert-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .horizontal-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .ref-line:hover rect { stroke: #FFFFFF60; } .gt-nanoplot-823267d1 .ref-line:hover line { stroke: #FF0000; } .gt-nanoplot-823267d1 .ref-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .y-axis-line:hover rect { fill: #EDEDED; fill-opacity: 60%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .y-axis-line:hover text { stroke: white; stroke-width: 0.20em; fill: #1A1C1F; } .gt-nanoplot-823267d1 .boxplot-line:hover text { stroke: white; fill: #212427; } </style><line x1="226.2536356846288" y1="65.0" x2="420.815774953721" y2="65.0" stroke="#3290CC" stroke-width="4"></line><rect x="306.73526219912236" y="35.0" width="54.1883895739042" height="60" stroke="#3290CC" stroke-width="4" fill="white"></rect><line x1="226.2536356846288" y1="50.0" x2="226.2536356846288" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="420.815774953721" y1="50.0" x2="420.815774953721" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="330.0049066019139" y1="35.0" x2="330.0049066019139" y2="95.0" stroke="#3290CC" stroke-width="4"></line><circle cx="221.71348628302027" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="213.7838909513815" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="489.1522596564172" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><g class="boxplot-line"><rect x="0" y="35.0" width="600" height="60" stroke="transparent" stroke-width="12" fill="transparent"></rect><text x="216.2536356846288" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−3.88</text><text x="300.73526219912236" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−0.99</text><text x="330.0049066019139" y="27.5" fill="transparent" stroke="transparent" font-size="30px" text-anchor="middle">−0.16</text><text x="366.92365177302656" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">0.95</text><text x="430.815774953721" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">3.09</text></g></svg></div></td>
    <td headers="stub-7 close" class="gt_row gt_right">3,840</td>
  </tr>
  <tr>
    <th scope="row" id="stub-8" class="gt_row gt_left gt_stub">2023</th>
    <td headers="stub-8 ret" class="gt_row gt_center"><div><svg class="gt-nanoplot-823267d1" role="img" aria-label="Box plot of 250 values: median 0.084, quartiles −0.42 and 0.63, whiskers from −1.85 to 1.96, 2 outliers" viewBox="0 0 600 130" style="height: 2em; margin-left: auto; margin-right: auto; font-size: inherit; overflow: visible; vertical-align: middle; position:relative;"><defs><pattern id="ret-7-area_pattern_4054a389" width="8" height="8" patternUnits="userSpaceOnUse"><path class="pattern-line" d="M 0,8 l 8,-8 M -1,1 l 4,-4 M 6,10 l 4,-4" stroke="#FF0000" stroke-width="1.5" stroke-linecap="round" shape-rendering="geometricPrecision"></path></pattern></defs><style> .gt-nanoplot-823267d1 text { font-family: ui-monospace, 'Cascadia Code', 'Source Code Pro', Menlo, Consolas, 'DejaVu Sans Mono', monospace; stroke-width: 0.15em; paint-order: stroke; stroke-linejoin: round; cursor: default; } .gt-nanoplot-823267d1 .vert-line:hover rect { fill: #911EB4; fill-opacity: 40%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .vert-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .horizontal-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .ref-line:hover rect { stroke: #FFFFFF60; } .gt-nanoplot-823267d1 .ref-line:hover line { stroke: #FF0000; } .gt-nanoplot-823267d1 .ref-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .y-axis-line:hover rect { fill: #EDEDED; fill-opacity: 60%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .y-axis-line:hover text { stroke: white; stroke-width: 0.20em; fill: #1A1C1F; } .gt-nanoplot-823267d1 .boxplot-line:hover text { stroke: white; fill: #212427; } </style><line x1="282.9316003055481" y1="65.0" x2="389.0520160630397" y2="65.0" stroke="#3290CC" stroke-width="4"></line><rect x="322.78381326950824" y="35.0" width="29.228838383472123" height="60" stroke="#3290CC" stroke-width="4" fill="white"></rect><line x1="282.9316003055481" y1="50.0" x2="282.9316003055481" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="389.0520160630397" y1="50.0" x2="389.0520160630397" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="336.7790590126049" y1="35.0" x2="336.7790590126049" y2="95.0" stroke="#3290CC" stroke-width="4"></line><circle cx="398.1907787308416" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="278.51691833617963" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><g class="boxplot-line"><rect x="0" y="35.0" width="600" height="60" stroke="transparent" stroke-width="12" fill="transparent"></rect><text x="272.9316003055481" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−1.85</text><text x="316.78381326950824" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−0.42</text><text x="336.7790590126049" y="27.5" fill="transparent" stroke="transparent" font-size="30px" text-anchor="middle">0.084</text><text x="358.01265165298037" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">0.63</text><text x="399.0520160630397" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">1.96</text></g></svg></div></td>
    <td headers="stub-8 close" class="gt_row gt_right">4,770</td>
  </tr>
  <tr>
    <th scope="row" id="stub-9" class="gt_row gt_left gt_stub">2024</th>
    <td headers="stub-9 ret" class="gt_row gt_center"><div><svg class="gt-nanoplot-823267d1" role="img" aria-label="Box plot of 252 values: median 0.099, quartiles −0.30 and 0.57, whiskers from −1.57 to 1.70, 11 outliers" viewBox="0 0 600 130" style="height: 2em; margin-left: auto; margin-right: auto; font-size: inherit; overflow: visible; vertical-align: middle; position:relative;"><defs><pattern id="ret-8-area_pattern_4054a389" width="8" height="8" patternUnits="userSpaceOnUse"><path class="pattern-line" d="M 0,8 l 8,-8 M -1,1 l 4,-4 M 6,10 l 4,-4" stroke="#FF0000" stroke-width="1.5" stroke-linecap="round" shape-rendering="geometricPrecision"></path></pattern></defs><style> .gt-nanoplot-823267d1 text { font-family: ui-monospace, 'Cascadia Code', 'Source Code Pro', Menlo, Consolas, 'DejaVu Sans Mono', monospace; stroke-width: 0.15em; paint-order: stroke; stroke-linejoin: round; cursor: default; } .gt-nanoplot-823267d1 .vert-line:hover rect { fill: #911EB4; fill-opacity: 40%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .vert-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .horizontal-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .ref-line:hover rect { stroke: #FFFFFF60; } .gt-nanoplot-823267d1 .ref-line:hover line { stroke: #FF0000; } .gt-nanoplot-823267d1 .ref-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .y-axis-line:hover rect { fill: #EDEDED; fill-opacity: 60%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .y-axis-line:hover text { stroke: white; stroke-width: 0.20em; fill: #1A1C1F; } .gt-nanoplot-823267d1 .boxplot-line:hover text { stroke: white; fill: #212427; } </style><line x1="290.54713769983425" y1="65.0" x2="381.8258542768157" y2="65.0" stroke="#3290CC" stroke-width="4"></line><rect x="326.1381324494911" y="35.0" width="24.086501457796317" height="60" stroke="#3290CC" stroke-width="4" fill="white"></rect><line x1="290.54713769983425" y1="50.0" x2="290.54713769983425" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="381.8258542768157" y1="50.0" x2="381.8258542768157" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="337.21831937610756" y1="35.0" x2="337.21831937610756" y2="95.0" stroke="#3290CC" stroke-width="4"></line><circle cx="289.4999719630027" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="393.3965203873416" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="269.84362229080807" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="283.14785684473736" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="250.8113594271987" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="398.75404917775893" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="275.4196225793164" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="286.2779733888826" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="282.49805744602503" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="405.04247876794005" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="252.13964543311235" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><g class="boxplot-line"><rect x="0" y="35.0" width="600" height="60" stroke="transparent" stroke-width="12" fill="transparent"></rect><text x="280.54713769983425" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−1.57</text><text x="320.1381324494911" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−0.30</text><text x="337.21831937610756" y="27.5" fill="transparent" stroke="transparent" font-size="30px" text-anchor="middle">0.099</text><text x="356.2246339072874" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">0.57</text><text x="391.8258542768157" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">1.70</text></g></svg></div></td>
    <td headers="stub-9 close" class="gt_row gt_right">5,882</td>
  </tr>
  <tr>
    <th scope="row" id="stub-10" class="gt_row gt_left gt_stub">2025</th>
    <td headers="stub-10 ret" class="gt_row gt_center"><div><svg class="gt-nanoplot-823267d1" role="img" aria-label="Box plot of 250 values: median 0.13, quartiles −0.36 and 0.57, whiskers from −1.76 to 1.83, 15 outliers" viewBox="0 0 600 130" style="height: 2em; margin-left: auto; margin-right: auto; font-size: inherit; overflow: visible; vertical-align: middle; position:relative;"><defs><pattern id="ret-9-area_pattern_4054a389" width="8" height="8" patternUnits="userSpaceOnUse"><path class="pattern-line" d="M 0,8 l 8,-8 M -1,1 l 4,-4 M 6,10 l 4,-4" stroke="#FF0000" stroke-width="1.5" stroke-linecap="round" shape-rendering="geometricPrecision"></path></pattern></defs><style> .gt-nanoplot-823267d1 text { font-family: ui-monospace, 'Cascadia Code', 'Source Code Pro', Menlo, Consolas, 'DejaVu Sans Mono', monospace; stroke-width: 0.15em; paint-order: stroke; stroke-linejoin: round; cursor: default; } .gt-nanoplot-823267d1 .vert-line:hover rect { fill: #911EB4; fill-opacity: 40%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .vert-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .horizontal-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .ref-line:hover rect { stroke: #FFFFFF60; } .gt-nanoplot-823267d1 .ref-line:hover line { stroke: #FF0000; } .gt-nanoplot-823267d1 .ref-line:hover text { stroke: white; fill: #212427; } .gt-nanoplot-823267d1 .y-axis-line:hover rect { fill: #EDEDED; fill-opacity: 60%; stroke: #FFFFFF60; color: red; } .gt-nanoplot-823267d1 .y-axis-line:hover text { stroke: white; stroke-width: 0.20em; fill: #1A1C1F; } .gt-nanoplot-823267d1 .boxplot-line:hover text { stroke: white; fill: #212427; } </style><line x1="285.3389341895192" y1="65.0" x2="385.5541884365011" y2="65.0" stroke="#3290CC" stroke-width="4"></line><rect x="324.2774632356421" y="35.0" width="26.17348123177635" height="60" stroke="#3290CC" stroke-width="4" fill="white"></rect><line x1="285.3389341895192" y1="50.0" x2="285.3389341895192" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="385.5541884365011" y1="50.0" x2="385.5541884365011" y2="80.0" stroke="#3290CC" stroke-width="4"></line><line x1="338.05960488420084" y1="35.0" x2="338.05960488420084" y2="95.0" stroke="#3290CC" stroke-width="4"></line><circle cx="284.71862592821265" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="259.17171656486073" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="393.79553643268923" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="279.3653098957192" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="199.386306151774" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="167.7000040343135" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="600.0" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="237.86559584984994" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="271.9107759259402" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="268.6759406759016" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="404.5437556470143" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="390.98589488914706" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="425.3114304421425" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="391.5439101144165" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><circle cx="258.7849479456603" cy="65.0" r="4" stroke="#3290CC" stroke-width="2" fill="white"></circle><g class="boxplot-line"><rect x="0" y="35.0" width="600" height="60" stroke="transparent" stroke-width="12" fill="transparent"></rect><text x="275.3389341895192" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−1.76</text><text x="318.2774632356421" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="end">−0.36</text><text x="338.05960488420084" y="27.5" fill="transparent" stroke="transparent" font-size="30px" text-anchor="middle">0.13</text><text x="356.4509444674184" y="120" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">0.57</text><text x="395.5541884365011" y="75.0" fill="transparent" stroke="transparent" font-size="30px" text-anchor="start">1.83</text></g></svg></div></td>
    <td headers="stub-10 close" class="gt_row gt_right">6,846</td>
  </tr>
</tbody>
</table>
</div>

Box plots suit a table well, since they compress a whole distribution
into the height of a row, where it can be read alongside the row's other
values. Each box marks the quartiles and the median of a row's values,
and its whiskers extend across the rest of the range, with any outliers
drawn beyond them as separate points. A row with fewer than 20 values
also shows each of its values as a faint point. A reference line can be
drawn through each plot as well (`reference_line="mean"` marks each
row's mean), and `nanoplot_options()` sets the color and thickness of
the boxes and whiskers.

Dates and times have new options as well. The `format_str=` argument of
`fmt_datetime()` now accepts patterns in the notation of the Unicode
Common Locale Data Repository (CLDR), so `"EEEE d MMMM y"` writes out
the weekday, the day, the name of the month, and the year, with the
names given in the table's locale. There are also new flexible date and
time styles, such as `"yMMMEd"` and `"hm"`, which name the parts of a
date or time to include and leave their order and punctuation to the
locale. The `vals` functions accept the same arguments, which makes it
easy to compare a few locales side by side.

```python
when = ["2026-12-16 09:30"]
locales = ["en", "de", "fr", "ja", "ko", "hi"]

dates = pl.DataFrame(
    {
        "locale": locales,
        "pattern": [
            vals.fmt_datetime(when, format_str="EEEE d MMMM y", locale=lc)[0] for lc in locales
        ],
        "flexible": [
            vals.fmt_datetime(when, date_style="yMMMEd", time_style="hm", locale=lc)[0]
            for lc in locales
        ],
    }
)

(
    GT(dates, rowname_col="locale")
    .tab_stubhead(label="Locale")
    .cols_label(pattern='Pattern: "EEEE d MMMM y"', flexible='Flexible: "yMMMEd" and "hm"')
)
```

<div id="qqnpywmllt" style="padding-left:0px;padding-right:0px;padding-top:10px;padding-bottom:10px;overflow-x:auto;overflow-y:auto;width:auto;height:auto;">
<style>
#qqnpywmllt table {
          font-family: var(--gt-font-family, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, 'Helvetica Neue', 'Fira Sans', 'Droid Sans', Arial, sans-serif);
          -webkit-font-smoothing: antialiased;
          -moz-osx-font-smoothing: grayscale;
        }
#qqnpywmllt {
  --_gt-background: var(--gt-table-background-color, var(--gt-color-background, #FFFFFF));
  --_gt-border: var(--gt-color-border, #D3D3D3);
  --_gt-border-strong: var(--gt-color-border-strong, #A8A8A8);
  --_gt-stripe: var(--gt-color-stripe, #F4F4F4);
  --_gt-text-dark: var(--gt-table-font-color, var(--gt-color-foreground, #333333));
  --_gt-text-light: var(--gt-table-font-color-light, #FFFFFF);
  --_gt-font-color-table: var(--_gt-text-dark);
  --_gt-font-color-heading: var(--_gt-text-dark);
  --_gt-font-color-column-labels: var(--_gt-text-dark);
  --_gt-font-color-row-group: var(--_gt-text-dark);
  --_gt-font-color-stub: var(--_gt-text-dark);
  --_gt-font-color-stub-row-group: var(--_gt-text-dark);
  --_gt-font-color-summary-row: var(--_gt-text-dark);
  --_gt-font-color-grand-summary-row: var(--_gt-text-dark);
  --_gt-font-color-footnotes: var(--_gt-text-dark);
  --_gt-font-color-source-notes: var(--_gt-text-dark);
  --_gt-font-color-row-striping: var(--_gt-text-dark);
}
@supports (color: light-dark(#000, #fff)) {
  #qqnpywmllt {
    --_gt-background: light-dark(var(--gt-table-background-color, var(--gt-color-background, #FFFFFF)), var(--gt-table-background-color, var(--gt-color-background, #1E1E1E)));
    --_gt-border: light-dark(var(--gt-color-border, #D3D3D3), var(--gt-color-border, #4A4A4A));
    --_gt-border-strong: light-dark(var(--gt-color-border-strong, #A8A8A8), var(--gt-color-border-strong, #6E6E6E));
    --_gt-stripe: light-dark(var(--gt-color-stripe, #F4F4F4), var(--gt-color-stripe, #2A2A2A));
    --_gt-text-dark: light-dark(var(--gt-table-font-color, var(--gt-color-foreground, #333333)), var(--gt-table-font-color, #333333));
    --_gt-text-light: light-dark(var(--gt-table-font-color-light, #FFFFFF), var(--gt-table-font-color-light, var(--gt-color-foreground, #E0E0E0)));
    --_gt-font-color-table: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-heading: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-column-labels: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-stub-row-group: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-grand-summary-row: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-footnotes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-source-notes: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
    --_gt-font-color-row-striping: light-dark(var(--_gt-text-dark), var(--_gt-text-light));
  }
}
@layer {
  body[data-jp-theme-light="false"] #qqnpywmllt,
  body.vscode-dark #qqnpywmllt,
  body.vscode-high-contrast:not(.vscode-high-contrast-light) #qqnpywmllt,
  body.quarto-dark #qqnpywmllt,
  [data-bs-theme="dark"] #qqnpywmllt,
  body.dark-theme[data-theme="dark"] #qqnpywmllt {
    color-scheme: dark;
  }
  body[data-jp-theme-light="true"] #qqnpywmllt,
  body.vscode-light #qqnpywmllt,
  body.vscode-high-contrast-light #qqnpywmllt,
  body.quarto-light #qqnpywmllt,
  [data-bs-theme="light"] #qqnpywmllt,
  body.light-theme[data-theme="light"] #qqnpywmllt {
    color-scheme: light;
  }
}
@scope (body[data-jp-theme-light="false"], body.vscode-dark, body.vscode-high-contrast:not(.vscode-high-contrast-light), body.quarto-dark, [data-bs-theme="dark"], body.dark-theme[data-theme="dark"]) {
  #qqnpywmllt {
    color-scheme: dark;
  }
}
@scope (body[data-jp-theme-light="true"], body.vscode-light, body.vscode-high-contrast-light, body.quarto-light, [data-bs-theme="light"], body.light-theme[data-theme="light"]) {
  #qqnpywmllt {
    color-scheme: light;
  }
}
#qqnpywmllt thead, #qqnpywmllt tbody, #qqnpywmllt tfoot, #qqnpywmllt tr, #qqnpywmllt td, #qqnpywmllt th { border-style: none; }
#qqnpywmllt tr { background-color: transparent; }
#qqnpywmllt p { margin: 0; padding: 0; }
 #qqnpywmllt .gt_table { display: table; border-collapse: collapse; line-height: normal; margin-left: var(--gt-table-margin-left, auto); margin-right: var(--gt-table-margin-right, auto); color: var(--_gt-font-color-table); font-size: var(--gt-table-font-size, var(--gt-font-size, 16px)); font-weight: var(--gt-table-font-weight, normal); font-style: var(--gt-table-font-style, normal); background-color: var(--_gt-background); width: var(--gt-table-width, auto); border-top-style: var(--gt-table-border-top-style, solid); border-top-width: var(--gt-table-border-top-width, 2px); border-top-color: var(--gt-table-border-top-color, var(--_gt-border-strong)); border-right-style: var(--gt-table-border-right-style, none); border-right-width: var(--gt-table-border-right-width, 2px); border-right-color: var(--gt-table-border-right-color, var(--_gt-border)); border-bottom-style: var(--gt-table-border-bottom-style, solid); border-bottom-width: var(--gt-table-border-bottom-width, 2px); border-bottom-color: var(--gt-table-border-bottom-color, var(--_gt-border-strong)); border-left-style: var(--gt-table-border-left-style, none); border-left-width: var(--gt-table-border-left-width, 2px); border-left-color: var(--gt-table-border-left-color, var(--_gt-border)); }
 #qqnpywmllt .gt_caption { padding-top: 4px; padding-bottom: 4px; }
 #qqnpywmllt .gt_title { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-title-font-size, 125%); font-weight: var(--gt-heading-title-font-weight, initial); padding-top: var(--gt-heading-padding, 4px); padding-bottom: var(--gt-heading-padding, 4px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-bottom-color: var(--_gt-background); border-bottom-width: 0; }
 #qqnpywmllt .gt_subtitle { color: var(--_gt-font-color-heading); font-size: var(--gt-heading-subtitle-font-size, 85%); font-weight: var(--gt-heading-subtitle-font-weight, initial); padding-top: calc(var(--gt-heading-padding, 4px) - 1px); padding-bottom: calc(var(--gt-heading-padding, 4px) + 1px); padding-left: var(--gt-heading-padding-horizontal, 5px); padding-right: var(--gt-heading-padding-horizontal, 5px); border-top-color: var(--_gt-background); border-top-width: 0; }
 #qqnpywmllt .gt_heading { background-color: var(--gt-heading-background-color, var(--_gt-background)); text-align: var(--gt-heading-align, center); border-bottom-color: var(--_gt-background); border-left-style: var(--gt-heading-border-lr-style, none); border-left-width: var(--gt-heading-border-lr-width, 1px); border-left-color: var(--gt-heading-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-heading-border-lr-style, none); border-right-width: var(--gt-heading-border-lr-width, 1px); border-right-color: var(--gt-heading-border-lr-color, var(--_gt-border)); }
 #qqnpywmllt .gt_bottom_border { border-bottom-style: var(--gt-heading-border-bottom-style, solid); border-bottom-width: var(--gt-heading-border-bottom-width, 2px); border-bottom-color: var(--gt-heading-border-bottom-color, var(--_gt-border)); }
 #qqnpywmllt .gt_col_headings { border-top-style: var(--gt-column-labels-border-top-style, solid); border-top-width: var(--gt-column-labels-border-top-width, 2px); border-top-color: var(--gt-column-labels-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-column-labels-border-lr-style, none); border-left-width: var(--gt-column-labels-border-lr-width, 1px); border-left-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-border-lr-style, none); border-right-width: var(--gt-column-labels-border-lr-width, 1px); border-right-color: var(--gt-column-labels-border-lr-color, var(--_gt-border)); }
 #qqnpywmllt .gt_col_heading { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); border-left-style: var(--gt-column-labels-vlines-style, none); border-left-width: var(--gt-column-labels-vlines-width, 1px); border-left-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); border-right-style: var(--gt-column-labels-vlines-style, none); border-right-width: var(--gt-column-labels-vlines-width, 1px); border-right-color: var(--gt-column-labels-vlines-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: calc(var(--gt-column-labels-padding, 5px) + 1px); padding-left: var(--gt-column-labels-padding-horizontal, 5px); padding-right: var(--gt-column-labels-padding-horizontal, 5px); overflow-x: hidden; }
 #qqnpywmllt .gt_column_spanner_outer { color: var(--_gt-font-color-column-labels); background-color: var(--gt-column-labels-background-color, var(--_gt-background)); font-size: var(--gt-column-labels-font-size, 100%); font-weight: var(--gt-column-labels-font-weight, normal); text-transform: var(--gt-column-labels-text-transform, inherit); padding-top: 0; padding-bottom: 0; padding-left: 4px; padding-right: 4px; }
 #qqnpywmllt .gt_column_spanner_outer:first-child { padding-left: 0; }
 #qqnpywmllt .gt_column_spanner_outer:last-child { padding-right: 0; }
 #qqnpywmllt .gt_column_spanner { border-bottom-style: var(--gt-column-labels-border-bottom-style, solid); border-bottom-width: var(--gt-column-labels-border-bottom-width, 2px); border-bottom-color: var(--gt-column-labels-border-bottom-color, var(--_gt-border)); vertical-align: bottom; padding-top: var(--gt-column-labels-padding, 5px); padding-bottom: var(--gt-column-labels-padding, 5px); overflow-x: hidden; display: inline-block; width: 100%; }
 #qqnpywmllt .gt_spanner_row { border-bottom-style: hidden; }
 #qqnpywmllt .gt_group_heading { padding-top: var(--gt-row-group-padding, 8px); padding-bottom: var(--gt-row-group-padding, 8px); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); text-transform: var(--gt-row-group-text-transform, inherit); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-row-group-border-left-style, none); border-left-width: var(--gt-row-group-border-left-width, 1px); border-left-color: var(--gt-row-group-border-left-color, var(--_gt-border)); border-right-style: var(--gt-row-group-border-right-style, none); border-right-width: var(--gt-row-group-border-right-width, 1px); border-right-color: var(--gt-row-group-border-right-color, var(--_gt-border)); vertical-align: middle; text-align: left; }
 #qqnpywmllt .gt_empty_group_heading { padding: 0.5px; color: var(--_gt-font-color-row-group); background-color: var(--gt-row-group-background-color, var(--_gt-background)); font-size: var(--gt-row-group-font-size, 100%); font-weight: var(--gt-row-group-font-weight, initial); border-top-style: var(--gt-row-group-border-top-style, solid); border-top-width: var(--gt-row-group-border-top-width, 2px); border-top-color: var(--gt-row-group-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-row-group-border-bottom-style, solid); border-bottom-width: var(--gt-row-group-border-bottom-width, 2px); border-bottom-color: var(--gt-row-group-border-bottom-color, var(--_gt-border)); vertical-align: middle; }
 #qqnpywmllt .gt_from_md> :first-child { margin-top: 0; }
 #qqnpywmllt .gt_from_md> :last-child { margin-bottom: 0; }
 #qqnpywmllt .gt_row { padding-top: var(--gt-data-row-padding, 8px); padding-bottom: var(--gt-data-row-padding, 8px); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); margin: 10px; border-top-style: var(--gt-table-body-hlines-style, solid); border-top-width: var(--gt-table-body-hlines-width, 1px); border-top-color: var(--gt-table-body-hlines-color, var(--_gt-border)); border-left-style: var(--gt-table-body-vlines-style, none); border-left-width: var(--gt-table-body-vlines-width, 1px); border-left-color: var(--gt-table-body-vlines-color, var(--_gt-border)); border-right-style: var(--gt-table-body-vlines-style, none); border-right-width: var(--gt-table-body-vlines-width, 1px); border-right-color: var(--gt-table-body-vlines-color, var(--_gt-border)); vertical-align: middle; overflow-x: hidden; }
 #qqnpywmllt .gt_stub { color: var(--_gt-font-color-stub); background-color: var(--gt-stub-background-color, var(--_gt-background)); font-size: var(--gt-stub-font-size, 100%); font-weight: var(--gt-stub-font-weight, initial); text-transform: var(--gt-stub-text-transform, inherit); border-right-style: var(--gt-stub-border-style, solid); border-right-width: var(--gt-stub-border-width, 2px); border-right-color: var(--gt-stub-border-color, var(--_gt-border)); padding-left: var(--gt-data-row-padding-horizontal, 5px); padding-right: var(--gt-data-row-padding-horizontal, 5px); }
 #qqnpywmllt .gt_indent_1 { text-indent: var(--gt-stub-indent-length, 5px); }
 #qqnpywmllt .gt_indent_2 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 2); }
 #qqnpywmllt .gt_indent_3 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 3); }
 #qqnpywmllt .gt_indent_4 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 4); }
 #qqnpywmllt .gt_indent_5 { text-indent: calc(var(--gt-stub-indent-length, 5px) * 5); }
 #qqnpywmllt .gt_stub_row_group { color: var(--_gt-font-color-stub-row-group); background-color: var(--gt-stub-row-group-background-color, var(--_gt-background)); font-size: var(--gt-stub-row-group-font-size, 100%); font-weight: var(--gt-stub-row-group-font-weight, initial); text-transform: var(--gt-stub-row-group-text-transform, inherit); border-right-style: var(--gt-stub-row-group-border-style, solid); border-right-width: var(--gt-stub-row-group-border-width, 2px); border-right-color: var(--gt-stub-row-group-border-color, var(--_gt-border)); padding-left: var(--gt-row-group-padding-horizontal, 5px); padding-right: var(--gt-row-group-padding-horizontal, 5px); vertical-align: top; }
 #qqnpywmllt .gt_row_group_first td { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #qqnpywmllt .gt_row_group_first th { border-top-width: var(--gt-row-group-border-top-width, 2px); }
 #qqnpywmllt .gt_striped { color: var(--_gt-font-color-row-striping); background-color: var(--gt-row-striping-background-color, var(--_gt-stripe)); }
 #qqnpywmllt .gt_table_body { border-top-style: var(--gt-table-body-border-top-style, solid); border-top-width: var(--gt-table-body-border-top-width, 2px); border-top-color: var(--gt-table-body-border-top-color, var(--_gt-border)); border-bottom-style: var(--gt-table-body-border-bottom-style, solid); border-bottom-width: var(--gt-table-body-border-bottom-width, 2px); border-bottom-color: var(--gt-table-body-border-bottom-color, var(--_gt-border)); }
 #qqnpywmllt .gt_summary_row { color: var(--_gt-font-color-summary-row); background-color: var(--gt-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-summary-row-text-transform, inherit); padding-top: var(--gt-summary-row-padding, 8px); padding-bottom: var(--gt-summary-row-padding, 8px); padding-left: var(--gt-summary-row-padding-horizontal, 5px); padding-right: var(--gt-summary-row-padding-horizontal, 5px); }
 #qqnpywmllt .gt_first_summary_row { border-top-style: var(--gt-summary-row-border-style, solid); border-top-width: var(--gt-summary-row-border-width, 2px); border-top-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #qqnpywmllt .gt_last_summary_row_top { border-bottom-style: var(--gt-summary-row-border-style, solid); border-bottom-width: var(--gt-summary-row-border-width, 2px); border-bottom-color: var(--gt-summary-row-border-color, var(--_gt-border)); }
 #qqnpywmllt .gt_grand_summary_row { color: var(--_gt-font-color-grand-summary-row); background-color: var(--gt-grand-summary-row-background-color, var(--_gt-background)); text-transform: var(--gt-grand-summary-row-text-transform, inherit); padding-top: var(--gt-grand-summary-row-padding, 8px); padding-bottom: var(--gt-grand-summary-row-padding, 8px); padding-left: var(--gt-grand-summary-row-padding-horizontal, 5px); padding-right: var(--gt-grand-summary-row-padding-horizontal, 5px); }
 #qqnpywmllt .gt_first_grand_summary_row_bottom { border-top-style: var(--gt-grand-summary-row-border-style, double); border-top-width: var(--gt-grand-summary-row-border-width, 6px); border-top-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #qqnpywmllt .gt_last_grand_summary_row_top { border-bottom-style: var(--gt-grand-summary-row-border-style, double); border-bottom-width: var(--gt-grand-summary-row-border-width, 6px); border-bottom-color: var(--gt-grand-summary-row-border-color, var(--_gt-border)); }
 #qqnpywmllt .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #qqnpywmllt .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #qqnpywmllt .gt_left { text-align: left; }
 #qqnpywmllt .gt_center { text-align: center; }
 #qqnpywmllt .gt_right { text-align: right; font-variant-numeric: tabular-nums; }
 #qqnpywmllt .gt_font_normal { font-weight: normal; }
 #qqnpywmllt .gt_font_bold { font-weight: bold; }
 #qqnpywmllt .gt_font_italic { font-style: italic; }
 #qqnpywmllt .gt_super { font-size: 65%; }
 #qqnpywmllt .gt_footnotes { color: var(--_gt-font-color-footnotes); background-color: var(--gt-footnotes-background-color, var(--_gt-background)); border-bottom-style: none; border-bottom-width: 2px; border-bottom-color: #D3D3D3; border-left-style: none; border-left-width: 2px; border-left-color: #D3D3D3; border-right-style: none; border-right-width: 2px; border-right-color: #D3D3D3; }
 #qqnpywmllt .gt_footnote { margin: 0px; font-size: 90%; padding-top: 4px; padding-bottom: 4px; padding-left: 5px; padding-right: 5px; }
 #qqnpywmllt .gt_sourcenotes { color: var(--_gt-font-color-source-notes); background-color: var(--gt-source-notes-background-color, var(--_gt-background)); border-bottom-style: var(--gt-source-notes-border-bottom-style, none); border-bottom-width: var(--gt-source-notes-border-bottom-width, 2px); border-bottom-color: var(--gt-source-notes-border-bottom-color, var(--_gt-border)); border-left-style: var(--gt-source-notes-border-lr-style, none); border-left-width: var(--gt-source-notes-border-lr-width, 2px); border-left-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); border-right-style: var(--gt-source-notes-border-lr-style, none); border-right-width: var(--gt-source-notes-border-lr-width, 2px); border-right-color: var(--gt-source-notes-border-lr-color, var(--_gt-border)); }
 #qqnpywmllt .gt_sourcenote { font-size: var(--gt-source-notes-font-size, 90%); padding-top: var(--gt-source-notes-padding, 4px); padding-bottom: var(--gt-source-notes-padding, 4px); padding-left: var(--gt-source-notes-padding-horizontal, 5px); padding-right: var(--gt-source-notes-padding-horizontal, 5px); text-align: left; }
 #qqnpywmllt .gt_footnote_marks { font-size: 75%; vertical-align: 0.4em; position: initial; }
 #qqnpywmllt .gt_asterisk { font-size: 100%; vertical-align: 0; }
 #qqnpywmllt .gt_table a { color: inherit; font-weight: inherit; text-decoration: underline; text-underline-position: under; text-underline-offset: auto; }
</style>
<table class="gt_table" data-quarto-disable-processing="true" data-quarto-bootstrap="false">
<thead>
<tr class="gt_col_headings">
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="Locale">Locale</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="pattern">Pattern: &quot;EEEE d MMMM y&quot;</th>
  <th class="gt_col_heading gt_columns_bottom_border gt_left" rowspan="1" colspan="1" scope="col" id="flexible">Flexible: &quot;yMMMEd&quot; and &quot;hm&quot;</th>
</tr>
</thead>
<tbody class="gt_table_body">
  <tr>
    <th scope="row" id="stub-1" class="gt_row gt_left gt_stub">en</th>
    <td headers="stub-1 pattern" class="gt_row gt_left">Wednesday 16 December 2026</td>
    <td headers="stub-1 flexible" class="gt_row gt_left">Wed, Dec 16, 2026 9:30 AM</td>
  </tr>
  <tr>
    <th scope="row" id="stub-2" class="gt_row gt_left gt_stub">de</th>
    <td headers="stub-2 pattern" class="gt_row gt_left">Mittwoch 16 Dezember 2026</td>
    <td headers="stub-2 flexible" class="gt_row gt_left">Mi., 16. Dez. 2026 9:30 AM</td>
  </tr>
  <tr>
    <th scope="row" id="stub-3" class="gt_row gt_left gt_stub">fr</th>
    <td headers="stub-3 pattern" class="gt_row gt_left">mercredi 16 décembre 2026</td>
    <td headers="stub-3 flexible" class="gt_row gt_left">mer. 16 déc. 2026 9:30 AM</td>
  </tr>
  <tr>
    <th scope="row" id="stub-4" class="gt_row gt_left gt_stub">ja</th>
    <td headers="stub-4 pattern" class="gt_row gt_left">水曜日 16 12月 2026</td>
    <td headers="stub-4 flexible" class="gt_row gt_left">2026年12月16日(水) 午前9:30</td>
  </tr>
  <tr>
    <th scope="row" id="stub-5" class="gt_row gt_left gt_stub">ko</th>
    <td headers="stub-5 pattern" class="gt_row gt_left">수요일 16 12월 2026</td>
    <td headers="stub-5 flexible" class="gt_row gt_left">2026년 12월 16일 (수) AM 9:30</td>
  </tr>
  <tr>
    <th scope="row" id="stub-6" class="gt_row gt_left gt_stub">hi</th>
    <td headers="stub-6 pattern" class="gt_row gt_left">बुधवार 16 दिसंबर 2026</td>
    <td headers="stub-6 flexible" class="gt_row gt_left">बुध, 16 दिस॰ 2026 9:30 am</td>
  </tr>
</tbody>
</table>
</div>

The difference between the two approaches is clearest in the Japanese
and Korean rows. The fixed pattern keeps its weekday, day, month, and
year order in every locale, while the flexible style puts the year first
and the weekday last, as those locales do by convention (the `"hm"`
style asks for a 12-hour clock, which is why the German and French rows
have an AM). The flexible styles also bring each locale's own
punctuation and markers, such as the period after the day in German and
the characters for year, month, and day in Japanese.

A few smaller additions round out these releases. The new
`tab_spanner_label_with()` method is to spanners what
`cols_label_with()` is to column labels. It relabels spanners with a
function, and a common use is tidying the lowercase labels that
`tab_spanner_delim()` derives from column names (with
`.tab_spanner_label_with(fn=str.title)`). Icons from `fmt_icon()` now
come from Font Awesome 7.1 and carry labels that screen readers
announce, unless `a11y="decorative"` marks them as decoration only. The
`fmt_number()` and `fmt_integer()` methods accept `system="ind"` for the
Indian numbering system, which groups the digits beyond the first three
in pairs.

## Getting started

Great Tables `v1.3.0` is available now on PyPI, and
`pip install --upgrade great_tables` brings in everything described here
apart from the new file formats, which need the gridwell extra
(`pip install --upgrade "great_tables[gridwell]"`). The [documentation
site](https://posit-dev.github.io/great-tables/) was revised
substantially alongside the code. Every reference docstring was
rewritten or expanded, the User Guide's pages on interactive tables were
split into three and rewritten for `GTI`, and the Examples section is
now a gallery of tables arranged by discipline, with ten new examples.
The repository also includes an Agent Skill for Great Tables, which
helps coding assistants design tables and use the package correctly. The
full changelogs for
[`v1.2.0`](https://github.com/posit-dev/great-tables/releases/tag/v1.2.0)
and
[`v1.3.0`](https://github.com/posit-dev/great-tables/releases/tag/v1.3.0)
list every new feature, fix, and change in detail.

Looking across both releases, most of the work has gone into what
happens after a table is made: how readers can work with it in a
browser, how it fits the page or the app in which it appears, and the
kinds of documents it can be saved to. The formatting and structure that
Great Tables has always been concerned with remain the foundation of all
of this, since a `GTI` table, a themed table, and a Word document are
each the same table underneath. Many people contributed to these
releases. [\@FBruzzesi](https://github.com/FBruzzesi) moved the
library's data access onto Narwhals and did the testing work across
backends that made PyArrow a fully supported one (and also contributed
the Zen of Great Tables, which `import great_tables.this` prints),
[\@timkpaine](https://github.com/timkpaine) contributed themes,
automatic dark mode, and shared CSS, and
[\@NaumanRafay](https://github.com/NaumanRafay) added
`tab_spanner_label_with()`. We are also grateful to
[\@LuisFigueroaG](https://github.com/LuisFigueroaG),
[\@pcbeingused33](https://github.com/pcbeingused33),
[\@budescode](https://github.com/budescode),
[\@ability-spec](https://github.com/ability-spec),
[\@aarab-malik](https://github.com/aarab-malik),
[\@Amadeus415](https://github.com/Amadeus415),
[\@B-Bhava-Ram-18](https://github.com/B-Bhava-Ram-18),
[\@CyberNativeAI](https://github.com/CyberNativeAI),
[\@draarivpatel-ui](https://github.com/draarivpatel-ui),
[\@Enesuygurs](https://github.com/Enesuygurs),
[\@harison-ford](https://github.com/harison-ford),
[\@HarshDhru23](https://github.com/HarshDhru23),
[\@Hesham245](https://github.com/Hesham245),
[\@itzzdev09](https://github.com/itzzdev09),
[\@manan28025](https://github.com/manan28025),
[\@pietroppeter](https://github.com/pietroppeter),
[\@raams95](https://github.com/raams95),
[\@umarasghar4](https://github.com/umarasghar4),
[\@umeriqbal633](https://github.com/umeriqbal633),
[\@wasil-7](https://github.com/wasil-7), and
[\@ybai08](https://github.com/ybai08). If you have a feature to request
or a bug to report, the [GitHub
repository](https://github.com/posit-dev/great-tables) is the right
place to get in touch!
