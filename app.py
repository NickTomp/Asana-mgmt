import requests
import os
from datetime import datetime, timezone
import time


ASANA_TOKEN = os.getenv("ASANA_TOKEN")

if not ASANA_TOKEN:
    raise ValueError("ASANA_TOKEN is not set")

headers = {
    "Authorization": f"Bearer {ASANA_TOKEN}"
}

LOG_FILE = os.getenv("LOG_FILE", "/app/logs/run.log")


def log(text):
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {text}"
    print(line)

    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(line + "\n")
        f.flush()


def load_projects():
    with open("projects.txt", "r") as f:
        return [line.strip() for line in f if line.strip()]


def get_tasks(project_id):
    url = f"https://app.asana.com/api/1.0/projects/{project_id}/tasks"
    params = {
        "completed": True,
        "opt_fields": "completed_at,name"
    }

    r = requests.get(url, headers=headers, params=params)
    r.raise_for_status()
    return r.json().get("data", [])


def delete_task(task_id):
    url = f"https://app.asana.com/api/1.0/tasks/{task_id}"
    r = requests.delete(url, headers=headers)

    if r.status_code not in (200, 204):
        log(f"ERROR deleting task {task_id}: {r.text}")


def main():
    log("=== START RUN ===")

    try:
        projects = load_projects()
    except Exception as e:
        log(f"ERROR loading projects: {e}")
        return

    log(f"Projects count: {len(projects)}")

    total_deleted = 0

    for project_id in projects:
        log(f"Project: {project_id}")

        try:
            tasks = get_tasks(project_id)
        except Exception as e:
            log(f"ERROR project {project_id}: {e}")
            continue

        for task in tasks:
            if task.get("completed_at"):
                log(f"DELETE: {task.get('name')}")
                delete_task(task.get("gid"))
                total_deleted += 1

    log(f"DONE. Deleted: {total_deleted}")
    log("=== END RUN ===\n")


#запуск раз в X часов
INTERVAL_HOURS = int(os.getenv("INTERVAL_HOURS", "24"))

if __name__ == "__main__":
    while True:
        main()
        sleep_seconds = INTERVAL_HOURS * 3600
        log(f"Sleeping {INTERVAL_HOURS} hours...")
        time.sleep(sleep_seconds)