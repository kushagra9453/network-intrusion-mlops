import pandas as pd
import pickle
import os
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from src.utils.config_manager import load_config
from src.utils.logger import logging


class TrainingPipeline:
    def __init__(self):
        self.config = load_config()

    def run(self):
        print("\nSTARTING TRAINING PIPELINE...\n")

        # ---------------- LOAD DATA ----------------
        processed_path = self.config["data_transformation"]["processed_data_path"]

        if not os.path.exists(processed_path):
            print(f"ERROR: Processed file not found → {processed_path}")
            return

        df = pd.read_csv(processed_path)
        print("Processed data loaded")

        # ---------------- SPLIT X / y ----------------
        if "target" not in df.columns:
            print("ERROR: target column not found in processed data")
            print("Columns:", df.columns.tolist())
            return

        X = df.drop(columns=["target"])
        y = df["target"]

        print("Training model...")

        # ---------------- MODEL ----------------
        model = LogisticRegression(max_iter=200, random_state=42)
        model.fit(X, y)

        preds = model.predict(X)
        acc = accuracy_score(y, preds)

        print(f"Training Accuracy: {acc:.4f}")

        # ---------------- CREATE EXPERIMENT ----------------
        base_dir = "artifacts"
        os.makedirs(base_dir, exist_ok=True)

        existing = [d for d in os.listdir(base_dir) if d.startswith("exp_")]
        exp_id = len(existing) + 1
        exp_dir = os.path.join(base_dir, f"exp_{exp_id}")
        os.makedirs(exp_dir, exist_ok=True)

        # ---------------- SAVE MODEL ----------------
        model_path = os.path.join(exp_dir, "model.pkl")
        with open(model_path, "wb") as f:
            pickle.dump(model, f)

        # ---------------- SAVE METRICS ----------------
        metrics_path = os.path.join(exp_dir, "metrics.json")
        with open(metrics_path, "w") as f:
            f.write(f'{{"accuracy": {acc}}}')

        # ---------------- SAVE PARAMS ----------------
        params_path = os.path.join(exp_dir, "params.json")
        with open(params_path, "w") as f:
            f.write('{"model": "LogisticRegression", "random_state": 42}')

        print("\nTRAINING COMPLETED")
        print(f"Model saved → {model_path}")
        print(f"Metrics saved → {metrics_path}")
        print(f"Params saved → {params_path}")


# ---------------- RUN ----------------
if __name__ == "__main__":
    pipeline = TrainingPipeline()
    pipeline.run()