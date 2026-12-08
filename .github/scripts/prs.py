"""Rewrite the README block between PRS markers with my pull requests to other people's repos."""
import json, os, re, urllib.request

USER = "NAMAN-VERMA-02"


def api(url):
    token = os.environ.get("GITHUB_TOKEN")
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               **({"Authorization": f"Bearer {token}"} if token else {})})
    return json.load(urllib.request.urlopen(req, timeout=30))


def classify(state, merged_by, user=USER):
    """'merged' only when someone else merged it; closed-unmerged and self-merged PRs are left out."""
    if state == "open":
        return "open"
    if merged_by and merged_by != user:
        return "merged"
    return None


def clean_title(title):
    t = re.sub(r"^\w+(\([^)]*\))?!?:\s*", "", title.strip())  # drop "fix(scope): " style prefixes
    return (t[:1].upper() + t[1:]).replace("<", "&lt;")


def row(repo, pr, title, note):
    return (f"- **[{repo}](https://github.com/{repo})** [#{pr['number']}]({pr['html_url']}) "
            f"{clean_title(title)} <sub>· {note}</sub>")


def main():
    items = api(f"https://api.github.com/search/issues?q=author:{USER}+is:pr+-user:{USER}&per_page=100")["items"]
    assert items, "GitHub returned no PRs; refusing to blank the section"
    merged, open_ = [], []
    for it in items:
        repo = it["repository_url"].split("/repos/", 1)[1]
        pr = api(it["pull_request"]["url"])
        kind = classify(it["state"], (pr.get("merged_by") or {}).get("login"))
        if kind == "merged":
            merged.append((pr["merged_at"], row(repo, pr, it["title"], f"merged {pr['merged_at'][:10]}")))
        elif kind == "open":
            open_.append((pr["created_at"], row(repo, pr, it["title"], f"opened {pr['created_at'][:10]}")))
    parts = []
    if merged:
        parts += ["**Merged by the project's maintainers**", ""] + [r for _, r in sorted(merged, reverse=True)] + [""]
    if open_:
        parts += ["**Waiting for review**", ""] + [r for _, r in sorted(open_, reverse=True)] + [""]
    block = "<!--PRS:START-->\n" + "\n".join(parts) + "<!--PRS:END-->"
    text = open("README.md", encoding="utf-8").read()
    new, n = re.subn(r"<!--PRS:START-->.*?<!--PRS:END-->", lambda _: block, text, flags=re.S)
    assert n == 1, "PRS markers not found exactly once"
    open("README.md", "w", encoding="utf-8", newline="\n").write(new)
    print(f"{len(merged)} merged, {len(open_)} open")


if __name__ == "__main__":
    main()
