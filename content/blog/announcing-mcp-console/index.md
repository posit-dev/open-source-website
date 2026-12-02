---
title: Announcing MCP Console
date: 2026-12-02
people:
  - Tomasz Kalinowski
description: An interactive data workbench for AI agents
image: mcp-console-hero.gif
image-alt: >-
  MCP Console analyzing penguin data with R, SQL, and Python, alongside a
  scatterplot of body mass and flipper length.
topics:
  - Artificial Intelligence
other_software:
  - MCP Console
languages:
  - R
  - Python
  - SQL
source: ai
---


<!-- fmt: wrap=sentence -->

What tools does an agent need to work with data?
How can we give agents those tools safely?

Decades of effort have gone into building rich interactive environments for people who work with data in R, Python, and SQL.
Which of the affordances of these environments are also useful to agents?
What new affordances would be useful, both to agents and to the people supervising them?
And which of these tools will continue to make sense as models get smarter?

We're pleased to introduce MCP Console, a new open-source project that explores these questions.
It gives agents access to persistent, sandboxed sessions with R, Python, and SQL runtimes.
It provides agents a powerful environment for working with data, safely and efficiently.

MCP Console is a standalone binary written in Rust that runs on macOS, Linux, and Windows.
It integrates with MCP-compatible clients such as Codex, Claude Code, and Pi, as well as libraries and SDKs for building AI-powered applications, such as Ellmer, Chatlas, the Anthropic SDK, and the Codex SDK.

