---
date: '2026-11-30'
description: "You test a Shiny app in R by writing testthat unit and snapshot tests for your code, then using shinytest2 to record browser tests that check your app's values and screenshots, so you catch regressions without clicking through the app by hand.\n\nIn this Data Science Lab session, Barret Schloerke from the Shiny team at Posit shows how to test Shiny apps in R, starting with the testthat basics and ending with shinytest2 and reactlog. Hosts Libby and Isabella Velásquez run it as part of \"Testober\", with audience questions throughout.\n\nThe Data Science Lab is a live weekly call. Register at pos.it/dslab! Discord invites go out each week on lives calls. We'd love to have you! It's is an open, messy space for learning and asking questions. Think of it like pair coding with a friend or two. Learn something new, and share what you know to help others grow.\n\nThis episode was originally recorded on October 20, 2026.\n\n0:00 Welcome, Discord, and housekeeping\n1:00 Meet Barret Schloerke and the Shiny team\n5:33 testthat basics\n6:00 expect_equal()\n7:44 waldo and clearer test failures\n10:06 Snapshot testing\n17:28 Snapshot files (CSV, JSON, PNG)\n22:29 Skipping tests and committing snapshots to git\n24:38 The Old Faithful example app\n27:21 Why unit test your app instead of testing by hand\n29:05 shinytest2: record_test() and your first test\n31:37 Rerunning tests with test_app()\n33:49 Reviewing screenshot differences\n34:48 Headless browsers and how shinytest2 runs your app\n39:14 chromote questions, including temp files\n44:04 shinytest2 for packages, Rhino, and Golem\n46:06 Testing non-UI functions (data wrangling and ETL)\n47:42 reactlog: what it shows about your app\n52:29 A larger reactlog example (CRAN Whales)\n55:07 profvis for time and memory\n56:19 What's coming in reactlog\n58:16 Wrap-up and next week's Shiny for Python session\n\nResources mentioned:\n- Shiny: https://shiny.posit.co/\n- Positron (IDE that Barret uses): https://positron.posit.co/\n- Shinytest2: https://rstudio.github.io/shinytest2/\n- Old Faithful example: https://shiny.posit.co/r/gallery/start-simple/faithful/ \n- shinytest2: https://rstudio.github.io/shinytest2/\n- expect_equal:  https://testthat.r-lib.org/reference/equality-expectations.html\n- Mastering Shiny: https://mastering-shiny.org/scaling-testing.html \n- testthat: https://testthat.r-lib.org/reference/equality-expectations.html\n- waldo: https://waldo.r-lib.org/\n- Snapshot testing in testthat: https://testthat.r-lib.org/reference/expect_snapshot.html\n- Third edition page: https://testthat.r-lib.org/articles/third-edition.html\n- Using shinytest2 with R packages: https://rstudio.github.io/shinytest2/articles/use-package.html\n- Rhino by Appsilon: https://appsilon.github.io/rhino/\n- Golem docs: https://thinkr-open.github.io/golem/\n- reactlog: https://rstudio.github.io/reactlog/\n- reactlog video from 2022: https://www.youtube.com/watch?v=slXcW99ftk4\n- profvis: https://profvis.r-lib.org/\n- lobstr: https://lobstr.r-lib.org/\n- chromote: https://rstudio.github.io/chromote/"
image: thumbnail.jpg
people:
- Barret Schloerke
- Isabella Velásquez
- Shiny Team
resource_type: video
resources: []
software:
- chromote
- lobstr
- positron
- profvis
- reactlog
- rstudio
- shiny-python
- shiny-r
- shinytest2
- testthat
- waldo
tags: []
title: How do you test a Shiny App in R? testthat and shinytest2 explained | Barret Schloerke | DS Lab

