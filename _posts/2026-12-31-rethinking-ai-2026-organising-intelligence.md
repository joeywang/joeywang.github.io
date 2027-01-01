---
layout: post
title: "Rethinking AI in 2026: From Using Intelligence to Organising It"
date: 2026-12-31
author: joeywang
description: "If I spend as long next year explaining a problem I have already solved to a much cleverer model, which of us has made progress? A year-end look at dividing work between large models, small models and scripts."
tags: [ai, agents, llm, workflow, reflection]
categories: [AI, Engineering]
---

<div class="audio-summary">
  <p><strong>Audio summary:</strong> about a minute, read by an AI voice.</p>
  <audio controls preload="metadata">
    <source src="/assets/audio/rethinking-ai-2026-organising-intelligence-summary.mp3" type="audio/mpeg">
    Your browser does not support the audio element.
  </audio>
</div>

{% include audio-drama/forty-minutes-en.html %}

[中文版](/posts/rethinking-ai-2026-organising-intelligence-zh/)

*When Intelligence Is No Longer Scarce*, Part I. [Part II](/posts/if-we-could-see-the-roads-ahead/)

Suppose that next year, with a much cleverer model at my disposal, I spend just as long explaining a problem I’ve already solved several times this year. Which of us, exactly, has made progress?

It seems a fair question to put to myself, looking back at all the things I’ve been tinkering with.

I can’t compete with a large company on computing power, money or the hours I can put into a project. Still, I’m curious. Could I get so good at working with machines on a few very particular problems that I could do something even a large company would struggle to do for me?

Those last two words matter.

## A plane ticket, a table of contents and tomorrow’s work

Of all the things I could take away from the technical writing on AI this year, I’d keep a plane ticket and a table of contents.

In January, Anthropic published [a piece on evaluating agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). Imagine an agent booking a flight for you. At the end of the conversation it says, “Your flight has been booked.” To find out how well it did, look in the reservation database. Is there a booking?

After years of building software, I find it slightly embarrassing that I needed the reminder. Give me a green tick on a screen and I might still think to check the data. Give me a fluent account of what went wrong along the way, how it was put right and how everything worked out in the end, and I can almost feel as though I watched it happen.

