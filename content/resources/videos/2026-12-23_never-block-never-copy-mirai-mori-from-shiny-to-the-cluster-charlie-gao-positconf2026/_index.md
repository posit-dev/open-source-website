---
date: '2026-12-23'
description: "Never Block, Never Copy: mirai + mori from Shiny to the Cluster\n\n\U0001F4AC Speaker(s): Charlie Gao, Posit\n\n\U0001F4DD Abstract: \n\nMost parallel R is batch-and-wait: send off your tasks, wait for the slowest — and you're locked out while it runs. In a Shiny app, every user freezes. There's a quieter cost: eight workers each need their own copy of your data, so a 200 MB data frame becomes 1.6 GB to serialize, move, and hold in RAM. Your laptop habits die at deployment.\n\nThis talk shows you how to fix both problems with two CRAN packages, mirai and mori, building a production-ready memory model for event-loop applications. mirai keeps the event loop moving: it processes results as they arrive instead of blocking, and it's first-class in Shiny. When many users show up at once, mirai can put a hard cap on how much data waits in the queue. When that limit is reached, it hands back control to your app rather than freezing every session. mori, on the other hand, removes the pressure at source: put a dataset into shared memory once and every worker maps the same pages, so 200 MB per worker collapses to a 200-byte reference, with no changes to your downstream code.\n\nThe same app runs anywhere you have compute. A new HTTP launcher makes the cloud, Kubernetes, and Posit Workbench as easy to reach as your own servers over SSH or an HPC cluster through its scheduler, and moving between them takes a single line of configuration. \n\nScale further. Scale safely. Never block, never copy — from your Shiny app to your cluster. \n\nTimestamps:\n\n0:00 Introduction\n1:27 Shiny, event loops and async with mirai\n4:01 Scaling safely with dispatcher\n7:31 Bounded queue and trimirai\n9:27 Shared memory with mori\n11:47 Deploy everywhere and launchers\n15:28 Q&A\n\n\U0001F4C1 Materials: https://github.com/shikokuchuo/posit2026\n\nposit::conf(2026) \n\nKeywords: #Shiny #mirai #Rstats #Kubernetes #PositWorkbench \n\nSubscribe to posit::conf updates: https://posit.co/about/subscription-management \n\nDescription for search: Make Shiny apps responsive and scalable with the mirai and mori R packages. Charlie Gao (Posit) shows how mirai runs non-blocking async tasks in Shiny with a bounded queue, how mori shares one dataset across workers in memory instead of copying it, and how the same app runs on clusters, Kubernetes and Posit Workbench with one line of configuration."
image: thumbnail.jpg
people:
- Charlie Gao
resource_type: video
resources: []
software:
- mirai
- mori
- shiny-r
tags: []
title: 'Never Block, Never Copy: mirai + mori from Shiny to the Cluster | Charlie Gao | posit::conf(2026)'

external:  # updated automatically, do not edit
  channel: Posit PBC
  comment_count: 0
  date: '2026-12-23T14:00:20Z'
  definition: hd
  description: "Never Block, Never Copy: mirai + mori from Shiny to the Cluster\n\n\U0001F4AC Speaker(s): Charlie Gao, Posit\n\n\U0001F4DD Abstract: \n\nMost parallel R is batch-and-wait: send off your tasks, wait for the slowest — and you're locked out while it runs. In a Shiny app, every user freezes. There's a quieter cost: eight workers each need their own copy of your data, so a 200 MB data frame becomes 1.6 GB to serialize, move, and hold in RAM. Your laptop habits die at deployment.\n\nThis talk shows you how to fix both problems with two CRAN packages, mirai and mori, building a production-ready memory model for event-loop applications. mirai keeps the event loop moving: it processes results as they arrive instead of blocking, and it's first-class in Shiny. When many users show up at once, mirai can put a hard cap on how much data waits in the queue. When that limit is reached, it hands back control to your app rather than freezing every session. mori, on the other hand, removes the pressure at source: put a dataset into shared memory once and every worker maps the same pages, so 200 MB per worker collapses to a 200-byte reference, with no changes to your downstream code.\n\nThe same app runs anywhere you have compute. A new HTTP launcher makes the cloud, Kubernetes, and Posit Workbench as easy to reach as your own servers over SSH or an HPC cluster through its scheduler, and moving between them takes a single line of configuration. \n\nScale further. Scale safely. Never block, never copy — from your Shiny app to your cluster. \n\nTimestamps:\n\n0:00 Introduction\n1:27 Shiny, event loops and async with mirai\n4:01 Scaling safely with dispatcher\n7:31 Bounded queue and trimirai\n9:27 Shared memory with mori\n11:47 Deploy everywhere and launchers\n15:28 Q&A\n\n\U0001F4C1 Materials: https://github.com/shikokuchuo/posit2026\n\nposit::conf(2026) \n\nKeywords: #Shiny #mirai #Rstats #Kubernetes #PositWorkbench \n\nSubscribe to posit::conf updates: https://posit.co/about/subscription-management \n\nDescription for search: Make Shiny apps responsive and scalable with the mirai and mori R packages. Charlie Gao (Posit) shows how mirai runs non-blocking async tasks in Shiny with a bounded queue, how mori shares one dataset across workers in memory instead of copying it, and how the same app runs on clusters, Kubernetes and Posit Workbench with one line of configuration."
  duration: 1117
  has_captions: true
  language: en
  last_updated: '2026-12-26T05:07:37.427651+00:00'
  like_count: 4
  people:
  - Charlie Gao
  playlist: ''
  software:
  - mirai
  - mori
  - shiny-r
  tags: []
  thumbnail: https://i.ytimg.com/vi/nGHa8MvyL_o/maxresdefault.jpg
  title: 'Never Block, Never Copy: mirai + mori from Shiny to the Cluster | Charlie Gao | posit::conf(2026)'
  url: https://www.youtube.com/watch?v=nGHa8MvyL_o
  view_count: 174
---

