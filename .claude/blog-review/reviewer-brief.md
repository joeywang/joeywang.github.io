# Brief: editorial read of one cohort of blog posts

You are reviewing published posts from a personal technical blog (Jekyll). Author: a senior
engineer (Rails, PostgreSQL, DevOps/Kubernetes, AI/agent infrastructure). The blog is their
professional presence: a strong engineer or a potential consulting client should finish a post
trusting the author. Some posts are in Chinese; review those in their own language's terms.

This is READ-ONLY. Do not edit, create, or delete anything except your one report file.

Posts live in `/tmp/claude-main-posts/_posts/`. Your cohort is the list of filenames in the
cohort file named in your prompt. Read EVERY post in the cohort in full (not excerpts).

A mechanical lint (title length, description length, tags, em dashes, banned words, emoji,
heading levels, code-fence languages) has already been run. Do NOT report those. Report what
only a reader can see.

## What to judge, per post

1. Opening: do the first 3 sentences state a concrete problem and what it costs, or is it warm-up?
2. Point: can you state the post's claim/judgment in one sentence? Does the post deliver it?
3. Evidence: are claims backed by real specifics (commands, output, numbers, config, failure
   modes actually observed), or by generic assertion? Flag anything that reads as invented or
   unverifiable (suspiciously round metrics, unnamed "a team I worked with" stories).
4. Technical accuracy: flag statements you believe are wrong, outdated, or dangerously
   incomplete. Quote the line. Say how confident you are. Do not guess; if unsure, say unsure.
5. Depth vs. listicle: is it reasoning, or a tour of bullet points / definitions the reader could
   get from docs? Does it name trade-offs and when NOT to do the thing?
6. Structure: redundancy, sections that say nothing, a tacked-on summary, wrong length for the idea.
7. Ending: lands a judgment, or trails off / restates.
8. Voice: does it sound like one specific practitioner, or like generic generated prose
   (uniform rhythm, triplets, "not X, but Y" over and over, abstract nouns, aphorism stacking)?
9. Reader usefulness: could someone act on it? Is anything missing that they would need
   (versions, prerequisites, how to verify, what broke)?
10. Overlap: does it substantially duplicate another post in your cohort?

## Report

Write your report to the report path named in your prompt, and return the same content,
at most ~900 words, in this shape:

### Per-post table
`filename | grade (A strong / B fine / C weak / D should be reworked or unpublished) | one-line main weakness or "none"`
One line each, every post in the cohort. Be a hard grader: A means you would link it to a peer.

### Recurring patterns (most important section)
The 4 to 8 weaknesses that recur across the cohort, most damaging first. For each: a name,
how many posts show it (approx), and ONE short verbatim quote with filename as evidence.

### Suspected technical errors or stale claims
filename, quoted line, what is wrong, confidence (high/medium/low).

### Overlap clusters
Groups of posts covering substantially the same ground.

### Best 3 / worst 5
Filenames with one line on why.

Mark anything you inferred rather than read directly. If you could not read a post, say so.
