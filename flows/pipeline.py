from prefect import flow
from flows.git_tasks import clone_or_update_project
from flows.tasks import (
    prepare_data_task,
    train_model_task,
    evaluate_model_task,
    save_model_task,
    load_model_task,
)


@flow(name="train")
def train_flow():
    x_train, x_test, y_train, y_test = prepare_data_task()
    model = train_model_task(x_train, y_train)
    save_model_task(model)
    return "Training completed"


@flow(name="evaluate")
def evaluate_flow():
    x_train, x_test, y_train, y_test = prepare_data_task()
    model = load_model_task()
    accuracy = evaluate_model_task(model, x_test, y_test)
    return accuracy


@flow(name="all")
def all_flow():
    clone_or_update_project()
    train_flow()
    return evaluate_flow()


@flow(name="predict")
def predict_flow():
    model = load_model_task()
    x_train, x_test, y_train, y_test = prepare_data_task()
    predictions = model.predict(x_test[:5])
    print("Predictions:", predictions)
    return predictions.tolist()


@flow(name="clean")
def clean_flow():
    import os

    for filename in ["model.joblib", "scaler.joblib"]:
        if os.path.exists(filename):
            os.remove(filename)
            print(f"{filename} deleted")

    return "Cleaning completed"


@flow(name="code")
def code_flow():
    import subprocess

    result = subprocess.run(
        ["python", "-m", "pytest", "-q"],
        capture_output=True,
        text=True,
    )
    print(result.stdout)
    if result.returncode != 0:
        raise RuntimeError(result.stderr or "Tests failed")

    return "Code tests passed"


@flow(name="install")
def install_flow():
    import subprocess

    subprocess.run(
        ["python", "-m", "pip", "install", "-r", "requirements.txt"],
        check=True,
    )

    return "Installation completed"
