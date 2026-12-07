---
title: httr2 1.4.0
date: 2026-12-07T00:00:00.000Z
people:
  - Hadley Wickham
description: >
  httr2 1.4.0 is a security-focussed release, prompted by an LLM-assisted audit.
  It introduces deferred secrets, which keep credentials out of printed output
  and saved objects, and tightens up a handful of other rough edges.
image: featured.jpg
image-alt: >-
  Three scuffed Major League baseballs in a row on a concrete ledge, the nearest
  in sharp focus and the others blurred against an out-of-focus crowd.
topics:
  - Best Practices
software:
  - httr2
languages:
  - R
source: tidyverse
hidesubscription: false
photo:
  url: https://unsplash.com/photos/gNYQxI5ufII
  author: Lesly Juarez
---


We're pleased to announce the release of [httr2](https://httr2.r-lib.org) 1.4.0. httr2 makes it easy to work with web APIs from R, providing a pipeable interface for building requests and a suite of tools for processing the responses.

Get it now:

``` r
# install.packages("pak")
pak::pak("httr2")
```

This release is mostly about security. LLMs have made it SO much easier to find security problems in code, and I want to do my best to ensure that I'm the one finding them. For this release, I used both Claude and Codex to hunt for problems so that I could fix them. To be clear, I don't know of any exploits, and in my opinion none of the problems I found were major. But the hunt did reveal that httr2 lacked a solid framework for handling secrets, along with a handful of smaller issues around caching and file permissions.

This post introduces httr2's new system for keeping secrets secret, rounds up the smaller security fixes, and then covers the other improvements and lifecycle changes. See the full list of changes in the [release notes](https://github.com/r-lib/httr2/releases/tag/v1.4.0).

## Deferred secrets

Almost every API requires a credential, like an API key, a token, or a password. Your code needs access to it, but nobody else should see it. Credentials can leak in three ways:

- **Code**: if you paste a key into a script, it ends up in your git history; if you type it in the console, it ends up in your R history.
- **Output**: if you print a request (e.g. with `print()`, `req_dry_run()`, or `req_verbose()`), a secret might end up in a log file, a rendered document, or a bug report.
- **Saved objects**: responses, errors, and `last_request()` all carry the full request. That means credentials reach disk whenever those objects are saved, whether you do it explicitly (e.g. `saveRDS()`) or implicitly (e.g. via knitr caching or targets).

httr2 1.4.0 tackles these with one idea: instead of giving httr2 the secret itself, you give it a recipe to get the secret, i.e. a deferred secret. httr2 follows the recipe only when the request is performed, and redacts the secret everywhere else. The simplest recipe is `secret_envvar()`, which reads an environment variable at perform time:

``` r
req <- request("https://example.com") |>
  req_auth_bearer_token(secret_envvar("EXAMPLE_TOKEN")) |>
  req_body_json(list(
    username = "hadley", 
    password = secret_envvar("PASSWORD")
  ))

req
#> <httr2_request>
#> POST https://example.com
#> Headers:
#> * Authorization: <REDACTED (env: EXAMPLE_TOKEN)>
#> Body: JSON data

req |> req_dry_run()
#> POST / HTTP/1.1
#> accept: */*
#> accept-encoding: deflate, gzip
#> authorization: <REDACTED>
#> content-length: 61
#> content-type: application/json
#> host: example.com
#> user-agent: httr2/1.3.0.9000 r-curl/8.2.0 libcurl/8.14.1-DEV
#> 
#> {
#>   "username": "hadley",
#>   "password": "<REDACTED (env: PASSWORD)>"
#> }
```

For credentials stored somewhere else, use a zero-argument function. This makes it easy to plug in a credential store like keyring, or a secret manager's command-line tool:

``` r
request("https://example.com") |>
  req_headers(`X-API-Key` = \() keyring::key_get("example"))
```

If you already have the value in hand, wrap it in `secret_value()`. This holds the value in a weak reference so it's never saved to disk. The tradeoff is that if you save a request and load it again, the value is gone, and performing the request throws an error.

All three kinds of secret work in all the places you're likely to need a credential: `req_headers()`, `req_auth_basic()`, `req_auth_bearer_token()`, `req_auth_aws_v4()`, `req_body_json()`, `req_body_multipart()`, and `oauth_client()`. Secrets in bodies get the same protection as secrets in headers: `req_verbose()` (and hence `req_perform(verbosity = 2/3)`) redacts them, so they can't leak into logs and bug reports.

