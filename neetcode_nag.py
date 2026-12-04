#!/usr/bin/env python3
"""
Duolingo-style NeetCode reminder.

NeetCode has no public progress API, but its GitHub Sync feature commits every
submission to a repo you choose. This script checks that repo for a commit
"today" and, if there isn't one, sends a push notification via ntfy.sh.

"Today" follows NeetCode's day, which resets at midnight UTC. The workflow runs
at 19:00, 21:00 and 23:00 UTC, and the messages get more insistent as the
reset gets closer.

Env vars:
  NEETCODE_REPO      owner/repo that NeetCode syncs to (e.g. hein/neetcode-submissions)
  GITHUB_TOKEN       token with read access to that repo (auto-provided in Actions)
  NTFY_TOPIC         your ntfy.sh topic name (pick something unguessable)
  TZ_NAME            IANA timezone for "today", default UTC (NeetCode's day)
  GITHUB_EVENT_NAME  set by Actions; a manual run (workflow_dispatch) acts as the 23:00 run
Stdlib only, no installs needed.
"""
import json
import os
import random
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

REPO = os.environ["NEETCODE_REPO"]
TOKEN = os.environ.get("GITHUB_TOKEN", "")
TOPIC = os.environ["NTFY_TOPIC"]
TZ_NAME = os.environ.get("TZ_NAME", "UTC")
TZ = timezone.utc if TZ_NAME == "UTC" else ZoneInfo(TZ_NAME)
LOOKBACK_DAYS = 120
FIRST_RUN_HOUR = 19  # earliest scheduled run (UTC)
MANUAL_RUN_HOUR = 23  # a manual run pretends to be the last-call run


def github_commit_dates():
    """Return the set of dates (in TZ) that have at least one commit."""
    since = (datetime.now(TZ) - timedelta(days=LOOKBACK_DAYS)).astimezone(timezone.utc)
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
            # The API gives an ISO-8601 timestamp with its UTC offset ("...Z");
            # convert it to TZ (UTC) before taking the date.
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
    """Escalate by UTC hour: 19 gentle, 21 high, 23 urgent."""
    at_stake = f"Your {streak}-day streak is on the line. " if streak else ""
    if hour < 21:
        return "Time for NeetCode 🧠", at_stake + random.choice([
            "About 5 hours until NeetCode's day resets. 15 minutes, one problem.",
            "About 5 hours left today. One problem is all it takes.",
        ]), "default"
    if hour < 23:
        return "Still no NeetCode today 👀", at_stake + random.choice([
            "About 3 hours until the reset. Just open the next problem.",
            "About 3 hours left. You did Duolingo, you can do one problem.",
        ]), "high"
    return "Last call 🦉", at_stake + random.choice([
        "Under 1 hour until NeetCode resets. Don't let today be a zero.",
        "Less than an hour left. One easy re-solve, five minutes. Go.",
    ]), "urgent"


def notify(title, body, priority):
    req = urllib.request.Request(
        f"https://ntfy.sh/{TOPIC}",
        data=body.encode(),
        headers={"Title": title, "Priority": priority, "Tags": "computer",
                 "Click": "https://neetcode.io/roadmap"},
    )
    urllib.request.urlopen(req).read()


def main():
    now = datetime.now(TZ)
    if os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch":
        hour = MANUAL_RUN_HOUR
    else:
        hour = now.hour
        if hour < FIRST_RUN_HOUR:
            # GitHub delayed a scheduled run past the reset; it would nag
            # about a day that has only just started.
            print(f"Scheduled run started late ({now:%H:%M} {TZ_NAME}). Skipping.")
            return 0
    dates = github_commit_dates()
    streak = current_streak(dates, now.date())
    if now.date() in dates:
        print(f"Done today. Streak: {streak}. No reminder sent.")
        return 0
    title, body, prio = pick_message(hour, streak)
    notify(title, body, prio)
    print(f"Reminder sent ({prio}). Streak at risk: {streak}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