In February, an OpenAI engineer [described his team’s experiment building software with Codex](https://openai.com/index/harness-engineering/). They’d tried putting a great many instructions in a single file for the agent to read. Eventually they made that file a table of contents. The agent could follow the pointers to documentation in the repository as it needed it.

I like the modesty of a table of contents. You don’t have to know everything just now. When it does matter, you ought to be able to find the original.

Then, in November, the introduction to Anthropic’s [*The components of agent memory*](https://www.anthropic.com/research/components-of-agent-memory) raised a harder question. How does an agent decide what’s worth remembering when it doesn’t yet know what it’ll be asked to do next?

Taken together, these details describe how my own interest in AI has shifted this year. At first I cared about the answer. Once the model could act, I needed a way to see what had happened. And once I expected to work with it again tomorrow, I had to decide how much of today’s experience ought to influence tomorrow’s judgement.

That last part has been bothering me.

## What happened to “for now”?

Early in December I wrote a question in my notes: why don’t we read every line of assembly, yet feel the need to put so many safeguards around an AI agent? I was thinking of compilers. I’m quite content to let a compiler translate a program I’ve written into another form. When I ask an AI to translate a discussion into a piece of work for tomorrow, I sometimes have to go back and read the discussion.

Imagine a long meeting that ends with this agreement:

> Keep the old API for now. Remove it once the last customer using it has migrated. Check how the migration is going on Friday.

The following morning I open my task list.

> Friday: retire the old API.

There’s an action, an object and a date. Friday used to be the day we’d have a look. Now it’s the day we pull the plug. If an agent does a beautiful job of removing the API and all the tests pass, who gets the credit for that little triumph?

Programming languages give precise meanings to many operations. People often put the most important condition in what sounds like an aside. The compiler analogy runs out of road fairly quickly. It did leave me with one useful question to ask at every handover: what can’t we afford to lose in this translation?

Here I’d happily give the ticket a couple of extra lines:

> Friday: check migration progress.
>
> Condition for removal: confirm that no customers still use the old API.
>
> Permitted action for now: read only.

If the issue tracker can already enforce the dependency reliably, I’ll use that. I’m reluctant to acquire another system to look after for the sake of saving myself two lines of reading.

## Making the hard part smaller

This is the division of labour I’ve been experimenting with.

The first time I come across a problem like this, I’m happy to spend time with a large model that can reason across unfamiliar territory. Why are we keeping two APIs? Who can tell us whether the old one is in use? If we see no traffic for a week, does that rule out a customer who runs a job at the end of each month? That last question alone might justify the cost of the conversation.

Once I’ve seen enough examples to know I’m looking for dates, actions, conditions and the scope of permission, I can try a smaller model. It can extract those details and make a few bounded decisions. Which action does “Friday” refer to? Does the text actually authorise removal? If the answer is unclear, send back the original sentence and the question. I’ll find out whether a small model is up to it by trying the sentences I’d be most likely to misread myself.

On Friday, a script can retrieve the records, check the period they cover and list the clients still using the old API. I want a separate result for “no records available”. Nobody using the API and our having lost sight of who’s using it are different states of the world.

My favourite outcome would be to discover that I can dispense with the small model too. If we’re willing to enter the review date and the condition for action in separate fields in the first place, why pay anything to guess what we meant?

There’s a particular pleasure in sitting down with a very clever model and working out, together, how to do without it next time.

This is roughly what I mean by distilling experience into a workflow. The model weights haven’t changed. The way I do the job has.

## The journey back

By now I could draw a fairly attractive diagram. Large model, small model, script. Follow the arrows to the right and things get cheaper and more predictable.

I’m interested in the arrows that run back the other way.

Suppose someone changes the way the system records the identity of an API client. The script runs on schedule. The report looks immaculate. Under the old identifier there isn’t a single customer left. It looks like the good news we’ve been waiting for.

Who’s going to get suspicious first?

If total traffic holds steady while every identifiable request disappears, we have a reason to stop. But if both counts happen to depend on the same broken field, they’ll agree beautifully and give me a remarkably reassuring wrong answer. I might have to check with a client at the other end, or send a known request and see where the record ends up.

For a system to sense change, it needs some way of hearing evidence that contradicts it. For it to learn, I’d like to find out why we missed that evidence, keep the example and try it again the next time we change the process. I’d go a step further and let us reopen the original decision about who gets to judge the case and on what grounds we allow automatic action. At that point I’m prepared, a little cautiously, to talk about a system evolving.

That’s what I’m working towards. I’m a long way from claiming to have a system that discovers its own blind spots and fixes them. Even the clue about traffic holding steady was one I planted in the story. Faced with a genuinely unfamiliar change, I might have no idea where to look.

## What one person has going for them

A large company can shorten its feedback cycles too. It can afford testing facilities, specialist knowledge and years of maintenance that I can’t. Much of what I get to try on my own is possible precisely because someone else has put in that work.

So where’s my opening?

In my little corner of the world, the person asking for a change, the person changing the workflow and the poor soul who has to live with it the following morning all happen to be me. If a report feels too long over breakfast, I can cut it in half that evening. If tomorrow I discover I’ve removed the one line worth reading, I know exactly whom to blame.

A company serving a million different needs would struggle to change tomorrow’s product on account of a mistake I made yesterday. I can. Whether I’ve improved it is a separate question.

I’d like to try a small experiment with that ticket. Take cases where we know what eventually happened and hide the endings. Give the old workflow and the new one the same evidence in the same order. Sometimes Friday really is the day to act. Sometimes we’re only allowed to look. Sometimes a message arrives on Thursday that overturns the decision.

I’d count the conditions we missed and the legitimate work we held up. I’d also keep track of my own time spent reviewing, explaining and clearing up afterwards. If a cheaper model bill comes at the price of reading every conversation all over again each evening, I’ll probably go back to the simple ticket.

That’s why I’m reluctant to settle on a permanent division of labour. The models will change, prices will change, I’ll have more or less time, and I may well lose interest in the problem. Any one of those is a good reason to do the sums again. It would be odd to end up with a universal recipe when what I wanted all along was a way to adapt.

## The evening I saved

Suppose it all works rather well. One evening, a job that used to keep me at the computer checking one thing after another comes down to a single doubtful case. I take a look, make a decision and close the laptop. It’s still early.

Now what?

Knowing me, I’ll probably open it again. There’s something else I’ve been meaning to get round to. Why not do it while I have the time?

It’s funny. I’ll gladly spend any number of evenings trying to save myself an evening. The moment I get one back, my first instinct is to fill it.

On this last day of 2026, I think I’ll leave it empty for a little while.

If one day I could explore the paths my life might take as readily as I can explore a technical design today, would I have a better idea of what to do with tonight?
