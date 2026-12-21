---
date: '2026-12-13'
description: "You build a modeling assistant in R by wrapping a TabPFN fit-and-predict workflow in one function, registering it as a tool with ellmer, and handing it to a local LLM (Gemma 4 running in Ollama), so your data never leaves your machine.\n\nIn this Data Science Lab session, Frank Hull shows how to build a local modeling assistant with ellmer and a local model served by Ollama. Hosted by Libby Heeren and Isabella Velásquez of Posit, with Max Kuhn joining as a subject-matter expert. Questions came live from the Discord and Zoom chat.\n\nThe Data Science Lab is a live weekly call. Register at pos.it/dslab! Discord invites go out each week on lives calls. We'd love to have you! It's is an open, messy space for learning and asking questions. Think of it like pair coding with a friend or two. Learn something new, and share what you know to help others grow.\n\nOriginally recorded November 3, 2026.\n\nResources\n\n- Positron (IDE that Frank is using): https://positron.posit.co/\n- Positron view/data explorer: https://positron.posit.co/data-explorer.html\n- Frank's repo: https://github.com/frankiethull/tablab\n- Frank's meme: https://bsky.app/profile/frankiethull.bsky.social/post/3mvhcm4ri6k2l\n- ellmer: https://ellmer.tidyverse.org/\n- Tool calling in ellmer: https://ellmer.tidyverse.org/articles/tool-calling.html\n- yardstick: https://yardstick.tidymodels.org/\n- TabFM: https://research.google/blog/introducing-tabfm-a-zero-shot-foundation-model-for-tabular-data/\n- Torch for R: https://torch.mlverse.org/\n- TabPFN cookbook from Prior Labs: https://docs.priorlabs.ai/cookbook\n- Synthetic training: https://topepo.github.io/2026-posit-lightning/#/simulated-random-data\n- Mistral time series foundation models: https://mistral.ai/news/timestral/\n- Chronos (also wrapped in brulee): https://www.amazon.science/blog/introducing-chronos-2-from-univariate-to-universal-forecasting\n- Causal inference seminar talk on imputation foundation models: https://youtu.be/JGv3tfwV03I?si=P7mW0SGvexfYCn8N\n- matrixformer paper: https://arxiv.org/abs/2610.06751\n- ellmer providers: https://ellmer.tidyverse.org/#providers \n- Setting up local llms in R (ellmer) or Python (chatlas): https://posit.co/blog/setting-up-local-llms-for-r-and-python\n- dataskyence feed: https://bsky.app/profile/handle.invalid/feed/aaaliuvkd5zls\n- Statsky feed https://bsky.app/profile/steveharoz.com/feed/aaaizix3x5clu\n- rstats feed https://bsky.app/profile/andrew.heiss.phd/feed/aaaeckvqc3gzg\n\nTimestamps\n\n0:00 Welcome and housekeeping\n4:04 Overview: a modeling assistant with a local LLM\n7:26 What is TabPFN?\n11:25 Prior-data fitted networks explained\n16:00 Synthetic training data and time series\n21:01 Train/test split and TabPFN fit and predict\n25:41 Chatting with Gemma 4 through ellmer and Ollama\n27:19 Wrapping predictions in one forward-pass function\n30:25 Registering the function as an ellmer tool\n34:30 Checking predictions with RMSE\n36:40 Generating a Quarto validation report\n40:43 Reviewing the generated report\n45:30 Licensing: TabPFN, TabICL, and other tabular models\n49:38 TabPFN in R: reticulate vs. brulee\n53:44 Hardware requirements\n55:48 Wrap-up and what's next\n\nTools covered: ellmer, Ollama, Gemma 4, TabPFN, TabICL, brulee, torch, reticulate, rsample, dplyr, yardstick, Quarto, Positron, Hugging Face\n\nLearn more about Posit open source: https://opensource.posit.co/"
image: thumbnail.jpg
people:
- Isabella Velásquez
- Max Kuhn
resource_type: video
resources: []
software:
- chatlas
- dplyr
- ellmer
- positron
- quarto
- reticulate
- rsample
- tabpfn
- tidymodels
- tidyverse
- tidyverse.org
- torch
- yardstick
tags: []
title: How do you build a local LLM modeling assistant in R? ellmer, Ollama, and TabPFN | Frank Hull

