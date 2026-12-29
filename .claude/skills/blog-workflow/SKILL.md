---
name: blog-workflow
description: End-to-end blog post workflow - from idea to published post with social media content
user-invocable: true
disable-model-invocation: false
---

# Blog Workflow - Full Automation

This skill orchestrates the entire blog post creation process. You provide creative input (topic, ideas, opinions), and the system handles structure, writing, review, and publishing.

## Workflow Overview

```
1. Capture Your Input (topic, experiences, opinions)
   ↓
2. Draft the Post (from supplied material only)
   ↓
3. Auto-Review for Quality
   ↓
4. Generate Social Media Posts
   ↓
5. Preview & Publish Guidance
```

---

## Phase 1: Capture Your Creative Input

Ask the user for:

### Required Information
1. **Topic/Title**: What are you writing about?
2. **Your Take**: What's your opinion or unique angle?
3. **Personal Experience**: Have you tried this? What happened?

### Optional But Valuable
4. **Key Failure Story**: Did something go wrong? What did you learn?
5. **Specific Costs/Numbers**: Any dollar amounts, time spent, metrics?
6. **Gotchas**: What surprised you or wasn't obvious?
7. **Target Audience**: Who is this for? (Rails devs, DevOps engineers, etc.)

### Example Prompt to User
```
Let's write a blog post! I need your creative input:

1. **Topic**: What are you writing about?
   Example: "Setting up Kubernetes monitoring with Prometheus"

2. **Your Take**: What's your opinion or angle?
   Example: "Most guides overcomplicate it. Here's the minimal setup that actually works."

3. **Personal Experience**: Did you try this? What happened?
   Example: "I spent 2 days fighting Helm charts before realizing I could just use kubectl apply"

4. **Failure Story** (optional): What went wrong?
   Example: "First attempt cost me $200 in EC2 because I didn't set resource limits"

5. **Key Numbers** (optional): Any costs, time, metrics to share?
   Example: "Final setup: 30 minutes, $5/month, monitors 50 services"

6. **Gotchas** (optional): What surprised you?
   Example: "Prometheus scrape interval defaults to 1m - set it to 15s for alerts to work"
```

---

## Phase 2: Draft the Post

The voice and frontmatter rules are in `.claude/blog-style-contract.md`. The evidence rules
are in `.claude/blog-review/checklist.md`. Read both first. They override anything in this
file that seems to disagree.

### The one hard rule

Write only from what the user supplied in Phase 1 or what was run during this session.
Never invent an anecdote, a date, a dollar amount, hours spent, a metric, a benchmark
table, or sample output to make the post feel lived. If a section needs material the user
did not give, ask for it or leave the section out. A shorter true post beats a longer
plausible one.

If the user has not built or run the thing yet, say so in the post and frame it as a plan,
or suggest running it first.

### File creation
- **Filename**: `_posts/{TODAY}-{slug}.md`. The slug is the URL and cannot be renamed
  later: short, no typos, no second date.
- Before writing, search `_posts/` for an existing post on the topic. Link it, or propose
  extending it instead.

### Template

```markdown
---
title: "{Specific, keyword first, 65 chars or fewer}"
date: {TODAY}
author: "Joey Wang"
description: "{One complete sentence, 140 to 160 chars, keyword plus concrete payoff}"
categories: [{1-2 of: Engineering, DevOps, Rails, Database, AI, Security, Notes}]
tags: [{3-6 lowercase-kebab tags from the contract's list}]
---

{Open on the concrete problem and what it cost. No H1 in the body.}

## {What happened}

{The actual error text, value, command or config from the user. Versions.}

## {What I tried first, and why it was wrong}

## {What fixed it}

{Code that was run. Output that was pasted. How to verify it worked.}

## {The trade-off, and when not to do this}

{Close with the judgment in a couple of sentences.}
```

The headings are prompts. Write descriptive H2/H3 headings for the real content and drop
any section the user gave no material for.

### Style

- First person, plain declaratives, short sentences of varied length.
- No emojis in headings or bullets. No em dashes. No H1 in the body.
- No "Introduction", "Conclusion", "Key Takeaways" or "Best Practices" scaffolding.
- Banned vocabulary is listed in the contract (delve, crucial, robust, seamless, leverage,
  landscape, and so on).
- Avoid the tics that the last rewrite spread across the site: a `## The principle`
  closer, "actually" in headings ("What Actually Worked"), repeated "is not X. It is Y."
  sentences, "boring" as praise, an aphorism at the end of every section.
- State a limitation once, where it applies.
- Explain private names (project code names, internal tools) on first use, and replace
  internal identifiers from work codebases, hostnames and home-directory paths.
- Name the standard alternative and say when not to use this approach.

---

## Phase 3: Review

1. Run `python3 .claude/blog-review/audit.py _posts 12` and fix what it reports for the
   new post.
2. Run the leftovers grep from section 0 of the checklist. It must return nothing.
3. Check the draft against the checklist, in this order:
   - Every command, flag and API call exists and was run, or is marked untested.
   - Every number and anecdote traces to the user's input.
   - The title and description promise no more than the body delivers.
   - The claim fits in one sentence.
   - One ending, not three.
4. For an independent read, invoke the `content-reviewer` agent with the filename only.
   Do not tell it what you think of the post.

**Output to user:**
```
Post created: _posts/{DATE}-{SLUG}.md

Review:
- Lint: {clean | items}
- Unverified commands or claims: {list, or none}
- Material I left out because it was not supplied: {list, or none}

Ready for Phase 4 (social media posts)?
```

