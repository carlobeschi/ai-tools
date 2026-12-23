# AI Tools

## It started with a treemap.

A friend and colleague of mine, Alexis Santos, shared something on LinkedIn. He’d been experimenting with how much Claude could do on its own, given a single, fairly open-ended prompt.

The result was an [AI Dev Tools Field Guide](https://alexissantos.dev/ai-dev-tools/).

I thought I’d have a little play with the visualisation. I’ve always had a soft spot for treemaps.

**[Explore the treemaps →](https://carlobeschi.github.io/ai-tools/)**

[![Treemaps of terminal agents, editors and tools for running multiple agents. Larger rectangles indicate more Hacker News commenters mentioning a tool within its category.](docs/treemap.jpg)](https://carlobeschi.github.io/ai-tools/?snapshot=2026-12-21)

*Three of the twelve categories, 21 December 2026.*

Then I started wondering how mainstream (or peculiar) my own choice of tools was. And whether other people might be curious about theirs.

**[Check your stack →](https://carlobeschi.github.io/ai-tools/assess.html)**

And then, given how quickly things are changing, wouldn’t it be interesting to see how some of these numbers evolve over time?

So I set up a little automation to go back to the sources every couple of weeks, collect fresh data and build a history.

**[Explore the trends →](https://carlobeschi.github.io/ai-tools/trends.html)**

## A little more than a personal curiosity

At Treatwell, where I work, we have a fairly standard engineering toolkit, but we also give people quite a bit of freedom to choose their own tools.

We often compare notes on what we’re using, what we’re trying and what’s working for us.

This is one of those pleasant intersections between something I’m personally curious about and something I do for a living.

## What are we actually measuring?

I’ve spent quite a bit of my working life thinking about how we measure things in software engineering. Team performance, productivity, developer experience.

Some of the same questions have followed me here.

What people mention on Hacker News, what they star on GitHub, what they download and what they actually use every day are rather different things.

How much can we learn about the latter from the former?

I’ve recently come back to this project with a renewed interest in the methodology. There’s quite a bit more I’d like to explore.

[Notes on data collection, methodology and limitations →](docs/methodology.md)

## Building on somebody else’s work

The starting point for all of this was Alexis’s [AI Dev Tools Field Guide](https://alexissantos.dev/ai-dev-tools/), including its original dataset, taxonomy and scoring approach.

My contributions include the visualisations, the stack self-assessment, the recurring data collection and the exploration of trends over time.

If any of this gives you an idea, take it and make it your own. I’d love to see where you take it.

## Under the hood

- [Running locally](docs/development.md#running-locally)
- [How the stack assessment works](docs/scoring.md)
- [Historical snapshots](docs/development.md#historical-snapshots)
- [Automated data collection](docs/methodology.md#recurring-snapshots-every-two-weeks)
- [Development and testing](docs/development.md#testing)
