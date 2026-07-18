"""
data_cleaning.py
-----------------
Komponen untuk membersihkan data mentah dan membangun fitur
'content_soup' yang akan dipakai TF-IDF di tahap modeling.
"""

import os
import pandas as pd

from netflix_recommender import logger
from netflix_recommender.entity.config_entity import DataCleaningConfig


class DataCleaning:
    def __init__(self, config: DataCleaningConfig, cast_limit: int = 3):
        self.config = config
        self.cast_limit = cast_limit

    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Menangani missing value dan duplikat.

        Strategi:
        - director, cast, country -> isi 'Unknown'
        - rating -> isi modus
        - date_added, duration -> drop baris (jumlahnya kecil)
        - drop duplikat
        """
        df_clean = df.copy()

        for col in ["director", "cast", "country"]:
            df_clean[col] = df_clean[col].fillna("Unknown")

        df_clean["rating"] = df_clean["rating"].fillna(df_clean["rating"].mode()[0])

        df_clean = df_clean.dropna(subset=["date_added", "duration"])
        df_clean = df_clean.drop_duplicates()
        df_clean = df_clean.reset_index(drop=True)

        logger.info(f"Data cleaned. Shape: {df_clean.shape}, missing values left: {df_clean.isnull().sum().sum()}")
        return df_clean

    def _create_content_soup(self, row: pd.Series) -> str:
        genres = str(row["listed_in"]).replace(",", " ")
        description = str(row["description"])
        director = str(row["director"]).replace(",", " ")
        cast = " ".join(str(row["cast"]).split(",")[: self.cast_limit])
        return f"{genres} {description} {director} {cast}"

    def build_content_soup(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Menambahkan kolom 'content_soup' hasil gabungan genre,
        deskripsi, director, dan cast — dipakai sebagai input TF-IDF.
        """
        df = df.copy()
        df["content_soup"] = df.apply(self._create_content_soup, axis=1)
        logger.info("Content soup column created.")
        return df

    def save_cleaned_data(self, df: pd.DataFrame) -> None:
        """
        Simpan data yang sudah dibersihkan ke data/processed/.
        """
        os.makedirs(self.config.processed_data_dir, exist_ok=True)
        df.to_csv(self.config.cleaned_data_path, index=False)
        logger.info(f"Cleaned data saved at: {self.config.cleaned_data_path}")