"""
training_pipeline.py
---------------------
Orkestrasi alur training sekali jalan:
Data Ingestion -> Data Cleaning -> Feature Engineering -> Modeling -> Save Artifacts

Dipanggil dari main.py atau langsung dijalankan sebagai script.
"""

from netflix_recommender import logger
from netflix_recommender.config.configuration import ConfigurationManager
from netflix_recommender.components.data_ingestion import DataIngestion
from netflix_recommender.components.data_cleaning import DataCleaning
from netflix_recommender.components.recommender import Recommender


class TrainingPipeline:
    def __init__(self):
        self.config_manager = ConfigurationManager()

    def run(self):
        logger.info(">>>>>> Training pipeline started <<<<<<")

        # 1. Data Ingestion
        ingestion_config = self.config_manager.get_data_ingestion_config()
        data_ingestion = DataIngestion(config=ingestion_config)
        raw_df = data_ingestion.load_data()

        # 2. Data Cleaning + Feature Engineering
        cleaning_config = self.config_manager.get_data_cleaning_config()
        recommender_config = self.config_manager.get_recommender_config()
        data_cleaning = DataCleaning(config=cleaning_config, cast_limit=recommender_config.cast_limit)
        clean_df = data_cleaning.clean_data(raw_df)
        clean_df = data_cleaning.build_content_soup(clean_df)
        data_cleaning.save_cleaned_data(clean_df)

        # 3. Modeling (TF-IDF + Cosine Similarity)
        recommender = Recommender(config=recommender_config)
        vectorizer, tfidf_matrix = recommender.build_tfidf_matrix(clean_df)
        similarity_matrix = recommender.compute_similarity_matrix(tfidf_matrix)

        # 4. Save Artifacts
        recommender.save_artifacts(vectorizer, similarity_matrix, clean_df)

        logger.info(">>>>>> Training pipeline finished successfully <<<<<<")


if __name__ == "__main__":
    pipeline = TrainingPipeline()
    pipeline.run()