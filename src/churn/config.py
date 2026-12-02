from pathlib import Path
from pydantic import BaseModel

class Settings(BaseModel):
    data_path: Path = Path("data/churn.csv")
    id_column: str = "customerID"
    target: str = "Churn"
    positive_label: str = "Yes"
    test_size: float = 0.25
    random_state: int = 42
    n_estimators: int = 200
    model_path: Path = Path("artifacts/churn_model.pkl")

settings = Settings()