[Get started with MCP Console](https://posit-dev.github.io/mcp-console/getting-started/)

## An interactive session for your agent

"Finding the question is often more important than finding the answer," [wrote John Tukey in 1980](https://doi.org/10.1080/00031305.1980.10482706).
An analyst rarely knows at the outset all the steps an analysis will involve, since what they discover along the way informs what they do next.

This is why so many of the tools analysts prefer, like REPLs and notebooks, are designed to make it trivial to ask another question.
They are built around a stateful session, where data and intermediate results persist between turns.

In contrast, asking another question is much more involved for an agent working through a shell tool.
Each time the agent wants to run a snippet of R or Python code, it typically starts a fresh process.
Even a simple follow-up can mean editing a script or resubmitting code from previous turns, reloading the data, and repeating preprocessing steps --- wasting time, compute, tokens, and context redoing work every turn.

When asking questions is expensive, fewer questions get asked.
Making it cheaper to ask questions doesn't just make the analysis faster; it can also lead to a different and better analysis.

## An interface for agents

There is already a rich set of facilities for interactive sessions, built and refined over decades by and for people who work with data.
R and Python come with help systems, debuggers, introspection tools, package management facilities, ways of working with plots, and so on.

Many of these are a natural fit for agents, and not just because models already know how to use them (these tools have been around long enough that examples of their use are likely abundant in the training data).
They have stood the test of time as tools for working with data through a largely text-based, turn-based interface.
As it happens, that's also how agents interact with their tools.

Simply giving an agent a terminal running an interactive R or Python session, however, falls short in a few ways.
The agent or its tooling has to infer when a computation has finished, often by polling the terminal, parsing prompts, or waiting longer than necessary.
Other facilities, such as tab completion, aren't particularly useful to agents in their existing form.

Console embeds the runtimes directly, giving it access to their internal state.
It can report whether a runtime is idle, busy, or waiting for input, and return results as soon as they're available, without parsing prompts or waiting for terminal output to settle.

We've also adapted many of the runtimes' interactive facilities to the way agents work.
Agents can browse help pages and vignettes without the repeated text that comes from navigating a pager designed for humans.
Custom hooks into the graphics systems capture and return plots as images, so agents can see and refine the plots they produce.
An agent can drive a debugger, step through code, and inspect live objects.
To protect agents from unintentionally flooding their own context, Console truncates large outputs but saves the full output to files that agents can read selectively.

### Long-running computations and parallel sessions

Console lets an agent manage multiple sessions in parallel.
An agent can start a long-running computation in one session and continue working in another.
It can monitor the computation's progress, interrupt it, or restart a hung session.
It can also pursue several lines of inquiry concurrently, each in its own session.

## Which language?

R?
Python?
SQL?

It's the same question analysts have faced for years, and [one we've written about before](https://posit.co/blog/r-vs-python-what-s-the-best-for-language-for-data-science).

For many tasks, any of these languages will do.
But some things are simply [easier to express in one language than another](https://www.paulgraham.com/avg.html).
Sometimes it's because of the language itself, sometimes because of a package, and sometimes because of the idioms that have developed within a language's community.

This idea has motivated much of our work on language interoperability over the years, from the introduction of [reticulate](../../blog/2018-03-26_reticulate-r-interface-to-python/) in 2018 to our [collaboration on Apache Arrow](../../blog/2018-04-19_arrow-and-beyond/).
The easier we make it to move between languages, the more freely we can draw on the strengths of each and the work of their respective communities.

With agents, we have an opportunity to take this idea further.
For most people, how well they know a language and its ecosystem weighs heavily in their choice of language.
Today's models, however, can write perfectly adequate code in R, Python, SQL, and most other common languages.
For an agent, as for a polyglot programmer equally proficient in several languages, the choice can be guided more by the tooling available than by familiarity with any particular language.

How fine-grained that choice can be depends on the cost of moving between languages.
If the switching cost is low enough, the choice can be made anew at each step of an analysis.
There is a parallel in human languages: people who speak multiple languages often [switch languages mid-sentence](https://aclanthology.org/2024.scil-1.25/) when what they want to say is easier to express in another language.

MCP Console embeds R, Python, and SQL runtimes in the same process.
An agent can create a data frame in R, query it directly with SQL, and work with it in Python, without writing intermediate files or reloading the data.
Native bridges move data between the runtimes efficiently, often without copying it, by sharing views of the same underlying buffers.
The agent can switch to another language for a single operation and then switch back.

The SQL interface uses an in-memory DuckDB database by default, and can also use existing database connections from R or Python.

Of course, your own familiarity with a language remains an important consideration, especially if you intend to develop or maintain the resulting code.
An instruction as simple as "All else being equal, prefer R because I'm more familiar with it" can guide the agent's choices.
Console makes it easy for agents to work across languages, but works equally well as a pure R, Python, or SQL REPL.

[Sessions and languages](https://posit-dev.github.io/mcp-console/builtin_runtime/)

## Packages and environments

A data analysis environment is much more than its language runtime.
Much of what makes R and Python useful for working with data comes from the packages developed by their communities.

It's rarely possible to anticipate all the packages an analysis will need.
An interesting question might come up halfway through that calls for a particular statistical method, visualization, or file reader.
Agents, like analysts, benefit from having a breadth of tools to draw on as the need arises.

Console lets agents request packages as they work, even when the runtime has no network access or permission to write to package libraries.
An agent can declare package requirements alongside its code, and Console prepares the dependencies in a separate sandbox with its own permissions before evaluation.
Compatible packages can be added without restarting the session or losing the work already in memory.

By default, Console manages its own Python environment and separate R package libraries, so the agent's package installations don't alter the environments you use for other work.
It prepares a starter set of packages, including NumPy, pandas, and Matplotlib for Python and tidyverse packages for R.
You can also point Console at an existing Python environment.

[Packages and environments](https://posit-dev.github.io/mcp-console/requirements/)

## Power and safety

So far, we've described a workbench that gives agents full R and Python runtimes and access to the large ecosystems of packages built around them.
These are powerful tools: without constraints, they give agents the ability to execute arbitrary native code, run shell commands, access the filesystem, and make network requests.

An agent might run code that overwrites source data, deletes files unrelated to the task, or exposes sensitive information.
This could happen because the model misunderstood a request, was misled by something it read, or loaded a package containing malicious code.

If we want to leave an agent working unattended, instructions about what it should or shouldn't do are not enough.
We need firm limits on what its code can access and change outside the runtime.

Console runs the agent's code in an operating-system sandbox.
The boundaries it establishes are walls, not signposts for the model: limits on file and network access are enforced independently of the agent's decisions.
These restrictions apply equally to the code the agent writes, the packages it loads, and any subprocesses it starts.
The agent is free to explore and manipulate data within its session, while decisions about what it can access and change outside the session remain up to you.

By default, Console uses a built-in sandbox policy named `read_only`.
Under this policy, agents can read files accessible to your account and work in private temporary storage, but cannot create, modify, or delete files elsewhere, nor can they access the network.

Console also ships with a built-in `workspace` policy designed for ordinary project work.
It extends the `read_only` policy by allowing agents to create, edit, and delete files in the project directory, with exceptions for sensitive locations such as `.git` and agent configuration files.
Filesystem modifications outside the project and private temporary storage remain restricted, and network access is configured separately.
This is the default policy in project configurations created with `mcp-console config init`.

The built-in policies are starting points for a more extensive configuration system that supports layering global and project policies.
You can grant write access to selected directories, deny reads from sensitive paths, configure temporary storage, and allow network access to selected domains through a proxy.

[Sandbox and trust](https://posit-dev.github.io/mcp-console/sandbox/) · [Configuration](https://posit-dev.github.io/mcp-console/configuration/)

## Keeping a journal

A scientist's notebook is as much a tool for doing science as it is a record of it.
It's a scratchpad for planning an investigation, a ledger for tracking progress and recording findings as the work unfolds, and a durable record once it's complete.
The scientist or their colleagues can return to it to retrace how a result was discovered, revisit earlier lines of inquiry, and develop the work further.

We think it makes sense for agents to have this kind of notebook too.

By default, Console records every session as it happens, capturing code, outputs, plots, timings, and runtime events.
The agent can also add notes alongside or between code submissions, treating the recording as an append-only journal.
It can jot down observations, hypotheses, tentative conclusions, and leads worth pursuing.
By capturing free-form prose alongside code and results, Console provides a readable account of the investigation, preserving the false starts and dead ends as well as the discoveries.

The journal is also a way for you to engage with the work the agent is doing.
Rather than relying solely on the agent's summary, you can see how it prepared the data, examine the code and intermediate results, and see what other approaches it tried.
You might find something in the journal that prompts another question, or you might want to take up a line of inquiry yourself.

Console makes session recordings available in several forms.
A structured JSONL event log lends itself to programmatic monitoring, tracing, debugging, and model evaluation.
A Markdown document brings together the code, notes, and results in a readable account of how the investigation unfolded.
A Quarto (`.qmd`) projection captures the analysis in a reproducible document, complete with package requirements declared inline; you can use `ir render session-transcript.qmd` to prepare the session packages and render the report.
Either the Markdown or Quarto document can also serve as a starting point for a report that you and the agent can review, refine, and develop further.

[Recordings and reports](https://posit-dev.github.io/mcp-console/recording/)

## Equip your own agent

We've designed MCP Console to be easy to integrate into other AI-powered applications.
Console provides the data workbench for your agent.
It manages persistent sessions, package environments, sandboxing, and session recordings, and provides an agent-facing interface to the runtimes and their interactive facilities.

You're free to use whatever model, SDK, or framework suits your application and manage the conversation however you like.

Console also lets you tailor the interface presented to the agent: you can choose which languages and tool arguments to expose and customize the accompanying tool descriptions and prompts.
You can initialize sessions with preloaded datasets or database connections and configure the sandbox permissions to suit your application.
A database assistant, for example, might expose only SQL over a read-only database connection.

MCP Console is a standalone binary written in Rust that runs on macOS, Linux, and Windows.
It works with any MCP client, and its R and Python packages make it easy to integrate with a variety of libraries, agent frameworks, and model provider SDKs, including [Ellmer](https://posit-dev.github.io/mcp-console/r-guide/), [Chatlas](https://posit-dev.github.io/mcp-console/python-guide/#choose-a-model-integration), the Anthropic SDK, and the Codex SDK.

[Build on Console](https://posit-dev.github.io/mcp-console/build/)

## General-purpose tools

One of the questions we posed at the beginning of this post was which tools will continue to make sense as models get smarter.

Giving an agent a general-purpose language runtime means we don't have to anticipate everything it might want to do with data and build a tool for each task.
An agent with access to R and Python has at its disposal decades of work by their communities, as well as the ability to combine those tools in new ways and write tools of its own.

As models get better at programming and working with data, they can make increasingly sophisticated use of the same environment.
The range of things an agent can accomplish with Console can grow considerably without the interface we present to the agent having to change at all.


## Get started

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) if you don't already have it.

To use Console with an MCP-compatible client, register `uvx mcp-console serve` as a stdio MCP server.
For clients that use an `mcpServers` configuration, this looks like:

``` json
{
  "mcpServers": {
    "console": {
      "command": "uvx",
      "args": ["mcp-console", "serve"]
    }
  }
}
```

For Codex and Claude Code, we also provide one-time setup commands that configure the client for you and make Console available across your projects.

For Codex:

``` sh
uvx mcp-console configure-client codex
```

For Claude Code:

``` sh
uvx mcp-console configure-client claude
```

Restart your client and you're ready to go.
Python and SQL work out of the box.
To use R, you'll need to have R installed separately.

A good way to get a feel for Console is to try it with an analysis you're already working on.
Ask your agent to explore some data using Console, follow up on something you find interesting, and have a look at the session recording.

[Install and connect](https://posit-dev.github.io/mcp-console/clients/) · [Source and issues](https://github.com/posit-dev/mcp-console)
