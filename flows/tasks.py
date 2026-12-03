from prefect import task
from model_pipeline import (
    prepare_data,
    train_model,
    evaluate_model,
    save_model,
    load_model,
)


@task(name="Prepare data", retries=1, retry_delay_seconds=2)
def prepare_data_task():
    return prepare_data()


@task(name="Train model")
def train_model_task(x_train, y_train):
    return train_model(x_train, y_train)


@task(name="Evaluate model")
def evaluate_model_task(model, x_test, y_test):
    return evaluate_model(model, x_test, y_test)


@task(name="Save model")
def save_model_task(model):
    save_model(model)


@task(name="Load model")
def load_model_task():
    return load_model()
