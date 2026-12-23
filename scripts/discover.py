#!/usr/bin/env python3
"""Find new GitHub repos about Kimi K3.2 Flash that are not in the README yet.

Writes data/candidates.md. Run daily by .github/workflows/discover.yml.
"""
import json, os, re, urllib.parse, urllib.request

QUERIES = ["kimi k3.2", "kimi-k3.2", "kimi-k3-2", "k3.2 flash", "k3.2-flash"]
readme = open("README.md", encoding="utf-8").read()
headers = {"User-Agent": "awesome-kimi-k3.2-flash", "Accept": "application/vnd.github+json"}
if os.environ.get("GITHUB_TOKEN"):
    headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]

found = {}
for q in QUERIES:
    url = "https://api.github.com/search/repositories?q=" + urllib.parse.quote(q) + "&sort=updated&per_page=50"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers)) as r:
        for item in json.load(r)["items"]:
            found[item["full_name"]] = item

match = re.compile(r"k3[.\-_]2", re.I)
new = [r for r in found.values()
       if r["html_url"].lower() not in readme.lower()
       and match.search(r["full_name"] + " " + (r["description"] or ""))]
new.sort(key=lambda r: -r["stargazers_count"])
os.makedirs("data", exist_ok=True)
with open("data/candidates.md", "w", encoding="utf-8") as f:
    f.write("# Candidates to review\n\nAuto-generated. Not endorsed until a maintainer moves them into the README.\n\n")
    f.write("| Stars | Repo | Description |\n|---|---|---|\n")
    for r in new:
        desc = re.sub(r"[|\n]", " ", r["description"] or "")[:140]
        f.write(f"| {r['stargazers_count']} | [{r['full_name']}]({r['html_url']}) | {desc} |\n")
print(f"{len(new)} candidates")
