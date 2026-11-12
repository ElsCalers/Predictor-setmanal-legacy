import pickle

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from src.github_storage import ( save_model )

from src.feature_engineering import (
    add_features,
    FEATURES
)


def train(df):

    df = add_features(df)

    X = df[FEATURES]
    y = df["target"]

    split = int(len(df) * 0.8)

    X_train = X[:split]
    X_test = X[split:]

    y_train = y[:split]
    y_test = y[split:]

    model = RandomForestClassifier(
        n_estimators=300,
        max_depth=8,
        min_samples_leaf=10,
        random_state=42
    )

    model.fit(X_train, y_train)

    pred = model.predict(X_test)

    acc = accuracy_score(
        y_test,
        pred
    )

    save_model( model, "model.pkl" )

        pickle.dump(
            model,
            f
        )

    return acc
