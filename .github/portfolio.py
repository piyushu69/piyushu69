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
END = date(2027, 1, 23)
PROJECTS = json.loads(Path(__file__).with_name("projects.json").read_text())
TOKEN = os.getenv("PORTFOLIO_TOKEN")


def api(path, data=None, method=None, optional=False):
    headers = {"Accept": "application/vnd.github+json"}
    read_only = data is None and method in (None, "GET")
    credential = TOKEN or (os.getenv("AUDIT_TOKEN") if read_only else None)
    if credential:
        headers["Authorization"] = "Bearer " + credential
    body = json.dumps(data).encode() if data else None
    request = Request(
        "https://api.github.com/" + path, data=body, headers=headers, method=method
    )
    try:
        with urlopen(request, timeout=25) as response:
            if path == "user" and TOKEN:
                expires = response.headers.get("GitHub-Authentication-Token-Expiration")
                if expires:
                    print("Cloud credential expires", expires)
                scopes = response.headers.get("X-OAuth-Scopes")
                if scopes is not None and not {"public_repo", "repo"}.intersection(
                    scopes.replace(" ", "").split(",")
                ):
                    raise RuntimeError(
                        "Cloud token lacks public repository write access"
                    )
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


def finish_fork(project, branch, sha):
    source = project["project"]
    target = "repos/" + OWNER + "/" + source.split("/")[1]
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
            "description": "Piyush Upadhyay · Learning fork of "
            + source
            + " • Goal: "
            + project["goal"]
        },
        method="PATCH",
    )
    print("Verified", fork["html_url"], sha)


def run(today):
    if not START <= today <= END:
        return
    if os.getenv("RUN_DAY", today.strftime("%Y%m%d")) != today.strftime("%Y%m%d"):
        raise RuntimeError("Retry crossed midnight in India. Refusing to advance.")
    pending = (
        Path(os.environ["RUNNER_TEMP"]) / "pending-fork.json"
        if TOKEN and os.getenv("RUNNER_TEMP")
        else None
    )
    # December 24 and 25 were missed. Keep the original project order.
    day = 1 + max(0, (today - date(2026, 12, 25)).days)
    if TOKEN:
        if api("user")["login"] != OWNER:
            raise RuntimeError("Wrong account")
        print("Authenticated as", OWNER, flush=True)
    elif os.getenv("AUDIT") == "true":
        if not os.getenv("AUDIT_TOKEN"):
            raise RuntimeError("Missing read-only GitHub Actions audit token")
        print("Read-only authenticated audit", flush=True)
    # A timed-out POST may already have created the fork. Resume that
    # exact project, including commit verification and the About update.
    if pending and pending.exists():
        source, branch, sha = json.loads(pending.read_text())
        project = next(p for p in PROJECTS[:day] if p["project"] == source)
        if api("repos/" + OWNER + "/" + source.split("/")[1], optional=True):
            finish_fork(project, branch, sha)
            return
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
            timestamp = datetime.fromisoformat(names[name.lower()]["created_at"])
            if timestamp.astimezone(IST).date() == today:
                completed_today = True
            continue
        print("Outstanding project:", source, flush=True)
        if completed_today and today < END:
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
        if pending:
            if pending.exists() and json.loads(pending.read_text())[0] != source:
                raise RuntimeError("Pending fork changed during retry")
            pending.write_text(json.dumps([source, branch, sha]))
        api("repos/" + source + "/forks", {"default_branch_only": True})
        finish_fork(project, branch, sha)
        return
    print("All scheduled projects present through day", day)


if __name__ == "__main__":
    run(datetime.now(IST).date())
