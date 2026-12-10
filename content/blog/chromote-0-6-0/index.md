---
title: "chromote 0.6.0"
date: 2026-12-11
people:
  - Garrick Aden-Buie
description: >
  chromote 0.6.0 is now on CRAN: more informative errors, a new GitHub Action for installing Chrome in CI, and Chrome for Testing support on Linux ARM64.
image: featured.jpg
image-alt: >
  Aerial view of a container ship loaded with colorful shipping containers,
  moving across deep blue-green water, with a small tugboat alongside.
topics:
  - Interactive Apps
software:
  - chromote
  - shinytest2
languages:
  - R
hidesubscription: false
photo:
  url: https://unsplash.com/photos/aerial-view-of-boat-on-water-1cqIcrWFQBI
  author: Venti Views
---

We're thrilled to announce the release of [chromote](https://rstudio.github.io/chromote/) 0.6.0.

chromote provides an R interface to the [Chrome DevTools Protocol](https://chromedevtools.github.io/devtools-protocol/), letting you drive Chrome, Chromium, Microsoft Edge, and other Chromium-based browsers from R. You can use chromote for web scraping, automated screenshots, testing Shiny apps with [shinytest2](https://rstudio.github.io/shinytest2/), and more.

You can install it from CRAN with:

```r
install.packages("chromote")
```

This is largely a maintenance release, focused on making chromote easier to configure and easier to debug. The highlights:

- New [scoped timeout options](#scoped-timeout-options), `chromote.timeout.command` and `chromote.timeout.connect`
- New [options to control Chrome's sandbox](#more-control-over-chromes-sandbox) and container behavior, `chromote.disable_sandbox`
- [Informative, classed errors](#better-errors) for command and timeout failures
- A new `rstudio/chromote/setup-chromote` [GitHub Action for CI](#a-new-github-action-for-ci)
- Support for [Chrome for Testing on Linux ARM64](#chrome-for-testing-on-linux-arm64-and-other-fixes)

Let's look at each in turn.

## Scoped timeout options

Previously, the `chromote.timeout` option controlled how long chromote waited to connect to Chrome, while the timeout for individual commands was hard-coded to 10 seconds. In 0.6.0, you can set each timeout separately:

```r
options(chromote.timeout.command = 60)
options(chromote.timeout.connect = 30)
```

Both options default to the value of `chromote.timeout`. `chromote.timeout.command` sets the initial `default_timeout` of a new `Chromote` object, and `chromote.timeout.connect` applies to launching and connecting to Chrome.

## More control over Chrome's sandbox

chromote tries to detect when it's running somewhere Chrome needs special setup, such as inside a container or as the root user, and automatically configures Chrome to match. The best-known example is `--no-sandbox`, which chromote automatically adds in those situations. Container detection now covers any OCI-style runtime (Docker, Podman, containerd/Kubernetes, LXC, ...), not just Docker. That matters on modern cgroup v2 hosts, such as Posit Connect Cloud, where Docker-specific markers are invisible.

If chromote gets the detection wrong, you can now override it. Set the new `chromote.disable_sandbox` option (or the `CHROMOTE_DISABLE_SANDBOX` environment variable) to one of:

- `"auto"` (the default): detect automatically
- `"always"`: always disable the sandbox
- `"never"`: never disable the sandbox

Relatedly, on Linux chromote now always adds `--disable-dev-shm-usage`, as Puppeteer and Playwright do. `/dev/shm` is routinely too small in containers, and the only cost is some extra I/O in `/tmp`.

## Better errors

All errors signaled by chromote now inherit from `chromote_error`, and each is classified by what went wrong:

- `chromote_error_command` — the browser returned an error for a CDP command; the `code` and `data` from the browser are available as fields on the condition
- `chromote_error_command_timeout`, `chromote_error_event_timeout`, `chromote_error_connect_timeout` — timeouts waiting for a command, an event, or the browser connection

Because the classes are specific, you can catch one kind of failure and rethrow it with a message that makes sense in your own code:

```r
b <- chromote::ChromoteSession$new()
b$Page$navigate("about:blank")

tryCatch(
  b$DOM$querySelector(nodeId = 999999, selector = "p"),
  chromote_error_command = function(err) {
    cli::cli_abort(
      "Can't find that element. Has the page changed since you got its node ID?",
      parent = err
    )
  }
)
#> Error:
#> ! Can't find that element. Has the page changed since you got its node ID?
#> Caused by error:
#> ! Could not find node with given id [-32000]
```

## A new GitHub Action for CI

If your package, Shiny app, or Quarto project uses chromote in its tests or builds, your CI runners need a Chrome-based browser. GitHub Actions runners come with Chrome installed, but the version depends on what the runner image includes. The new [`rstudio/chromote/setup-chromote`](https://github.com/rstudio/chromote/blob/main/setup-chromote/README.md) action makes it easy to use the Chrome version you want, whether that's the latest stable release or a specific pin, with one step that works the same way on Linux, macOS, and Windows runners:

```yaml
steps:
  - uses: actions/checkout@v4
  - uses: r-lib/actions/setup-r@v2
  - uses: rstudio/chromote/setup-chromote@actions/v1
```

The action installs chromote (or reuses the copy already installed by `setup-r-dependencies`), downloads the version of Chrome for Testing you ask for, and caches it between runs. It also sets `CHROMOTE_CHROME`, so in every later step of the job `ChromoteSession$new()` uses that browser, as does anything built on chromote, like [paparazzi](https://posit-dev.github.io/paparazzi), [shinytest2](https://rstudio.github.io/shinytest2/), or [webshot2](https://rstudio.github.io/webshot2/).

### Pinning Chrome in CI

The action's `chrome-version` input accepts anything `local_chrome_version()` does:

```yaml
- uses: rstudio/chromote/setup-chromote@actions/v1
  with:
    chrome-version: 133.0.6943.141
```

- A **label**, like `latest-stable` (the default), `latest-beta`, or `latest`, follows Chrome's release channels.
- A **partial version**, like `133`, gives you the most recent release of that major version.
- A **full version number**, like `133.0.6943.141`, gives the most reproducible results: the action downloads that exact binary once and restores it from the cache on later runs.

We recommend starting with `latest-stable`, the default. Move to a partial version or a specific pin only if your project's complexity requires it and you want to limit breakage between Chrome updates.

By default the action installs the full Chrome for Testing build. If you only need a headless browser, which covers most screenshot and testing work, set `binary: chrome-headless-shell` for a much smaller download. This is the legacy "old headless" mode; see [Choosing which Chrome-based browser to use](https://rstudio.github.io/chromote/articles/which-chrome.html) for how it differs.

The action is versioned independently of the package, with its own floating tag, `actions/v1`, rather than package-style tags like `v0.5.1`.

See [Using chromote on GitHub Actions](https://rstudio.github.io/chromote/articles/github-actions.html) for the full guide, including the action's inputs, outputs, and troubleshooting tips.

## Chrome for Testing on Linux ARM64, and other fixes

Chrome for Testing now publishes ARM64 Linux builds, and thanks to a suggestion by [&#x0040;king-of-poppk](https://github.com/king-of-poppk), `chrome_versions_add()` and related functions support `linux-arm64` (AArch64) systems. ([#248](https://github.com/rstudio/chromote/pull/248))

This release also makes launching Chrome more robust:

- Chrome now runs with a unique profile directory under R's `tempdir()`, so profiles are cleaned up even if Chrome is forcibly stopped. ([#245](https://github.com/rstudio/chromote/pull/245))
- Browsers that relaunch themselves — like Microsoft Edge on Windows — are detected immediately, with a clear error suggesting `--edge-skip-compat-layer-relaunch`, rather than a puzzling "Cannot find an available port". ([#244](https://github.com/rstudio/chromote/pull/244))
- Cached and freshly downloaded Chrome binaries are validated before use, so an empty or corrupt cache entry fails with an actionable error instead of a mysterious launch failure. ([#242](https://github.com/rstudio/chromote/pull/242))

## Acknowledgements

Thank you to everyone who opened issues and tested development versions: [&#x0040;ashjindal96](https://github.com/ashjindal96), [&#x0040;delt87](https://github.com/delt87), [&#x0040;gadenbuie](https://github.com/gadenbuie), [&#x0040;hadley](https://github.com/hadley), [&#x0040;jmvera255](https://github.com/jmvera255), [&#x0040;jobreu](https://github.com/jobreu), [&#x0040;JosiahParry](https://github.com/JosiahParry), [&#x0040;king-of-poppk](https://github.com/king-of-poppk), [&#x0040;mcaselli](https://github.com/mcaselli), [&#x0040;mslynch](https://github.com/mslynch), [&#x0040;PatrickRWright](https://github.com/PatrickRWright), [&#x0040;Stuart-Aotearoa](https://github.com/Stuart-Aotearoa), and [&#x0040;Upipa](https://github.com/Upipa).