external:  # updated automatically, do not edit
  channel: Posit PBC
  comment_count: 1
  date: '2026-12-13T15:00:37Z'
  definition: hd
  description: "You build a modeling assistant in R by wrapping a TabPFN fit-and-predict workflow in one function, registering it as a tool with ellmer, and handing it to a local LLM (Gemma 4 running in Ollama), so your data never leaves your machine.\n\nIn this Data Science Lab session, Frank Hull shows how to build a local modeling assistant with ellmer and a local model served by Ollama. Hosted by Libby Heeren and Isabella Velásquez of Posit, with Max Kuhn joining as a subject-matter expert. Questions came live from the Discord and Zoom chat.\n\nThe Data Science Lab is a live weekly call. Register at pos.it/dslab! Discord invites go out each week on lives calls. We'd love to have you! It's is an open, messy space for learning and asking questions. Think of it like pair coding with a friend or two. Learn something new, and share what you know to help others grow.\n\nOriginally recorded November 3, 2026.\n\nResources\n\n- Positron (IDE that Frank is using): https://positron.posit.co/\n- Positron view/data explorer: https://positron.posit.co/data-explorer.html\n- Frank's repo: https://github.com/frankiethull/tablab\n- Frank's meme: https://bsky.app/profile/frankiethull.bsky.social/post/3mvhcm4ri6k2l\n- ellmer: https://ellmer.tidyverse.org/\n- Tool calling in ellmer: https://ellmer.tidyverse.org/articles/tool-calling.html\n- yardstick: https://yardstick.tidymodels.org/\n- TabFM: https://research.google/blog/introducing-tabfm-a-zero-shot-foundation-model-for-tabular-data/\n- Torch for R: https://torch.mlverse.org/\n- TabPFN cookbook from Prior Labs: https://docs.priorlabs.ai/cookbook\n- Synthetic training: https://topepo.github.io/2026-posit-lightning/#/simulated-random-data\n- Mistral time series foundation models: https://mistral.ai/news/timestral/\n- Chronos (also wrapped in brulee): https://www.amazon.science/blog/introducing-chronos-2-from-univariate-to-universal-forecasting\n- Causal inference seminar talk on imputation foundation models: https://youtu.be/JGv3tfwV03I?si=P7mW0SGvexfYCn8N\n- matrixformer paper: https://arxiv.org/abs/2610.06751\n- ellmer providers: https://ellmer.tidyverse.org/#providers \n- Setting up local llms in R (ellmer) or Python (chatlas): https://posit.co/blog/setting-up-local-llms-for-r-and-python\n- dataskyence feed: https://bsky.app/profile/handle.invalid/feed/aaaliuvkd5zls\n- Statsky feed https://bsky.app/profile/steveharoz.com/feed/aaaizix3x5clu\n- rstats feed https://bsky.app/profile/andrew.heiss.phd/feed/aaaeckvqc3gzg\n\nTimestamps\n\n0:00 Welcome and housekeeping\n4:04 Overview: a modeling assistant with a local LLM\n7:26 What is TabPFN?\n11:25 Prior-data fitted networks explained\n16:00 Synthetic training data and time series\n21:01 Train/test split and TabPFN fit and predict\n25:41 Chatting with Gemma 4 through ellmer and Ollama\n27:19 Wrapping predictions in one forward-pass function\n30:25 Registering the function as an ellmer tool\n34:30 Checking predictions with RMSE\n36:40 Generating a Quarto validation report\n40:43 Reviewing the generated report\n45:30 Licensing: TabPFN, TabICL, and other tabular models\n49:38 TabPFN in R: reticulate vs. brulee\n53:44 Hardware requirements\n55:48 Wrap-up and what's next\n\nTools covered: ellmer, Ollama, Gemma 4, TabPFN, TabICL, brulee, torch, reticulate, rsample, dplyr, yardstick, Quarto, Positron, Hugging Face\n\nLearn more about Posit open source: https://opensource.posit.co/"
  duration: 3492
  has_captions: true
  language: en
  last_updated: '2026-12-21T05:08:53.797436+00:00'
  like_count: 41
  people:
  - Isabella Velásquez
  - Max Kuhn
  playlist: ''
  software:
  - chatlas
  - dplyr
  - ellmer
  - positron
  - quarto
  - reticulate
  - rsample
  - tabpfn
  - tidymodels
  - tidyverse
  - tidyverse.org
  - torch
  - yardstick
  tags: []
  thumbnail: https://i.ytimg.com/vi/nsPehIvQykc/maxresdefault.jpg
  title: How do you build a local LLM modeling assistant in R? ellmer, Ollama, and TabPFN | Frank Hull
  url: https://www.youtube.com/watch?v=nsPehIvQykc
  view_count: 3238
---

