---
layout: post
title: "Choosing a Local Model and Agent for Real Work"
date: 2026-12-10 12:00:00 +0000
author: "joeywang"
description: "What six local-model tests revealed about speed, exactness, and choosing safe, supervised agent workflows."
tags: [ai, llm, local-llm, agents, hermes]
categories: [AI, Engineering]
---

<div class="audio-summary">
  <p><strong>Audio summary:</strong> a short spoken summary of this post.</p>
  <audio controls preload="metadata">
    <source src="/assets/audio/2026-12-10-choosing-local-models-and-agents-summary.ogg" type="audio/ogg">
    Your browser does not support the audio element.
  </audio>
</div>

Qwen4 found the blue asset. It also changed its name.

The task was to find the blue inventory item and preserve its identifier: `Kestrel-42`. The model found the right item, but returned `Kestrel‑42`, with a nonbreaking hyphen. I read both without noticing the difference. A program looking up the exact identifier can't. I wouldn't pass that answer straight to a tool that acts on asset IDs.

That one character tells me more about choosing an agent than a perfect screening score does. What I'm really choosing is a system: a model, a harness that decides what the model can do, and checks that catch mistakes before they matter.

## What six local model runs showed

I compared six models on a 64 GiB Apple Silicon Mac, using saved runs from November 6 to December 9, 2026. The tests covered basic retrieval, arithmetic, JSON, small code, summaries, multi-step constraints, missing information, quoted instructions, noisy-record retrieval, and a small code repair. A separate screen tested tool selection, exact arguments, two requested lookups, and a follow-up using a tool result.

Treat these results as a shortlist for this machine, not a controlled model ranking. Context sizes, output limits, and runtime settings differed. The deeper screen had eight prompts, and five models scored 8/8. Some graders checked only for a substring or for required fields, which is weaker than strict output equality. I inspected the code repair but didn't execute it. None of this establishes repository-scale coding ability.

| Model | Deeper checks | Median per task | Tool checks | Initial fit |
|---|---:|---:|---:|---|
| Unsloth Flint | 8/8 | 5.38 s | 4/4 | Fast interactive read and tool work |
| Qwen4 35B A3B | 8/8 | 8.15 s | Four tool checks passed; separate unhinted follow-up also passed | Longer-context extraction and bounded jobs |
| Qwen3.8 27B | 8/8 | 15.19 s | 4/4 | Smaller installed artifact (15.17 GiB); fallback |
| Muse Glimmer 30B | 8/8 | 76.95 s | 3/4 | One two-color vision smoke test passed |
| Ternary Bonsai 2 27B | 8/8 | 20.36 s | Not measured | Supervised offline summaries |
| Nemotron Bolt E4B | 7/8 | 9.87 s | Not measured | Checked, small transformations |

The medians are across eight different prompts, not repeated measurements of one task. Five perfect scores leave little room to distinguish quality. Flint finished the sampled tasks fastest. Muse omitted the stock lookup after requesting the price, a miss that matters more to tool use than its text score suggests. Bolt answered an ambiguity question with “No” before explaining that the information was insufficient, so I wouldn't use it to decide whether to escalate an uncertain report.

Qwen4 was faster than Qwen3.8 in these runs, but the evidence doesn't show that it's better overall. Its more distinctive result came from a dedicated cache probe. On a roughly 10,570-token prompt, a fresh-prefix request took a median 25.30 seconds; immediate byte-identical repeats took a median 1.31 seconds. The server didn't report cached-token counts, so this is evidence of a latency improvement, not a cache-hit percentage. We didn't run the same probe on the other models.

The trade-off is memory: the loaded Qwen4 process used roughly 40–41 GiB RSS in the tested configuration. Its native API reported median decode throughput of 38.7 tokens per second. Those figures describe this setup, not a general hardware requirement or apples-to-apples comparison with the other models. Repeated long prompts may make Qwen4 attractive; a machine sharing memory with other workloads may tell a different story.

