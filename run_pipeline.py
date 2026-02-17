from src.pipeline.etl_pipeline import ETLPipeline

if __name__ == "__main__":
    print("STARTING ETL PIPELINE...")
    pipeline = ETLPipeline()
    pipeline.run()
    print("ETL FINISHED.")