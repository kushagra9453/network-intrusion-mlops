from dataclasses import dataclass
from pathlib import Path


@dataclass
class DataConfig:
    raw_data_path: Path
    processed_data_path: Path
    test_size: float
    random_state: int


@dataclass
class ModelConfig:
    model_name: str
    n_estimators: int
    max_depth: int


@dataclass
class ExperimentConfig:
    experiment_name: str
    artifact_dir: Path
