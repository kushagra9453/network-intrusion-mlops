import pandas as pd
import pickle
import os


class PredictionPipeline:
    def __init__(self):
        self.artifacts_dir = "artifacts"

    def _get_latest_experiment(self):
        exps = [d for d in os.listdir(self.artifacts_dir) if d.startswith("exp_")]
        if not exps:
            raise Exception("No trained model found")

        exps.sort(key=lambda x: int(x.split("_")[1]))
        return os.path.join(self.artifacts_dir, exps[-1])

    def run(self):
        print("\nSTARTING PREDICTION PIPELINE...\n")

        # ---------- Load latest model ----------
        exp_dir = self._get_latest_experiment()
        model_path = os.path.join(exp_dir, "model.pkl")

        if not os.path.exists(model_path):
            print("Model not found")
            return

        with open(model_path, "rb") as f:
            model = pickle.load(f)

        print(f"Loaded model from: {model_path}")

        # ---------- Load preprocessor ----------
        preprocessor_path = "artifacts/preprocessor.pkl"
        if not os.path.exists(preprocessor_path):
            print("Preprocessor not found")
            return

        with open(preprocessor_path, "rb") as f:
            preprocessor = pickle.load(f)

        # ---------- Sample Input (replace later with real data) ----------
        sample = pd.DataFrame([{
            "duration": 0,
            "protocol_type": "tcp",
            "service": "http",
            "flag": "SF",
            "src_bytes": 181,
            "dst_bytes": 5450
        }])

        print("\nInput Sample:")
        print(sample)

        # ---------- Transform ----------
        X = preprocessor.transform(sample)
        if hasattr(X, "toarray"):
            X = X.toarray()

        # ---------- Predict ----------
        pred = model.predict(X)[0]

        print("\nPrediction:", pred)
        print("\nPREDICTION PIPELINE COMPLETED\n")


if __name__ == "__main__":
    pipeline = PredictionPipeline()
    pipeline.run()