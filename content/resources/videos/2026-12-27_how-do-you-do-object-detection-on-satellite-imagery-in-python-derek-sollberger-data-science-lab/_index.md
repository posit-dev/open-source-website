---
date: '2026-12-27'
description: "You can detect objects like baseball diamonds, bridges, storage tanks, and ships in satellite imagery by searching STAC catalogs for satellite data, tiling the images, fine-tuning a ResNet neural network, and running the trained model in Python with the geoai package.\n\nIn this Posit Data Science Lab session, Derek Sollberger, who teaches data science at Princeton University, walks through a side project built from Qiusheng Wu's book \"GeoAI with Python.\" Isabella Velasquez hosts, with Kristen Bott from Posit's education team.\n\nThe Data Science Lab is a live weekly call. Register at pos.it/dslab! Discord invites go out each week on lives calls. We'd love to have you! It's is an open, messy space for learning and asking questions. Think of it like pair coding with a friend or two. Learn something new, and share what you know to help others grow.\n\nOriginally recorded on November 10, 2026.\n\nTimestamps:\n\n0:00 Welcome and how the Data Science Lab works\n4:47 Meet Derek Sollberger\n6:04 What is geospatial AI?\n7:19 The project: Geo AI with Python\n9:30 Isolated Conda environments \n2:36 Working in a Positron notebook\n16:17 Searching satellite data with STAC catalogs\n18:53 Bounding boxes\n22:23 Satellite bands and raster bricks\n26:06 Building footprints (vector data) from Overture\n29:59 Tiling images for a neural network\n32:14 Sending computation to Modal\n41:39 Object detection with a 10-class model\n43:57 Running inference\n44:41 Using a model from Hugging Face\n49:01 Geospatial AI for good: forecasting and disaster response\n49:45 Live demo: detecting objects in Vancouver, BC\n54:50 Next week: Quarto manuscripts\n\nResources:\n\n- Derek's website: https://dsollbergerquarto.netlify.app/\n- Derek’s blog post: https://dsollbergerquarto.netlify.app/posts/geoai_intro/geoai_intro\n- 30 Day Map Challenge: https://30daymapchallenge.com/\n- Qiusheng Wu: https://gishub.org/\n- Qiusheng Wu's YouTube channel: https://www.youtube.com/@giswqs\n- GeoAI with Python book (free online): https://book.opengeoai.org/\n- Another good geo website with good courses: https://spatialthoughts.com/\n- geocomp: https://r.geocompx.org/\n- Coordinates: https://opengeocode.com/\n- Modal: https://modal.com/docs/guide\n- Tuple: https://www.w3schools.com/python/python_tuples.asp\n- uv: https://docs.astral.sh/uv/ \n- Hugging Face: https://huggingface.co/\n- resnet-50: https://huggingface.co/microsoft/resnet-50 \n- Actual model Derek accessed in his code, which is a newer version of resnet-50: “fasterrcnn_resnet50_fpn_v2”\n- Blog post: https://dsollbergerquarto.netlify.app/posts/geoai_intro/geoai_intro\n\nTools covered: Python, Conda, Positron, leafmap, geoai, PyTorch, TorchVision, STAC, Overture, Modal, uv, ResNet, Hugging Face, Quarto, Discord\n\nLearn more about Posit's open source tools: https://opensource.posit.co/"
image: thumbnail.jpg
people: []
resource_type: video
resources: []
software:
- positron
- quarto
- torchvision
tags: []
title: How do you do object detection on satellite imagery in Python? | Derek Sollberger | Data Science Lab

external:  # updated automatically, do not edit
  channel: Posit PBC
  comment_count: 0
  date: '2026-12-27T15:27:14Z'
  definition: hd
  description: "You can detect objects like baseball diamonds, bridges, storage tanks, and ships in satellite imagery by searching STAC catalogs for satellite data, tiling the images, fine-tuning a ResNet neural network, and running the trained model in Python with the geoai package.\n\nIn this Posit Data Science Lab session, Derek Sollberger, who teaches data science at Princeton University, walks through a side project built from Qiusheng Wu's book \"GeoAI with Python.\" Isabella Velasquez hosts, with Kristen Bott from Posit's education team.\n\nThe Data Science Lab is a live weekly call. Register at pos.it/dslab! Discord invites go out each week on lives calls. We'd love to have you! It's is an open, messy space for learning and asking questions. Think of it like pair coding with a friend or two. Learn something new, and share what you know to help others grow.\n\nOriginally recorded on November 10, 2026.\n\nTimestamps:\n\n0:00 Welcome and how the Data Science Lab works\n4:47 Meet Derek Sollberger\n6:04 What is geospatial AI?\n7:19 The project: Geo AI with Python\n9:30 Isolated Conda environments \n2:36 Working in a Positron notebook\n16:17 Searching satellite data with STAC catalogs\n18:53 Bounding boxes\n22:23 Satellite bands and raster bricks\n26:06 Building footprints (vector data) from Overture\n29:59 Tiling images for a neural network\n32:14 Sending computation to Modal\n41:39 Object detection with a 10-class model\n43:57 Running inference\n44:41 Using a model from Hugging Face\n49:01 Geospatial AI for good: forecasting and disaster response\n49:45 Live demo: detecting objects in Vancouver, BC\n54:50 Next week: Quarto manuscripts\n\nResources:\n\n- Derek's website: https://dsollbergerquarto.netlify.app/\n- Derek’s blog post: https://dsollbergerquarto.netlify.app/posts/geoai_intro/geoai_intro\n- 30 Day Map Challenge: https://30daymapchallenge.com/\n- Qiusheng Wu: https://gishub.org/\n- Qiusheng Wu's YouTube channel: https://www.youtube.com/@giswqs\n- GeoAI with Python book (free online): https://book.opengeoai.org/\n- Another good geo website with good courses: https://spatialthoughts.com/\n- geocomp: https://r.geocompx.org/\n- Coordinates: https://opengeocode.com/\n- Modal: https://modal.com/docs/guide\n- Tuple: https://www.w3schools.com/python/python_tuples.asp\n- uv: https://docs.astral.sh/uv/ \n- Hugging Face: https://huggingface.co/\n- resnet-50: https://huggingface.co/microsoft/resnet-50 \n- Actual model Derek accessed in his code, which is a newer version of resnet-50: “fasterrcnn_resnet50_fpn_v2”\n- Blog post: https://dsollbergerquarto.netlify.app/posts/geoai_intro/geoai_intro\n\nTools covered: Python, Conda, Positron, leafmap, geoai, PyTorch, TorchVision, STAC, Overture, Modal, uv, ResNet, Hugging Face, Quarto, Discord\n\nLearn more about Posit's open source tools: https://opensource.posit.co/"
  duration: 3325
  has_captions: true
  language: en
  last_updated: '2026-12-29T05:12:15.760757+00:00'
  like_count: 10
  playlist: ''
  software:
  - positron
  - quarto
  - torchvision
  tags: []
  thumbnail: https://i.ytimg.com/vi/IhVZWVDX9kU/maxresdefault.jpg
  title: How do you do object detection on satellite imagery in Python? | Derek Sollberger | Data Science Lab
  url: https://www.youtube.com/watch?v=IhVZWVDX9kU
  view_count: 937
---

