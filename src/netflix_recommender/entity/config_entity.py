"""
config_entity.py
-----------------
Definisi struktur data (dataclass) untuk tiap konfigurasi komponen.
Dipakai supaya seluruh pipeline punya kontrak data yang jelas dan
type-safe, alih-alih passing dict mentah dari config.yaml.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DataIngestionConfig:
    raw_data_path: Path


@dataclass(frozen=True)
class DataCleaningConfig:
    processed_data_dir: Path
    cleaned_data_path: Path


@dataclass(frozen=True)
class RecommenderConfig:
    model_dir: Path
    vectorizer_path: Path
    similarity_matrix_path: Path
    cleaned_data_reference_path: Path
    stop_words: str
    max_features: int
    cast_limit: int


@dataclass(frozen=True)
class PredictionConfig:
    vectorizer_path: Path
    similarity_matrix_path: Path
    cleaned_data_reference_path: Path
    default_top_n: int