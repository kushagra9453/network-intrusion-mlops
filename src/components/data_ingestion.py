import pandas as pd
from src.utils.logger import logging
from src.utils.common import read_yaml

class DataIngestion:
    def __init__(self, config):
        self.config = config

    def run(self):
        logging.info("Starting Data Ingestion")

        file_path = self.config["data_ingestion"]["raw_data_path"]
        df = pd.read_csv(file_path)

        logging.info(f"Raw data loaded: {df.shape}")
        return df