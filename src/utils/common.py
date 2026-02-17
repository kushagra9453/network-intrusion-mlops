import yaml
import os
import json


def read_yaml(file_path: str):
    with open(file_path, "r") as yaml_file:
        return yaml.safe_load(yaml_file)


def create_directories(path_to_directories: list):
    for path in path_to_directories:
        os.makedirs(path, exist_ok=True)


def save_json(path: str, data: dict):
    with open(path, "w") as f:
        json.dump(data, f, indent=4)
