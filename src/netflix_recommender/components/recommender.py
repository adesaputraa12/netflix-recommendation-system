"""
recommender.py
---------------
Komponen inti content-based recommender: fit TF-IDF, hitung cosine
similarity antar semua judul, simpan/load artifacts, dan sediakan
fungsi pencarian rekomendasi.
"""

import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from netflix_recommender import logger
from netflix_recommender.entity.config_entity import RecommenderConfig
from netflix_recommender.utils.common import save_object, load_object, find_closest_title


class Recommender:
    def __init__(self, config: RecommenderConfig):
        self.config = config

    def build_tfidf_matrix(self, df: pd.DataFrame, text_column: str = "content_soup"):
        """
        Fit TfidfVectorizer pada kolom content_soup.

        Returns
        -------
        vectorizer : TfidfVectorizer (sudah di-fit)
        tfidf_matrix : sparse matrix
        """
        vectorizer = TfidfVectorizer(
            stop_words=self.config.stop_words,
            max_features=self.config.max_features,
        )
        tfidf_matrix = vectorizer.fit_transform(df[text_column])
        logger.info(f"TF-IDF matrix built. Shape: {tfidf_matrix.shape}")
        return vectorizer, tfidf_matrix

    def compute_similarity_matrix(self, tfidf_matrix) -> np.ndarray:
        """
        Menghitung cosine similarity antar semua judul.
        """
        similarity_matrix = cosine_similarity(tfidf_matrix, tfidf_matrix)
        logger.info(f"Similarity matrix computed. Shape: {similarity_matrix.shape}")
        return similarity_matrix

    def save_artifacts(self, vectorizer, similarity_matrix, df: pd.DataFrame) -> None:
        """
        Simpan vectorizer, similarity matrix, dan data referensi
        (title + metadata) ke disk supaya backend tidak perlu re-train.
        """
        save_object(vectorizer, self.config.vectorizer_path)
        save_object(similarity_matrix, self.config.similarity_matrix_path)
        save_object(
            df[["title", "type", "listed_in"]].reset_index(drop=True),
            self.config.cleaned_data_reference_path,
        )
        logger.info("All recommender artifacts saved.")

    @staticmethod
    def load_artifacts(vectorizer_path, similarity_matrix_path, reference_data_path):
        """
        Load vectorizer, similarity matrix, dan data referensi
        yang sudah tersimpan.
        """
        vectorizer = load_object(vectorizer_path)
        similarity_matrix = load_object(similarity_matrix_path)
        reference_df = load_object(reference_data_path)
        return vectorizer, similarity_matrix, reference_df

    @staticmethod
    def get_recommendations(
        title: str,
        reference_df: pd.DataFrame,
        similarity_matrix: np.ndarray,
        top_n: int = 10,
    ) -> pd.DataFrame:
        """
        Mengembalikan top_n judul paling mirip dengan `title`.
        Menghandle typo/penulisan tidak persis lewat fuzzy matching.

        Returns
        -------
        pd.DataFrame dengan kolom: title, type, listed_in, similarity_score
        atau None kalau judul tidak ditemukan sama sekali.
        """
        all_titles = reference_df["title"].tolist()
        matched_title = find_closest_title(title, all_titles)

        if matched_title is None:
            logger.warning(f"Title not found: {title}")
            return None

        idx = reference_df.index[reference_df["title"] == matched_title][0]
        sim_scores = list(enumerate(similarity_matrix[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        sim_scores = [s for s in sim_scores if s[0] != idx][:top_n]

        indices = [i[0] for i in sim_scores]
        scores = [i[1] for i in sim_scores]

        result = reference_df.iloc[indices][["title", "type", "listed_in"]].copy()
        result["similarity_score"] = scores
        return result.reset_index(drop=True)