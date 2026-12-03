import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
import joblib


def prepare_data(data_path="Churn_Modelling.csv"):
    """Charge, nettoie et prépare les données."""

    data = pd.read_csv(data_path)

    # Supprimer les colonnes inutiles
    data = data.drop(["Surname", "Geography"], axis=1)

    # Encoder Gender en valeurs numériques
    encoder = LabelEncoder()
    data["Gender"] = encoder.fit_transform(data["Gender"])

    # Supprimer les lignes contenant des valeurs manquantes
    data = data.dropna()

    # Séparer les caractéristiques (X) et la cible (y)
    X = data.drop(["Exited", "RowNumber", "CustomerId"], axis=1)
    y = data["Exited"]

    # Diviser les données en entraînement et test
    x_train, x_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=1
    )

    # Normaliser les données
    scaler = StandardScaler()
    x_train_scaled = scaler.fit_transform(x_train)
    x_test_scaled = scaler.transform(x_test)

    # Sauvegarder le scaler
    joblib.dump(scaler, "scaler.joblib")

    return x_train_scaled, x_test_scaled, y_train, y_test


def train_model(x_train, y_train):
    """Entraîne un modèle Random Forest."""

    model = RandomForestClassifier(n_estimators=100, random_state=1)
    model.fit(x_train, y_train)

    return model


def evaluate_model(model, x_test, y_test):
    """Évalue le modèle avec Accuracy."""

    y_pred = model.predict(x_test)
    accuracy = accuracy_score(y_test, y_pred)

    print(f"Accuracy: {accuracy}")

    return accuracy


def save_model(model, model_path="model.joblib"):
    """Sauvegarde le modèle entraîné."""

    joblib.dump(model, model_path)
    print(f"Model saved to {model_path}")


def load_model(model_path="model.joblib"):
    """Charge un modèle sauvegardé."""

    model = joblib.load(model_path)
    print(f"Model loaded from {model_path}")

    return model
