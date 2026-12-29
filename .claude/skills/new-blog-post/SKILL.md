---
name: new-blog-post
description: Create a new blog post with proper frontmatter and structure
user-invocable: true
disable-model-invocation: true
---

# New Blog Post Creator

Creates a new post skeleton in `_posts/`. The rules for voice and frontmatter are in
`.claude/blog-style-contract.md`; the rules for evidence are in
`.claude/blog-review/checklist.md`. Read both before filling anything in.

## Workflow

1. **Get post details from the user:**
   - Title (required): specific, topic keyword first, 65 characters or fewer. No
     "Mastering", "Comprehensive Guide", "Ultimate", "Deep Dive".
   - Description: one complete sentence, 140 to 160 characters, with the primary keyword
     and the concrete payoff.
   - Tags: 3 to 6, lowercase-kebab, from the canonical list in the contract.
   - Categories: one or two of Engineering, DevOps, Rails, Database, AI, Security, Notes.

2. **Check for an existing post on the topic** (`grep -ril "<keyword>" _posts`). If one
   exists, tell the user; extending or linking it is usually better than a second post.

3. **Generate the filename:** `_posts/YYYY-MM-DD-{slug}.md` with today's date. The slug is
   the URL and can never be renamed after publishing, so check it for typos and keep it
   short. No second date in the slug.

4. **Create the post with this template:**

```markdown
---
title: "{TITLE}"
date: {YYYY-MM-DD}
author: "Joey Wang"
description: "{DESCRIPTION}"
categories: [{CATEGORIES}]
tags: [{TAGS}]
---

{Open on the concrete problem and what it cost. No H1: the theme renders the title.}

## {What happened / what I was trying to do}

{The actual error text, command, config, or output. Versions of everything involved.}

## {What I tried, including the wrong first guess}

## {What fixed it, and how to verify}

## {When not to do this / the trade-off}

{Close with the judgment or lesson in a couple of sentences. No "Conclusion" or
"Key Takeaways" section that restates the headings.}
```

   The headings above are prompts, not fixed titles. Write descriptive H2/H3 headings for
   the actual content. No emojis in headings or bullets. No em dashes.

5. **Never fill placeholders with invented material.** Anecdotes, numbers, sample output
   and benchmark figures come from the user or from something that was run. If the user has
   not supplied them, leave the placeholder and ask.

6. **After creation:**
   - Show the file path.
   - Remind the user to preview with `bundle exec jekyll serve`.
   - Remind them to run `python3 .claude/blog-review/audit.py _posts 12` before publishing.

## Example

User: `/new-blog-post "Rails N+1 queries that includes does not fix"`

Creates: `_posts/2026-03-26-rails-n-plus-one-includes-does-not-fix.md`

```yaml
---
title: "Rails N+1 queries that includes does not fix"
date: 2026-03-26
author: "Joey Wang"
description: "Three N+1 patterns in Rails that survive includes, shown in real query logs, with the preload or query change that removes each one."
categories: [Rails]
tags: [rails, performance, database, postgresql]
---
```
