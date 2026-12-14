---
title: "SQL support in Positron"
date: 2026-12-14
people:
  - Sam Clark
description: >
  Positron now completes, checks, and runs SQL against the database you wrote it for, in SQL files and Quarto cells. It's on by default as of the 2026.12 release.
image: "featured.png"
image-alt: "The Positron logo with '+ SQL' stacked below it, beside two screenshots on a dark blue background: a Quarto {sql} cell with a '-- @connect: sqlite://coffee_shop.sqlite' line and its results table, and a SQL editor showing column completions for a customers table"
topics:
  - Data Wrangling
software:
  - positron
  - ggsql
  - quarto
other_software:
  - DuckDB
languages:
  - SQL
tags:
  - databases
source: positron
hidesubscription: false
---

<div class="callout callout-note" role="note" aria-label="Note">
<div class="callout-header">
<span class="callout-title">Note</span>
</div>
<div class="callout-body">

[Positron](https://positron.posit.co) is Posit's next-generation IDE for data science. Positron is designed to be an extensible, polyglot tool for exploring data and reproducible authoring in Python, R, and more.

</div>
</div>

Until recently, Positron treated a `.sql` file as plain text.
There were no completions or diagnostics, and to run a query you had to go through R or Python, with a package like dbplyr or SQLAlchemy.
Native SQL support has been one of our most requested features since 2024 ([#7233](https://github.com/posit-dev/positron/issues/7233)).

Positron now knows which database a SQL file is written against, and uses it to complete, check, and run your queries.
We [shipped this as an experiment](https://github.com/posit-dev/positron/discussions/17156) in 2026.11, and as of [Positron 2026.12](https://positron.posit.co/download) it's on by default, in `.sql` files and in Quarto documents.

## Each file has a connection

SQL support builds on [the Data Connections pane](https://positron.posit.co/data-connections.html), which has been on by default [since 2026.10](/blog/2026-10-13_positron-2026-10-release/).
Every `.sql` file is tied to one of your connections, and the status bar shows which one.
Hover it to see the dialect.
Click it to pick a different connection, or switch back to **Automatic**, which uses your open connection when there's only one.

![The Select Data Connection picker, asking "Which database is this file written against?" and listing Automatic, a connected SQLite database marked Current, and a DuckDB database that's not connected](connection.png)

Positron remembers this per file, even across renames & Save As.
When you reopen the file, Positron reconnects to its database for you.
If you'd rather it didn't, like for a connection that prompts for credentials or a warehouse that bills you for waking up, turn off [`sql.connectOnOpen`](positron://settings/sql.connectOnOpen).

## Completions

Completions come straight from your connection's schema:

- Tables after `FROM` and `JOIN`
- Columns from the tables in the statement, including common table expressions (CTEs) and aliases
- The target table's columns in an `INSERT` column list or `UPDATE ... SET`
- Qualified names, so `warehouse.sales.` only lists tables in that catalog and schema

No more flipping over to the Data Connections pane to check whether it was `customer_id` or `cust_id`.

![A .sql file with the cursor after "c." in a SELECT list, and a completion list showing the customers table's columns: city, customer_id, email, first_name, last_name, and signup_date](completions.png)

## Diagnostics and hovers

Misspell a table or column and you'll get a warning in the editor before the query ever runs.
Syntax errors get flagged too.
Names your query defines itself, like aliases and CTEs, are left alone.

![A warning on a misspelled column, "c.cty", reading "No column named 'cty' in main.customers."](diagnostics.png)

Hovering a name shows a column's type or a table's columns, and <kbd>Cmd/Ctrl+Click</kbd> jumps to that table in the Data Connections pane.

![A hover over unit_price showing its type, DECIMAL(6,2), the table it belongs to, and a link to reveal it in the Data Connections pane](hover.png)

## Dialects

Positron picks the dialect based on the connection's driver: DuckDB, PostgreSQL, SQLite, Snowflake, Databricks, BigQuery, Redshift, MySQL, and others.
Quoting, string escapes, comments, and keywords follow that database's rules.
If it picks the wrong one, you can override it with [`sql.dialect`](positron://settings/sql.dialect).

## Running statements

Running SQL works the same way as R and Python:

- <kbd>Cmd/Ctrl+Enter</kbd> runs the statement under the cursor and moves to the next one, or runs your selection if you have one
- <kbd>Alt+Enter</kbd> runs the statement under the cursor and keeps the cursor where it is
- <kbd>Cmd/Ctrl+Alt+Home</kbd> and <kbd>Cmd/Ctrl+Alt+End</kbd> run everything above or below the cursor (<kbd>Cmd/Ctrl+Alt+B</kbd> and <kbd>Cmd/Ctrl+Alt+E</kbd> with the RStudio keymap)

If you run several statements at once, each one runs on its own and gets its own result.
If one fails, the rest are skipped.

Statements run in a [ggsql](https://ggsql.org) console connected to the file's database.
Positron reuses a console that's already connected, or starts a new one.
Your SQL is sent as-is, not wrapped in R or Python.
And since ggsql is a [grammar of graphics for SQL](/blog/2026-04-20_ggsql_alpha_release/), you can add a plot to the end of a query, like `SELECT ... VISUALISE x, y DRAW line`, and it shows up in the Plots pane.

Running SQL requires the [ggsql extension](https://ggsql.org/get_started/installation.html); Positron offers to install it the first time you run a statement without it.
It works with DuckDB, SQLite, MotherDuck, PostgreSQL, Redshift, and ODBC connections.
PostgreSQL & Redshift go through ODBC, so you'll also need that database's ODBC driver installed.
Everything else in this post works with any connection in the Data Connections pane.

On [Posit Workbench](https://posit.co/products/enterprise/workbench/), you can also run against Snowflake & Databricks connections that use Workbench managed credentials.
Databricks needs [ggsql 0.6.0](/blog/2026-12-11_ggsql_0_6_0/) or later.

## SQL in Quarto

`{sql}` and `{ggsql}` cells in Quarto documents now get the same completions, hovers, and warnings as `.sql` files, and they run in a ggsql console.
A cell picks its database with a `-- @connect:` line at the top:

![Two {sql} cells in a Quarto document in Positron. The first starts with a "-- @connect: sqlite://coffee_shop.sqlite" line and shows its results table inline. The second has no @connect line and shows completions for the products table's columns.](quarto-sql.png)

A cell without its own `-- @connect:` line uses the database of the nearest cell above it that has one, like the second cell above.
Relative DuckDB and SQLite paths start from the document's folder.
To get the right line for one of your connections, right-click it in the Data Connections pane and choose **Connect With** > **ggsql**.

If knitr renders your document, for example because it has `{r}` cells, `{sql}` cells still run with R when you preview or render, same as before.
Positron still gives those cells completions, hovers, and warnings from the open data connection.

## How it works

There's no language server here.
Positron parses SQL with [`datafusion-sqlparser-rs`](https://github.com/apache/datafusion-sqlparser-rs), compiled to WebAssembly and running right inside Positron.
There's no separate process or Python interpreter to start, and it's fast enough to keep up as you type.

The tradeoff is that one parser handles every dialect instead of each engine's own grammar, so some valid SQL gets a syntax warning, like DuckDB's `ASOF JOIN`.
If you hit this, you can turn off [`sql.diagnostics.enabled`](positron://settings/sql.diagnostics.enabled), and please let us know!
The [SQL guide](https://positron.posit.co/guide-sql#current-limitations) lists the other current limitations.

## Try it out

SQL support is on by default in [Positron 2026.12](https://positron.posit.co/download).
Add a database in the Data Connections pane, open a `.sql` file, and start typing.
If you'd rather not have it, turn off [`sql.enabled`](positron://settings/sql.enabled).
The [SQL guide](https://positron.posit.co/guide-sql) has the full details, and the [release notes](https://positron.posit.co/release-notes) cover everything else in 2026.12.

Thank you to everyone who tried the experimental version and shared feedback.
A few changes in this release, like <kbd>Alt+Enter</kbd> and the run to/from line shortcuts, came straight from your replies.

We want SQL in Positron to work as well as R and Python do, so please tell us what you run into, including the small stuff:

- Warnings on valid SQL
- Missing or wrong completions
- The wrong dialect for your database
- Runs that fail, hang, or end up somewhere you didn't expect
- Anything confusing, or features you'd like to see

Reply on the [GitHub discussion](https://github.com/posit-dev/positron/discussions/17156) or [open an issue](https://github.com/posit-dev/positron/issues/new/choose).
It helps a lot to include the database you're connected to and the SQL involved, or a screenshot.
If you'd rather talk it through, you can [book time with the Positron team](https://pos.it/positronfeedback).
What should we tackle next?

<div class="callout callout-tip" role="note" aria-label="Tip">
<div class="callout-header">
<span class="callout-title">Tip</span>
</div>
<div class="callout-body">

[Download Positron](https://positron.posit.co/download) to try SQL support and the other new features in 2026.12.

</div>
</div>
