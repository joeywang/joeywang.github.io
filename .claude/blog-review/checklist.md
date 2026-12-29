# Blog review checklist

Companion to `.claude/blog-style-contract.md`. The contract covers voice and frontmatter.
This file covers what the contract does not: whether a post is true, evidenced, and worth
publishing. It comes from a full read of all 267 posts on `main` on 2026-12-29
(per-post grades and error lists are in `reports-2026-12-29/`).

Baseline on that date: 9 A, 70 B, 123 C, 65 D. Mechanical style compliance was already
good. Almost every low grade came from sections 1 to 3 below, not from style.

## How to run a review

1. Mechanical lint: `python3 .claude/blog-review/audit.py _posts 12`
2. Residue grep (section 0 below). Must return nothing.
3. Editorial read against sections 1 to 6. For a batch, give a fresh reviewer
   `reviewer-brief.md` and a list of filenames; do not give it your own opinion of the posts.
4. Verify before fixing: reviewer findings on technical accuracy are from reading, with a
   stated confidence. Run the command or check the docs before changing a post.

## 0. Blockers: fix before anything else

- Generation leftovers in the body: `</content>`, "Continuing in next message", "The user
  asked me", "based on our discussion", "As you discovered", "Your assumption is".
  `grep -nE "^</content>|Continuing in next message|[Tt]he user asked me|our discussion|As you discovered|Your assumption" _posts/*`
- Text addressed to an unseen asker (a pasted chat answer).
- Internal identifiers: work class names, cache keys, app code names, hostnames, namespaces,
  `/home/<user>/` paths. Decide deliberately; default is to replace.
- Broken self-links and missing images (absolute `joeywang.github.io/posts/...` links too).
- Advice that can destroy data or weaken security with no caveat (delete loops, eviction
  policy on a job store, auto-wipe scripts, unpinned third-party actions with secrets).

## 1. Is every command and snippet real?

The most common and most damaging failure: about 80 posts contain code that was never run.

- Every command, flag, config key and API call was executed, or is marked as untested.
- Output shown is pasted, not composed. Check dates and weekdays in sample output against
  the post date.
- Prose and code agree (the prose says "label", the code greps names).
- State versions: language, framework, tool, OS. Say how the reader verifies it worked.
- Explanations of internals cite a source or an experiment. A fluent mechanism story with
  nothing behind it is the usual shape of a wrong one.
- When a post names a bug, check that the fix does not have the same bug (races, token
  handling).

## 2. Is there evidence, or only assertion?

- Numbers and anecdotes are traceable to something that happened. Round before/after
  figures, "$47 in 30 minutes" stories and benchmark tables with ranges are suspect.
- A hypothetical is labelled as one and is not the main support for the claim.
- Incident posts contain the incident: the actual error text, the value that was wrong,
  the timeline, the wrong first guess.
- Sanitizing removes identifiers, not substance. Keep config, versions and output.
- Do not publish the design before the experiment. If nothing was built or run, either run
  it first or title and frame the post as a plan.
- Tool comparisons require having installed and used the tools. A README comparison is not
  a post.

## 3. Is there a point?

- The claim fits in one sentence, and the title and description promise no more than the
  body delivers ("zero-downtime" needs a cutover; "production-tested" needs output).
- It is reasoning under a constraint, not a docs tour or a pros/cons list. Name the
  trade-off, the standard alternative, and when not to do this.
- Lists do not stand in for argument. A "Warning signs include:" list with four bullets is
  a prompt to write the paragraph.
- Private names (project code names, internal tools) are explained on first use or removed.
- Stay in the practitioner lane. Generic essays with no first-hand material are the
  weakest posts on the site.

## 4. Voice tics introduced by rewriting

The September 2026 rewrite fixed the old AI tells and introduced new uniform ones.
Corpus counts on 2026-12-29:

- `## The principle` as a closing heading: 27 posts. Vary it or drop the heading.
- "actually" in a heading ("What actually worked"): 25 posts.
- "is not X. It is Y." negated-contrast sentences: 40 posts. One per post at most.
- "boring" as a virtue word: 27 posts. "That distinction matters." / "That matters."
- Aphorism closers on every section; one-sentence paragraphs stacked for effect.
- A punchy opener and closer grafted onto an untouched generic middle. If the middle is
  still "Upon reviewing the logs, it was discovered that", rewrite the middle or leave
  the post alone.
- Disclaimer stacking: state a limitation once, where it applies.
- Stacked endings: checklist, then lessons, then a closing section restating both.

## 5. Length and overlap

- One idea, said once. Several long posts are an 800-word idea at 3,000 words.
- Before writing, search for an existing post on the topic. Extend or link it. Known
  clusters to merge or cross-link: pgpool (5 posts), Redis and Sidekiq (4), agent layer
  taxonomy (6), evidence-bound agent delivery (8), local agent loop (5), LLM-era series
  (the same thesis in several), out-of-order job updates (3), Docker secrets (2), Docker
  build debugging (2), Kaminari (3), test data (4), replica recovery conflict (2).
- Only 22 of 267 posts link to another post. Link related posts both ways.
- Stubs, bare snippets, cheat sheets and single-link posts are notes, not posts. Unpublish
  or move them.

## 6. Site-level

- `pin: true` and `start_here: true` only on A-grade posts. On 2026-12-29 several pinned
  posts were graded C or D.
- Posts go stale: EOL versions, removed APIs (`Ractor#take`), archived tools (Kaniko,
  docker-sync). Re-check how-tos older than a year, or add a dated note.
- Translated pairs (`-zh`) get the same fixes in both files.
- Filename slugs: no typos, no trailing second date. Never rename a published file (the
  contract forbids it), so check before first publish.
- Chinese posts: tags and categories still follow the canonical lists.

## Tooling

`.claude/skills/blog-workflow/SKILL.md`, `.claude/skills/new-blog-post/SKILL.md` and
`.claude/agents/content-reviewer.md` were rewritten on 2026-12-29 to follow the contract
and this checklist. Before that they asked for emoji headings, an H1, Conclusion sections
and an opening with "dates, dollar amounts, hours wasted". If generated posts drift again,
check these three files first.

## Models to imitate

2024-07-03-n-plus-one, 2024-08-02-fail-vs-raise, 2026-06-28-the-callback-that-duplicated-a-database,
2026-07-18-read-only-cloud-kubernetes-access-for-hermes, 2026-08-07-the-ci-failure-that-moved-every-rerun,
2026-08-10-vm-security-tightening, 2026-08-16-auditing-the-openvpn-guide-i-wrote,
2026-12-03-why-we-dont-read-assembly, 2026-12-12-learning-mode-for-everyday-work.

What they share: a real failure, the actual artifact (query log, helper code, command
output), a wrong first guess admitted, and limits stated once.
