"""What gitrecon collected, merged into the kept data. Usage: keep.py <collected> <kept>

  <collected>/repos.json, events.jsonl   gitrecon's output of this run
  <kept>/repos.json                      the public repositories as they are now
  <kept>/events/<year>-<month>.jsonl     every public event once, oldest first

An event keeps who did what, where and when. Its payload is left out: it repeats whole
profiles and commit e-mails, which nobody needs from here.
"""

import json
import sys
from pathlib import Path

FIELDS = ("id", "type", "action", "actor", "repo", "created_at", "url")


def lines(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()] if path.exists() else []


def main(collected: Path, kept: Path) -> None:
    repos = sorted(
        (repo for repo in json.loads((collected / "repos.json").read_text()) if not repo["private"]),
        key=lambda repo: repo["full_name"].lower(),
    )
    if not repos:
        sys.exit("no public repository came back: the kept data stays as it is")
    kept.mkdir(parents=True, exist_ok=True)
    (kept / "repos.json").write_text(json.dumps(repos, indent=2, ensure_ascii=False) + "\n")

    public = {repo["full_name"] for repo in repos}
    months: dict[str, dict[str, dict]] = {}
    for event in lines(collected / "events.jsonl"):
        if event["repo"] in public:
            months.setdefault(event["created_at"][:7], {})[event["id"]] = {key: event.get(key) for key in FIELDS}
    (kept / "events").mkdir(exist_ok=True)
    for month, new in months.items():
        path = kept / "events" / f"{month}.jsonl"
        known = {event["id"]: event for event in lines(path)}
        merged = sorted({**new, **known}.values(), key=lambda event: (event["created_at"], event["id"]))
        path.write_text("".join(json.dumps(event, ensure_ascii=False) + "\n" for event in merged))
        print(f"{month}: {len(merged) - len(known)} new events, {len(merged)} kept")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
