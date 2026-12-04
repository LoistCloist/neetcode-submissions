#!/usr/bin/env python3
"""
Duolingo-style NeetCode reminder.

NeetCode has no public progress API, but its GitHub Sync feature commits every
submission to a repo you choose. This script checks that repo for a commit
"today" (in your timezone). If there isn't one, it sends a push notification
via ntfy.sh, and the messages get more insistent as the night goes on.

Env vars:
  NEETCODE_REPO   owner/repo that NeetCode syncs to (e.g. hein/neetcode-submissions)
  GITHUB_TOKEN    token with read access to that repo (auto-provided in Actions)
  NTFY_TOPIC      your ntfy.sh topic name (pick something unguessable)
  TZ_NAME         IANA timezone, default America/New_York
Stdlib only, no installs needed.
"""
import json
import os
import random
import sys
import urllib.request
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

REPO = os.environ["NEETCODE_REPO"]
TOKEN = os.environ.get("GITHUB_TOKEN", "")
TOPIC = os.environ["NTFY_TOPIC"]
TZ = ZoneInfo(os.environ.get("TZ_NAME", "America/New_York"))
LOOKBACK_DAYS = 120


def github_commit_dates():
    """Return the set of local dates that have at least one commit."""
    since = (datetime.now(TZ) - timedelta(days=LOOKBACK_DAYS)).astimezone(ZoneInfo("UTC"))
    dates, page = set(), 1
    while True:
        url = (f"https://api.github.com/repos/{REPO}/commits"
               f"?since={since:%Y-%m-%dT%H:%M:%SZ}&per_page=100&page={page}")
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
        if TOKEN:
            req.add_header("Authorization", f"Bearer {TOKEN}")
        with urllib.request.urlopen(req) as r:
            commits = json.load(r)
        for c in commits:
            ts = c["commit"]["author"]["date"].replace("Z", "+00:00")
            dates.add(datetime.fromisoformat(ts).astimezone(TZ).date())
        if len(commits) < 100:
            return dates
        page += 1


def current_streak(dates, today):
    """Consecutive days ending today (or yesterday, if today isn't done yet)."""
    day = today if today in dates else today - timedelta(days=1)
    streak = 0
    while day in dates:
        streak += 1
        day -= timedelta(days=1)
    return streak


def pick_message(hour, streak):
    at_stake = f"Your {streak}-day streak is on the line. " if streak else ""
    if hour < 20:
        return "Time for NeetCode 🧠", at_stake + "15 minutes. One problem. That's it.", "default"
    if hour < 22:
        return "Still no NeetCode today 👀", at_stake + random.choice([
            "Just open the next problem. Watching the solution still counts.",
            "You did Duolingo. You can do one problem.",
        ]), "high"
    return "Last call 🦉", at_stake + random.choice([
        "Midnight is coming. Don't let today be a zero.",
        "One easy re-solve. Five minutes. Go.",
    ]), "urgent"


def notify(title, body, priority):
    req = urllib.request.Request(
        f"https://ntfy.sh/{TOPIC}",
        data=body.encode(),
        headers={"Title": title, "Priority": priority, "Tags": "computer",
                 "Click": "https://neetcode.io/roadmap"},
    )
    urllib.request.urlopen(req).read()


NAG_HOURS = {19, 21, 23}  # local hours to remind at; the cron runs hourly


def main():
    now = datetime.now(TZ)
    manual_test = os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch"  # TEMP: test only
    if now.hour not in NAG_HOURS and not manual_test:
        return 0
    dates = github_commit_dates()
    streak = current_streak(dates, now.date())
    if now.date() in dates:
        print(f"Done today. Streak: {streak}. No reminder sent.")
        return 0
    title, body, prio = pick_message(now.hour, streak)
    notify(title, body, prio)
    print(f"Reminder sent ({prio}). Streak at risk: {streak}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
