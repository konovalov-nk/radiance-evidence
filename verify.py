"""Reproduce the timeline and check the exported evidence using Python 3."""
from datetime import datetime, timezone
from pathlib import Path
import csv
import json

data = Path(__file__).parent / "data"


def load(name):
    return json.loads((data / name).read_text(encoding="utf-8"))


def milliseconds(post_id):
    return (int(post_id) >> 22) + 1288834974657


posts = {p["id"]: p for p in load("thread.json")}
for key, post in posts.items():
    seconds, ms = divmod(milliseconds(key), 1000)
    assert seconds == int(post["created_timestamp"])
    stamp = datetime.fromtimestamp(seconds, timezone.utc)
    assert post["utc"] == f"{stamp:%Y-%m-%d %H:%M:%S}.{ms:03d}"
    if post["reply"] in posts:
        assert post["reply_to_handle"].lower() == posts[post["reply"]]["author"].lower()

request = "2134493298307801144"
other = "2134494067249631692"
direct = "2134494394715672651"
assert posts[other]["reply"] == "2134492389205021019"
assert posts[other]["reply_to_handle"] == "yunqalus"
assert posts[direct]["quote"] == other and posts[direct]["reply"] == request
for key in (direct, "2134504310407123271"):
    parent = posts[key]["reply"]
    delta = milliseconds(key) - milliseconds(parent)
    print(f'{key} → @{posts[parent]["author"]}: {delta / 1000:.3f} seconds')

graph = load("graph.json")
refs = load("references.json")
inventory = {item["file"] for item in load("manifest.json").values()}
for edge in graph["edges"]:
    assert edge["src"] in graph["nodes"] and edge["dst"] in graph["nodes"]
    assert edge["refs"] and set(edge["refs"]) <= refs.keys()
    if edge["view"] == "thread":
        assert posts[edge["src"][1:]][edge["label"]] == edge["dst"][1:]
for ref in refs.values():
    assert ref["url"].startswith("https://") and set(ref["files"]) <= inventory
print(f'{len(graph["nodes"])} nodes, {len(refs)} references, {len(posts)} posts')

with (data / "amitabha.csv").open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
assert len({r["sha"] for r in rows}) == len(rows) == 109
for row in rows:
    assert row["author_name"] == row["committer_name"] == "ReversedGravity"
    assert not row["author_login"] and not row["committer_login"]
print(f'{len(rows)} commits with unlinked Git names, {rows[-1]["sha"][:7]} → {rows[0]["sha"][:7]}')
