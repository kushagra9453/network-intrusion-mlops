import pandas as pd
import pickle
import os
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from src.utils.logger import logging


class DataTransformation:
    def __init__(self, config):
        self.config = config

    def run(self, df):
        logging.info("Starting Data Transformation")

        schema = self.config["data_validation"]["schema"]

        # ---- SAFE COLUMN FETCH ----
        num_cols = schema.get("numerical_columns", [])
        cat_cols = schema.get("categorical_columns", [])
        target_col = schema.get("target_column", "label")

        print("COLUMNS FOUND →", df.columns.tolist())   # debug

        # ---- CHECK TARGET ----
        if target_col not in df.columns:
            raise Exception(f"Target column '{target_col}' NOT FOUND in dataset")

        X = df.drop(columns=[target_col])
        y = df[target_col]

        # ---- PREPROCESSOR ----
        preprocessor = ColumnTransformer(
            transformers=[
                ("num", StandardScaler(), num_cols),
                ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
            ],
            remainder="passthrough"
        )

        X_transformed = preprocessor.fit_transform(X)

        if hasattr(X_transformed, "toarray"):
            X_transformed = X_transformed.toarray()

        processed_df = pd.DataFrame(X_transformed)
        processed_df["target"] = y.values

        processed_path = self.config["data_transformation"]["processed_data_path"]
        preprocessor_path = self.config["data_transformation"]["preprocessor_obj_path"]

        os.makedirs(os.path.dirname(processed_path), exist_ok=True)
        os.makedirs(os.path.dirname(preprocessor_path), exist_ok=True)

        processed_df.to_csv(processed_path, index=False)

        with open(preprocessor_path, "wb") as f:
            pickle.dump(preprocessor, f)

        logging.info("Data Transformation Completed")
        logging.info(f"Processed data saved at: {processed_path}")
        logging.info(f"Preprocessor saved at: {preprocessor_path}")

        return processed_df