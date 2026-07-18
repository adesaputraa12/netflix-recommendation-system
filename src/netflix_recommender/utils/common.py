"""
common.py
---------
Kumpulan fungsi bantu (helper) yang dipakai lintas modul:
membaca file yaml, membuat direktori, menyimpan/memuat objek
(joblib), dan pencarian judul yang toleran terhadap typo.
"""

import os
import difflib
from pathlib import Path
from typing import Any, List, Optional

import yaml
import joblib
import pandas as pd

from netflix_recommender import logger


def read_yaml(path: Path) -> dict:
    """
    Membaca file YAML dan mengembalikan isinya sebagai dict.

    Parameters
    ----------
    path : Path
        Path menuju file .yaml

    Returns
    -------
    dict
    """
    with open(path, "r") as f:
        content = yaml.safe_load(f)
    logger.info(f"YAML file loaded: {path}")
    return content


def create_directories(path_list: List[Path]) -> None:
    """
    Membuat direktori dari list of Path kalau belum ada.
    """
    for path in path_list:
        os.makedirs(path, exist_ok=True)
        logger.info(f"Directory created (or already exists): {path}")


def save_object(obj: Any, path: Path) -> None:
    """
    Simpan objek Python (vectorizer, similarity matrix, dataframe, dll)
    ke disk menggunakan joblib.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    joblib.dump(obj, path)
    logger.info(f"Object saved at: {path}")


def load_object(path: Path) -> Any:
    """
    Load objek Python yang sudah disimpan dengan save_object().
    """
    obj = joblib.load(path)
    logger.info(f"Object loaded from: {path}")
    return obj


def normalize_title(title: str) -> str:
    """
    Normalisasi string judul (lowercase, strip whitespace) supaya
    pencarian lebih toleran terhadap perbedaan huruf besar/kecil
    atau spasi berlebih.
    """
    return title.strip().lower()


def find_closest_title(user_input: str, all_titles: List[str], cutoff: float = 0.6) -> Optional[str]:
    """
    Mencari judul di dataset yang paling mendekati input user,
    untuk menghandle typo atau penulisan yang tidak 100% sama persis.

    Parameters
    ----------
    user_input : str
    all_titles : List[str]
        Semua judul unik yang ada di dataset (versi asli, bukan lowercase)
    cutoff : float
        Ambang batas kemiripan (0-1), semakin tinggi semakin ketat

    Returns
    -------
    str atau None
        Judul asli (dengan kapitalisasi asli) yang paling mendekati,
        atau None kalau tidak ada kandidat yang cukup mirip.
    """
    normalized_input = normalize_title(user_input)
    normalized_titles = {normalize_title(t): t for t in all_titles}

    matches = difflib.get_close_matches(
        normalized_input, normalized_titles.keys(), n=1, cutoff=cutoff
    )

    if not matches:
        return None

    return normalized_titles[matches[0]]


def format_recommendation_response(recommendations_df: pd.DataFrame) -> list:
    """
    Ubah dataframe hasil rekomendasi menjadi list of dict, siap
    di-serialize jadi JSON oleh Flask.
    """
    return recommendations_df.to_dict(orient="records")