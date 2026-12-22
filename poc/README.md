# POC: usage traces vs HN devs (2026-12-22)

Exploratory, separate from the snapshots: nothing here changes production scores or tags.
Scope (from the Chopin plan "what's next?"): option C (usage traces in public GitHub repos) for the Terminal agents and
Editors top 10, compared with our HN devs counts, with uncertainty intervals (a light version of option A).

## Scripts

- `hn_bootstrap.py`: recounts HN devs from the 19 curated setup threads, bootstraps over developers (2,000 rounds)
  for 90% intervals on counts and ranks, and recounts without text that quotes the thread's own question.
- `usage_traces.py`: GitHub code search (tool-specific files) and commit search (tool-specific trailers), paced for the
  search API's secondary rate limit.
- `compare.py`: table and Spearman rank correlation per category. Output in `out/`.

## Findings

1. **Below the top 5, HN ranks are noise.** In Terminal agents ranks 1-5 are stable, but from 6th place the 90%
   rank intervals span 4-6 places (Gemini CLI 6-11, Goose 6-10). In Editors, VS Code + Copilot, Zed and Windsurf are a
   statistical tie for 2nd-4th. Rising/Fading tags and rank changes in that zone can't be told from chance.
2. **Quoting the question inflates counts.** The largest thread (50366117) lists tools in its questions and answers
   repeat them: Muse Code 9 → 4, Aider 62 → 57, Codex CLI 261 → 258, OpenCode 150 → 146 after removing quoted text.
   In Always-on agents it also hits Dots, Muse, OpenClaw, Hermes Agent (see the review on PR #9).
3. **Talk and use agree for editors, not for terminal agents.** Spearman's rho between HN devs and tool-specific files:
   Editors 0.89 (n=6), Terminal 0.40 (n=5). The terminal gap is almost all Gemini CLI: 8 HN devs, 5th of 5 there,
   but 74k `GEMINI.md` files, 2nd. Either HN under-represents Gemini users, or other Google tools also write
   `GEMINI.md` (not checked). That gap is the kind of finding worth publishing.
4. **Coverage is partial.** Only 11 of 20 tools have a file we can attribute to them. Pi, Zed (`.rules` is too generic),
   Antigravity, DeepSeek Harness, Copilot CLI (shares `.github/copilot-instructions.md`), Mistral Vibe and Neovim
   plugins have none; Codex's `.codex/` and Kilo's `.kilocode/rules` hold many files per repo, so they are left out of
   the correlation.
5. **Commit trailers aren't usable yet.** Monthly totals swing without explanation (`noreply@anthropic.com`
   15.3M in Oct vs 10.5M in Nov; `Co-authored-by: Copilot` 345k vs 786k), probably indexing lag and estimation in
   commit search. Default trailers also measure default settings, not use.
6. **Search totals are estimates.** Large code-search totals come back as round numbers (32,000, 44,800, 74,240) and
   count files, not repos.

## Suggested next step

- Adopt option A now: intervals on every count, rank ranges in the UI, no Rising/Fading tag unless the change is
  outside the interval, and strip quoted question text in the collector (dated entry in `docs/methodology.md`).
- Add a "Use" column from file traces only where a tool-specific file exists, labelled as such; keep option B (two
  axes) until coverage is better.
- Check where `GEMINI.md` comes from before telling the Gemini story.
