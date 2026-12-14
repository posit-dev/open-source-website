---
title: rig 0.12.0
date: 2026-12-14T00:00:00.000Z
people:
  - Gábor Csárdi
description: >
  rig 0.12.0 adds security audits, dependency scanning for projects, RHEL 8
  support in user mode, better Posit Package Manager support, and new logging.
image: pexels-emreayata-40887686.jpg
image-alt: >
  Red and white fireboat crossing the blue water of the Bosphorus, with ferries
  and a cargo ship behind it and the Istanbul skyline under a cloudy sky.
source: tidyverse
topics:
  - MLOps and Admin
  - Best Practices
software:
  - rig
languages:
  - R
tags:
  - R installation
  - package management
hidesubscription: false
photo:
  url: https://www.pexels.com/photo/40887686/
  author: Emre Ayata
---


<style>
.prose pre {
  font-size: 0.65em;
}
</style>

We're excited to announce rig 0.12.0. [rig](https://rig.r-lib.org) started
as a tool to install and switch between R versions, but it does a lot more
now. It also installs and manages R packages, manages the dependencies of R
projects, and talks to Posit Package Manager.

Starting with this release, the `rig pkg`, `rig proj` and `rig ppm` commands
are no longer experimental:

- `rig pkg` installs, updates and queries R packages,
- `rig proj` creates, locks and syncs R projects, using an `rproj.toml`
  manifest file and an `rproj.lock` lock file,
- `rig ppm` queries Posit Package Manager: its repositories, snapshots,
  packages, etc.

We are committed to keep rig compatible with current `rproj.toml` and
`rproj.lock` files.

rig 0.12.0 also has `rig audit` for security audits, `rig proj scan` to find
a project's dependencies, user-mode support for RHEL 8 and compatible Linux
distros, much better support for private Posit Package Manager users and
revamped logging and messaging. We go through all of these in more detail
below.

