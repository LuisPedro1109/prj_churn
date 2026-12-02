from sklearn.metrics import accuracy_score, roc_auc_score

def compute_metrics(y_true, proba, threshold=0.5):
    return {"accuracy": accuracy_score(y_true, proba > threshold),
            "roc_auc": roc_auc_score(y_true, proba)}