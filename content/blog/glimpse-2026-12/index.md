---
title: "posit::glimpse() Newsletter – December 2026"
date: 2026-12-02
people:
  - Isabella Velásquez
description: >
  Posit's 2026 Open Source Pledge update, a Positron survey, Polars validation libraries, new releases including Shiny for R 1.15 and commons 0.2.0, Posit Assistant updates, and community showcases.
image: "thumbnail.jpg"
image-alt: "A blue background with a repeating pattern of white line drawings of various data-related icons, such as graphs, code symbols, and animals. Centered on the image is the white text 'posit::glimpse()'."
topics:
  - Community
software: []
languages:
  - R
  - Python
tags:
  - glimpse-newsletter
hidesubscription: false
---

> Welcome to our newsletter, posit::glimpse()!
>
> If you're currently reading this on our blog, consider subscribing to Product Updates - Open Source on our <a href="https://posit.co/about/subscription-management" target="_blank" rel="noopener">subscription page</a> to receive this newsletter directly in your inbox.

Every month, we round up some of the most important open-source news for Posit's community! We hope that you enjoy this newsletter and maybe even share it with a friend.

The table of contents on the right can help you navigate through all the updates. As you scroll, it will open up to show you subcategories →

## Announcements

### Posit's 2026 Open Source Pledge update