I spotted the identifier substitution while inspecting Qwen4's output; the automated screen didn't catch it. Qwen4 also added extra formatting to an exact-output prompt. For tool arguments, filenames, IDs, and machine-consumed JSON, semantic similarity isn't enough. Validate exact strings and schemas in code.

## The agent decides where mistakes can go

A direct API test tells me what a model emitted. An agent adds a permission boundary: which files it reads, which commands it can run, and whether it can change anything without approval. I would choose the harness according to the job, then test the actual model and tool loop inside it.

What follows is how I would set up those trials. The model numbers above came from direct API screens, so none of this is a measured result for the harnesses themselves.

### Pi for read-first exploration

I would start Pi with Flint for interactive repository exploration: locate a file, read a relevant section, and report the evidence. Qwen4 is worth trying when the task begins with a larger bundle of logs or documentation and its memory cost is acceptable.

The first test should be small and observable: give the agent a fixture containing an unknown value, let it read the file, and check that the answer comes from the tool result. Begin with read and search only. Pi's security guidance notes that built-in tools run with the user's permissions, so a narrow tool list is not a substitute for process isolation when isolation matters.[1]

### OpenCode for a bounded patch

For a code change, I would give Flint or Qwen4 a disposable worktree, one failing test, and a narrow description of the fix. The useful result is a reviewable diff with the targeted test passing, not an impressive explanation.

OpenCode documents per-tool `allow`, `ask`, and `deny` permissions.[2] Set them deliberately. Don't enable automatic commits or pushes just because a model produced a plausible patch. If the change sprawls or the regression test still fails, stop and inspect the diff before granting more access.

### Hermes as the control plane

I would keep routing and approvals with a stronger manager model or a person. Flint can handle quick read-only lookups; Qwen4 can draft an extraction or summary from local notes. Hermes supports local OpenAI-compatible providers[3], but a successful answer alone doesn't prove which backend served it or rule out cloud fallback.

Earlier chat checks showed Flint and Qwen3.8 responding through Hermes aliases. Those checks didn't test permissions, and the Qwen4 comparison used the direct API, not Hermes. So before expanding access, I would verify the selected backend and run a real tool-result test. Messaging, writes, and durable memory should stay behind explicit approval until that boundary has been tested.

Aider is another candidate for a narrow edit with a person at the keyboard. Its documentation covers OpenAI-compatible endpoints, but it wasn't part of these runs. Comparing it with OpenCode on the same small bug would be a useful experiment, not a result I can claim today.[4]

## Measure the result you can use

Raw response time is only one part of the job. For Pi, I want a sourced answer after the right file has been read. For OpenCode, I want a small diff that passes both the targeted test and the relevant existing checks. For Hermes, I want the local route verified and an attempted consequential action held at the approval boundary.

A fair next test would use the same model settings across clients, varied prompts, and repeated trials. It should include a failed tool call, exact-output cases, and a task that can only be answered from a tool result. I would count retries, human corrections, memory headroom, and time to a verified result, not just tokens per second.

For now, Flint is my first choice for quick reads, and Qwen4 is a promising supervised worker for longer context. Neither earns authority from a benchmark score. When the next step expects `Kestrel-42`, compare the string before letting anything act on it.

## Sources

- [1] [Pi security: run Pi safely](https://docs.pi.dev/latest/security)
- [2] [OpenCode permissions](https://opencode.ai/docs/permissions)
- [3] [Hermes local and custom providers](https://hermesagent.com/docs/integrations/providers)
- [4] [Aider OpenAI-compatible APIs](https://aider.chat/docs/llms/openai-compat.html)

Benchmark details and raw artifact links are in the [local model comparison report](https://github.com/joeywang/joeywang.github.io/blob/main/local-model-comparison-20261209.md) and [Qwen4 run index](https://github.com/joeywang/joeywang.github.io/tree/main/benchmarks/qwen4-35b-a3b-20261209-234642). The model results came from direct API screens, not matched end-to-end trials across Pi, OpenCode, and Hermes.
