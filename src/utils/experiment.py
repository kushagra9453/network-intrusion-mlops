import os
import json


class ExperimentManager:
    def __init__(self, base_dir="artifacts"):
        self.base_dir = base_dir
        os.makedirs(base_dir, exist_ok=True)

    def _get_next_experiment_id(self):
        existing = [
            int(d.split("_")[1])
            for d in os.listdir(self.base_dir)
            if d.startswith("exp_")
        ]
        return max(existing) + 1 if existing else 1

    def create_experiment_dir(self):
        exp_id = self._get_next_experiment_id()
        exp_path = os.path.join(self.base_dir, f"exp_{exp_id}")
        os.makedirs(exp_path, exist_ok=True)
        return exp_path

    def save_json(self, data, path):
        with open(path, "w") as f:
            json.dump(data, f, indent=4)