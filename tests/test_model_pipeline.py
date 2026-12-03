import pytest
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.ensemble import RandomForestClassifier

from model_pipeline import (
    prepare_data,
    train_model,
    evaluate_model,
    save_model,
    load_model,
)


def test_prepare_data_normal():
    x_train, x_test, y_train, y_test = prepare_data()

    assert len(x_train) > 0
    assert len(x_test) > 0
    assert len(y_train) > 0
    assert len(y_test) > 0


def test_prepare_data_missing_file():
    with pytest.raises(FileNotFoundError):
        prepare_data("fichier_inexistant.csv")


def test_train_model_normal():
    x = np.array([[0, 0], [1, 1], [2, 2], [3, 3]])
    y = np.array([0, 0, 1, 1])

    model = train_model(x, y)

    assert isinstance(model, RandomForestClassifier)
    assert len(model.predict(x)) == 4


def test_train_model_empty_data():
    with pytest.raises(ValueError):
        train_model(np.empty((0, 2)), np.array([]))


def test_evaluate_model_normal():
    x = np.array([[0, 0], [1, 1], [2, 2], [3, 3]])
    y = np.array([0, 0, 1, 1])

    model = train_model(x, y)
    accuracy = evaluate_model(model, x, y)

    assert 0 <= accuracy <= 1


def test_evaluate_model_empty_data():
    x = np.empty((0, 2))
    y = np.array([])

    model = train_model(
        np.array([[0, 0], [1, 1], [2, 2], [3, 3]]),
        np.array([0, 0, 1, 1])
    )

    with pytest.raises(ValueError):
        evaluate_model(model, x, y)


def test_save_model_normal(tmp_path):
    model = train_model(
        np.array([[0, 0], [1, 1], [2, 2], [3, 3]]),
        np.array([0, 0, 1, 1])
    )

    path = tmp_path / "test_model.joblib"
    save_model(model, str(path))

    assert path.exists()


def test_load_model_normal(tmp_path):
    model = train_model(
        np.array([[0, 0], [1, 1], [2, 2], [3, 3]]),
        np.array([0, 0, 1, 1])
    )

    path = tmp_path / "test_model.joblib"
    save_model(model, str(path))

    loaded_model = load_model(str(path))

    assert isinstance(loaded_model, RandomForestClassifier)


def test_load_model_missing_file(tmp_path):
    path = tmp_path / "inexistant.joblib"

    with pytest.raises(FileNotFoundError):
        load_model(str(path))


def test_save_model_invalid_path():
    model = train_model(
        np.array([[0, 0], [1, 1], [2, 2], [3, 3]]),
        np.array([0, 0, 1, 1])
    )

    with pytest.raises(Exception):
        save_model(model, "/chemin_inexistant/model.joblib")
