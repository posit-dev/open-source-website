# Blog Post Instructions

For full authoring guidance — post placement, format choice, environments, previewing — see `_authoring-guide.md` in this directory.

To create a new post, use the `new-post` skill — it handles branch creation, scaffolding, frontmatter inference, and environment setup interactively. Only scaffold manually if the skill is unavailable.

For porting guidance, see `_porting-notes.md` (how to port) and `_editing-ported-posts.md` (working with ported posts).

## Validation

Use the `check-post` skill to validate a post's frontmatter interactively — it runs `scripts/validate-blog-posts.py`, reports issues, and can offer fixes. CI also runs this automatically on PRs that touch `content/blog/**`.

## Required Metadata

Every post must have:

| Field | Purpose |
|-------|---------|
| `title` | Post title |
| `date` | Publication date (`YYYY-MM-DD`) |
| `people` | Author full names (list) |
| `description` | 1-2 sentences; shown in card listings, under the post hero, and in social previews |
| `image` | Thumbnail/hero image filename; 1920×1080 PNG or JPG recommended (16:9); GIF is supported and animation will play |
| `image-alt` | Alt text for the image — describe what it shows, not just "screenshot" |
| `image-video` | Optional hero video filename (mp4). On the post page the hero autoplays it muted (once, unless `image-video-loop: true`) with `image` as the poster; `image` is still what the listing card and social previews show |
| `topics` | Fixed set — see below |
| `software` | Projects the post is about; use folder names from `content/software/` |
| `languages` | Programming languages (R, Python, etc.) |

**On `image` and `image-alt`:** The site can auto-discover images but falls back to the post title for alt text, which is poor for accessibility. Always set both explicitly.

## Taxonomies

### `topics` (required)

Use the fixed set defined in `data/topics.yaml` — these power the blog filter UI.

### `software` (required)

Which projects the post is about (not a category substitute). Use the folder name from `content/software/`, e.g. `ggplot2`, `quarto`, `great-tables`. Links to `/software/<name>/`.

### `other_software` (optional)

Software the post is about that has no page in `content/software/` (e.g. `Polars`, `knitr`, `Apache Arrow`). Use the display name. These aren't a taxonomy, so Hugo doesn't create pages for them; they render as greyed-out, non-clickable pills before the linked `software` pills. Don't use this for software that does have a page; use `software` instead.

### `languages` (required)

R, Python, etc. Links to `/languages/<name>/`.

### `events` (optional)

Related conferences/events, e.g. `posit-conf-2025`. Links to `/events/<name>/`.

### `resources` (optional)

Related resource types: tutorials, videos, cheatsheets, webinars. Links to `/resources/<name>/`.

### `tags` (optional)

Freeform. Avoid duplicating `software` or `topics` values.

## Optional Metadata

| Field | Purpose |
|-------|---------|
| `slug` | Override URL — use to preserve URLs when reorganizing folders |
| `nohero` | Boolean, hides the hero image |
| `hidesubscription` | Boolean, hides the subscription CTA |
| `photo.url` / `photo.author` | Stock photo attribution |
| `canonical_url` | Set only when another site's copy is the canonical version (e.g. the same post on `posit.co/blog`); the `<link rel="canonical">` tag and JSON-LD then point there. Omit for the default: our page is canonical (self-referencing tag). |
| `code-line-numbers` | Boolean, turns on line-number gutters for every code block on the page |

## Project Blog Listing

| Field | Purpose |
|-------|---------|
| `source` | Project blog this post belongs to. Drives inclusion on the project blog listing pages (e.g. `/blog/q/tidyverse/`) — older project blog URLs (e.g. `tidyverse.org/blog/`) redirect there, so a new post about one of these projects should set `source` to keep appearing for those readers. Required for all ported posts (must match `ported_from`; full set: `positron`, `tidyverse`, `ai`, `shiny`, `great_tables`, `plotnine`, `pointblank`, `quarto`, `education`, `rstudio`). New posts use the actively published subset: `positron`, `tidyverse`, `ai`, `shiny`, `great_tables`, `plotnine`, `pointblank`, `quarto`. (`education` and `rstudio` are reserved for ported posts.) |

## Porting Metadata

Used to identify and track posts ported from legacy blogs. Do not add to new posts.

| Field | Purpose |
|-------|---------|
| `ported_from` | Source blog: positron, tidyverse, ai, shiny, great_tables, plotnine, pointblank, quarto, education, rstudio |
| `port_status` | Progress: `raw`, `in-progress`, `review`, `complete` |

**Tracking page:** `/blog/all/` shows porting progress and metadata completeness.

## URL Structure

By default, the folder name becomes the URL: `blog/my-post/` → `/blog/my-post/`

To override (e.g., when organizing into subfolders without changing URLs):
```yaml
slug: original-post-slug
```

## Exploring Post Metadata

`scripts/extract-blog-metadata.R` extracts frontmatter from all blog posts to JSON, which is useful for bulk queries across the post corpus.

```sh
Rscript scripts/extract-blog-metadata.R > posts.json
```

**Don't leave `posts.json` inside `content/` — Hugo will try to process it and fail.** Write it outside the content tree, or delete it when done.

Each entry in the JSON array has:

```json
{
  "md_path": "content/blog/ported/tidyverse/my-post/index.md",
  "source_path": "content/blog/ported/tidyverse/my-post/index.qmd",  // null if no source file
  "frontmatter": {
    "title": "My Post",
    "date": "2025-01-15",
    "people": ["Jane Smith"],
    "topics": ["Visualization"],
    "software": ["ggplot2"],
    ...
  }
}
```

`source_path` is populated if a `.qmd`, `.Rmd`, `.Rmarkdown`, or `.ipynb` file exists alongside the rendered `.md`. It is `null` for posts with no source file.

Pipe through Python for quick queries, e.g. to find posts missing a description:

```sh
Rscript scripts/extract-blog-metadata.R | python3 -c "
import json, sys
for p in json.load(sys.stdin):
    if not p['frontmatter'].get('description'):
        print(p['md_path'])
"
```
