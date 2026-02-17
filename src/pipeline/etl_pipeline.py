from src.components.data_ingestion import DataIngestion
from src.components.data_validation import DataValidation
from src.components.data_transformation import DataTransformation
from src.utils.config_manager import load_config
from src.utils.logger import logging


class ETLPipeline:
    def __init__(self):
        self.config = load_config()

    def run(self):
        logging.info("ETL Pipeline Started")

        ingestion = DataIngestion(self.config)
        df = ingestion.run()

        validation = DataValidation(self.config)
        validation.validate(df)

        transformation = DataTransformation(self.config)
        transformation.run(df)

        logging.info("ETL Pipeline Completed")