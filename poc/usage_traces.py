"""POC (option C): usage traces of AI dev tools in public GitHub repos.

Counts two kinds of trace per tool and writes them to poc/out/usage_traces_<date>.json:
- files: GitHub code search hits for a tool-specific file (code search counts files, not repos,
  and excludes forks; large totals are approximate).
- commits: GitHub commit search hits for a tool-specific trailer or bot address in a monthly window.

Only markers that belong to one tool are used; tools with no such marker are reported as "none".
GitHub's search API has a strict secondary rate limit, so queries are paced and retried.

Usage: python3 poc/usage_traces.py [--months 2026-10,2026-11]
Needs the gh CLI, signed in.
"""
import argparse, calendar, datetime, json, os, subprocess, time

# tool -> list of (kind, query, note). kind: "file" (code search) or "commit" (commit search).
TRACES = {
    "terminal": {
        "Claude Code": [("file", "filename:CLAUDE.md", "project memory file"),
                        ("commit", "\"noreply@anthropic.com\"", "default Co-Authored-By trailer")],
        "Codex CLI": [("file", "path:.codex", "repo-level .codex folder (candidate)")],
        "OpenCode": [("file", "filename:opencode.json", "project config")],
        "Pi": [],
        "Aider": [("file", "filename:.aider.conf.yml", "project config"),
                  ("commit", "\"aider@aider.chat\"", "Co-authored-by: aider (<model>) trailer")],
        "Gemini CLI": [("file", "filename:GEMINI.md", "context file")],
        "DeepSeek Harness": [],
        "Copilot CLI": [],  # shares .github/copilot-instructions.md with VS Code + Copilot
        "Mistral Vibe": [],
        "Goose": [("file", "filename:.goosehints", "hints file")],
    },
    "editors": {
        "Zed": [],  # Zed reads `.rules`, a name too generic to count
        "Cursor": [("file", "filename:.cursorrules", "legacy rules file"),
                   ("commit", "\"cursoragent@cursor.com\"", "background agent co-author")],
        "Cline": [("file", "filename:.clinerules", "rules file")],
        "VS Code + Copilot": [("file", "filename:copilot-instructions.md path:.github", "repo instructions (also Copilot CLI and coding agent)"),
                              ("commit", "\"Co-authored-by: Copilot\"", "Copilot coding agent co-author")],
        "Antigravity": [],
        "Windsurf": [("file", "filename:.windsurfrules", "rules file")],
        "Kilo Code": [("file", "path:.kilocode/rules", "rules folder (files, not repos)")],
        "Neovim (CodeCompanion / avante)": [],
        "Kiro": [("file", "filename:product.md path:.kiro/steering", "default steering file, about one per repo")],
        "Roo Code": [("file", "filename:.roomodes", "custom modes file")],
    },
}


def gh(endpoint, q):
    for attempt in range(6):
        r = subprocess.run(["gh", "api", "-X", "GET", endpoint, "-f", f"q={q}", "-f", "per_page=5"],
                           capture_output=True, text=True)
        if r.returncode == 0:
            return json.loads(r.stdout)
        wait = 90 * (attempt + 1)
        print(f"  retry in {wait}s: {r.stdout[:120] or r.stderr[:120]}".replace("\n", " "), flush=True)
        time.sleep(wait)
    return None


def month_window(m):
    y, mo = map(int, m.split("-"))
    return f"{y:04d}-{mo:02d}-01..{y:04d}-{mo:02d}-{calendar.monthrange(y, mo)[1]:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--months", default="2026-10,2026-11")
    a = ap.parse_args()
    months = a.months.split(",")
    out = {"date": datetime.date.today().isoformat(), "months": months, "tools": {}}
    for cat, tools in TRACES.items():
        for name, traces in tools.items():
            rec = out["tools"].setdefault(f"{cat}/{name}", {"category": cat, "name": name, "traces": []})
            for kind, q, note in traces:
                if kind == "file":
                    d = gh("search/code", q)
                    rec["traces"].append({"kind": kind, "q": q, "note": note,
                                          "total": d and d.get("total_count"),
                                          "incomplete": d and d.get("incomplete_results"),
                                          "sample": [i["repository"]["full_name"] + "/" + i["path"] for i in (d or {}).get("items", [])]})
                    time.sleep(8)
                else:
                    for m in months:
                        d = gh("search/commits", f"{q} committer-date:{month_window(m)}")
                        rec["traces"].append({"kind": kind, "q": q, "month": m, "note": note,
                                              "total": d and d.get("total_count"),
                                              "sample": [i["repository"]["full_name"] for i in (d or {}).get("items", [])]})
                        time.sleep(30)
                print(f"{cat}/{name}: {rec['traces'][-1]['q']} -> {rec['traces'][-1]['total']}", flush=True)
    os.makedirs("poc/out", exist_ok=True)
    path = f"poc/out/usage_traces_{out['date']}.json"
    json.dump(out, open(path, "w"), indent=1)
    print("wrote", path, flush=True)


if __name__ == "__main__":
    main()
