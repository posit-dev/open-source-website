---
title: 'Quarto 1.11.10: security update for quarto preview'
date: 2026-12-21T00:00:00.000Z
people:
  - Christophe Dervieux
description: >
  Quarto 1.11.10 and the Quarto 1.12 pre-release 1.12.4 fix two security issues
  in the server started by quarto preview.
image: thumbnail.png
image-alt: >-
  A padlock on the left, next to the Quarto logo and the version number 1.11.10
  in white, on a steel blue background.
source: quarto
topics:
  - Publishing
software:
  - quarto
languages:
  - R
  - Python
tags:
  - Quarto 1.11
  - Releases
  - Security
hidesubscription: false
---


Quarto 1.11.10 is out. It fixes two security issues in the server that `quarto preview` starts. The same fix is in the Quarto 1.12 pre-release, starting with 1.12.4. We recommend that all users upgrade.

You can get it from the [download page](https://quarto.org/docs/download/index.html) and see the full list of changes in the [release notes](https://quarto.org/docs/download/changelog/1.11/).

## Security update

Posit Security published two advisories for these issues:

- [PSA-2026-0011](https://docs.posit.co/announcements/posts/PSA-2026-0011.html) (CVE-2026-135889): the `quarto preview` server had no authentication on its control endpoints. While a preview was running, a web page that you visited could make Quarto re-render the open document, read the preview's render log, and stop the preview. This affects Quarto 1.11.9 and earlier, and the 1.12 pre-releases.
- [PSA-2026-0021](https://docs.posit.co/announcements/posts/PSA-2026-0021.html) (CVE-2026-152294): when RStudio or Positron previews a Shiny document, Quarto starts a small control service so the IDE can ask it to re-render or stop the preview. Since 1.8.24, this service listened on all network interfaces on port 8000 instead of only on the machine itself. Anyone who could reach that port could read files in the previewed document's folder, stop the preview, and make it re-render. This affects Quarto 1.8.24 through 1.11.9.

Neither issue lets an attacker supply their own code or write files. A security researcher reported the first issue to Posit through coordinated disclosure.

## What you need to do

Upgrade to Quarto 1.11.10, or to the 1.12 pre-release 1.12.4 if you use the pre-releases. For most people this is all: you don't have to change your documents or your settings.

Two cases need a look:

- If you use RStudio 2022.07 or earlier, re-render on save no longer works with `quarto preview`. Preview and stop still work. Current RStudio, Positron and the Quarto VS Code extension are not affected.
- If you start a preview with `--host` set beyond `localhost`, the preview is still unauthenticated, so anyone who can reach it can control it. The `--host` help now says so.

If you preview Shiny for Python documents from an IDE, the control service is again reachable only from your own machine. IDE re-render and stop requests for these documents had stopped working, and they work again.

## Until you can upgrade

- Stop `quarto preview` when you are not using it, and avoid browsing untrusted websites while a preview is running.
- Do not start a preview with `--host 0.0.0.0` unless other machines need to reach it.
- For Shiny documents previewed from an IDE, block inbound connections to port 8000 with your host firewall, and do not preview them on untrusted networks.

## Other changes in 1.11.10

Quarto 1.11.10 also includes two changes backported from Quarto 1.12. They are not related to the security issues above.

- `quarto install tinytex` and `quarto update tinytex` no longer fail with `403 - Forbidden` when many machines share an IP address, such as CI runners or corporate networks ([#15388](https://github.com/quarto-dev/quarto-cli/pull/15388)).
- The macOS installer now refuses macOS older than 12. On macOS 12 and 13, Quarto still installs and runs, and `quarto` warns that Sass compilation needs macOS 14 ([#15486](https://github.com/quarto-dev/quarto-cli/issues/15486)).

Thank you to the researcher who reported the issue, and to the Posit Security team who handled the advisories.
