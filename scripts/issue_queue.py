"""Durable GitHub issue queue. Run from the target repository root."""
import argparse
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import uuid


def api(path, **fields):
    cmd = ["gh", "api", "--hostname", "github.com", path]
    if fields:
        for key, value in fields.items():
            cmd.extend(["-f", f"{key}={value}"])
    else:
        cmd.extend(["--paginate", "--jq", ".[] | @json"])
    result = subprocess.check_output(cmd, timeout=60)
    return json.loads(result) if fields else [json.loads(line) for line in result.splitlines()]


def deliver(repo, task, action, body, event, number):
    base = f"repos/{repo}/issues"
    marker = f"<!-- progress:{event} -->"
    content = f"{body}\n\n{marker}"
    if not number:
        items = api(base + "?state=all&per_page=100")
        matches = [i for i in items if "pull_request" not in i and
                   (marker in (i["body"] or "") or
                    (i["state"] == "open" and i["title"] == task))]
        if len(matches) > 1:
            raise ValueError("Ambiguous issue title. Resolve duplicates before sync.")
        if not matches:
            if action != "start":
                raise ValueError("Missing start event")
            return api(base, title=task, body=content)["number"]
        number = matches[0]["number"]
        if marker in (matches[0]["body"] or ""):
            return number
    comments = f"{base}/{number}/comments"
    if not any(marker in (c["body"] or "") for c in api(comments + "?per_page=100")):
        api(comments, body=content)
    return number


def sync(db, repo):
    while True:
        with db:
            db.execute("BEGIN IMMEDIATE")
            row = db.execute("SELECT id,task,action,body,event,number FROM queue ORDER BY id LIMIT 1").fetchone()
            if not row:
                print("Queue empty")
                return
            key, task, action, body, event, number = row
            number = deliver(repo, task, action, body, event, number)
            db.execute("UPDATE queue SET number=? WHERE task=?", (number, task))
            db.execute("DELETE FROM queue WHERE id=?", (key,))
        print(f"Synced {key} https://github.com/{repo}/issues/{number}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo")
    parser.add_argument("action", choices=["start", "comment", "sync", "status"])
    parser.add_argument("task", nargs="?", help="Unique issue title or #number")
    parser.add_argument("body", nargs="?")
    args = parser.parse_args()
    repo = args.repo
    if not re.fullmatch(r"[\w-]+/[\w.-]+", repo):
        parser.error("Expected OWNER/REPO")
    origin = subprocess.check_output(["git", "remote", "get-url", "origin"], text=True).strip()
    if origin.removesuffix(".git") not in (f"https://github.com/{repo}", f"git@github.com:{repo}"):
        parser.error("Origin mismatch")
    folder = Path(".ai/issue-queue")
    if Path(".ai").is_symlink() or folder.is_symlink():
        parser.error("Unsafe queue directory")
    os.umask(0o077)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / (repo.replace("/", "+") + ".sqlite")
    if path.is_symlink() or subprocess.run(["git", "check-ignore", "-q", str(path)]).returncode:
        parser.error("Queue must be local and ignored by Git")
    db = sqlite3.connect(path, timeout=65)
    db.execute("""CREATE TABLE IF NOT EXISTS queue(
        id INTEGER PRIMARY KEY AUTOINCREMENT, task TEXT, action TEXT,
        body TEXT, event TEXT UNIQUE, number INTEGER, created TEXT DEFAULT CURRENT_TIMESTAMP)""")
    if args.action in ("start", "comment"):
        if not args.task or not args.body:
            parser.error("Supply task and body")
        number = int(args.task[1:]) if re.fullmatch(r"#[1-9][0-9]*", args.task) else None
        with db:
            db.execute("BEGIN IMMEDIATE")
            pending = db.execute("SELECT 1 FROM queue WHERE task=?", (args.task,)).fetchone()
            if not number and args.action == "comment" and not pending:
                parser.error("Use #number after start syncs, or queue start first")
            if pending and args.action == "start":
                parser.error("Already queued. Use comment or sync.")
            db.execute("INSERT INTO queue(task,action,body,event,number) VALUES(?,?,?,?,?)",
                       (args.task, args.action, args.body, uuid.uuid4().hex, number))
        print("Saved locally")
    if args.action == "sync":
        sync(db, repo)
    else:
        for row in db.execute("SELECT id,created,action,task FROM queue ORDER BY id"):
            print(*row)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.SubprocessError, sqlite3.Error) as error:
        sys.exit(f"Queue error ({type(error).__name__}): check status before retrying.")
