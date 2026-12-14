---
title: 'Quarto 2: Preview Share'
date: 2026-12-15T00:00:00.000Z
people:
  - Charlie Gao
  - Carlos Scheidegger
description: >
  A look at Quarto 2's local-first preview share. This feature lets you host a
  live Quarto collaborative editing session. It's peer-to-peer, end-to-end
  encrypted, and doesn't require logins or a deploy step.
image: thumbnail.png
image-alt: >
  The Quarto 2 shared editor: a file sidebar and Monaco source editor on the
  left, a live preview on the right showing a website titled "Urban heat in a
  warming decade" with a colourful heatmap, its intro paragraph open for
  rich-text editing with a floating formatting toolbar.
topics:
  - Publishing
software:
  - quarto
source: quarto
languages:
  - R
  - Python
  - Julia
tags:
  - Quarto 2
hidesubscription: false
---


<style>
div:has(> picture img[src*="quarto-2-preview-share/thumbnail"], > img[src*="quarto-2-preview-share/thumbnail"]) {
  position: relative;
}

div:has(> picture img[src*="quarto-2-preview-share/thumbnail"], > img[src*="quarto-2-preview-share/thumbnail"]) img {
  object-position: center top;
}

div:has(> picture img[src*="quarto-2-preview-share/thumbnail"], > img[src*="quarto-2-preview-share/thumbnail"])::after {
  content: "";
  position: absolute;
  inset: 0;
  background: url("/blog/2026-12-15_quarto-2-preview-share/thumbnail-dark.webp") center top / cover no-repeat;
  opacity: 0;
  transition: opacity 0.35s ease;
  pointer-events: none;
}

div:has(> picture img[src*="quarto-2-preview-share/thumbnail"], > img[src*="quarto-2-preview-share/thumbnail"]):hover::after {
  opacity: 1;
}
</style>

