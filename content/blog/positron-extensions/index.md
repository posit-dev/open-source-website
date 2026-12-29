---
title: Building and testing extensions in Positron
date: 2027-01-07T00:00:00.000Z
people:
  - Jon Vanausdeln
  - Isabel Zimmerman
description: |
  Learn to build and test an extension to add custom functionality to Positron.
image: thumbnail.jpg
image-alt: >-
  Three plant cuttings propagating in round glass bulbs of water, held in a
  wooden stand on a table.
photo:
  url: >-
    https://unsplash.com/photos/a-wooden-shelf-with-vases-and-plants-on-it-gKC8tAdlBQU
  author: Pricilla Parras
topics:
  - Best Practices
software:
  - positron
  - shiny-vscode
languages:
  - R
  - Python
  - Julia
  - TypeScript
  - JavaScript
source: positron
hidesubscription: false
---


[Positron](https://positron.posit.co/) ships with strong defaults for data science, but "one editor, one workflow" was never really the goal.
Extensions allow Positron to be flexible for workflows that benefit from support inside the IDE.
Some people are building web apps.
Some work entirely in Julia.
Some spend their day writing Quarto documents.
No single set of built-in features covers all of that well, and it shouldn't have to.

There are already great examples available in the community.
[shiny-vscode](https://github.com/posit-dev/shiny-vscode) gives Shiny developers a workflow that goes straight through the API into their running session.
[positron-julia](https://github.com/TidierOrg/positron-julia), built by the TidierOrg team, does the same for Julia: an interactive console and language support that behave the way R and Python sessions already do in Positron.

Each of these extensions are built for different workflows, different kinds of users, and none of it feels bolted on.
That's what the API is for: it lets Positron flex to fit whatever you're actually doing, while staying one IDE underneath it.

## What extensions let you do

Positron extensions build on the standard VS Code extension model, then add APIs that reach into the parts of a data science session VS Code doesn't know about --- the active R or Python console, execution state, database connections.
That's the piece that makes the flexibility real instead of cosmetic.
An extension isn't limited to changing how things look or adding a menu item; it can ask what's running, send code into a live session, or register a way for Positron to talk to a new kind of data source.
The API is the reason these can feel like part of Positron, instead of a plugin sitting on top of it.

## Why an extension, and not something else

There are two other ways to solve this kind of problem, and both cost you something.
Positron could try to build every workflow in directly --- Julia support, Shiny tooling, Quarto authoring, and whatever comes after that --- but that means shipping features most people don't need and never quite keeping pace with what any one community actually wants.
Or you could build a standalone tool that lives outside the editor entirely, which solves your specific case but gives up the thing that made Positron worth building for in the first place: a session you can actually reach into.

An extension is the middle path.
It only ships to the people who install it, so Positron's core doesn't have to carry every workflow.
And because it's written against the same API that powers Positron's own features, it can be just as integrated as anything built-in --- reading from the console, running in the session, showing up where you'd expect.
You get the fit of a custom tool without giving up the parts of the IDE that made you want to build inside it instead of next to it.

## Building and testing your extension

The fastest way to start is the [Positron extension template](https://github.com/posit-dev/positron-extension-template).
Click "Use this template" and you get a working extension with a demo command, a test suite, and a CI workflow already wired up.

### Use the API package

A Positron extension is a VS Code extension with one extra dependency: [`@posit-dev/positron`](https://github.com/posit-dev/positron-api-pkg).
It gives you TypeScript types for the Positron API and a safe way to ask for it at runtime.

``` typescript
import * as vscode from 'vscode';
import { tryAcquirePositronApi } from '@posit-dev/positron';

export function activate(context: vscode.ExtensionContext) {
    const positron = tryAcquirePositronApi();

    if (positron) {
        // Running in Positron: run code in the user's session
        positron.runtime.executeCode('python', 'print("Hello from my extension!")', true);
    } else {
        // Running in VS Code: fall back to something that works everywhere
        vscode.window.showInformationMessage('Hello from my extension!');
    }
}
```

`tryAcquirePositronApi()` returns the API in Positron and `undefined` everywhere else.
That one check is what lets you publish a single extension that works in VS Code and does more in Positron.
shiny-vscode does exactly this: a Shiny app opens in the Viewer pane in Positron and in a browser in VS Code.

### Try it by hand

Open your extension folder in Positron and press <kbd>F5</kbd>.
A second Positron window opens with your extension loaded, and you can set breakpoints in the first one.
This is the quickest loop while you're building.

### Test it against a real Positron

Manual testing doesn't tell you when a new Positron release changes something your extension depends on.

Positron publishes a downloadable build for macOS, Windows, and Linux with every release, and [`@posit-dev/positron-test-electron`](https://github.com/posit-dev/positron-test-electron) downloads it and runs your tests inside it:

``` javascript
import { runTests } from '@posit-dev/positron-test-electron';

const code = await runTests({
    channel: 'stable', // or 'daily', or pin an exact version
    extensionDevelopmentPath: extensionRoot,
    extensionTestsPath: compiledTestEntryPoint,
});
process.exit(code);
```

The tests are ordinary Mocha tests, except the Positron API is real:

``` typescript
import * as assert from 'assert';
import * as vscode from 'vscode';
import { tryAcquirePositronApi } from '@posit-dev/positron';

suite('My extension in Positron', () => {
    test('activates with the Positron API available', async () => {
        const positron = tryAcquirePositronApi();
        assert.ok(positron, 'the Positron API should be available');

        const extension = vscode.extensions.getExtension('my-publisher.my-extension');
        await extension?.activate();
        assert.ok(extension?.isActive);
    });
});
```

By default the test build runs with Positron's bundled extensions turned off, so your extension is tested on its own.
Set `disableExtensions: false` if your tests need them, for example to start an R or Python session.

### Run it in CI

The [`setup-positron`](https://github.com/posit-dev/setup-positron) GitHub Action runs the same command on every pull request:

``` yaml
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
      - run: npm ci
      - uses: posit-dev/setup-positron@v1
        with:
          positron-channel: stable
          # Positron needs a display server on Linux
          run: xvfb-run -a npm run test-positron
```

Both extensions from the top of this post now test this way: see the Positron tests in [shiny-vscode](https://github.com/posit-dev/shiny-vscode/tree/main/src/test/positron) and [positron-julia](https://github.com/TidierOrg/positron-julia/tree/main/src/test/positron).
So do Quarto, Publisher, and Posit Assistant.
It paid off right away.
The first CI run in `shiny-vscode` failed because the extension's copy of the Positron types described a value as a number that Positron had been sending as a string for months.
Nothing was broken yet, but a fallback path would have sent Positron a value it didn't understand.
That kind of drift is invisible until you run against the real thing.

## Try it yourself

1.  **Start from the template.** Go to the [Positron extension template](https://github.com/posit-dev/positron-extension-template), click "Use this template," and clone your new repository.
2.  **Run the demo.** Open the folder in Positron, press <kbd>F5</kbd>, and run the demo command in the second window. Then set a breakpoint in the first window and watch it hit.
3.  **Run the tests against a real Positron.** Install [`@posit-dev/positron-test-electron`](https://github.com/posit-dev/positron-test-electron) and run `npm run test-positron` locally. The first run downloads a Positron build, so give it a few minutes.
4.  **Turn on CI.** Copy the workflow from the [`setup-positron`](https://github.com/posit-dev/setup-positron) section above into `.github/workflows/`, and open a pull request to see it run.
5.  **Read a real extension.** Browse [shiny-vscode](https://github.com/posit-dev/shiny-vscode) or [positron-julia](https://github.com/TidierOrg/positron-julia), starting with their Positron test folders, to see how a shipping extension is structured and tested.

For reference, the [VS Code extension API documentation](https://code.visualstudio.com/api) covers the base model that Positron extensions build on, and the [`@posit-dev/positron` API package](https://github.com/posit-dev/positron-api-pkg) has the Positron-specific types.

## Conclusion

Positron extensions let you build the workflow you need without forking the IDE or waiting for it to ship in core. Because they use the same API as Positron's own features, they can reach live R and Python sessions and feel like part of the editor.

Testing is what keeps that promise over time. Running your tests against the latest Positron build in CI catches changes that manual testing would miss. The template gives you the test suite and CI workflow from day one, so the cheapest time to start testing is right now, before your first release.
