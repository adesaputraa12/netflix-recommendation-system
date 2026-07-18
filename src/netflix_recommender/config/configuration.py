"""
configuration.py
-----------------
ConfigurationManager: membaca config.yaml, params.yaml, dan schema.yaml,
lalu menyediakan objek config (dataclass dari entity/config_entity.py)
ke tiap komponen. Ini satu-satunya tempat yang tahu detail file YAML,
sehingga komponen lain tidak perlu tahu isi/struktur YAML sama sekali.
"""

from pathlib import Path

from netflix_recommender.utils.common import read_yaml
from netflix_recommender.entity.config_entity import (
    DataIngestionConfig,
    DataCleaningConfig,
    RecommenderConfig,
    PredictionConfig,
)

CONFIG_FILE_PATH = Path("config/config.yaml")
PARAMS_FILE_PATH = Path("params.yaml")
SCHEMA_FILE_PATH = Path("schema.yaml")


class ConfigurationManager:
    def __init__(
        self,
        config_filepath: Path = CONFIG_FILE_PATH,
        params_filepath: Path = PARAMS_FILE_PATH,
        schema_filepath: Path = SCHEMA_FILE_PATH,
    ):
        self.config = read_yaml(config_filepath)
        self.params = read_yaml(params_filepath)
        self.schema = read_yaml(schema_filepath)

    def get_data_ingestion_config(self) -> DataIngestionConfig:
        cfg = self.config["data_ingestion"]
        return DataIngestionConfig(
            raw_data_path=Path(cfg["raw_data_path"]),
        )

    def get_data_cleaning_config(self) -> DataCleaningConfig:
        cfg = self.config["data_cleaning"]
        return DataCleaningConfig(
            processed_data_dir=Path(cfg["processed_data_dir"]),
            cleaned_data_path=Path(cfg["cleaned_data_path"]),
        )

    def get_recommender_config(self) -> RecommenderConfig:
        cfg = self.config["recommender"]
        params = self.params
        return RecommenderConfig(
            model_dir=Path(cfg["model_dir"]),
            vectorizer_path=Path(cfg["vectorizer_path"]),
            similarity_matrix_path=Path(cfg["similarity_matrix_path"]),
            cleaned_data_reference_path=Path(cfg["cleaned_data_reference_path"]),
            stop_words=params["tfidf"]["stop_words"],
            max_features=params["tfidf"]["max_features"],
            cast_limit=params["recommender"]["cast_limit"],
        )

    def get_prediction_config(self) -> PredictionConfig:
        cfg = self.config["recommender"]
        params = self.params
        return PredictionConfig(
            vectorizer_path=Path(cfg["vectorizer_path"]),
            similarity_matrix_path=Path(cfg["similarity_matrix_path"]),
            cleaned_data_reference_path=Path(cfg["cleaned_data_reference_path"]),
            default_top_n=params["recommender"]["default_top_n"],
        )