from src.utils.logger import logging

class DataValidation:
    def __init__(self, config):
        self.config = config

    def validate(self, df):
        logging.info("Starting Data Validation")

        schema = self.config["data_validation"]["schema"]

        required_cols = (
            schema["numerical_columns"]
            + schema["categorical_columns"]
            + [schema["target_column"]]
        )

        missing = [col for col in required_cols if col not in df.columns]

        if missing:
            raise Exception(f"Missing columns: {missing}")

        logging.info("Data validation passed")
        return True