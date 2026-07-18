"""
data_ingestion.py
------------------
Komponen untuk membaca dataset mentah (netflix_titles.csv).
"""

import pandas as pd

from netflix_recommender import logger
from netflix_recommender.entity.config_entity import DataIngestionConfig


class DataIngestion:
    def __init__(self, config: DataIngestionConfig):
        self.config = config

    def load_data(self) -> pd.DataFrame:
        """
        Load dataset mentah dari path yang ditentukan di config.yaml.

        Returns
        -------
        pd.DataFrame
        """
        logger.info(f"Loading raw data from: {self.config.raw_data_path}")
        df = pd.read_csv(self.config.raw_data_path)
        logger.info(f"Raw data loaded. Shape: {df.shape}")
        return df