import os
import hmac
import hashlib
import subprocess
import shutil

from fastapi import FastAPI, Request, HTTPException, BackgroundTasks

app = FastAPI(title="GitHub Webhook Receiver")

WEBHOOK_SECRET = os.getenv("GITHUB_WEBHOOK_SECRET")
PREFECT_API_URL = "http://127.0.0.1:4200/api"


def verify_signature(body, signature):
    if not WEBHOOK_SECRET or not signature:
        return False

    expected = "sha256=" + hmac.new(
        WEBHOOK_SECRET.encode(),
        body,
        hashlib.sha256
    ).hexdigest()

    return hmac.compare_digest(expected, signature)


def trigger_prefect():
    prefect_command = shutil.which("prefect")

    if not prefect_command:
        raise RuntimeError("Prefect command not found")

    subprocess.run(
        [
            prefect_command,
            "deployment",
            "run",
            "code/code-deployment"
        ],
        check=True,
        env={
            **os.environ,
            "PREFECT_API_URL": PREFECT_API_URL
        },
        timeout=60
    )


@app.get("/")
def home():
    return {"status": "Webhook receiver is running"}


@app.post("/webhook")
async def github_webhook(
    request: Request,
    background_tasks: BackgroundTasks
):
    body = await request.body()

    signature = request.headers.get("X-Hub-Signature-256")

    if not verify_signature(body, signature):
        raise HTTPException(
            status_code=401,
            detail="Invalid webhook signature"
        )

    event = request.headers.get("X-GitHub-Event")

    if event != "push":
        return {"message": "Event ignored"}

    background_tasks.add_task(trigger_prefect)

    return {
        "message": "GitHub push received",
        "deployment": "code/code-deployment"
    }
