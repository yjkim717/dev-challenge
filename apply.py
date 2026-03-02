import hashlib
import hmac
import json
import os
import sys
from datetime import datetime, timezone

import requests

SIGNING_SECRET = os.environ["SIGNING_SECRET"]
ACTION_RUN_LINK = os.environ["ACTION_RUN_LINK"]

now = datetime.now(timezone.utc)
timestamp = now.strftime("%Y-%m-%dT%H:%M:%S.") + f"{now.microsecond // 1000:03d}Z"

payload = {
    "action_run_link": ACTION_RUN_LINK,
    "email": "yejinjenny717@gmail.com",
    "name": "YeoJin Kim",
    "repository_link": "https://github.com/yjkim717/dev-challenge",
    "resume_link": "https://www.linkedin.com/in/yeo-jin-jenny-k/",
    "timestamp": timestamp,
}

body = json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")

signature = hmac.new(SIGNING_SECRET.encode("utf-8"), body, hashlib.sha256).hexdigest()

response = requests.post(
    "https://b12.io/apply/submission",
    data=body,
    headers={
        "Content-Type": "application/json",
        "X-Signature-256": f"sha256={signature}",
    },
)

if response.status_code == 200:
    print("Submission successful!")
    print(response.text)
else:
    print(f"Submission failed with status {response.status_code}: {response.text}")
    sys.exit(1)