Install the new version from the [rig web site](https://rig.r-lib.org), or
update an existing install with `rig self update`.

[Full changelog on the rig web site](https://rig.r-lib.org/news.html#rig-0.12.0).

## `rig pkg`, `rig proj` and `rig ppm` are no longer experimental

The package (`rig pkg`), project (`rig proj`) and Posit Package Manager
(`rig ppm`) commands are not marked as experimental any more. We expect that
the `rproj.toml` manifest file and especially the `rproj.lock` lock file
formats will still have smaller changes, but your current projects will
keep working with future versions of rig.

Now is an even better time to try out [managing packages](../../blog/2026-10-12_rig-0-11-0-part-two/)
and [projects](../../blog/2026-10-15_rig-0-11-0-part-three/) with rig.

## Security audits

rig now uses Posit Package Manager's [vulnerability database](https://docs.posit.co/rspm/admin/security/package.html#vulnerability-reporting-overview)
to check for known vulnerabilities in packages. The dependency solver warns
about vulnerable packages:

``` console
❯ rig pkg install plotly@==4.11.0
▶ Downloading binary package metadata
▶ Solving dependencies
✓ Solved dependencies
⚠ plotly 4.11.0 has known vulnerabilities: RSEC-2025-1.
ℹ Run `rig audit` for details.
```

`rig audit` checks a project or a package library for known vulnerabilities
and `rig audit --fix` updates the vulnerable packages to safe versions:

``` console
❯ rig audit
▶ Checking packages against the repositories
ℹ The repositories know about 14 vulnerabilities in 115 package versions, and 0 blocked package versions.
package    version  issue       details                 fixed in  where
plotly     4.11.0   vulnerable  RSEC-2025-1             4.12.0    library main (R 4.6.1)
⚠ Found 1 vulnerable package version. `rig audit --fix` upgrades them.
```

``` console
❯ rig audit --fix
▶ Checking packages against the repositories
[...]
ℹ Upgrading plotly from 4.11.0 to 4.12.0 (RSEC-2025-1)
[...]
✓ Downloaded: plotly
✓ 1 packages downloaded, 0 already cached
▶ Installing 1 packages.
✓ Installed plotly 4.12.0
✓ Installed all 1 packages successfully
✓ Installed 1 package (/Users/gaborcsardi/Library/R/arm64/4.6/library)
▶ Checking packages against the repositories
✓ No known vulnerabilities or blocked packages are left.
```

The new `rig ppm pkg vulns` subcommand lists all known vulnerabilities for
a package:

``` console
❯ rig ppm pkg vulns plotly
package   id            fixed    repos   summary
----------------------------------------------------------------------------------
plotly    RSEC-2025-1   4.12.0   cran    Risk of __proto__ pollution Vulnerability
```

## Finding project dependencies

The new `rig proj scan` subcommand scans a project's or directory's R code
and finds the packages it uses. It is similar to `renv::dependencies()` and
`pak::pkg_deps()`.

You can use it without a project manifest, in a directory with R scripts,
it prints all used packages and guesses their dependency types:

``` console
~/works/r-hub/cran-metadata main*
❯ rig proj scan
Package        Type   Used in
-------------------------------------------------------
cli            prod   R/download.R (+3 more)
curl           prod   R/download.R
desc           prod   R/package-files.R
glue           prod   R/package-files.R (+2 more)
pkgload        prod   index.R
rvest          prod   R/parse.R
tibble         prod   R/package-files.R (+2 more)
cranmetadata   dev    tests/testthat.R
mockery        dev    tests/testthat/test-package-files.R (+1 more)
testthat       dev    tests/testthat.R (+1 more)
webfakes       dev    tests/testthat/helper.R
withr          dev    tests/testthat/test-download.R (+2 more)
```

Use `rig proj init --scan` to create a new project manifest with the scanned
dependencies:

``` console
❯ rig proj init --scan
✓ Created rproj.toml
✓ Created .Renviron
✓ Created .gitignore
✓ Created .rvenvlib/.gitignore
✓ Created .rvenvlib/rvenv
✓ Added cli to [dependencies] (used in R/download.R (+3 more))
✓ Added curl to [dependencies] (used in R/download.R)
✓ Added desc to [dependencies] (used in R/package-files.R)
✓ Added glue to [dependencies] (used in R/package-files.R (+2 more))
✓ Added pkgload to [dependencies] (used in index.R)
✓ Added rvest to [dependencies] (used in R/parse.R)
✓ Added tibble to [dependencies] (used in R/package-files.R (+2 more))
✓ Added cranmetadata to [dependency-groups.dev] (used in tests/testthat.R)
✓ Added mockery to [dependency-groups.dev] (used in tests/testthat/test-package-files.R (+1 more))
✓ Added testthat to [dependency-groups.dev] (used in tests/testthat.R (+1 more))
✓ Added webfakes to [dependency-groups.dev] (used in tests/testthat/helper.R)
✓ Added withr to [dependency-groups.dev] (used in tests/testthat/test-download.R (+2 more))
ℹ Project set up for R 4.6.1. Next: check the dependencies in rproj.toml, then run `rig proj lock` and `rig proj sync`.
```

In a project with an existing `rproj.toml`, `rig proj scan --check` will print
the dependencies that are not yet listed in the manifest, and `rig proj scan --fix`
will add them to the manifest. Let's remove the cli package from the
manifest to show how it works:

``` console
❯ rig proj remove cli --no-lock
✓ Removed cli from rproj.toml
ℹ Next: run `rig proj lock` to update rproj.lock.
```

``` console
❯ rig proj scan --check
✗ Used, but not in rproj.toml:
  cli (prod, used in R/download.R (+3 more))
ℹ Run `rig proj scan --fix` to add the missing dependencies.
✗ The dependencies in rproj.toml do not match the scan
```

``` console
❯ rig proj scan --fix --no-lock
✓ Added cli to [dependencies] (used in R/download.R (+3 more))
ℹ Next: run `rig proj lock` to update rproj.lock.
```

You'll typically need to adjust the scanned dependencies because rig may
miss packages, may detect their dependency types incorrectly, or you may
need to add package sources for packages not on CRAN or Bioconductor.

## Improvements for Projects

rig 0.12.0 has many small improvements for `rproj.toml` projects. As a
reminder, `rproj.toml` is the manifest file of a rig project. It lists the
R version and the packages the project depends on, and optionally the
package repositories to use.
`rig proj lock` resolves it into an `rproj.lock` lock file with exact package
versions, and `rig proj sync` installs those into the project's library.

When importing an renv project, `rig proj renv import` now imports
repositories and GitHub, GitLab and git packages correctly.

`rig proj renv import` now creates both `rproj.toml` and `rproj.lock`. The
lock file has the same package versions as in `renv.lock`, but package
versions are not pinned in `rproj.toml`. After importing you can run
`rig proj lock --upgrade-package` to selectively upgrade packages to newer
versions, or `rig proj lock --upgrade` to upgrade all packages to their
latest versions.

When importing a `DESCRIPTION` file, `rig proj import` now rewrites the
`DESCRIPTION` file from the imported `rproj.toml` manifest, to prepare you
for `rproj.toml` being the ground truth.

`rproj.toml` manifests can now override the URLs of the default 'cran'
and 'bioc' repositories. We still suggest that you use the default
for best results.

## New in R installations

Posit now creates self-contained, relocatable R builds that are compatible
with glibc 2.28 Linux distros, like RHEL 8, Rocky Linux 8 and Ubuntu 20.04.
This allows rig to install R in user mode, without admin privileges on
these distros.

On Windows, rig no longer modifies the signed `.exe` shortcuts files, to
avoid problems with security software. Run `rig system make-links` and
`rig proj sync` to update existing links and shims.

## Private Posit Package Manager

rig 0.12.0 comes with better support for private Posit Package Manager
instances. It now picks up the `PACKAGEMANAGER_ADDRESS` environment variable,
that should point to your PPM instance. The R package repositories at this
instance are used by default for new R installations. You can switch existing
R installations to use the PPM repositories with `rig repos setup`.
(You might also need to run `rig config delete repos-setup` before that, to
remove a customized repository setup.)

The rig dependency solver now uses the full history of every repository
type, even when the server with the extended CRAN and Bioconductor metadata
is not reachable. For local and git PPM repositories rig uses the PPM API
to make all package versions available to use in the dependency solver.

The rig dependency solver now also checks for blocked packages and
automatically leaves them out instead of failing to download them.
`rig audit` also reports blocked packages.

Much improved `rig ppm` command, see the docs for details about these:
- `rig ppm repos`, `rig ppm snapshots`, `rig ppm sources`,
`rig ppm transactions` to list repositories, snapshots, sources and
transactions,
- `rig ppm whoami` to show your PPM identity and token,
- `rig ppm url` to print repo URLs,
- `rig ppm status` for a detailed status report,

New `rig ppm pkg` subcommand to list or search packages, show package info,
history, known vulnerabilities, download counts, builds and build logs, and
publish packages to PPM.

## Messages and logs

rig 0.12.0 revamps its logging and messaging to make the output less
repetitive:
- rig is more quiet by default.
- Use `-v` for debug, `-vv` for trace (HTTP client, dependency solver)
messages.
- Set `RIG_LOG` (or `RUST_LOG`) for a custom filter.
- The debug log is written to a file on every run; see `rig system dirs`
for the location.
- Errors show their causes.
- With `--json` a failed command prints the error as JSON.
- Failed package installations now print the installation log.

## Nightly builds

rig now has nightly builds, available from [GitHub Releases](https://github.com/r-lib/rig/releases/tag/nightly).
`rig self update --nightly` also installs the latest nightly build.
(You can use `rig self update` if you installed rig with its install
script, and not as an OS, Homebrew, Chocolatey or Winget package.)

## Acknowledgements

A big thank you to everyone who contributed to rig since 0.11.0 by opening
issues, sending pull requests, joining discussions or commenting:
[@asgeissler](https://github.com/asgeissler),
[@atheriel](https://github.com/atheriel),
[@awong234](https://github.com/awong234),
[@bschneidr](https://github.com/bschneidr),
[@cderv](https://github.com/cderv),
[@CoryMcCartan](https://github.com/CoryMcCartan),
[@eitsupi](https://github.com/eitsupi),
[@etiennebacher](https://github.com/etiennebacher),
[@gadenbuie](https://github.com/gadenbuie),
[@gowerc](https://github.com/gowerc),
[@jeroen](https://github.com/jeroen),
[@jrosell](https://github.com/jrosell),
[@kevinushey](https://github.com/kevinushey),
[@kscott-1](https://github.com/kscott-1),
[@marianovosolov](https://github.com/marianovosolov),
[@mcanouil](https://github.com/mcanouil),
[@michaelmayer2](https://github.com/michaelmayer2),
[@ngoodkind](https://github.com/ngoodkind),
[@noamross](https://github.com/noamross),
[@oelashkar-exelixis](https://github.com/oelashkar-exelixis),
[@OndrejMottl](https://github.com/OndrejMottl),
[@svraka](https://github.com/svraka),
[@thanasibakis](https://github.com/thanasibakis), and
[@thedbcooper](https://github.com/thedbcooper).