external:  # updated automatically, do not edit
  channel: Posit PBC
  comment_count: 0
  date: '2026-11-30T14:00:32Z'
  definition: hd
  description: "You test a Shiny app in R by writing testthat unit and snapshot tests for your code, then using shinytest2 to record browser tests that check your app's values and screenshots, so you catch regressions without clicking through the app by hand.\n\nIn this Data Science Lab session, Barret Schloerke from the Shiny team at Posit shows how to test Shiny apps in R, starting with the testthat basics and ending with shinytest2 and reactlog. Hosts Libby and Isabella Velásquez run it as part of \"Testober\", with audience questions throughout.\n\nThe Data Science Lab is a live weekly call. Register at pos.it/dslab! Discord invites go out each week on lives calls. We'd love to have you! It's is an open, messy space for learning and asking questions. Think of it like pair coding with a friend or two. Learn something new, and share what you know to help others grow.\n\nThis episode was originally recorded on October 20, 2026.\n\n0:00 Welcome, Discord, and housekeeping\n1:00 Meet Barret Schloerke and the Shiny team\n5:33 testthat basics\n6:00 expect_equal()\n7:44 waldo and clearer test failures\n10:06 Snapshot testing\n17:28 Snapshot files (CSV, JSON, PNG)\n22:29 Skipping tests and committing snapshots to git\n24:38 The Old Faithful example app\n27:21 Why unit test your app instead of testing by hand\n29:05 shinytest2: record_test() and your first test\n31:37 Rerunning tests with test_app()\n33:49 Reviewing screenshot differences\n34:48 Headless browsers and how shinytest2 runs your app\n39:14 chromote questions, including temp files\n44:04 shinytest2 for packages, Rhino, and Golem\n46:06 Testing non-UI functions (data wrangling and ETL)\n47:42 reactlog: what it shows about your app\n52:29 A larger reactlog example (CRAN Whales)\n55:07 profvis for time and memory\n56:19 What's coming in reactlog\n58:16 Wrap-up and next week's Shiny for Python session\n\nResources mentioned:\n- Shiny: https://shiny.posit.co/\n- Positron (IDE that Barret uses): https://positron.posit.co/\n- Shinytest2: https://rstudio.github.io/shinytest2/\n- Old Faithful example: https://shiny.posit.co/r/gallery/start-simple/faithful/ \n- shinytest2: https://rstudio.github.io/shinytest2/\n- expect_equal:  https://testthat.r-lib.org/reference/equality-expectations.html\n- Mastering Shiny: https://mastering-shiny.org/scaling-testing.html \n- testthat: https://testthat.r-lib.org/reference/equality-expectations.html\n- waldo: https://waldo.r-lib.org/\n- Snapshot testing in testthat: https://testthat.r-lib.org/reference/expect_snapshot.html\n- Third edition page: https://testthat.r-lib.org/articles/third-edition.html\n- Using shinytest2 with R packages: https://rstudio.github.io/shinytest2/articles/use-package.html\n- Rhino by Appsilon: https://appsilon.github.io/rhino/\n- Golem docs: https://thinkr-open.github.io/golem/\n- reactlog: https://rstudio.github.io/reactlog/\n- reactlog video from 2022: https://www.youtube.com/watch?v=slXcW99ftk4\n- profvis: https://profvis.r-lib.org/\n- lobstr: https://lobstr.r-lib.org/\n- chromote: https://rstudio.github.io/chromote/"
  duration: 3566
  has_captions: true
  language: en
  last_updated: '2026-12-02T05:12:47.704049+00:00'
  like_count: 7
  people:
  - Barret Schloerke
  - Isabella Velásquez
  - Shiny Team
  playlist: ''
  software:
  - chromote
  - lobstr
  - positron
  - profvis
  - reactlog
  - rstudio
  - shiny-python
  - shiny-r
  - shinytest2
  - testthat
  - waldo
  tags: []
  thumbnail: https://i.ytimg.com/vi/o84JsRaphMs/maxresdefault.jpg
  title: How do you test a Shiny App in R? testthat and shinytest2 explained | Barret Schloerke | DS Lab
  url: https://www.youtube.com/watch?v=o84JsRaphMs
  view_count: 659
---

