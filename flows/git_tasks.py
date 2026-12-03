import subprocess
from pathlib import Path
from prefect import task


@task(name="clone-or-update-project")
def clone_or_update_project():
    project_dir = Path(__file__).resolve().parent.parent

    subprocess.run(
        ["git", "-C", str(project_dir), "pull", "origin", "main"],
        check=True
    )

    return "GitHub project updated successfully"
