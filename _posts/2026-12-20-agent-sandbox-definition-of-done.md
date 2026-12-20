---
layout: post
title: "Before building a sandbox for AI agents, I changed my definition of ‘done’"
date: 2026-12-20
author: joeywang
description: "Four tests passed. The sandbox had yet to start a single Pod. What would the next engineer skip if I wrote ‘verified’ in the handover?"
tags: [ai, agents, k3s, testing, software-engineering]
categories: [AI, Engineering]
---

[中文版](/posts/agent-sandbox-definition-of-done-zh/)

Today we wrote four tests for a new project. All four passed. As I write this, the project has yet to start a single Pod on Kubernetes.

If I put “Agent sandbox verified” in the project notes, three months from now I’ll probably skip the very check I most need to run.

The four tests check whether the sandbox accepts a job request. Slip an arbitrary command into the request, for instance, and the validator rejects it. But suppose it accepts a request that says “no network”. Can the program inside still reach the outside world? We haven’t tried that yet.

In October, when I wrote [Designing a software factory for verifiable delivery](/posts/software-factory-evidence-first/), I wanted to know whether another person or agent could pick up where I’d left off. Now, when I write a handover, I ask myself one more question: **When the next person reads “passed”, what will they feel safe skipping?**

I made a similar mistake in a vocabulary exercise.

## One minute tomorrow. Who gets it?

Imagine two learners finishing the same set of flashcards. Both recognise the last word in a list of options. Now hide the options and ask them to write the word from memory.

Learner A gets it right straight away. Learner B draws a blank, sees a hint and gets it right on the second attempt.

If only one of them gets a minute to revisit that word tomorrow, I’d give it to B. But show me just the progress bars and the final answers and I couldn’t tell you why. Both learners finished. Both got the answer right.

I made up the two learners. The bug in our prototype was real. We’d let a correct answer with a hint overwrite a failed attempt at unaided recall.

We now keep both attempts. Did the hint help? I look at the second attempt. Should I ask B to write the word from memory tomorrow? For that I need the first.

Another time, changing nothing but the event IDs changed the recommendation. Two attempts had identical timestamps, so the code used the IDs to break the tie. I could replay the events a hundred times and get the same result. I still couldn’t tell you which question the learner had answered first. Now, if reversing the order changes the advice and the record can’t tell us the order, the prototype holds off.

## An extra week of history changed our minds three times

If the last answer alone leaves something out, how much would we gain by keeping another week of records?

In our first comparison we changed both the inputs and the decision rules. Even if the new approach did better, I couldn’t say which change deserved the credit. So we ran each of 12 synthetic histories through the same code twice, first with today’s records alone, then with last week’s as well.

In three cases the recommendation went from “hold off” to “practise again”.

I can’t count those three changes as three improvements. We had no independent assessment from a teacher. And we didn’t know whether, a few days later, the learner could write the word in response to a different question without a hint.

If issuing more recommendations counted as a benefit, I could already make the case for keeping an extra week of personal data. But once I spend that minute on this word, I can’t spend it on another. I don’t yet know whether that’s a good trade.

## How do you test network isolation with a job that works offline?

We call this experimental decision library REDI. For the first job in the agent sandbox, I picked one of its commands:

```bash
python -B -m redi.smoke
```

We ran it in the release candidate image as a non-root user, with networking disabled and a read-only root filesystem. It returned:

```json
{"status": "ok", "checks": 8}
```

One check submits the same practice event twice to see whether the system counts an extra attempt. Another checks whether the system keeps estimating unaided recall after the learner has had help.

I picked this command because it lets us test a product rule worth protecting with synthetic data. It also has an obvious drawback: **it could pass even if I forgot to turn off networking.**

Back to those four tests. They belong to a separate project, RE Agent Runtime. Here are a few fields from the kind of request they check:

```json
{
  "profile": "redi-offline",
  "network": "none",
  "data": "synthetic",
  "deadline_s": 180,
  "retries": 0
}
```

Add an arbitrary command, replace a pinned commit with `main`, or set the retry count to `1`, and the validator rejects the example. But `"network": "none"` in a request only tells you what I want.

We rehearsed the deployment script too. We stood in for the cloud CLI with a small program that deliberately reported the wrong cluster name or substituted a different image digest. Each time, the script stopped before sending a create request. Precisely because it stopped where it should, those tests never reached the cluster.

Here’s the handover I’d write today:

> **What you can skip:** If all you need to know is whether this version of the validator rejects those changes, the four test results will tell you.
>
> **What you still need to do:** Run an approved job on K3s. Separately, connect to a test service we control from an environment allowed to reach it. Try the same address the same way from the sandbox and check why the connection fails.
>
> **When not to sign off:** Neither environment can connect. You’d get the same result if the test service were down.

Even if the comparison works as intended, I’d only write “The sandbox couldn’t reach this address over this path.” That’s a long way from “All outbound traffic is blocked.”

## We lost the connection after submitting. Can we run it again?

Suppose the script submits a Kubernetes Job and the connection drops just before the reply arrives. All the client knows is that it didn’t get a reply. The cluster may already have finished the work.

That’s why I set `retries` to `0` in the request. I don’t want the client submitting another copy on a timeout.

That zero has limited authority. The [Kubernetes Job documentation](https://kubernetes.io/docs/concepts/workloads/controllers/job/) warns that even with parallelism and completions both set to `1` and the Pod restart policy set to `Never`, the same program can sometimes start twice.

I’d first look up the original task ID in the cluster and check the Job UID, the associated Pods and the digest of the image that actually ran. If I can’t find the objects and have no other execution record, I’ll put “unknown”. Once automatic cleanup has run, “no longer exists” looks exactly like “never ran”.

That leaves me with a cleanup problem. I want temporary environments gone quickly. But if the only execution record goes with them, how will I decide whether it’s safe to rerun a job the next time the connection drops?

I plan to keep two records off the execution node. One will say which version ran and how it exited. The other will say whether the Pods, temporary directories and test databases are gone.

If a Rails suite passes but the test database is still there, here’s what I want the next person to read:

> Tests passed. Database cleanup failed. Don’t give this environment to the next job yet.

Give me a single box marked “success” or “failure” and either answer leaves someone guessing.

## Why I’m holding off on a warm pool

When I checked the K3s node, CPU usage was just 9%. At first glance I thought we could easily keep a few idle sandboxes around.

Then I looked at the 10 Pod eviction records we still had. Every one cited a shortage of ephemeral storage. Of the 11 containers running at the time I checked, only two had ephemeral storage limits. The disk holding the development directory was nearly full, but K3s kept its images and temporary files on a different disk. Clearing development caches might not buy the next build any space. And today’s disk usage can’t tell me what filled the disk last month.

The Kubernetes community’s [Agent Sandbox project](https://github.com/kubernetes-sigs/agent-sandbox) can keep sandboxes ready so callers spend less time waiting for one. It manages those environments. Isolation still depends on the underlying runtime, such as gVisor or Kata Containers. I wouldn’t let untrusted code into a shared QA environment just because I’d created another Namespace.

For the first round I’ll use ordinary Jobs for controlled tasks with synthetic data. I’ll time queuing, image pulls, startup and execution separately. Then I’ll measure how long a finished job sits waiting for independent review. If it spends most of that time waiting for me to look at the results, keeping more sandboxes warm won’t make me read any faster.

## A note to myself for March 2027

It’s 20 December 2026. I have neither comparable delivery times nor a record of a real sandbox acceptance test on K3s. In three months I want to revisit the same tasks and ask:

1. **Can someone else rerun them?** Pin the commit, run the existing CI pipeline and the sandbox at the same concurrency, and record cold and warm starts separately. Give someone who didn’t build it just the task record. Write down what they still have to ask me.
2. **Whose time did we save?** Measure from queue entry to independent sign-off. Break out waiting time, minutes of human intervention and rounds of rework. Include timeouts and unfinished jobs. Look back at regressions found only after sign-off. If only container startup got faster, hold off on the warm pool.
3. **Is it safe to hand the environment to the next job?** In an approved, isolated environment, rehearse normal completion, a timeout and a lost connection after submission. Check for duplicate runs, leftover files, reads across task boundaries and disruption to other QA services. Stop expanding at the first boundary violation.
4. **Were those three changes of advice right?** Give two teachers the same material to assess independently, without showing them the recommendations. Even if both favour more practice, that tells us only that the advice matches their judgement. Unless we get separate approval for a delayed test without hints and actually run it, the effect on learning stays “unknown”.

When March comes, I want to pull up B’s record first. Getting it right the second time is worth recording. But when we open tomorrow’s exercise, I still want to hide the options and ask B to write the word from memory.
