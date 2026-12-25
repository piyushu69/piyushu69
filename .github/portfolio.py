"""Check the first outstanding project and create at most one verified fork per IST day."""

from datetime import date, datetime
import json
import os
from pathlib import Path
import time
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from zoneinfo import ZoneInfo

OWNER = "piyushu69"
IST = ZoneInfo("Asia/Kolkata")
START = date(2026, 12, 23)
PROJECTS = json.loads(Path(__file__).with_name("projects.json").read_text())
TOKEN = os.getenv("PORTFOLIO_TOKEN")


def api(path, data=None, method=None, optional=False):
    headers = {"Accept": "application/vnd.github+json"}
    if TOKEN:
        headers["Authorization"] = "Bearer " + TOKEN
    body = json.dumps(data).encode() if data else None
    request = Request(
        "https://api.github.com/" + path, data=body, headers=headers, method=method
    )
    try:
        with urlopen(request, timeout=25) as response:
            return json.load(response)
    except HTTPError as exc:
        if optional and exc.code == 404:
            return None
        raise


def verify(fork, project):
    if (
        fork.get("parent", {}).get("id") != project["id"]
        or fork["private"]
        or fork["owner"]["login"] != OWNER
    ):
        raise RuntimeError("Fork parent or ownership mismatch. No changes made.")


def run(today):
    day = (today - START).days + 1
    if not 1 <= day <= 30:
        return
    if TOKEN:
        if api("user")["login"] != OWNER:
            raise RuntimeError("Wrong account")
        print("Authenticated as", OWNER, flush=True)
    existing = api("users/" + OWNER + "/repos?type=owner&per_page=100&sort=created")
    names = {repo["name"].lower(): repo for repo in existing}
    created = any(
        repo["fork"]
        and datetime.fromisoformat(repo["created_at"]).astimezone(IST).date() == today
        for repo in existing
    )
    completed_today = False
    for index, project in enumerate(PROJECTS[:day]):
        source = project["project"]
        name = source.split("/")[1]
        target = "repos/" + OWNER + "/" + name
        if name.lower() in names:
            if not names[name.lower()]["fork"]:
                raise RuntimeError("Existing non-fork at " + name)
            fork = api(target)
            verify(fork, project)
            # Migrate the original fork label once, leaving later manual edits intact.
            if (
                TOKEN
                and source == "karpathy/micrograd"
                and fork.get("description")
                == "Contribution fork of karpathy/micrograd • Fixes one-shot iterator inputs across neurons and tests outputs, gradients and remaining values."
            ):
                label = "Piyush Upadhyay · Contribution to karpathy/micrograd · PR #138 shares iterator inputs across neurons and checks the gradients."
                result = api(target, {"description": label}, method="PATCH")
                if result.get("description") != label:
                    raise RuntimeError("Fork description update failed")
                print("Verified fork metadata write on", target)
            timestamp = datetime.fromisoformat(names[name.lower()]["created_at"])
            if timestamp.astimezone(IST).date() == today:
                completed_today = True
            continue
        print("Outstanding project:", source, flush=True)
        if completed_today and day < len(PROJECTS):
            print(
                f"::warning::Daily fork verified. {index}/{len(PROJECTS)} complete. Next: {source}. Behind schedule by {day-index}."
            )
            return
        if not TOKEN:
            raise RuntimeError(
                "Missing scheduled fork. Check the local run or authorize the cloud fork credential."
            )
        if created:
            raise RuntimeError("One fork already created today. Backlog remains.")
        upstream = api("repos/" + source)
        if (
            upstream["id"] != project["id"]
            or upstream["full_name"] != source
            or upstream["archived"]
            or upstream["private"]
            or upstream["disabled"]
            or not project["license"]
            or (upstream["license"] or {}).get("spdx_id") != project["license"]
        ):
            raise RuntimeError("Project identity, availability or license needs review")
        if api(target, optional=True):
            raise RuntimeError("Name conflict")
        branch = "/commits/" + upstream["default_branch"]
        sha = api("repos/" + source + branch)["sha"]
        api("repos/" + source + "/forks", {"default_branch_only": True})
        for _ in range(12):
            time.sleep(5)
            fork = api(target, optional=True)
            if fork:
                verify(fork, project)
                head = api(target + branch, optional=True)
                if head and head["sha"] == sha:
                    break
        else:
            raise RuntimeError("Could not verify the fork commit")
        api(
            target,
            {
                "description": "Learning fork of "
                + source
                + " • Goal: "
                + project["goal"]
            },
            method="PATCH",
        )
        print("Verified", fork["html_url"], sha)
        return
    print("All scheduled projects present through day", day)


if __name__ == "__main__":
    run(datetime.now(IST).date())
