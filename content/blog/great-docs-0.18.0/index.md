---
title: 'Great Docs v0.18.0: A New Layout, Extensions, and a Way In from quartodoc'
description: >
  Great Docs v0.18.0 moves your documentation into a docs folder, opens the API
  reference to extensions, and gives quartodoc sites a path to Great Docs. This
  post covers those highlights and more, from Termshow and WebMCP to faster
  builds and GitLab support.
people:
  - Hassan Kibirige
  - Rich Iannone
date: 2026-12-11T00:00:00.000Z
image: assets/great-docs-0.18.0.png
image-alt: >-
  The blue Great Docs logo, the letters GD, above the version number v0.18.0 on
  a background fading from blush pink to lavender.
software:
  - great-docs
topics:
  - Publishing
  - Best Practices
languages:
  - Python
tags:
  - Great Docs
  - Documentation
  - Python Packages
---


[Great Docs](https://posit-dev.github.io/great-docs/) `v0.18.0` is here, and we're excited to tell you about it.
Our [last update](../../blog/2026-11-12_great-docs-general-update/) previewed some of this work as coming in the next release, and this is that release.
It's a big one, so this post sticks to the highlights.
The [release notes](https://github.com/posit-dev/great-docs/releases/tag/v0.18.0) list everything else, and we will come back to some of these features for a closer look.

We'll start with the change you'll meet first when you upgrade: documentation now lives in a `docs/` folder, and a command moves an existing project there.
For anyone coming from quartodoc, there is now a migration guide.
Then we'll look at the new `quarto` key, which hands more of your site to the [Quarto](https://quarto.org) settings you already know, and at the extension mechanism, which lets you change what the API reference contains and how it looks.
After that come docstring directives, Termshow, WebMCP, parallel rendering and GitLab support, then a round-up of smaller additions.

## A New Project Layout

Until now, a Great Docs project lived at the root of your repository.
`great-docs.yml` sat next to `pyproject.toml`, and the build wrote its Quarto project to `great-docs/` and the site to `great-docs/_site`.
That layout had a certain logic: the repository was the documentation project, and anything in it was fair game for a page.
Linking to (or rendering) top-level files such as `README.md`, `CONTRIBUTING.md` and `CITATION.cff`, which code hosts like GitHub expect at the top level, felt natural.

Still, we prefer a single way into the documentation, and that is how most projects organise theirs.

Here is the same project in both layouts:

``` text
v0.17                              v0.18
my-package/                        my-package/
├── great-docs.yml                 ├── docs/
├── user_guide/                    │   ├── great-docs.yml
├── great-docs/   (generated)      │   ├── user_guide/
│   └── _site/    (built site)     │   ├── _quarto/  (generated)
├── my_package/                    │   └── _site/    (built site)
├── pyproject.toml                 ├── my_package/
└── README.md                      ├── pyproject.toml
                                   └── README.md
```

So `docs/` is now where the documentation project lives.
The configuration, your hand-written pages, the generated Quarto project and the built site all sit inside it.
Pages can still reach beyond it.
For example, a page can include `README.md` from the repository root with a relative path such as `../README.md`.

In a new project,

``` bash
great-docs init
```

writes the configuration to `docs/great-docs.yml`, and

``` bash
great-docs build
```

finds it there without being told.
The build generates the Quarto project in `docs/_quarto/default/` and writes the site to `docs/_site`.

You can use another directory, such as `custom-dir/`, by passing its configuration file to each command:

``` bash
great-docs init --config custom-dir/great-docs.yml
great-docs build --config custom-dir/great-docs.yml
```

The [configuration guide](https://posit-dev.github.io/great-docs/user-guide/configuration.html#configuration-location) covers where the configuration can live.

Having `great-docs.yml` at the root of the project is deprecated.
It still works, but each build ends with a notice nagging you to move to the new layout.
If the move is straightforward, the notice gives you the command:

``` bash
great-docs migrate-layout --dry-run
great-docs migrate-layout
```

The first lists every file move, configuration edit and `.gitignore` change without writing anything, and the second makes them once you confirm.
Beyond moving files, the command also rewrites the links a move would break, such as navigation links, include paths and Quarto extension paths, which is where moving things by hand tends to go wrong.
If the move isn't straightforward, say because a file already sits where another must go, the notice gives you a prompt to hand to a coding agent instead.
It tells the agent to look into each problem, to ask you when a decision isn't clear, and to compare the migrated build with the old one.

After migrating, check how your site gets deployed.
The site is now built in `docs/_site` instead of `great-docs/_site`, and a GitHub workflow that still uploads the old path will quietly stop publishing.
The command checks the files that usually drive a build for the old path.
It rewrites the path itself in GitHub workflows, a `Makefile` and a `justfile`.
It doesn't edit `tox.ini`, `noxfile.py` or shell scripts, but if any of them mention the old path, its report names them so you can update them yourself.

Migrating changes only the source tree, not the published URLs.
The root layout will keep working, with its notice, until a future release removes it.

## Migrating from quartodoc

[quartodoc](https://machow.github.io/quartodoc/) pioneered Quarto-based API reference pages for Python packages, and Great Docs took the approach further.
At first we were single-minded about documentation that looks good out of the box, and this release adds flexibility within that vision.
quartodoc, by contrast, is rather no-frills and invites you to stamp your own opinions on it, so a project that had customised its site (even a little) had no easy way to move to Great Docs.

This release narrows that gap, with settings that let a migrated site keep its shape.
`reference.output` keeps the reference at its old path, a section's `output` keeps its URL, `members_on_same_page` gives each module a single page, and interlink aliases keep short names in prose working.
A new [migration guide](https://posit-dev.github.io/great-docs/user-guide/migrating-from-quartodoc.html) maps quartodoc's settings to Great Docs and comes with a ready-made prompt to hand to a coding agent.

Once you've moved, one `great-docs build` replaces `quartodoc build` followed by `quarto render`.
And when you tire of listing every object in the reference, Great Docs can find your public API for you.

## Quarto Settings

Great Docs builds its sites with Quarto, and in this release more of Quarto is yours to configure.

The biggest change to `great-docs.yml` is a new `quarto` key, for the Quarto settings that Great Docs used to control.
They go there under the same names Quarto uses:

- HTML options under `quarto.format.html`
- navbar, sidebar and footer settings under `quarto.website`
- render exclusions, post-render scripts and the execution directory under `quarto.project`

Great Docs writes `_quarto.yml` afresh on every build, which makes `great-docs.yml` the one place to configure your site.
Quarto extensions and filters kept beside it reach the site as well.
The [configuration guide](https://posit-dev.github.io/great-docs/user-guide/configuration.html#quarto-html-settings) covers each setting.

With the new key, a few old ones have moved, chiefly the old `site` group, which now lives under `quarto.format.html`.
You don't need to edit them by hand: `great-docs lint --fix` rewrites them in place and lists each change.
Until you do, the old spellings keep working, albeit with a warning.

## Extension Mechanism

This release lets you customise how Great Docs builds the API reference with an [extension](https://posit-dev.github.io/great-docs/user-guide/api-reference-customization.html#extension-setup).
An extension is a Python file, named by `api_reference_extension` in `great-docs.yml`, that defines a `setup(extension)` function.
Generating an API reference can be summed up as *turning information about objects into HTML*, and an extension can step in at either half of that.

<figure>
<img src="assets/extension-pipeline.png" alt="How Great Docs builds an API reference: it looks up your package to gather object information, renders that to .qmd files, and Quarto renders those to HTML pages. Hooks change the object information, and renderers change how it is rendered to .qmd." />
<figcaption aria-hidden="true">How Great Docs builds an API reference: it looks up your package to gather object information, renders that to <code>.qmd</code> files, and Quarto renders those to HTML pages. Hooks change the object information, and renderers change how it is rendered to <code>.qmd</code>.</figcaption>
</figure>

### Hooks

[Hooks](https://posit-dev.github.io/great-docs/user-guide/api-reference-customization.html#hooks) change the information itself, and so *what* the reference contains.
They run after Great Docs has looked up the objects to document and gathered their names, parameters, docstrings and members, but before any of it is turned into HTML.
For example, a function decorated with `@extension.on_object_resolved` runs when Great Docs finds an object to document.
It can edit the object's docstring, or return `None` to leave the object out of the reference.

### Renderers

Renderers change how that information is turned into HTML.
Going from objects to a website takes two rendering steps:

1.  object information and docstrings to `.qmd` files
2.  `.qmd` files to HTML

Great Docs does the first step itself and hands the second to Quarto.
[Custom renderers](https://posit-dev.github.io/great-docs/user-guide/api-reference-customization.html#custom-renderers) change the first step, which decides how objects and reference pages appear.
You can subclass the renderer for classes, functions, attributes, type aliases, modules, reference pages, the reference index or its sections, override the part you want to change, and leave the rest to Great Docs.
Hiding every class signature takes this much:

``` python
from great_docs.extensions import Extension
from great_docs.pandoc.blocks import BlockContent
from great_docs.rendering import ClassRenderer, Renderers


class NoClassSignature(ClassRenderer):
    def render_signature(self) -> BlockContent:
        return None


def setup(extension: Extension) -> None:
    extension.set_renderers(Renderers(classes=NoClassSignature))
```

The [API reference customisation guide](https://posit-dev.github.io/great-docs/user-guide/api-reference-customization.html) covers both hooks and renderers.

## Docstring Directives

[Docstring directives](https://posit-dev.github.io/great-docs/user-guide/api-documentation.html#docstring-directives), written with a `%`, give Great Docs instructions inside a docstring, and this release makes them the canonical way to do it.
They work the same whether your docstrings follow NumPy, Google or Sphinx style.

`%seealso` adds cross-references, and notices such as `%versionadded 2.0` or `%deprecated 3.0` turn into Quarto callouts on the page.

Until now, Great Docs also accepted reStructuredText forms such as `.. versionadded:: 2.0` and Sphinx roles such as `` :func:`load` `` without regard to the configured parser, so a NumPy-style project could reasonably wonder which syntax was the real one.
Now Sphinx syntax belongs to `parser: sphinx`, for projects whose docstrings must also build with Sphinx, and everyone else writes `%` directives.
Under the other parsers, Sphinx roles now appear as plain text.

Two directives are new in this release.
`%nodoc` leaves an object out of the reference.
`%nodoc_param` deals with a common situation when an API changes and a function still accepts an old argument for backwards compatibility, but you no longer want new users to see it.

``` python
def configure(value: int, old_option: bool = False):
    """
    Configure a value

    %nodoc_param old_option

    Parameters
    ----------
    value
        The value to configure.
    old_option
        The deprecated option.
    """
```

The reference then shows `configure(value)` and documents only `value` ([parameter exclusion](https://posit-dev.github.io/great-docs/user-guide/api-documentation.html#parameter-exclusion) has the details).
Under the hood, `%nodoc` and `%nodoc_param` are built on the same hooks that extensions use.

## The Terminal That Stole the Show

[Termshow](https://posit-dev.github.io/great-docs/user-guide/terminal-recordings.html) arrived in Great Docs `v0.12.0` as an alternative to screen-capture videos and GIFs for showing work on the command line.
You record a terminal session, timing and all, into a small `.termshow` file.
Beyond that simple idea, we couldn't let it out without ~~scenes~~ chapters, annotations, cuts, highlights and a browser-based editor.
We couldn't resist letting you, and ourselves, play director of the show in the terminal.

<figure>
<img src="assets/termshow-editor.png" alt="The Termshow Editor partway through a recording of pip install great-tables" />
<figcaption aria-hidden="true">The Termshow Editor partway through a recording of <code>pip install great-tables</code></figcaption>
</figure>

Back to being boring developers, this release adds tooling that keeps your demos up to date.

1.  Instead of recording by hand, you can write the steps in a `.termshow.yml` script, and [`great-docs termshow record --steps`](https://posit-dev.github.io/great-docs/user-guide/terminal-recordings.html#scripted-recordings) runs them in a hidden terminal to produce the recording.
2.  [`great-docs termshow check`](https://posit-dev.github.io/great-docs/user-guide/terminal-recordings.html#checking-for-drift) runs the script again and compares the output with the committed recording.
    You get a diff wherever they differ, and you can tell it to ignore parts of the output that are bound to change, such as dates and times.
3.  The guide includes a [sample GitHub Actions workflow](https://posit-dev.github.io/great-docs/user-guide/terminal-recordings.html#keeping-demos-up-to-date-in-ci) that fails a pull request when a demo has drifted.

Also, a recording no longer has to live on a web page.
[`great-docs termshow export`](https://posit-dev.github.io/great-docs/user-guide/terminal-recordings.html#exporting-a-gif-or-video) turns one into an animated SVG for a README, an asciicast file, or a GIF, MP4 or WebM video for pull request comments, chat and slides.
And every recording now comes with a [transcript](https://posit-dev.github.io/great-docs/user-guide/terminal-recordings.html#transcripts), which screen readers read in place of the moving picture and which the page's Markdown version carries for agents.

With all that in place, we decided Termshow was ready to leave home.
It is now a standalone Quarto extension, which you can install with

``` bash
quarto add posit-dev/great-docs/extensions/termshow
```

and a [`<termshow-player>` element](https://posit-dev.github.io/great-docs/user-guide/terminal-recordings.html#using-the-player-on-any-web-page) plays recordings on sites built with [MkDocs](https://www.mkdocs.org), [Sphinx](https://www.sphinx-doc.org), [Docusaurus](https://docusaurus.io) or plain HTML.
Recording and checking still use the Great Docs command line.

## WebMCP

Great Docs already caters to AI agents that fetch your documentation, with [`llms.txt`](https://posit-dev.github.io/great-docs/user-guide/llms-txt.html) files and [Agent Skills](https://posit-dev.github.io/great-docs/user-guide/agent-skills.html).
[WebMCP](https://github.com/webmachinelearning/webmcp) serves a different kind of agent: one working in the browser.
It is a proposed web standard that lets a page offer tools to such an agent, and with [`webmcp: true`](https://posit-dev.github.io/great-docs/user-guide/webmcp.html) in `great-docs.yml`, every page of your site registers read-only JavaScript tools for searching and reading the documentation.

Five tools are always there: `get_site_overview`, `get_current_page`, `list_pages`, `get_page` and `search_docs`.
The rest depend on what your site has.
A site with an API reference adds `list_api` and `get_api_reference`, so a reader on any page can ask "What arguments does `spin()` take?" and the agent gets the function's signature and parameters back as Markdown.
A CLI reference, a changelog, multiple versions and Agent Skills each bring a tool of their own.

If you are still wondering what is going on, an agent working in the browser now has an API it can use to query your documentation for specific information.
This makes it faster and cheaper than if it had to search the raw HTML.

WebMCP is still a draft, so treat its support in Great Docs as experimental.
Today it works only in Chrome 149 or later, with the `chrome://flags/#enable-webmcp-testing` flag turned on.

## Parallel Rendering

Most of a Great Docs build is Quarto rendering pages, and Quarto renders them one after another in a single process.
For a package with a large API that adds up: a site with a thousand or more reference pages can take half an hour or more to build.
This release adds an experimental `--jobs` option that renders a site with several Quarto processes at once:

``` bash
great-docs build --jobs 4
great-docs build --jobs auto
```

With `auto`, Great Docs chooses the number of processes from your machine's cores.
On a laptop with six performance cores, a 1,865-page site went from 19 minutes to just over 3 minutes.
Sites with fewer than 40 pages still render in one process, since starting several would cost more time than it saves.
The [parallel rendering guide](https://posit-dev.github.io/great-docs/user-guide/parallel-rendering.html) explains how it works.

## GitLab Support

Great Docs' repository features now recognise [GitLab](https://about.gitlab.com/) as a provider alongside GitHub.
A project hosted on GitLab gets the navbar repository widget, source links from API reference entries, the release badge, and changelogs built from published releases.

<figure>
<img src="assets/gitlab-navbar.png" alt="The navbar of a Great Docs site whose repository is on GitLab" />
<figcaption aria-hidden="true">The navbar of a Great Docs site whose repository is on GitLab</figcaption>
</figure>

Great Docs recognises gitlab.com URLs on its own, including nested group namespaces.
A self-managed instance needs `repo_provider: gitlab` in `great-docs.yml`, plus `repo_base_url` when GitLab is served under a path prefix; the [repository integration](https://posit-dev.github.io/great-docs/user-guide/configuration.html#repository-integration) settings cover both.
For deployment, [`great-docs setup-gitlab-pages`](https://posit-dev.github.io/great-docs/recipes/gitlab-pages-ci.html#setup-command) writes a CI configuration that publishes the site to [GitLab Pages](https://docs.gitlab.com/user/project/pages/) and builds the documentation for each merge request.
[`great-docs preview --mr`](https://posit-dev.github.io/great-docs/recipes/gitlab-pages-ci.html#local-previews) then downloads a merge request's built site so you can open it locally.

## More in This Release

A few smaller additions round out the release:

- Great Docs now documents [Typer](https://typer.tiangolo.com/) apps as well as [Click](https://click.palletsprojects.com/) commands, with the same [CLI reference pages](https://posit-dev.github.io/great-docs/user-guide/cli-documentation.html#python-cli) and no new options: `cli.enabled: true` covers both.
- [`reference.show_bases`](https://posit-dev.github.io/great-docs/user-guide/api-documentation.html#linking-to-base-classes) lists the base classes of each class in the API reference.
- [Pydantic](https://docs.pydantic.dev/) models get their field descriptions, from `Field(description=...)` or `Annotated`, in the [reference](https://posit-dev.github.io/great-docs/user-guide/api-documentation.html#pydantic-model-fields).
- [`add_function_parentheses`](https://posit-dev.github.io/great-docs/user-guide/configuration.html#function-parentheses) controls the `()` after function names in headings, summaries, the sidebar and links.
- `great-docs build` takes [`--no-execute`](https://posit-dev.github.io/great-docs/user-guide/building.html#skip-code-execution) to skip running code cells and `--no-freeze` to ignore the freeze cache.
- [Watch mode](https://posit-dev.github.io/great-docs/user-guide/building.html#watch-mode) (`great-docs build --watch`) now rebuilds when your package's source changes, and takes `--port` for a fixed port.
- [`great-docs check-examples`](https://posit-dev.github.io/great-docs/reference/cli/check_examples.html) runs the code in your pages and in the Examples sections of your docstrings, and reports any that raise.
- [D2](https://d2lang.com/) diagrams can be written in a `{d2}` block, and each one renders as a [light and a dark SVG](https://posit-dev.github.io/great-docs/user-guide/diagrams.html#d2-diagrams).

## Looking Ahead

Build speed remains a focus.
We're exploring a different way for Great Docs to render a site, one that could make builds a great deal faster.
It's too early to promise anything, but we're excited about it, and we'll say more when there's more to say.

In the meantime, if something in this release doesn't work the way you expect, or you have an idea for the next one, [open an issue](https://github.com/posit-dev/great-docs/issues).

## Thank You

This release includes the first contributions from seven people: [@AmirF194](https://github.com/AmirF194), [@mandajayde](https://github.com/mandajayde), [@bbrrck](https://github.com/bbrrck), [@tyza66](https://github.com/tyza66), [@drbenvincent](https://github.com/drbenvincent), [@mikeckennedy](https://github.com/mikeckennedy) and [@smprather](https://github.com/smprather).
Thank you!
