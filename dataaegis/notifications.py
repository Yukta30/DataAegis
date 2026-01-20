"""Notification helpers.

This module uses a *safe stub* approach: by default it prints alerts to stdout.
If you set SLACK_WEBHOOK_URL, it will POST to Slack.

Keep secrets out of GitHub; use environment variables.
"""

from __future__ import annotations

import os
import json
import requests


def notify(message: str) -> None:
    webhook = os.getenv("SLACK_WEBHOOK_URL")
    if not webhook:
        print(f"[DataAegis ALERT] {message}")
        return
    payload = {"text": message}
    r = requests.post(webhook, data=json.dumps(payload), headers={"Content-Type": "application/json"}, timeout=10)
    r.raise_for_status()
