---
title: 'shinywidgets 1.0: bring your Jupyter widgets to Shiny'
date: 2026-12-02T00:00:00.000Z
people:
  - Carson Sievert
  - Shiny Team
description: >
  shinywidgets 1.0 brings dedicated support for 40+ interactive Python libraries
  to Shiny, plus a new website and a simpler way to react to clicks, selections,
  and other user interactions.
image: featured.jpg
image-alt: >
  The words "shinywidgets 1.0: Bring your Jupyter widgets to Shiny" beside a
  wall of widget screenshots, including a map of US counties, a protein
  structure, ship tracks, a brain scan, 3D terrain, and a molecule grid.
topics:
  - Interactive Apps
  - Visualization
software:
  - py-shinywidgets
  - shiny-python
languages:
  - Python
source: shiny
hidesubscription: false
---


I'm excited to announce that [shinywidgets 1.0](https://pypi.org/project/shinywidgets/) is now on PyPI! Grab it now with:

``` bash
pip install -U shinywidgets
```

In principle, shinywidgets lets you use any Jupyter widget library (plotly, altair, and so on) in [Shiny](https://shiny.posit.co/py/).
In practice, most widgets are written for one person's notebook, and many need workarounds before they reliably load, size, re-render, and scale to many concurrent users.
In 1.0, dozens of libraries get those workarounds built in, and the failure modes they had in common led to fixes in the logic every widget shares.

Integrations are the bulk of this release, but not all of it. Here are the highlights:

- [Added support for 40+ libraries](#40-integrations), all documented on a new website, [shinywidgets.org](#a-new-website).
- [Reactive accessors](#reactive-accessors) that turn common interactions, from a click to a map pan, into reactive values.
- [Many fixes and improvements](#many-improvements), especially for widgets in deployed, multi-user apps.
- An [agent skill](#build-one-with-a-coding-agent) that teaches coding assistants to build widget apps.

If you're upgrading an existing app, see [Upgrading](#upgrading) for the few things to check.

## A new website

[shinywidgets.org](https://shinywidgets.org) has a guide for every supported library, a gallery of complete apps, and longer guides on everything from choosing a widget to keeping an app fast.

<img src="website-home.webp" alt="The shinywidgets.org homepage, with the headline 'Bring your Jupyter widgets to Shiny' over a tiled wall of widget app screenshots, and buttons to get started or browse the gallery." class="shadow rounded" />

### 40+ integrations

Before 1.0, only three libraries had their own decorator.
Everything else went through the generic `@render_widget`, and often needed extra work to look and behave right.
Now 40+ libraries each get their own decorator (e.g., `@render_geolibre`), an install extra (e.g., `pip install 'shinywidgets[geolibre]'`), sizing that fits Shiny's layouts, and a guide with runnable examples.
The table below groups them by what you're building, and each name links to its guide.

<img src="categories.png" alt="Eight screenshots, one per category of supported widget: charts, maps and geospatial, 3D, scientific, tables and grids, data exploration, networks, and input and drawing." />

| Category | Libraries |
|------------------------------------|------------------------------------|
| **Charts** | [plotly](https://shinywidgets.org/widgets/plotly/), [altair](https://shinywidgets.org/widgets/altair/), [bokeh](https://shinywidgets.org/widgets/bokeh/), [matplotlib](https://shinywidgets.org/widgets/matplotlib/), [plotnine](https://shinywidgets.org/widgets/plotnine/), [bqplot](https://shinywidgets.org/widgets/bqplot/), [HoloViews](https://shinywidgets.org/widgets/holoviews/) (with [hvPlot](https://shinywidgets.org/widgets/holoviews/), [GeoViews](https://shinywidgets.org/widgets/geoviews/), and [datashader](https://shinywidgets.org/widgets/datashader/)), [jupyter-scatter](https://shinywidgets.org/widgets/jscatter/), [Observable Plot](https://shinywidgets.org/widgets/obsplot/), [Panel](https://shinywidgets.org/widgets/panel/) |
| **Maps & geospatial** | [ipyleaflet](https://shinywidgets.org/widgets/ipyleaflet/), [leafmap](https://shinywidgets.org/widgets/leafmap/), [MapLibre](https://shinywidgets.org/widgets/maplibre/), [lonboard](https://shinywidgets.org/widgets/lonboard/), [GeoLibre](https://shinywidgets.org/widgets/geolibre/), [kepler.gl](https://shinywidgets.org/widgets/keplergl/) |
| **Tables & grids** | [itables](https://shinywidgets.org/widgets/itables/), [reactable](https://shinywidgets.org/widgets/reactable/), [ipydatagrid](https://shinywidgets.org/widgets/ipydatagrid/), [Perspective](https://shinywidgets.org/widgets/perspective/) |
| **Data exploration** | [PyGWalker](https://shinywidgets.org/widgets/pygwalker/), [quak](https://shinywidgets.org/widgets/quak/), [Mosaic](https://shinywidgets.org/widgets/mosaic/), [Embedding Atlas](https://shinywidgets.org/widgets/embedding-atlas/) |
| **3D** | [k3d](https://shinywidgets.org/widgets/k3d/), [pythreejs](https://shinywidgets.org/widgets/pythreejs/), [PyVista](https://shinywidgets.org/widgets/pyvista/), [ipyvolume](https://shinywidgets.org/widgets/ipyvolume/) |
| **Scientific** | [mols2grid](https://shinywidgets.org/widgets/mols2grid/), [nglview](https://shinywidgets.org/widgets/nglview/), [vizarr](https://shinywidgets.org/widgets/vizarr/), [NiiVue](https://shinywidgets.org/widgets/niivue/), [ipyaladin](https://shinywidgets.org/widgets/ipyaladin/), [Rerun](https://shinywidgets.org/widgets/rerun/) |
| **Networks** | [ipycytoscape](https://shinywidgets.org/widgets/ipycytoscape/), [ipysigma](https://shinywidgets.org/widgets/ipysigma/) |
| **Input & drawing** | [drawdata](https://shinywidgets.org/widgets/drawdata/), [ipycanvas](https://shinywidgets.org/widgets/ipycanvas/), [ipyfilechooser](https://shinywidgets.org/widgets/ipyfilechooser/) |

<div class="callout callout-tip" role="note" aria-label="Tip">
<div class="callout-header">
<span class="callout-title">Don't see your library?</span>
</div>
<div class="callout-body">

It may still work.
`@render_widget` renders any [ipywidget](https://ipywidgets.readthedocs.io/en/stable/), including [anywidget](https://anywidget.dev)-based ones you write yourself.
I can't test every widget out there --- if yours doesn't work, please [let me know](https://github.com/posit-dev/py-shinywidgets/issues).

</div>
</div>

### Gallery

The [gallery](https://shinywidgets.org/gallery/) has 18 complete apps and 17 smaller templates, all with source code.
These six are featured on the site's home page:

<div class="panel-tabset">
<ul id="tabset-1" class="panel-tabset-tabby">
<li><a data-tabby-default href="#tabset-1-1">Counties</a></li>
<li><a href="#tabset-1-2">Loans</a></li>
<li><a href="#tabset-1-3">Whales</a></li>
<li><a href="#tabset-1-4">Nearby stars</a></li>
<li><a href="#tabset-1-5">Issues</a></li>
<li><a href="#tabset-1-6">Trading</a></li>
</ul>
<div id="tabset-1-1">

**[Which US counties are alike?](https://shinywidgets.org/gallery/showcases/county-clusters/)** clusters US counties with k-means on income, age, health, and more, and draws the result on a plotly map.
Clicking a county highlights its closest matches, which are often nowhere near it.

<img src="showcase-counties.webp" alt="A dark-themed app with a US county map colored by five segments, where King County, WA is selected and lines connect it to its five closest matches, beside a chart of silhouette score by number of segments and a heatmap of how each segment differs from the average." class="shadow rounded" />

</div>
<div id="tabset-1-2">

**[Lending Club loans, in plain English](https://shinywidgets.org/gallery/showcases/loan-chat/)** uses [querychat](https://posit-dev.github.io/querychat/) to filter 10,000 loans from a chat, and every chart on the dashboard updates to match.
You can also lasso loans on the plotly scatter and ask Claude about that selection directly.

<img src="showcase-loans.webp" alt="An app with a scatter plot of interest rate against loan amount where a band of 3,284 loans is lassoed, and a chat panel where the assistant summarizes those loans by purpose, grade, and median amount." class="shadow rounded" />

</div>
<div id="tabset-1-3">

**[Ships slow down for whales](https://shinywidgets.org/gallery/showcases/whale-slowdown/)** puts 2.68 million vessel positions on a GPU-rendered lonboard map, filtered by brushing Mosaic charts.
The voluntary 10-knot speed limit that protects whales is easy to spot in the speed histogram.

<img src="showcase-whales.webp" alt="A dark-themed app showing ship tracks along the California coast on a map, beside a density plot, histograms of speed and hour, and a table of vessels that didn't slow down." class="shadow rounded" />

</div>
<div id="tabset-1-4">

**[Every star within 330 light-years](https://shinywidgets.org/gallery/showcases/nearby-stars/)** links three unrelated libraries.
Stars you lasso in a jupyter-scatter plot are also highlighted in a k3d 3D view and an ipyaladin sky map.

<img src="showcase-stars.webp" alt="A dark-themed app with a scatter plot of 256,000 stars in which one thin sequence is selected, and the same 372 stars highlighted in a 3D view and on a sky map." class="shadow rounded" />

</div>
<div id="tabset-1-5">

**[The Shiny issue atlas](https://shinywidgets.org/gallery/showcases/issue-atlas/)** uses Embedding Atlas to lay out 6,088 GitHub issues from nine Shiny repos by meaning.
Claude summarizes whatever region you select.

<img src="showcase-issues.webp" alt="A dark-themed app with an Embedding Atlas point map of GitHub issues where a rectangular region of 1,492 issues is selected, beside a summary of what the selected issues have in common." class="shadow rounded" />

</div>
<div id="tabset-1-6">

**[Live trading desk](https://shinywidgets.org/gallery/showcases/trading-desk/)** streams trades into a single Perspective table that feeds two views, a blotter and a treemap.
Pivots and filters you apply in either view sync back to Python, where they drive the summary boxes up top.

<img src="showcase-trade.webp" alt="A dark-themed app with a pivot table of trades by sector and symbol beside a treemap of notional value colored by profit and loss, under summary boxes for trade count, notional, and P&L." class="shadow rounded" />

</div>
</div>

### Guides

- **New to shinywidgets?** [Why shinywidgets?](https://shinywidgets.org/guide/why/) covers what an app adds to the widgets you use in notebooks, and how it compares to Voilà, Streamlit, and Dash. [Your first widget app](https://shinywidgets.org/guide/first-app/) builds one step by step, and each step opens in [Shinylive](https://shiny.posit.co/py/get-started/shinylive.html) so you can try it without installing anything.
- **[Choosing a widget](https://shinywidgets.org/guide/choosing-a-widget/)** compares the libraries by task and data size.
- **[Linking widgets](https://shinywidgets.org/guide/linked-views/)** walks through eight patterns for making widgets react to each other, from click-to-detail cards to crossfilter, with 20 runnable examples.
- **[Updating in place](https://shinywidgets.org/guide/updating-in-place/)** shows how to change a widget that's already on screen rather than rebuilding it. That keeps the user's zoom, and it's much cheaper. Recoloring a plotly chart's points this way sends 36 KB, versus 5.5 MB for a re-render.
- **[Large data & performance](https://shinywidgets.org/guide/performance/)** benchmarks three ways to scale, which are drawing on the GPU in the browser, summarizing on the server, and sending only what's visible. With datashader, for example, the payload stays around 2.2-2.5 MB whether you plot ten thousand points or ten million.
- **[AI exploration](https://shinywidgets.org/guide/ai-exploration/)** pairs widgets with an LLM chat that can both read and drive them.
- **[Any widget](https://shinywidgets.org/guide/any-widget/)** covers libraries without their own decorator, and how to write a widget of your own.

## Build one with a coding agent

If you use a coding agent, you can let it do the building.
shinywidgets ships an [Agent Skill](https://agentskills.io) that teaches coding agents its decorators, accessors, and what each library is good for.
To try it on your own data, paste this into your coding agent:

``` text
Help me build a Shiny for Python app with linked, interactive widgets
using shinywidgets.

1. Set up: create a uv project (`uv init`, `uv add shinywidgets`), then
   run `uvx library-skills -s shinywidgets --yes` (add `--claude` if
   you're Claude Code) and read the skill it installs.
2. Brainstorm with me: ask what data I have (or suggest an interesting
   public dataset) and what I want to learn from it, one question at a
   time. Then pitch three app ideas where widgets react to each other,
   at least one using a library I probably haven't tried.
3. Build it: once I pick one, install the extras it needs, build the
   app, run it in the background, and give me the URL and what to click
   first.
```

## Reactive accessors

Rendering a widget hasn't changed.
A `@render_*` function returns whatever you'd show in a notebook, and users get a widget they can click, hover, select, pan, and so on:

``` python
df = px.data.gapminder().query("year == 2007")

@render_plotly
def plot():
    return px.scatter(df, x="gdpPercap", y="lifeExp", log_x=True)
```

Doing something with those interactions in a larger app can be challenging.
That's because some interactions fire callbacks (e.g., `on_click()`), others update a synced property (e.g., an ipyleaflet map's `bounds`), and each widget has its own APIs to learn.

The new [reactive accessors](https://shinywidgets.org/guide/reacting-to-widgets/) API in 1.0 aims to unify and simplify how you work with widget interactions.
They behave much like any other Shiny input and aim to be as consistent as possible across widgets.
For instance, `plot.selected()` reactively reads what the user selected on a plot, and is available for plotly, altair, bokeh, and more. For a full list of accessors, see the [accessor cheat sheet](https://shinywidgets.org/guide/reacting-to-widgets/cheatsheet.html).

Since accessors are methods, they can also provide documentation and type hints, making it easier to understand how to use them and what data they return.
Reactive accessors also handle the fiddly parts of event handling, like debouncing rapid interactions, firing on repeat clicks, and keeping values across a re-render.

To get a feel for them, here are a few examples, each turning an interaction into something else in the app.

### Lasso to table

With selection reporting turned on via `@render_plotly(listen_to=)`, `plot.selected_rows(df)` returns the rows of your data frame that the user lassoed.

``` python { filename="app.py" shinylive="https://shinylive.io/py/editor/#code=NobwRAdghgtgpmAXGKAHVA6VBPMAaMAYwHsIAXOcpMASxlWICcyACVAG2LPewzgA9UjOAGcRLKONT8AOhABmjYjBYiAFjQi8BQ0eLoNmLYRAAmcRnhYBXGnMXLVGrQHcapgOZwy++k1Ym5owA+hxcPHJypvIsALxs-BimUGRQGB5oMJpBABQAlBgAjtYW2DkyYNhwUIxx8QBMAAyNAOwVeZEQtlhQXsHEqD45ZDTccLEVADKSIsQsZHOpAEbscBVW8jTs7FAr4wAqjCUdEHJuZGo2NBg72MTWZMEk7NYwECI5z8FuphciscAWlYAKwAXTyiDkLGhLHOl26hBqphy8ms22CIkIwkosUOx0hEBhRKuGERjFMwTU1VyUxmc1m8BYJGs5EYNFE7U6xJhAAFAhZQpxuGV2DQRBQIMEFgCKiI4KtCBQKUoXCIKuCodyWOYYmEyPkCVriZsPHEEhhMSkKIwctErPwJmAPKZUAAFCyI1DrFjYR2i+RwACigm9nA8wQdeLgVkI1nFymCyVSAOiGGyAg1hKNMOEZGsjEJJow1lQSbgwVu931pkYvRgxHMfrpnNOWehcJJZORqPRmOxEFxRzgEM13IRSMp1Is5TAAGV5XBFXBTEz7qz2WqwCdR8S+ZQgkkUlBgopYGs28SdaoF0vkSOL0bc-nCXqLTelcEVR9oicwABfPBwGgeBqGEYoaGEeByBEDAyH4Mh8CIUgJQQ5B1E0bAfi8Hw5D1CIIFQKAzEkOR-1BIA" }
from shiny.express import render

@render_plotly(listen_to=["selected_rows"])
def plot():
    fig = px.scatter(df, x="gdpPercap", y="lifeExp", log_x=True, custom_data=[df.index])
    return fig.update_layout(dragmode="lasso")

@render.data_frame
def selected():
    return plot.selected_rows(df)
```

<img src="lasso.webp" alt="A Shiny app with two cards. On the left, a bubble chart of life expectancy against GDP per capita with a lasso drawn around the wealthier countries. On the right, a table listing the 72 selected countries." class="shadow rounded" />

<div class="callout callout-tip" role="note" aria-label="Tip">
<div class="callout-header">
<span class="callout-title">More plotly accessors</span>
</div>
<div class="callout-body">

`@render_plotly` also has `.clicked()`, `.hover()`, `.relayout()`, and more, borrowed from `event_data()` in the R [plotly](https://plotly-r.com) package, which I also maintain.
[Reacting to widgets](https://shinywidgets.org/guide/reacting-to-widgets/) covers them all.

</div>
</div>

### Map to chart

Next, an ipyleaflet map of Montreal car-share pods drives a plotly histogram of just the pods currently in view, so panning or zooming the map updates the chart.

``` python { filename="app.py" shinylive="https://shinylive.io/py/editor/#code=NobwRAdghgtgpmAXGKAHVA6VBPMAaMAYwHsIAXOcpMASxlWICcyACGnAGzigDMvWoAZxYAZADoQ6DZi1RQIAEyEtlqBRKlNWqDsTIdsGOAA9UjOIOGrjEno2IwWggBY0Ihk2YvDNMgK40tvaOLm7YAO40CgDmcGQ+9Fos5opwjAD67NhcvPx4yZQKaek6egYSEgDEssQKgoiyuvrYAOTChFCMLp1wLEpkUPmRZM4qLGJgqGk0tRMsJBx+MBAsPEws3ISjDAptLABGfoI0FqxkdL3EPH1Q2BI7wgC8ssYY-VAYHV3OPQAUAJT3WqCYATKaMGbqMAAXRYzzUnz8ZF+EhYaJqdVBk24AGt0s5iH5GBNofl9m5BI9gABaACM+QArPlafSWLSAOz5ABMAGZSSwOFB9nAOJSsZJos4yBN8hMYExJBBojLxigeBRGBBiKQVRM4AA3ShuZUwiSAiASAJYKCxdLEVDxX7nfRwR4TADqPzIezcLH1J3CKp4NA4gv2XEeABVGH44OaJMNRlbBdhCWR0gslhBBL8FulIgoRmLOSwGdD-ohUejEywrV8FADKxaVujWwABFJFDJZHJ8OJV1toorXHbpGBoRsDwetxzPEQYACyE8IlA1j1+ABYGRgGVz8tT2TydwBOf75ABe2pgjxZ5un0-HjBxaSeLGA86XT7Sv10HXOpHXRhPlXewonSQUyHyICV3IUCFHA0h-n+VZ1kYNgVgeDAaA1Mg-B0CwAWhKd7xYGAMCgBQGw-Tpn0YABhRZBA1X5H1oylWJfJDiPvcxcM1UiKhbNEazrToGwrbi0VExh4OcbguxRMAAAVgXQv0AzJbADiOE4mJYc54BYK4bjuMB4yEwcO0KYpSmaSS+jga43HSf04HCScLJI35BDTZwhlOM8WF+LVmD8jYhDIZD4VqMc0AwfZCUUHM7xI9F-WOcNemizFMJgsg4PAqAyHiuJwjgShvN8-IQpGZCADIMUEYDYOIMDdAgEqyDKiqyqY-JuCY-4iM8ni4iJDDXlcJjiGiRhYF+dKaEy-JjDdbEIVmMyJDAABfPBwGgeBqHMABHAJzHgcgmrIYwyHwIhSAoKhkFCdwC1ieINE4bg+2lCBbPKf75CUQRtp26EgA" }
# pods: plotly's carshare data, with a "period" column for each pod's busiest time of day

@render_ipyleaflet
def pod_map():
    ...  # an ipyleaflet Map with a marker for every pod

@render_plotly
def in_view():
    (south, west), (north, east) = pod_map.bounds()
    visible = pods[pods.centroid_lat.between(south, north) & pods.centroid_lon.between(west, east)]
    return px.histogram(visible, x="period")
```

<img src="viewport.webp" alt="An app titled 'What's in view'. On the left, a street map of Montreal with clustered car-share markers. On the right, a bar chart counting the pods in the current view by the time of day they're busiest." class="shadow rounded" />

### Selection to chat

Accessors can be read from any code, including a tool that an LLM calls.
Below, a [chatlas](https://posit-dev.github.io/chatlas/) `client` gets a tool that returns the countries lassoed on the plot above, and a [shinychat](https://posit-dev.github.io/shinychat/) `Chat` passes along the user's questions.

``` python
def get_selection() -> str:
    """The countries the user lassoed on the scatter plot."""
    with reactive.isolate():  # temporary workaround to read reactive state in a tool call
        rows = plot.selected_rows(df)
    return rows[["country", "gdpPercap", "lifeExp"]].to_csv(index=False)

client = chatlas.ChatAnthropic()
client.register_tool(get_selection)
chat = Chat("chat", client=client)
```

In the screenshot below, I lassoed the handful of countries sitting well below the curve and asked why.
The model called the tool to find out which countries I meant, then explained the gap using things it knows that aren't in the data, like HIV/AIDS and oil and diamond wealth that never reaches most people.

<img src="chat-selection.webp" alt="An app with a scatter plot of GDP per capita against life expectancy, with four African countries selected well below the trend, beside a chat panel where the assistant explains that HIV/AIDS, resource wealth that doesn't reach most people, and inequality keep life expectancy low despite relatively high incomes." class="shadow rounded" />

Tools can go the other direction too.
One that sets `map.widget.center` lets the model move a map when asked.
[AI exploration](https://shinywidgets.org/guide/ai-exploration/) has examples of both.

### Any widget

Widgets without their own decorator don't get named accessors, but under `@render_widget`, `.read()` reactively reads any synced property, so even a custom [anywidget](https://anywidget.dev) can drive the rest of your app.

``` python { filename="app.py" shinylive="https://shinylive.io/py/editor/#code=NobwRAdghgtgpmAXGKAHVA6VBPMAaMAYwHsIAXOcpMASxlWICcyACCAV3uxagGc3UAHQgAzRsRgteACxoRsGOAA9UjOL350GzFmogATOIzwt2NYWIlTZ8gO419AczhlN9Jqz2HGAfXtOXYQtxSV5UKEYAawAbOTg-B2dWLQ8WAGVwqNiIOCCDKDIoFgBeFljeMgAKCExGKAMJDEMRKHZosh9GCEdKgEYASgwIJhgoaMreGgAvOGKAFgAGQcJOXk5K-v68sywoZx9iVFdKshoyaNnBMABBFhWKq3rsfySefnqWOVR2MiuTERo0WiUAARhdigAVRjsOBbCDCexkaSmGgYYHYYg-HwkaKcCC8So4hL6JG8YrAADsJgArABdfqIYQsZksRHInaECL6DaMiAs-kojCcxj6HzSOBQbyVK4AYVihEiLCRcCkmRicSucKZAuZAAEvEZiUltTrmqqIpEeSadSy1GR2F10mrsnBKgA3MYwsn6ApQfrMgDEPDu7AekieL0C8L5LLZguF3IZ1v5HK5YolUoA5GELRg1JLpUR5ZE4KK5IYlJrM1qYzr9ZRvELiIZkyyzYRi6WrbWbcy7Q6+TmonmM4WOzQFaWfOXlJrhGAAL54cDQeDUIfqnJGlxYXAEEjkShkahB268UZAkzSer6AC0tkYZwofIjiRcpl4pZYIO4n7dRjGFhlFgVALk0PkkRofhHDMFsICDSoFgAZh8V8Ag6Mg6jOHxeGwCBCF3EwFjmVC7DfDp4A0PZ1EIlgFgpVDCEIdReCYdNolQIxCOEINel6bFiCYfQ5AKeIQWhGQfDIYgpNBC5aN6AAmAShJEihZLBeJpO3Mhd0GFgABE4ABHJ9B4lhSGYlhxTUKRiCAqBCGRYD6AuKRCmwfgZA8ABuNhSBVYgRCVWR+ABNyoPSGxsFvMI4EIGgAUIczb1vT5kn4YDCHObhbGvVgMXYTN9FZR8KBYEQmBYUCoDkFgACl2BwChGCVQSMGCKwfB8EQfgdeIfE+dwdHqYZClOUheDyFIRrI9DhBm1hMNq84XCm6MfHqtISl0K49rACx2Hwia+QNRhKhAFgYGbOBohMW6WAXf0QG1A8KjueoPX4Up9GIFZ4HIIV8woABRC4AaqK5OQgL7NR817Pr4DB-CRHakMUhZ4ZjaGvowcUaEcaRWFKABOTHtQAegp6w5GecjoJof93gqwFogsn5vjIbMWGEtRsruWRohKgADEQLiURAWF6KWeB+YhhbsynqecHJH0IFhKjgDBHAwFgAB5hLdAA+W8QT4Ut-UjVx3LtJy2pZoEQrgGhWoTXXriV-Wcb4I3uZR6QKfxwnWGuCEIQAJQASQAIQAVQhEHtsqM5+H0Op7G6U32BEEQjF0dRiFxE64WZKmedITNWBII7WD4YMZTSbbJhmCqqqRApqodBhPxMVjWTOaRMVrvllFAiczk9ipsHk-3A+d4Pg296C1ptlwnK-aSHbZ5UPpFVlBZVFPPdQGglAekFs9z1qKigTyeFYdGFiUMmWFS4MwQdRhsBMJreE5C4Soul1gABTkBAOQjgnaewbk3aYKpN6jDIHbEscBUCaCro+MIGtPwqiuAAGVvkPHgBgpDTAgVcT4EFxSexgg4FUlVWo73CtEW8UBbARBVGMFq0BTj-klkUcO6g4EAHkQSfkYP+Rh+V85pzYe8X4MYy47xyLYUhMxBgIxhkjKeM8HCo1KEvZGejkQAGoWBXFQJWMAWNmSGJ0VrIORMdqGMcawMxFirE2I+lo3gGB7FCgdKxVqpQLHEDkC1K4XjboYDQJxAwMpBbciXv0Lxb0q5kCUM4xGvikgylIBQJQkMwCKTMmAFJeRmS9WOjQUgPN04bBYC9HsaSWAelxOoHa11DDRG1i4QsbSvRw2tC02QhNYgL1KF06JSRCyjOkOMommoWAAB9lksGALSLxtiMlCguBEQR2VEJERMIY-2Jzsl43nkTcpPZEoawGTRC43RUZ6xYIpf0-YuhbLuJNVgMA6qlAALIFGkBgf5EBKgYChQ83gNz+QtNGJkoFIKwVQCUJC6Fnp1BwpZC0nMfJJlotfldOqqypbfJaUobgpRk7+mKEbdZrZk4sGpu6LFvinmOFRmlAY-oABU3jcZnNbC4q5rA0qVDZe03gwAaC0mJeC-01N8X8o1qKgmTieVLGJdSPA1pNkVNxTskEcBHByGASCjY3yYUYAYSDRy0hJU+BMDQOlDKmk6hacAJQJhsDytKFS2l3zmQ0BKMUUoCwWAAH47g7Ouv+CExBKg+pYNgf0ktspKDRHERNybfU4uZE9ClOyKjiBLGkMg08VQhLAAGRSUAABsIgSYUkicMnZLoADqxidqKWLVm0txASxWsNaXam4diC2HAiwYWcyFlkAVprbWusijZBLCVQomluafguNlGpEB-SvCKL9XS1o50at0nah1krXUlHda2O5zLXmRrJaGo2pQbWcqRB8lwA5g0-PxKwb1vr-UsEDa6-9maMAmrNRAC1SIR09m2VmiIhA82pppMct5LABXAqRBgYBkcC1GqzcwitVadpXADHAAAHNSfQxE21IdjaR1miH+RFu1AuQ1ZdgHYCRLU28DKtqSzULI1ReVKBwEkTOmFCsqqzo1fOhWTl6jOF4C6vkNVmKe2qPZFR-d0ImGGPnWKR4GrbQvgYNyb8cHmLALHVAPpTjdCdoZ14lgYCez4wJ+EYBKFudoYYDRMYpk9NIGOa83Q4CIBhX8OpbCcVhYwBFqGUXnCIHPcHeL4mbmey2q-BlPnB4QH4XcYsGsqrHrqJA2zcAVTXVDHAeNKoTXREnT+7Q1tlSexyBw96DBwncxnJkt0NAihFFwvhDeWFdIzt4FAf82J0vqA2ArSKeUCie0cvaMY0RuBi1DOKfgO9hbJc-FUfoKm9v22K6QLxZdhYbhHAWKGnYywGFnGU+TVCVR3cHHQ6qE5IjoNMKgbB9XPZXEETtiB9smutXCQBPdpBNQdUUdTCE4pBV8G5jAtRKpk6sFLWvY79tmHpX4Amf0wkc5GDCiESnntxMQKznT6+cC1UXNnq4n+n4So-gS7YBpoJiD-n6L3Ygnsvg-GsjeC4jB+AwFDFXUgkilrSHEOwQmbmzpfhBJiAwcODcprGlAjHlDMJyEmOrE+Z82bNy1tqKpKO+QjeuFUWEjThm-NaeyzpN0ekzKuHFspFLfd82JjjnJLho6G+Et0OUNAjwHMu+HwDFU6jqxpVrccR4AAaxLI9omMmQJV+dspGJJNIdP71Q3Ivw1rgwlQxCORw-c9lJfnnIh5Zsb5ny+R4dBYio5LAh9grkFKr0XeuU96li6vvXHndHVd-nLrAA5CUagKia2etac7fS3vA6nCN+L7vPeL57Odxb8RVPRYJDi7j2MLmSn0CDf85A8FQWfEYMcxZ4tqAb5b7qBl5Yyey3DihCy3i-S2B8iyKQKAEeDMx1AnwlQk6wAWTBRNTOYdJvxNYC7cA7x1AUCeyxD-IuaQIuSgTwL2QkD0AcLEKmDkCa7EBkCrQlRui+LBiGAG4r5fj5iNgsCRwKJjo8DRB9yIHMAnbY7wHbqFDMBQoNiUIVi6BqacL8DCziRHY-ZWRqB7L86ex4H87fiEHY5QyCQihqRw7K7tA0DUGtLJ5ToUJaEyC3jSRuFyQqhUHyTagXCsDwEVoRBR4cBAipIv76Bv4f5kBf4VBSbnRXCNb86Tp+YmC753oawBHyFR7n676X7MgZwwExIRHv5HgxE-7xFgCJFwBNTxZpH0re63LBSVCZFBFhqlAhHRA-r2hfI+4Z5KGlA5GwjfIH5FIuHSDxbADj7grNE1aBHMD3QGAS5j4ooj4tHzFASLH0jDGB5+I37LZqEP7fJrHBFtDRBeKcbP4+JFGRGlHf5xGFhVEta1Fe71EeosiPrHEsAACE4abApxnWHgm+-WF+5xeWFuMoKuVglEC26mJgBWQmLA-2ksB+ze-oDCwYAUt4QUwU0m5m7cIhLK1MUEEAlc+ce23AVwN8JB-mEw9W9mEJYYV0LE1EU0-mdUO8QWsI6Oti4RNxn+dxqshY+gYI44CotRbqDR-IKJ3Il0lanEksVw2+Lgt4agAAjl6BQKUo9I-mCaIQydJJINCSySYP9oVhZpLFbH4g2A0rUjvKaZMIYDwIwI+EzJ7DZOocGAkbwI4IgPcAaRQmFkBFEdyVdDsalpUd6b6ZCV5vgBrDAN6RKW8SGk0fGTrHKdWr8VcGLHwOMWUpKQKHYpWvJOFC1JRmAOJBejkBoH0BgA2lsNYq2BdhCHQHAEPJKoma2DyVcf4iWXnDWkxjqEuG8gsEsN8k-oWrqULohk-qPKkM0K0O0I0vnJ9q1AuGAQdBuXkD4Pjv2ZuRAH4s6HEPeORNHkucJGEOiJLGCH9JEH5E-vtHtNGMIB2HwPwBkBaC6JUGhEkBgNcPIN2uhEmD2A+TcEqLTKeS6ALEEbrGkHSRuC6DpLuK3FIvQqcXZA6MxB1JuQdNGPyD4OoJIKUJtGkNaNiBoDtNuY3NaDCjtMtGcH4b4mUScLNgxRgAAGLtYFAbCDCFA9BTaECQjQiwhnpKYXq0UsVrQYBMV0WrSuAYCRzkDcUYC8UTB4QCVQgwgly4rvbTifZIpKgSVyUKVVB7aTo+DDA5CCUwgmDzltAdAPLFDr4BQ8V7CqX4RWXCU9hjHiUrSsXSWGW+LGVKUqX8UeU1jPnAjkXRwiRfzvlZBxBflzQ-l-nYAAVJBAX8ggXWhpCwAqiqbrEXysDCxyafDMzhCTglRizEAFDozfiXx5yVDCwcBcBDA+jOm3zKXEA-gUAP7CxaUhqAYZiYHBhbTCLr5lDf6vxpR2YLDUikR0zoQ+AggxXYBSSza7ghnMhZW4Usj4Xng7SMDbX8gu4nTLlSiXRhb3RsxPT5nwq+5Lw7S-T-RHhAwSigzgxHhjjZJDLManI9qlCPyQYXKuI7Rkz-plywXwLY6IJORw50EQwBZxWbhwDcx7XhgG58JA6-YsD46O6thKL2Q7ws6ZwXzs4E52RuYU7ohELQykkk5ILIiJVmTMZlwfyMD+iQRU4XIioXL+L+xZJXH83uJgCWIDkFm81FkOJioC24wg3C2i0NnMbRKxINgJKAhJLZLEa2L3UZIy1Iy5L5LKBFIlI-WtgnX7pTl77MaiG3DCzRz8bqAKwyVOkukdJ1xFAGS+gABqjhfkAh6UbwFUnFZA6Mm1BZvupNAe3SvSRSoeWtuKvuNF7RcAqiHF1VIdik1w7V2AlQpN0G9VxgdVIg0GDtwiOcF2Jged3VcAeClAs+LKLAcw8dyGuyW+qeo+Cw5ygtxiXdstYqzdnwTRn6ddLybyXRf6nZZQ744KO0ClJkZw38V0RKpQt4c9cgC9-6lSVUhIidw1MKz0g99y+sJKB6J9O0bofkj6boLADKiK-oiK59d5k9eK4QBKS9mSaUM9ZKvQm9LG0Gpq5qlqA9NqV6TkkqboC+6RSZNolKO0zKrKw93exKvK7ef11ev92tGe1K0elyYlEq7oCqcg5eKq7ehIwN0tWq-oaU1IGDnwbRdE0af9LWuaKaaaLAGaHaOaSarDA9FxvYUGg65aktZZAYJM+gcwpYpSv9UGXa-1UsGANDz9JamEQ6ro8d45AoyW4Zd+GWoeNl6c8d4m7GLIGjzIs5Ogtli5l0Z0j03yR1u1hA5FRFMC1F-upQMlrF9tPVGwylrloVGlnli4y4kAuV1AapZgagEMviGSx4+4htVAyAMgtMVs6035UYzVOA84C4tIQAA" }
@render_widget
def spark():
    return Sparkline(values=data)  # a custom anywidget

@render.code
def clicked():
    return spark.read("clicked_index")
```

[Linking widgets](https://shinywidgets.org/guide/linked-views/) has more patterns like these.

## Many improvements

Besides the new decorators and accessors, 1.0 fixes a lot of long-standing rough edges.
Most of these fixes help every widget, including ones without a dedicated decorator.

### Widgets that render right

- **More nested widgets render.** Some widgets nested inside other widgets, like a plotly chart in an ipyleaflet popup, didn't render at all, and others, like leafmap legends, rendered while logging errors.
  A newer version of the JavaScript that renders Jupyter widgets fixes both, along with widgets built on [ipyreact](https://github.com/widgetti/ipyreact) and icon fonts like FontAwesome.
- **Widgets fit your layout.** They fill their container in filling layouts (e.g., a card), respect an explicit `output_widget(height=...)`, and keep any size you set on the widget itself.
  That also fixes cases where a plot collapsed to a sliver or ignored the height you gave it.
  Some widgets, like ipydatagrid and bqplot, follow the app's dark mode too.
  [Layout & theming](https://shinywidgets.org/guide/layout-and-theming/) has the details.
- **Fewer silent failures.** A widget that breaks after its render function returns now shows an error instead of a blank output, and exceptions in handlers like `on_click()` reach the server log.
  Widget methods called before the output finishes rendering, like k3d's `start_auto_play()`, are no longer dropped.

### Apps with many visitors

Jupyter widgets were designed for notebooks, which usually means one person with one kernel on their own machine.
With Shiny, one Python process can serve many visitors at once, user sessions come and go, and the app may run for weeks.

- **Each visitor gets their own state.** `@render_matplotlib`, for example, keeps pyplot's global state separate per session.
  Returning a widget that belongs to another session now raises a clear error, and [`session_lifetime()` and `shared_lifetime()`](https://shinywidgets.org/guide/updating-in-place/#lifetimes) let you cache or share a widget when you mean to.
- **Memory is freed sooner.** Re-rendering, hiding, or removing an output could leave the old widget, and the data it held, in memory until the session ended.
  Those cases are fixed on both the server and in the browser, so widgets are freed as soon as they're replaced or removed.
- **One oversized message no longer disconnects a visitor.** It's dropped with a notification instead.
- **Widgets that assumed a local machine work on a server.** localtileserver raster layers load on Posit Connect and shinyapps.io with no extra code, and widgets that run SQL from the browser (quak, Mosaic, Embedding Atlas) are blocked from reading the server's files by default.
  [Deployment](https://shinywidgets.org/guide/deployment/) covers the rest.

### Other improvements

- **Clearer errors for things that aren't widgets.** Returning something that can't be rendered as a widget, like a string, now gets a clearer error message.
- **Plotly config options.** `@render_plotly` now accepts a Dash-style `(fig, config)` return value, for [Plotly.js config options](https://plotly.com/javascript/configuration-options/) like hiding the toolbar with `{"displayModeBar": False}`.
- **Bokeh assets load automatically**, including those for [extension models](https://docs.bokeh.org/en/latest/docs/user_guide/advanced/extensions.html) and in apps mounted under a URL prefix, so you no longer need `bokeh_dependency()` in your UI.
- **Updates from background threads arrive right away.** With shiny 1.9, widget updates made from a background thread (e.g., nglview's, or your own `threading.Thread`) reach the browser right away instead of waiting for the visitor's next input.

The [changelog](https://shinywidgets.org/changelog.html) has the full list.

## Upgrading

Most apps should upgrade without changes.
shinywidgets 1.0 requires shiny 1.9 and ipywidgets 8.1, plus plotly 5.12 if you use plotly.
The one change most likely to affect an existing app is that `@render_plotly` no longer sends plotly's own click, hover, and selection events to Python unless the app uses them.
If a plotly callback registered outside the render function stops firing, turn them back on with `shinywidgets.config(native_events=True)`.
The [changelog](https://shinywidgets.org/changelog.html) lists every breaking change and deprecation.

## Thanks, and what's next

In a lot of ways, shinywidgets 1.0 is a celebration of other people's work, from the 40+ libraries above to projects like [anywidget](https://anywidget.dev) that make new widgets easy to write.
Thank you to everyone who built them, and especially to the maintainers who welcomed fixes and reports from upstream: [@manzt](https://github.com/manzt) (anywidget), [@giswqs](https://github.com/giswqs) (GeoLibre), [@koaning](https://github.com/koaning) (drawdata), [@texodus](https://github.com/texodus) (Perspective), [@philippjfr](https://github.com/philippjfr) (Panel), and [@juba](https://github.com/juba) (pyobsplot).

If a library you rely on doesn't have its own decorator yet, you can help!
The repo includes an [agent skill for adding integrations](https://github.com/posit-dev/py-shinywidgets/tree/main/.agents/skills/adding-shinywidgets-integrations) that takes a coding agent from "does this widget even work?" to a decorator, sizing, accessors, and a guide, checking each step in a real browser.
Each new integration can surface another failure mode in the logic every widget shares, so Pull Requests are very welcome, and so is an [Issue](https://github.com/posit-dev/py-shinywidgets/issues) that just says what didn't work.

So go bring your Jupyter widgets to Shiny, and if you build something neat, I'd love to see it!
You can find me on socials via my [profile page](../../people/carson-sievert/).
