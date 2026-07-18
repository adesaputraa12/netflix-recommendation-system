"""
prediction_pipeline.py
------------------------
Orkestrasi alur prediksi (runtime): load artifacts yang sudah
di-training, terima judul dari user, kembalikan rekomendasi.

Dipanggil oleh backend/app.py.
"""

from netflix_recommender import logger
from netflix_recommender.config.configuration import ConfigurationManager
from netflix_recommender.components.recommender import Recommender
from netflix_recommender.utils.common import format_recommendation_response


class PredictionPipeline:
    def __init__(self):
        self.config_manager = ConfigurationManager()
        self.config = self.config_manager.get_prediction_config()

        logger.info("Loading recommender artifacts for prediction...")
        self.vectorizer, self.similarity_matrix, self.reference_df = Recommender.load_artifacts(
            vectorizer_path=self.config.vectorizer_path,
            similarity_matrix_path=self.config.similarity_matrix_path,
            reference_data_path=self.config.cleaned_data_reference_path,
        )
        logger.info("Artifacts loaded. Prediction pipeline ready.")

    def get_all_titles(self) -> list:
        """Kembalikan semua judul di dataset (untuk autocomplete frontend)."""
        return self.reference_df["title"].tolist()

    def predict(self, title: str, top_n: int = None) -> dict:
        """
        Terima judul dari user, kembalikan top-N rekomendasi dalam
        format siap di-JSON-kan oleh Flask.

        Returns
        -------
        dict
            {"recommendations": [...]}  atau  {"error": "..."}
        """
        top_n = top_n or self.config.default_top_n

        result_df = Recommender.get_recommendations(
            title=title,
            reference_df=self.reference_df,
            similarity_matrix=self.similarity_matrix,
            top_n=top_n,
        )

        if result_df is None:
            return {"error": f"Judul '{title}' tidak ditemukan di dataset."}

        return {"recommendations": format_recommendation_response(result_df)}