This is the latest in a series of posts about the design and features of Quarto 2, the ground-up rewrite of the Quarto CLI in Rust (previously: [What's next: Quarto 2](../../blog/2026-04-06_whats-next-quarto-2/) and [Quarto 2: Parsing and Source Maps](../../blog/2026-05-07_quarto-2-parsing/)).
You'll learn about **preview share**, Quarto 2's feature that lets you work collaboratively with anyone, anywhere, or for them to simply look over your shoulder as you work.

<div class="callout callout-important" role="note" aria-label="Important">
<div class="callout-header">
<span class="callout-title">Quarto 2 is a soft release</span>
</div>
<div class="callout-body">

This post describes Quarto 2 as it exists today (version 2.0.52).
We want to give you an early chance to try it out, and we are genuinely excited about it! With that said, commands, terminal output, and the visual appearance may all change between now and the official release, expected by January 2027.
Once Quarto 2 is released, treat the [documentation](https://quarto-dev.github.io/q2/) as the source of truth rather than this post.

</div>
</div>

## The thirty-second version

Let's say you're working on a Quarto 2 project and you want to get a colleague's opinion on a document or passage.
To share this with someone else, today you probably need to use explicit version control of some kind: you commit, push, and perhaps wait for CI or a server deployment.
With Quarto 2, you can have a colleague see it, rendered live and updating as you type, from your project directory with a single command:

``` sh
q2 preview --share
```

Quarto 2 will print a join string on the terminal, as well as a ready-to-copy command for your guest:

``` default
Sharing this preview session (end-to-end encrypted via iroh).
Anyone with the join string below can VIEW the project and RE-RUN its
code on this machine:

q2 preview --join q2preview…
```

When your colleague runs that command on their machine, a browser tab opens, and they will be looking at your live session.

## Joining a session

Guests need the `q2` CLI.
We have installer scripts for Linux, macOS, and Windows from our [latest GitHub release](https://github.com/quarto-dev/q2/releases/latest).
Homebrew users can `brew install quarto-dev/tap/q2`.
Python users can run it without installing anything:

``` sh
uvx --from quarto2 q2 preview --join q2preview…
```

Joining starts a tiny server on the guest's own machine: their browser connects to a local address, and nothing is read from or written to their disk.

## What a shared session feels like

Out of the box, guests get the **viewer**: a live, read-only rendering of your project that updates as the source changes. There's no need for full page reloads, or to manually refresh.

<figure>
<img src="preview-viewer.png" data-fig-alt="The Quarto 2 preview viewer in a browser, showing a rendered website page with a navbar, a colourful heatmap of monthly temperature anomalies for ten cities, a syntax-highlighted code block, and a table of contents." alt="The viewer: your rendered project, live in the guest’s browser" />
<figcaption aria-hidden="true">The viewer: your rendered project, live in the guest’s browser</figcaption>
</figure>

For a working session, the host can instead share the full **editor**:

``` sh
q2 preview --share --ui editor
```

That gives everyone a source editor, a files sidebar, and a live preview pane, complete with presence --- each collaborator has a named, coloured cursor, so you can see exactly where everyone is and what they're selecting.
Multiple guests can join the same session, and they all see the host's choice of UI.

<figure>
<img src="preview-editor.png" data-fig-alt="The Quarto 2 shared editor with a file sidebar and outline on the left, a Monaco source editor showing index.qmd in the center with a collaborator&#39;s named cursor, and a live preview on the right where a paragraph is open for rich-text editing with a floating formatting toolbar." alt="The editor: Monaco, a file sidebar, and a live preview — a guest’s cursor in the source, the host editing rich text in the preview" />
<figcaption aria-hidden="true">The editor: Monaco, a file sidebar, and a live preview — a guest’s cursor in the source, the host editing rich text in the preview</figcaption>
</figure>

Editing is deliberately decoupled from persistence.
Without `--allow-edit`, anyone in the session can edit --- changes synchronize to everyone live --- but nothing is written to the host's files, and the UI says so: *"Ephemeral session --- edits won't be saved to disk."*
Add `--allow-edit` when you do want the session's edits to land on the host's disk:

``` sh
q2 preview --share --ui editor --allow-edit
```

## Local-first, by design

Preview share is local-first.
It is not a hosted collaboration service with a sync layer on top.
The project lives on your disk, and disk stays the source of truth: changes on disk flow into the session automatically, while session edits touch your files only if you opted in with `--allow-edit`.
Session state lives in a temporary directory that's deleted when the preview exits.
Since the session exists only as long as the preview runs, there's nothing to revoke and nothing to clean up: stop the preview and the join string dies with it.
Starting a new session generates a fresh token.

Guests connect over [iroh](https://www.iroh.computer) (QUIC): directly where possible, by opening a path through any routers and firewalls in between, or as a last resort via an encrypted relay.
Even relayed traffic stays end-to-end encrypted --- the join string carries a 256-bit session token, and QUIC authenticates the host endpoint directly.

## A note on trust

Preview share is a **full-trust mode**, and we want to be direct about what that means.
Treat the join string like a password: depending on your engine settings, guests may be able to re-run the project's code on your machine, and with `--allow-edit` they can modify your project files.
There are no per-guest permission levels yet --- everyone with the join string shares the same capabilities.
Only share the join string with people you'd hand your keyboard to.

## Where this is headed

To say it once more: this is a look at where Quarto 2 is *heading*, from a codebase that's still moving.
The exact commands and output above may change before the official release; when it lands, the [Quarto 2 docs](https://quarto-dev.github.io/q2/guides/projects/preview.html#sharing) will always describe the up-to-date behaviour.

But collaboration is a built-in feature of Quarto 2.
Preview share lets this happen from files on your own machine, without moving your work into someone else's cloud.
We're excited to enable this for technical publishing going into 2027, and we can't wait to hear what you think.
Install `q2`, share a preview, and tell us how it goes on [GitHub](https://github.com/quarto-dev/q2).
