---
title: Positron December Release Highlights
date: 2026-12-15T00:00:00.000Z
people:
  - Julia Silge
description: >
  Highlights from the 2026.12 release of Positron, including SQL support and
  Data Connections out of preview, changes to GitHub Copilot, new options to
  save and copy plots, a Viewer built on the integrated browser, and more file
  types in the Data Explorer.
image: featured.svg
image-alt: >-
  The Positron logo and wordmark in white on a dark navy background, with the
  words December Release Highlights below and a faint box plot pattern along the
  right edge.
topics:
  - Data Wrangling
  - Visualization
  - Artificial Intelligence
  - Interactive Apps
software:
  - positron
  - ggsql
languages:
  - R
  - Python
  - SQL
source: positron
hidesubscription: false
---


<div class="callout callout-note" role="note" aria-label="Note">
<div class="callout-header">
<span class="callout-title">Note</span>
</div>
<div class="callout-body">

[Positron](https://positron.posit.co/?utm_source=opensource-posit-co&utm_medium=referral&utm_campaign=positron-2026-12-release-blog&utm_content=intro-note) is Posit's new, next-generation IDE for data science. Positron is designed to be an extensible, polyglot tool for exploring data and reproducible authoring in Python, SQL, R, and more.

</div>
</div>

Welcome back to another edition of our monthly Positron updates! Each month we share highlights from our [latest release](https://positron.posit.co/release-notes?utm_source=opensource-posit-co&utm_medium=referral&utm_campaign=positron-2026-12-release-blog&utm_content=release-notes-link) and useful resources. In [our October post](../../blog/2026-10-13_positron-2026-10-release/) we told you about [Posit Assistant driving Positron itself](../../blog/2026-10-21_assistant-drives-positron/), a built-in MCP server so you can [bring your own coding agent](../../blog/2026-11-04_positron-mcp/), Data Connections on by default, faster language features for Quarto, and smoother interpreter and project setup. We skipped a post for November but you can catch up on the highlights of the 2026.11 release, including our new Object Explorer, in the Positron survey section of [the December posit::glimpse() newsletter](../../blog/2026-12-02_glimpse-2026-12/#help-shape-positron-take-our-survey).

The 2026.12 release includes SQL support and Data Connections that are now out of preview, changes to how GitHub Copilot works in Positron, new ways to save and copy plots, a Viewer built on the integrated browser, and more file types in the Data Explorer.

## SQL support and Data Connections are out of preview

[SQL support](https://positron.posit.co/guide-sql?utm_source=opensource-posit-co&utm_medium=referral&utm_campaign=positron-2026-12-release-blog&utm_content=sql-section) and [Data Connections](https://positron.posit.co/data-connections?utm_source=opensource-posit-co&utm_medium=referral&utm_campaign=positron-2026-12-release-blog&utm_content=data-connections-section) are now out of preview and generally available. In `.sql` files and Quarto SQL cells, Positron provides table and column completions, hover information, and diagnostics from the connected database, using the driver's SQL dialect. In Quarto documents, `-- @connect:` specifies the database for a cell, and `{sql}` cells run with the ggsql kernel, just like `{ggsql}` cells.

<img src="sql-completions-in-quarto.gif" data-fig-align="center" data-fig-alt="A SQL cell in a Quarto document. Typing FROM tri opens a completion list of matching tables and views from the connected database: trips, trips_enriched, and undocked_trips. Choosing the trips table completes the query." />

The Data Connections pane now shows database connections that your R and Python code opens, and you can hide detected connections that you don't want to use. For Databricks, the pane shows Unity Catalog metric views and the details of each object. On [Posit Workbench](https://posit.co/products/enterprise/workbench?utm_source=opensource-posit-co&utm_medium=referral&utm_campaign=positron-2026-12-release-blog&utm_content=data-connections-workbench), you can connect to Azure Database for PostgreSQL with your Microsoft Entra ID credentials, and connect ggsql to Snowflake and Databricks with Workbench managed credentials.

## GitHub Copilot and Posit Assistant

Positron no longer bundles the GitHub Copilot Chat extension, including its chat view and inline chat. If you use GitHub Copilot models for chat, you can now use them with [Posit Assistant](https://assistant.posit.co/?utm_source=opensource-posit-co&utm_medium=referral&utm_campaign=positron-2026-12-release-blog&utm_content=assistant-section) by signing in to the GitHub Copilot [Agent Engine](https://assistant.posit.co/docs/getting-started/agent-engines/?utm_source=opensource-posit-co&utm_medium=referral&utm_campaign=positron-2026-12-release-blog&utm_content=copilot-agent-engines) provider, or with the Copilot CLI through the [Positron MCP server](https://positron.posit.co/mcp-server?utm_source=opensource-posit-co&utm_medium=referral&utm_campaign=positron-2026-12-release-blog&utm_content=mcp-server). Code completions now come from the built-in GitHub Copilot Completions extension, which uses the same GitHub sign-in.

<img src="copilot-agent-engine.gif" data-fig-align="center" data-fig-alt="Clicking Switch to GitHub Copilot Agent in Posit Assistant, after which the model picker shows Copilot Agent with the default model." />

Posit Assistant also has new updates. You can review its file edits in the editor and keep or undo each change, or open it in a separate window with its own conversation tabs. The Plots pane labels agent-generated plots with the agent's name; click the name to see where the agent ran the code. If you missed it, [auto mode is now the default in Posit Assistant](../../blog/2026-11-12_ai-newsletter/), so you spend less time approving each action.

For other coding agents, *Positron MCP: Add to Coding Agent* can now set up Antigravity CLI, and agents can reach the [Positron MCP server](https://positron.posit.co/mcp-server?utm_source=opensource-posit-co&utm_medium=referral&utm_campaign=positron-2026-12-release-blog&utm_content=mcp-server) through a local HTTP proxy when an agent sandbox blocks direct connections.

## More control over saving and copying plots

The **Save Plot** dialog in the [Plots pane](https://positron.posit.co/plots-pane?utm_source=opensource-posit-co&utm_medium=referral&utm_campaign=positron-2026-12-release-blog&utm_content=plots-section) has new options to size your plot. You can choose a custom size with a live preview and keep the aspect ratio when you change the width or height. For PNG, JPEG, and TIFF files, you can choose the resolution. For PDFs, you can set the size in inches and choose page presets such as Letter and A4, with portrait or landscape orientation. You can also copy a plot to the clipboard at a custom size and resolution.

<img src="plots-pane-live-preview.gif" data-fig-align="center" data-fig-alt="The Save Plot dialog for a matplotlib scatter plot, at 640 by 480 pixels. Unchecking Maintain aspect ratio and changing the height to 240 updates the live preview to a wider, shorter plot, and the dialog notes that the plot will be saved at 640 x 240." />

This release also improves plotting for both Python and R. In Python, Altair charts are interactive in the Plots pane, and plots appear while a loop is still running. In R, `locator()` and `identify()` now work in the Plots pane, and R plots on Windows and Linux now have the same text and line sizes as in RStudio.

## A Viewer built on the integrated browser

On desktop, the Viewer pane now uses a new integrated browser to show apps and HTML content. Our new Viewer supports copy and paste, DevTools, find in page, zoom, and auto-refresh. It also keeps a history of R HTML widgets. The URL bar tracks navigation in apps such as Shiny, Dash, and Streamlit, even when the page does not reload. From the Viewer, you can add elements, comments, screenshots, and console logs to Posit Assistant.

<img src="viewer-pane-dev-tools.png" data-fig-align="center" data-fig-alt="Positron with a Python Dash app&#39;s source code in the editor and the app, a bike share dashboard, running in the Viewer pane at 127.0.0.1:8050. DevTools is open beside the app in the Viewer, and the element inspector highlights the year dropdown on the dashboard&#39;s Overview page." />

To use the previous Viewer, turn off the [`viewer.useIntegratedBrowser`](positron://settings/viewer.useIntegratedBrowser) setting.

## Open more file types in the Data Explorer

The [Data Explorer](https://positron.posit.co/data-explorer?utm_source=opensource-posit-co&utm_medium=referral&utm_campaign=positron-2026-12-release-blog&utm_content=data-explorer-section) can now open SAS (`.sas7bdat`, `.xpt`), SPSS, Stata, ORC, OpenDocument spreadsheets, and geospatial files. The first time you open one of these formats, Positron downloads the corresponding DuckDB extension. For SAS files, [Import Data](https://positron.posit.co/import-data?utm_source=opensource-posit-co&utm_medium=referral&utm_campaign=positron-2026-12-release-blog&utm_content=import-data-section) can generate code that uses haven for R or pyreadstat for Python.

You can also now search for text and numbers across all columns in the Data Explorer, the most upvoted issue we addressed in this release.

<img src="data-explorer-search.gif" data-fig-align="center" data-fig-alt="The Data Explorer showing palomar-survey.parquet. Typing Sbc in the search box filters the 486 rows down to 8 and highlights the matching hubble_type values. Deleting the c widens the results to 129 rows." />

## What's coming next

- Help shape Positron in 2027 by [taking our survey](../../blog/2026-12-01_positron-survey/)! We want to hear from data practitioners of all kinds, whether you use Positron now, used it in the past, or have never tried it. We read every response and use the answers to decide what to work on next.
- Josh Starmer of StatQuest joins us on December 17 for the [Data Science Hangout](https://pos.it/dsh) season finale. Until then, watch his session on [Naive Bayes with Positron and Posit Assistant](https://www.youtube.com/live/u_9OA3WRHgo?t=2244s).
- The **Help** menu and the Help pane home page now link to free Positron courses from Posit Academy, such as [Introduction to Positron](../../resources/courses/introduction-to-positron/) and [Getting Started with Posit AI Pass in Positron](../../resources/courses/getting-started-with-posit-ai-in-positron/).
- Have a question, a tip, or something cool you've built? Come say hi on the [Positron subreddit](https://www.reddit.com/r/PositronIDE/)!

<div class="callout callout-tip" role="note" aria-label="Tip">
<div class="callout-header">
<span class="callout-title">Tip</span>
</div>
<div class="callout-body">

[Download Positron](https://positron.posit.co/download?utm_source=opensource-posit-co&utm_medium=referral&utm_campaign=positron-2026-12-release-blog&utm_content=download-cta) to try out the new features and improvements in this release!

</div>
</div>