When you need to see the actual value, every function that displays a request (`print()`, `req_dry_run()`, `req_verbose()`, `httr2_translate()`, `req_get_headers()`, and `req_get_body()`) now has the same `secrets` argument, which you can set to `"reveal"`. For example:

``` r
req |> req_dry_run(secrets = "reveal")
#> POST / HTTP/1.1
#> accept: */*
#> accept-encoding: deflate, gzip
#> authorization: Bearer token123
#> content-length: 55
#> content-type: application/json
#> host: example.com
#> user-agent: httr2/1.3.0.9000 r-curl/8.2.0 libcurl/8.14.1-DEV
#> 
#> {
#>   "username": "hadley",
#>   "password": "you'llneverguessthis"
#> }
```

To learn more, including advice on where to store your secrets and how to manage secrets when developing a package, read the updated [Managing secrets](https://httr2.r-lib.org/articles/secrets.html) article.

## Smaller security roundup

As well as deferred secrets, this release fixes a handful of smaller security issues:

- The on-disk OAuth token cache and `req_cache()` create directories with mode `700` and files with mode `600`, so other users on the same machine can't read them.

- `req_cache()` no longer saves the request (which might contain a password) alongside the cached response, and it respects the `Vary` header. Note that `req_cache()` is a private cache: **it's your responsibility to make sure it isn't shared between users**. If you point several users at the same cache directory, one user could be served a response that was meant for another.

- OAuth token cache keys include the parameters that affect the token you get back, like `scope`, so a token cached for one scope is no longer reused for another.

- `req_url_query()`, `url_modify_query()`, and `req_cookies_set()` throw an error for `obfuscated()` values (httr2's lightly scrambled secrets for use in package code). Previously they sent the scrambled text instead of the real value.

- `resp_stream_aws()` checks checksums for each event and errors on an invalid stream instead of hanging forever.

- `secret_decrypt()` and `secret_read_rds()` throw an informative error when decryption fails, which usually means you've used the wrong key.

## Other improvements

This release includes one new feature: `resp_body_multipart()`, which parses a multipart response body (e.g. `multipart/byteranges`) into a list of responses, one per part (thanks [@LTLA](https://github.com/LTLA)). I also squeezed in a few other improvements not related to security:

- `resp_body_json()` and other `resp_body_*()` functions match content types case-insensitively, so inputs like `Content-Type: Application/JSON` no longer error (thanks [@dylanpulver](https://github.com/dylanpulver)).

- Several performance improvements:

  - `req_body_json()` is faster for large bodies (thanks [@kaipingyang](https://github.com/kaipingyang)).
  - `resp_body_raw()` and similar functions read large bodies from `req_perform_connection()` in linear rather than quadratic time (thanks [@ptweezy](https://github.com/ptweezy)).
  - `req_perform_connection()` returns as soon as the response headers arrive, rather than waiting for the first bytes of the body.

- `req_perform_promise()` is more reliable: it respects the request timeout, starts queued requests promptly, and throws an informative error instead of leaving promises hanging forever when something goes wrong (thanks [@JamesHWade](https://github.com/JamesHWade)).

- `req_url_query()` and `url_modify_query()` keep existing query values when you modify other parameters (thanks [@Sinkleberg](https://github.com/Sinkleberg)), and no longer round numbers to 7 significant digits (thanks [@m-muecke](https://github.com/m-muecke)).

## Lifecycle changes

Finally, a few changes to be aware of when upgrading. The `warn` argument of `resp_stream_lines()` has been removed, so code that uses it will now throw an error. The following are deprecated, but keep working for now and warn you so you have time to update your code:

- The various arguments for controlling redaction (`obfuscated`, `redact_headers`, `redact`, and `redacted`) are deprecated in favour of the new `secrets` argument.
- `req_perform_stream()` is now fully deprecated; use `req_perform_connection()` instead.

## Acknowledgements

A big thanks to everyone who contributed to this release by filing issues, discussing ideas, and contributing code:
[@chenyangsu](https://github.com/chenyangsu), [@dylanpulver](https://github.com/dylanpulver), [@gaborcsardi](https://github.com/gaborcsardi), [@hadley](https://github.com/hadley), [@JamesHWade](https://github.com/JamesHWade), [@kaipingyang](https://github.com/kaipingyang), [@LTLA](https://github.com/LTLA), [@m-muecke](https://github.com/m-muecke), [@ptweezy](https://github.com/ptweezy), [@Sinkleberg](https://github.com/Sinkleberg), [@weswc](https://github.com/weswc), and [@wikisqueaks](https://github.com/wikisqueaks).
