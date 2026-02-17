import yaml
from src.utils.logger import logging


def load_config(config_path="config/config.yaml"):
    logging.info("Loading configuration file")

    with open(config_path, "r") as file:
        config = yaml.safe_load(file)

    logging.info("Configuration loaded successfully")
    return config