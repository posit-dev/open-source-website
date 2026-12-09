---
title: "Carson Sievert"
image: "profile.jpg"
role: "Principal Software Engineer"
affiliation: "Posit, PBC"
social:
  bluesky: "cpsievert.bsky.social"
  github: "cpsievert"
  linkedin: "carsonsievert"
  mastodon: "https://fosstodon.org/@cpsievert"
  orcid: "0000-0002-4958-2844"
  website: "https://cpsievert.me/"
  youtube: ""
software:
  - chatlas
  - querychat
  - shinychat
  - bslib
  - shiny-r
  - shiny-python
  - py-shinywidgets
  - thematic
  - htmltools
  - sass
---

I work on Shiny at Posit, mostly on the UI side for both R and Python. I maintain [`bslib`]({{< ref "software/bslib" >}}), which handles theming and layout (cards, sidebars, value boxes, and so on), along with lower-level pieces like [`htmltools`]({{< ref "software/htmltools" >}}) and [`sass`]({{< ref "software/sass" >}}). I also wrote [`thematic`]({{< ref "software/thematic" >}}), so plots pick up your app's colors and fonts, and [`shinywidgets`]({{< ref "software/py-shinywidgets" >}}), for using Jupyter widgets in [Shiny for Python]({{< ref "software/shiny-python" >}}).

Lately I've been bringing LLMs into Shiny. I work on [`shinychat`]({{< ref "software/shinychat" >}}) and [`querychat`]({{< ref "software/querychat" >}}), for adding chat to Shiny apps and asking questions of your data in plain language. I also wrote [`chatlas`]({{< ref "software/chatlas" >}}), a Python package for talking to LLMs, which is the recommended backend for both.

Before Posit, I did a PhD in Statistics at Iowa State and maintained the [`plotly`](https://plotly-r.com) R package.
