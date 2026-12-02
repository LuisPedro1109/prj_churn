import pickle
from sklearn.ensemble import RandomForestClassifier
from churn.evaluate import compute_metrics
from sklearn.model_selection import train_test_split
from churn.config import settings
from churn.data import load_clean
from churn.features import CategoricalEncoder, add_derived_features, split_features_target

def train(config=settings):
    df = add_derived_features(load_clean(config.data_path, config.id_column))
    X, y = split_features_target(df, config.target, config.positive_label)
    Xtr, Xte, ytr, yte = train_test_split(
        X, y, test_size=config.test_size, random_state=config.random_state, stratify=y)

    enc = CategoricalEncoder().fit(Xtr)
    model = RandomForestClassifier(
        n_estimators=config.n_estimators, random_state=config.random_state
    ).fit(enc.transform(Xtr), ytr)

    proba = model.predict_proba(enc.transform(Xte))[:, 1]
    metrics = compute_metrics(yte, proba)

    config.model_path.parent.mkdir(exist_ok=True)
    with open(config.model_path, "wb") as f:
        pickle.dump({"model": model, "encoder": enc}, f)
    return model, metrics

if __name__ == "__main__":
    print("métricas no teste:", train()[1])