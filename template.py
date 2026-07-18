import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='[%(asctime)s]:  %(message)s:')

project_name = "netflix_recommender"

# Catatan: README.md, .gitignore, dan LICENSE TIDAK dimasukkan ke list ini
# karena sudah dibuat otomatis oleh GitHub saat repo dibuat (hasil clone).
# Script ini hanya membuat file yang belum ada.
list_of_files = [
    ".github/workflows/.gitkeep",

    # --- Package utama (logic inti recommender) ---
    f"src/{project_name}/__init__.py",
    f"src/{project_name}/components/__init__.py",
    f"src/{project_name}/components/data_ingestion.py",
    f"src/{project_name}/components/data_cleaning.py",
    f"src/{project_name}/components/recommender.py",
    f"src/{project_name}/utils/__init__.py",
    f"src/{project_name}/utils/common.py",
    f"src/{project_name}/config/__init__.py",
    f"src/{project_name}/config/configuration.py",
    f"src/{project_name}/pipeline/__init__.py",
    f"src/{project_name}/pipeline/training_pipeline.py",
    f"src/{project_name}/pipeline/prediction_pipeline.py",
    f"src/{project_name}/entity/__init__.py",
    f"src/{project_name}/entity/config_entity.py",
    f"src/{project_name}/constants/__init__.py",

    # --- Config & parameter ---
    "config/config.yaml",
    "params.yaml",
    "schema.yaml",

    # --- Entry point ---
    "main.py",

    # --- Backend (Flask REST API) ---
    "backend/app.py",

    # --- Frontend (HTML/CSS/JS murni) ---
    "frontend/index.html",
    "frontend/style.css",
    "frontend/script.js",

    # --- Data ---
    "data/raw/.gitkeep",
    "data/processed/.gitkeep",

    # --- Model artifacts ---
    "models/.gitkeep",

    # --- Notebook riset/eksplorasi ---
    "research/trials.ipynb",

    # --- Dependency ---
    "requirements.txt",
    "setup.py",
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory: {filedir} for the file: {filename}")

    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass
        logging.info(f"Creating empty file: {filepath}")
    else:
        logging.info(f"{filename} already exists, skipped")

logging.info("Struktur project selesai dibuat. README.md, .gitignore, dan LICENSE tidak disentuh karena sudah ada dari GitHub.")