---

## Phase 4: Generate Social Media Posts

Create both Twitter and LinkedIn posts based on the article.

### Twitter Post

**Format:**
```
{HOOK - their contrarian opinion or failure}

{One-line summary}

Read how I {learned/fixed/discovered} this: {URL}

#{TAG1} #{TAG2} #{TAG3}
```

**Character limit:** Max 280 characters

**Example:**
```
Spent $200 learning Kubernetes monitoring the hard way.

Here's the 30-minute setup that actually works (and costs $5/month).

Read how I went from "why is this so complicated" to "oh, that's it?": https://joeywang.github.io/posts/kubernetes-monitoring-setup

#Kubernetes #DevOps #Monitoring
```

### LinkedIn Post

**Format:**
```
{OPENING - Expand the hook into 2-3 sentences}

{Why it matters - business context}

In this post, I share:
• {Key point 1 from their input}
• {Key point 2}
• {Key point 3}
• {Real costs/numbers if provided}

{Call to action or question}

Read the full breakdown: {URL}

#{TAG1} #{TAG2} #{TAG3} #{TAG4} #{TAG5}
```

**Character range:** 500-1000 characters

**Example:**
```
I spent two days and $200 trying to set up Kubernetes monitoring before I realized I was overcomplicating it.

Every guide I found assumed I wanted enterprise-grade observability with Grafana dashboards, AlertManager, and service mesh integration. I just needed to know if my pods were running.

Here's what I learned about minimal-but-useful Kubernetes monitoring:

• Prometheus alone is enough (no Helm charts needed)
• kubectl apply works better than Helm for simple setups
• Resource limits are critical or you'll get a surprise AWS bill
• 15-second scrape intervals make alerts actually useful

The final setup takes 30 minutes and costs $5/month. It monitors 50 services and has caught 3 production issues already.

What's your approach to Kubernetes monitoring? Over-engineered or minimal?

Read the full story (including the $200 mistake): https://joeywang.github.io/posts/kubernetes-monitoring-setup

#Kubernetes #DevOps #CloudNative #SRE #Monitoring
```

### Save Posts

- `static/twitter-{slug}.md`
- `static/linkedin-{slug}.md`

**Output to user:**
```
✅ Social media posts generated

Twitter (247 chars): static/twitter-{slug}.md
LinkedIn (823 chars): static/linkedin-{slug}.md

Preview both and edit as needed before posting.

Ready for Phase 5 (preview & publish)?
```

---

## Phase 5: Preview & Publish Guidance

Provide clear next steps:

```
✅ Blog post complete!
✅ Quality reviewed
✅ Social media posts ready

Next Steps:

1. Preview locally:
   bundle exec jekyll serve
   Visit: http://localhost:4000/posts/{slug}

2. Review and edit if needed:
   - Check the article reads naturally
   - Verify code examples work
   - Adjust any sections that feel off

3. When satisfied, commit:
   git add _posts/{DATE}-{slug}.md
   git add static/twitter-{slug}.md
   git add static/linkedin-{slug}.md
   git commit -m "Add post: {TITLE}"
   git push origin main

4. After GitHub Pages builds (~2 min), post to social:
   - Copy from static/twitter-{slug}.md
   - Copy from static/linkedin-{slug}.md

5. Monitor engagement:
   - Twitter: Retweet, reply to comments
   - LinkedIn: Respond to comments, engage in discussion

---

Files created:
- _posts/{DATE}-{slug}.md (main article)
- static/twitter-{slug}.md (Twitter post)
- static/linkedin-{slug}.md (LinkedIn post)

Total time: ~5 minutes of your input + automated generation
```

---

## Complete Example Run

**User invocation:**
```
/blog-workflow
```

**System prompt 1:**
```
Let's write a blog post! I need your creative input:

1. Topic: What are you writing about?
2. Your Take: What's your opinion or unique angle?
3. Personal Experience: Did you try this? What happened?
4. Failure Story (optional): What went wrong?
5. Key Numbers (optional): Any costs, time, metrics?
6. Gotchas (optional): What surprised you?
```

**User provides:**
```
1. Topic: "Setting up Sentry error tracking for a Rails app"
2. Take: "The official docs skip the most important part - what to actually do when you get 1000 errors"
3. Experience: "Added Sentry, immediately got flooded with 1000 errors, spent day triaging noise"
4. Failure: "Turned it off after 2 hours because alerts were useless"
5. Numbers: "1000 errors/day, 99% were known issues. Took 3 hours to configure useful alerts"
6. Gotcha: "You have to set up error grouping BEFORE turning on alerts or you'll get paged for CSS missing warnings"
```

**System generates:**
- Blog post built only from the experiences and numbers they supplied
- Quality review catches any issues
- Twitter post highlighting the "1000 errors" problem
- LinkedIn post expanding on triage workflow
- Clear next steps for preview and publish

**Total user effort:** 2 minutes of input

---

## Success Criteria

This workflow is successful when:

✅ User only spends 2-5 minutes providing creative input
✅ Generated post sounds like them (personal, authentic)
✅ Post includes specific stories and numbers they provided
✅ Social posts capture the hook and key points
✅ No manual formatting or structure decisions needed
✅ Quality review catches obvious issues
✅ Clear path from idea to published post

## Notes

- This skill can invoke the content-reviewer agent for deeper review
- Adapt the template to the article; drop sections with no real material
- Social posts should match the tone of the article
- Include the specific numbers and stories they supplied, and never add ones they did not
