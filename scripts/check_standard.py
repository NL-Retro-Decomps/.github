#!/usr/bin/env python3
"""Check the organisation's repositories against STANDARD.md. Reads only.

Usage: python3 -I scripts/check_standard.py [repository ...]

Needs Python 3.11+ and the GitHub CLI (gh), logged in or with GH_TOKEN set.
Exit status: 0 fine, 1 an adopted repository has problems, 2 the check itself failed.
"""
import json
import re
import subprocess
import sys
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path, PurePosixPath

CONFIG = Path(__file__).resolve().parent.parent / "standard.toml"


class ApiError(Exception):
    pass


def api(path, raw=False, pages=False):
    """The parsed answer of a GET request, or None when it does not exist."""
    cmd = ["gh", "api", path]
    if raw:
        cmd += ["-H", "Accept: application/vnd.github.raw"]
    if pages:
        cmd += ["--paginate", "--jq", ".[]"]  # one item per line; --slurp needs a newer gh
    run = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if run.returncode:
        if "HTTP 404" in run.stderr:
            return None
        raise ApiError(f"{path}: {run.stderr.strip()}")
    if raw:
        return run.stdout
    if pages:
        return [json.loads(line) for line in run.stdout.splitlines()]
    return json.loads(run.stdout)


def headings(markdown):
    """The level 2 headings, without those inside code blocks."""
    found, fence = [], None
    for line in markdown.splitlines():
        mark = re.match(r"\s*(```|~~~)", line)
        if mark:
            if fence is None:
                fence = mark[1]
            elif fence == mark[1]:
                fence = None
        elif fence is None and line.startswith("## "):
            found.append(line[3:].strip())
    return found


def check_sections(markdown, wanted):
    found = headings(markdown)
    missing = [s for s in wanted if s not in found]
    problems = [f'README.md: no section "{s}"' for s in missing]
    present = [s for s in wanted if s in found]
    if sorted(present, key=found.index) != present:
        problems.append("README.md: sections are not in the standard order")
    return problems


def check_settings(meta, rules):
    problems = []
    spdx = (meta.get("license") or {}).get("spdx_id")
    if spdx != rules["license"]:
        problems.append(f"license is {spdx or 'missing'}, not {rules['license']}")
    description = meta.get("description") or ""
    start = rules.get("description_start", "")
    if not description:
        problems.append("no description")
    elif not description.startswith(start):
        problems.append(f'description does not start with "{start.strip()}"')
    if rules.get("homepage") and not meta.get("homepage"):
        problems.append("website field is empty")
    if meta.get("has_wiki"):
        problems.append("wiki is on")
    if not meta.get("has_issues"):
        problems.append("issues are off")
    for topic in rules["topics"]:
        if topic not in meta.get("topics", []):
            problems.append(f"topic missing: {topic}")
    return problems


def check_files(tree, rules):
    files = {e["path"] for e in tree if e["type"] == "blob"}
    folders = {e["path"] for e in tree if e["type"] == "tree"}
    problems = [f"file missing: {f}" for f in rules["files"] if f not in files]
    problems += [f"folder missing: {f}/" for f in rules.get("folders", []) if f not in folders]
    if "root_markdown" in rules:
        extra = sorted(f for f in files if "/" not in f and f.lower().endswith(".md")
                       and f not in rules["root_markdown"])
        problems += [f"does not belong in the root: {f}" for f in extra]
    banned = tuple(rules.get("forbidden_extensions", []))
    problems += [f"may be a game file: {f}" for f in sorted(files)
                 if PurePosixPath(f).suffix.lower() in banned]
    return problems


def check_repo(org, name, entry, rules):
    """Returns (problems, notes) of one repository."""
    problems, notes = [], []
    meta = api(f"repos/{org}/{name}")
    if meta is None and "old_name" in entry:
        meta = api(f"repos/{org}/{entry['old_name']}")
    if meta is None:
        return ["repository not found"], notes
    if meta["name"] != name:
        problems.append(f"still named {meta['name']}")
    repo, branch = meta["full_name"], meta["default_branch"]
    if branch != "main":
        problems.append(f"default branch is {branch}, not main")

    problems += check_settings(meta, rules)
    if rules.get("delete_branch_on_merge"):
        # GitHub shows this setting only to people who can push.
        if "delete_branch_on_merge" not in meta:
            notes.append("could not see whether merged branches are deleted (needs push access)")
        elif not meta["delete_branch_on_merge"]:
            problems.append("merged branches are not deleted automatically")

    listing = api(f"repos/{repo}/git/trees/{branch}?recursive=1")
    if listing is None:
        return problems + ["no files"], notes
    if listing.get("truncated"):
        raise ApiError(f"{repo}: the file list is too long for one request")
    tree = listing["tree"]
    problems += check_files(tree, rules)
    present = {e["path"] for e in tree}

    def text(path):
        return api(f"repos/{repo}/contents/{path}?ref={branch}", raw=True) or ""

    if "README.md" in present:
        readme = text("README.md")
        problems += check_sections(readme, rules["readme_sections"])
        if rules.get("status_block") and not re.search(
                r"<!-- status -->.+?<!-- /status -->", readme, re.S):
            problems.append("README.md: no status block")
    if rules.get("claude_pointer") and "CLAUDE.md" in present:
        first_line = text("CLAUDE.md").lstrip().splitlines()[0].strip() if text("CLAUDE.md").strip() else ""
        if first_line != "@AGENTS.md":
            problems.append("CLAUDE.md: should start with @AGENTS.md")
    if "codeowners" in rules and ".github/CODEOWNERS" in present:
        owned = {line.split()[0] for line in text(".github/CODEOWNERS").splitlines()
                 if len(line.split()) > 1 and not line.startswith("#")}
        if "*" not in owned:
            problems += [f"CODEOWNERS: does not cover {p}" for p in rules["codeowners"]
                         if p not in owned]

    if "labels" in rules:
        labels = {label["name"] for label in api(f"repos/{repo}/labels?per_page=100", pages=True)}
        problems += [f"label missing: {x}" for x in rules["labels"] if x not in labels]
    if "branch_rules" in rules:
        active = {r["type"] for r in api(f"repos/{repo}/rules/branches/{branch}?per_page=100",
                                         pages=True)}
        problems += [f"branch rule missing on {branch}: {x}" for x in rules["branch_rules"]
                     if x not in active]
    return problems, notes


def main(names):
    config = tomllib.loads(CONFIG.read_text())
    repos = config["repos"]
    unknown = [n for n in names if n not in repos]
    if unknown:
        print(f"not in standard.toml: {', '.join(unknown)}", file=sys.stderr)
        return 2
    chosen = names or list(repos)

    def run(name):
        try:
            entry = repos[name]
            rules = dict(config["kinds"][entry["kind"]])
            for key in ("topics", "files", "folders"):
                rules[key] = [x for x in rules.get(key, []) if x not in entry.get("skip", [])]
            return check_repo(config["org"], name, entry, rules)
        except (ApiError, OSError, subprocess.TimeoutExpired, ValueError) as error:
            return error

    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(run, chosen))

    status = 0
    for name, result in zip(chosen, results):
        adopted = repos[name]["adopted"]
        print(f"## {name}" + ("" if adopted else " (not adopted yet)") + "\n")
        if isinstance(result, Exception):
            print(f"The check failed: {result}\n")
            status = 2
            continue
        problems, notes = result
        for problem in problems:
            print(f"- {problem}")
        for note in notes:
            print(f"- note: {note}")
        if not problems:
            print("Follows the standard.")
        elif adopted and status == 0:
            status = 1
        print()
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
