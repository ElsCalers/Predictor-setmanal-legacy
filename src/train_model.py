from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

from src.feature_engineering import (
    add_features,
    FEATURES
)

from src.github_storage import (
    save_model
)


def train(df, ticker):

    ticker = ticker.upper()

    df = add_features(df)

    X = df[FEATURES]
    y = df["target"]

    split = int(len(df) * 0.8)

    X_train = X.iloc[:split]
    X_test = X.iloc[split:]

    y_train = y.iloc[:split]
    y_test = y.iloc[split:]

    model = RandomForestClassifier(
        n_estimators=300,
        max_depth=8,
        min_samples_leaf=10,
        random_state=42
    )

    model.fit(
        X_train,
        y_train
    )

    pred = model.predict(
        X_test
    )

    accuracy = accuracy_score(
        y_test,
        pred
    )

    save_model(
        model,
        f"{ticker}.pkl"
    )

    return accuracy
