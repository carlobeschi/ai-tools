# Working with AI Tools

[Project overview](../README.md) · [Stack scoring](scoring.md) · [Methodology](methodology.md)

## Running locally

From the repository root, start a static HTTP server. The pages load JSON with `fetch`, so opening the HTML files directly will not work reliably.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [the local site](http://127.0.0.1:8000/). No build step is needed.

- [index.html](../index.html) displays a treemap per category. Hover over a tile for details. Switch between the number of Hacker News commenters naming a tool and its composite score.
- [assess.html](../assess.html) maps your picks onto the treemaps and calculates a [stack score](scoring.md).
- [trends.html](../trends.html) shows sparklines, the latest value, changes since the previous snapshot and the biggest movers. Choose between Hacker News comments, distinct commenters, stars, downloads and composite scores. Signals collected differently from the baseline are compared only where the methods match. Short-term changes in stars and rolling downloads can be noisy.

## Historical snapshots

The [snapshot index](../data/snapshots/index.json) lists available dates and the latest snapshot. The treemap links to previous dates. Add `?snapshot=YYYY-MM-DD` to the treemap or stack check to pin a date. The trends page loads the whole series.

Each [snapshot](../data/snapshots/) follows schema version 1 and records the source, corpus size, field definitions, setup poll and the top ten tools per category with raw metrics.

### Original data

The [7 November 2026 snapshot](../data/snapshots/2026-11-07.json) comes from [Alexis Santos’s AI Dev Tools Field Guide](https://alexissantos.dev/ai-dev-tools/). Categories 1–8 and the first four tools in “Model access & routing” match the guide’s `tools.json`. The remaining entries were transcribed from the rendered page and include rounded numbers flagged with `verbatim: false`. The [seed script](../scripts/seed_snapshot_2026-11-07.py) regenerates this snapshot.

### Recurring data

The [scheduled workflow](../.github/workflows/snapshot.yml) runs the [collector](../scripts/collect_snapshot.py) against the [tracked tools](../scripts/tracked_tools.json) roughly every two weeks. Review the resulting pull request before merging it. See the [collection method and limitations](methodology.md#recurring-snapshots-every-two-weeks).

Collected snapshots add `kind: "collected"`, `method`, `hn_devs_12m` and `others` for tracked tools outside the top ten. [Raw counts and samples](../data/raw/) are stored by date.

## Testing

From the repository root, install the dependencies and Chromium, then run the assessment tests.

```sh
npm ci
npx playwright install chromium
node tests/assess.test.js
```

The [seven scenarios](../tests/assess.test.js) cover category leaders, strong runners-up, a mixed stack, invented tools, a typed name matching a known tool, niche tools outside the top ten and someone who uses none. They check scores, labels, markers and shared links against hand-calculated expectations pinned to 7 November 2026. Update the expectations only if the calculation or that historical snapshot changes.

If the D3 CDN is unavailable, set `D3_PATH` to the path of a local D3 v7 file before running the tests.

```sh
D3_PATH=/path/to/d3.min.js node tests/assess.test.js
```
