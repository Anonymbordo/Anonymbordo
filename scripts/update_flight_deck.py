"""Show the newest eligible public repository on the profile flight deck."""
import json
import os
from pathlib import Path
import re
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape


def has_commits(owner, repository, headers):
    path = f"{quote(owner, safe='')}/{quote(repository, safe='')}"
    url = f"https://api.github.com/repos/{path}/commits?per_page=1"
    try:
        with urlopen(Request(url, headers=headers), timeout=20) as response:
            return bool(json.load(response))
    except HTTPError as error:
        if error.code in (404, 409):
            return False
        raise


def get_latest_project(owner, token):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-flight-deck"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    for page in range(1, 11):
        url = (
            f"https://api.github.com/users/{quote(owner, safe='')}/repos"
            f"?sort=created&direction=desc&type=owner&per_page=100&page={page}"
        )
        with urlopen(Request(url, headers=headers), timeout=20) as response:
            repos = json.load(response)
        for repo in repos:
            if (
                repo["name"].casefold() != owner.casefold()
                and repo["visibility"] == "public"
                and not repo["archived"]
                and not repo["fork"]
                and (repo["size"] > 0 or has_commits(owner, repo["name"], headers))
            ):
                return repo["name"]
        if len(repos) < 100:
            break
    return None


def update_deck(path, name):
    old_svg = path.read_text(encoding="utf-8")
    label = name if len(name) <= 38 else name[:35] + "…"
    new_svg, count = re.subn(
        r"(?<=<!-- project-name -->)[^<]*(?=<!-- /project-name -->)",
        lambda _: escape(label),
        old_svg,
    )
    if count != 1:
        raise ValueError("Expected one project name slot in the flight deck")
    if new_svg != old_svg:
        path.write_text(new_svg, encoding="utf-8")


if __name__ == "__main__":
    name = get_latest_project(os.environ["GITHUB_REPOSITORY_OWNER"], os.getenv("GH_TOKEN"))
    if name:
        update_deck(Path("assets/current-works-project.svg"), name)
