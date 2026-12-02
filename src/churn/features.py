import pandas as pd

def add_derived_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["gasto_por_mes"] = df["TotalCharges"] / (df["tenure"] + 1)
    return df

def split_features_target(df, target, positive_label):
    y = (df[target] == positive_label).astype(int)
    return df.drop(columns=[target]), y

class CategoricalEncoder:
    def fit(self, X):
        self.cat_cols = X.select_dtypes(exclude="number").columns.tolist()
        self.maps = {c: {v: i for i, v in enumerate(sorted(X[c].dropna().unique()))}
                     for c in self.cat_cols}
        self.medians = X.drop(columns=self.cat_cols).median()
        return self

    def transform(self, X):
        X = X.copy()
        for c in self.cat_cols:
            X[c] = X[c].map(self.maps[c]).fillna(-1)
        return X.fillna(self.medians)