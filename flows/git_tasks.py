import subprocess
from prefect import task


@task(name="clone-or-update-project")
def clone_or_update_project():
    repo_url = "https://github.com/chahdtroudi/mlops.git"

    subprocess.run(
        ["git", "pull", "origin", "main"],
        check=True,
        cwd="."
    )

    return "GitHub project updated successfully"