For the third year running, Posit has gone past the [Open Source Pledge](https://opensourcepledge.com/){target="_blank"} minimum of $2,000 per developer. This year, we gave more than $580,000 across 130 developers, about $4,500 each.

* Learn more: [Posit's 2026 Open Source Pledge update](https://posit.co/blog/posit-open-source-pledge-2026){target="_blank"}

## Help shape Positron: take our survey

The Positron team wants to hear from everyone who works with data in code, whether they use Positron, tried it and stopped, or have never opened it. The team reads every response and uses the answers to decide what to work on next.

* [Take the survey](https://survey.positron.posit.co/?src=glimpse){target="_blank"}.

Check out some of what is in the November release of Positron:

- Our new Object Explorer is like the [Data Explorer](https://positron.posit.co/data-explorer), but for data that is not rectangular, such as R lists, model fits, Python dicts, and JSON files. You can search across names and values, open a nested data frame in the Data Explorer, and copy the code that gets to any item, such as `fit$coefficients[["wt"]]`. To open the Object Explorer, run `%view` in Python or `View()` in R, or click the view button in the Variables pane. In the editor, you can also use the **Open in Object Explorer** code action on a variable.
 
- [Posit Assistant](https://assistant.posit.co/) and other coding agents that use the Positron MCP server can now do more with Positron. Agents can read help pages and vignettes from your installed R and Python packages, can read the output of data apps that Positron runs, read Viewer output such as Plotly charts, and trace Snowflake data lineage.

- Speaking of the [Positron MCP server](https://opensource.posit.co/blog/2026-11-04_positron-mcp/), it now starts through a launcher at a stable path, so your agent configuration keeps working after Positron upgrades. _Positron MCP: Add to Coding Agent_ can now also set up OpenCode, Copilot CLI, and Kiro CLI. **Fix** and **Explain** on errors can send the error to a coding agent such as Claude Code, with the [`ai.errorActions.agent`](positron://settings/ai.errorActions.agent) setting.

- Positron is now smaller and faster, about 224 MB smaller on each platform! We have also reduced file counts by many thousands, helping most when you install Positron on a network file system, where startup, upgrades, and antivirus scans can slow down with each file. Positron also does less work in the background now for interpreter discovery.
## Data validation libraries for Polars (2026 edition)

This follow-up to the 2025 survey runs nine Python libraries through the same checks on a shared Polars 2.2 table. Pandera, Patito, Pointblank, Validoopsie and Dataframely return, joined by newcomers Daffy, checkedframe, Pavise and polspec.

* Read more: [Data validation libraries for Polars (2026 edition)](https://opensource.posit.co/blog/2026-11-30_validation-libs-2026/){target="_blank"}

## Key product updates and new releases

### censored 0.4.0

censored 0.4.0 adds "ranger" and "randomForestSRC" engines for survival random forests with `rand_forest()`, plus a "censored regression" mode for `null_model()` that fits a Kaplan-Meier baseline. For mboost, `learn_rate` is now tunable, and a new `multi_predict()` method speeds up `tune_grid()` about 3×.

* Read more: [censored 0.4.0](https://opensource.posit.co/blog/2026-11-20_censored-0-4-0/){target="_blank"}

### commons 0.2.0

commons 0.2.0 for R splits `commons()` in two:` commons()` now only builds the data structure (data sources, semantic layer and context layer), while the new `agent()` creates the agent harness. The same trusted code and context can now power Shiny apps, other R packages, and coding agents such as Posit Assistant, Claude Code and Codex.

In apps deployed to Posit Connect, users can share conversations, plots, tables and documents as static content, and agents can write self-contained Quarto reports that fetch data through `commons()` methods. A matching Python release is expected in a few weeks.

* Read more: [commons 0.2.0](https://opensource.posit.co/blog/2026-11-19_commons-0-2-0/){target="_blank"}

### Great Docs since v0.10: new features, faster builds, and a firmer foundation

Great Docs v0.11.0 through v0.17.0 extend the Python documentation site generator beyond Python APIs. It now generates reference pages for Click, Go and Rust CLIs, and for MCP servers. Pages gain a lightbox for images, a `{{</* compare */>}}` image slider, embedded marimo notebooks, and Termshow terminal recordings, which can be scripted and checked for drift. Builds are faster thanks to reused work, Quarto freeze on by default, and parallel tasks.

* Read more: [Great Docs Since v0.10: New Features, Faster Builds, and a Firmer Foundation](https://opensource.posit.co/blog/2026-11-12_great-docs-general-update/){target="_blank"}

### mizu: thread-speed parallel R and Python over shared memory

mizu (R) and pymizu (Python) 0.1.0 are bindings to libmizu, a brand new C library for lock-free, shared-memory parallelism. A task round trip takes under 1 µs, about 100× faster than mirai or `ProcessPoolExecutor`. The two bindings share a wire format, so R and Python can drive each other's workers, and data frames and Arrow tables pass between them as zero-copy views. They also support async that works with promises, Shiny and asyncio.

* Read more: [mizu: thread-speed parallel R and Python over shared memory](https://opensource.posit.co/blog/2026-11-05_mizu-0-1-0/){target="_blank"}

### rray

rray is back on CRAN! Inspired by NumPy, this array-focused R package offers broadcasting throughout and supports all kinds of array manipulation, including combining, splitting and permuting.

  * Learn more: [rray](https://rray.r-lib.org/){target="_blank"}

### Shiny for R 1.15

Shiny for R 1.15 bundles a version-matched Agent Skill that steers coding agents toward bslib layouts, ExtendedTask and good debugging practices. btw finds it automatically, or you can install it with `btw::btw_skill_install_package("shiny")`. Autoreload now uses OS file events through watcher (now a required dependency). Session handling is fixed too: reactives stay readable after a session closes, and reconnecting no longer causes errors. The release also includes `dateInput()` and `testServer()` improvements.

* Read more: [Shiny for R 1.15](https://opensource.posit.co/blog/2026-11-23_shiny-r-1-15/){target="_blank"}

## AI updates

Catch up on the latest from Posit’s AI newsletter:

* [Auto mode is now the default in Posit Assistant](https://opensource.posit.co/blog/2026-11-12_ai-newsletter/){target="_blank"}: Auto mode makes Posit Assistant safer by reducing approval fatigue from Normal mode, the earlier default, which required users to approve most of the agent’s actions.
* [How to monitor costs with Posit Assistant](https://opensource.posit.co/blog/2026-11-06_ai-newsletter/){target="_blank"}: Monitor costs with Posit Assistant’s estimated cost tracker to see what you’re spending as you work.

## Recent Data Science Lab episodes

The Data Science Lab is an engaging, relaxed weekly webinar where we share data science workflows and tools. Missed a live session? Catch up on these recent episodes:

{{< insert-items format="card" hide-badge=true cols=2 >}}
- resources/videos/2026-11-11_how-can-you-add-ai-voice-agents-to-a-shiny-app-lucas-da-silva-ds-lab/- resources/videos/2026-11-04_how-do-you-build-a-shiny-app-in-2027-dan-chen-data-science-lab/
{{< /insert-items>}}

* Find all the recordings: [DS Lab YouTube Playlist](https://www.youtube.com/playlist?list=PL9HYL-VRX0oSeWeMEGQt0id7adYQXebhT){target="_blank"}
* Register for the Data Science Lab here: [pos.it/dslab](https://pos.it/dslab){target="_blank"}
* If you've watched an episode (live or on demand), please consider taking our DS Lab End-of-Year survey: [Take the survey](https://pos.it/dslab-survey){target="_blank"}

## Showcases from the community

Enjoyed Lucas' Data Science Lab above? See more of the amazing work Suffolk Construction is doing with data in this video from Blake Abbenante:

<script src="https://fast.wistia.com/player.js" async></script><script src="https://fast.wistia.com/embed/uc74eevf5o.js" async type="module"></script><style>wistia-player[media-id='uc74eevf5o']:not(:defined) { background: center / contain no-repeat url('https://fast.wistia.com/embed/medias/uc74eevf5o/swatch'); display: block; filter: blur(5px); padding-top:125.0%; }</style> <wistia-player media-id="uc74eevf5o" aspect="0.8"></wistia-player>

USDA_ERS' new interactive Food Dollar tool, built in [Shiny for Python](https://shiny.posit.co/py/){target="_blank"}! Thank you for sharing, Quinton Baker.

<center><iframe src="https://www.linkedin.com/embed/feed/update/urn:li:share:7528489493365178368?collapsed=1" height="551" width="504" frameborder="0" allowfullscreen="" title="Embedded post"></iframe></center>

## Help shape Glimpse in 2027

As 2026 comes to a close, I'd love to hear your ideas for making the Glimpse newsletter better in the new year. What would you like to see more (or less) of? Send your thoughts to isabella [dot] velasquez [at] posit [dot] co.
