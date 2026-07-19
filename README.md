# 🎬 Netflix Content-Based Recommender System

A content-based recommendation system for Netflix titles, built with TF-IDF vectorization and cosine similarity. Given a title the user likes, the system returns the most similar titles based on genre, description, director, and cast — no user rating history required.

## Problem Statement

With thousands of titles available on Netflix, users often face *choice overload* when looking for something new to watch. This project addresses that by building a **content-based filtering** system: instead of relying on collaborative data (ratings, watch history across many users), it recommends titles purely based on their content attributes.

**Approach:**
1. Combine each title's genre, description, director, and cast into a single text representation ("content soup")
2. Vectorize that text using TF-IDF
3. Compute cosine similarity between all titles
4. Return the top-N most similar titles for a given input

## Dataset

Source: [Netflix Movies and TV Shows](https://www.kaggle.com/datasets/shivamb/netflix-shows) (Kaggle)

12 columns including `title`, `type`, `director`, `cast`, `country`, `listed_in` (genres), `description`, `rating`, `duration`, and `release_year`. ~8,800 unique titles.

> The dataset itself is not included in this repository (see [Setup](#setup) below for how to get it).

## Tech Stack

| Layer | Tools |
|---|---|
| Data & ML | pandas, numpy, scikit-learn (TF-IDF, cosine similarity) |
| EDA | matplotlib, seaborn, wordcloud |
| Backend | Flask, Flask-Cors |
| Frontend | HTML, CSS, vanilla JavaScript |
| Config | PyYAML |

## Project Structure

```
netflix-recommendation-system/
├── config/config.yaml              # paths to data & model artifacts
├── params.yaml                     # TF-IDF & recommender parameters
├── schema.yaml                     # expected dataset schema
├── main.py                         # entry point to run the training pipeline
├── data/
│   ├── raw/                        # place netflix_titles.csv here
│   └── processed/                  # cleaned data (auto-generated)
├── models/                         # trained artifacts (auto-generated)
├── notebooks/                      # exploratory data analysis
├── research/trials.ipynb           # prototyping notebook
├── src/netflix_recommender/
│   ├── components/                 # data_ingestion, data_cleaning, recommender
│   ├── config/                     # ConfigurationManager
│   ├── entity/                     # config dataclasses
│   ├── pipeline/                   # training_pipeline, prediction_pipeline
│   └── utils/                      # shared helper functions
├── backend/app.py                  # Flask REST API
└── frontend/                       # simple web UI (HTML/CSS/JS)
```

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/adesaputraa12/netflix-recommendation-system.git
cd netflix-recommendation-system
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
pip install -e .
```

### 3. Add the dataset
Download `netflix_titles.csv` from [Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows) and place it in:
```
data/raw/netflix_titles.csv
```

### 4. Run the training pipeline
This cleans the data, builds the TF-IDF matrix, computes similarity scores, and saves all artifacts to `models/`.
```bash
python main.py
```

### 5. Run the backend API
```bash
python backend/app.py
```
Server runs at `http://127.0.0.1:5000`.

### 6. Open the frontend
Open `frontend/index.html` directly in your browser, or serve it locally:
```bash
cd frontend
python -m http.server 8000
```
Then visit `http://localhost:8000`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| GET | `/titles` | List of all titles (for autocomplete) |
| POST | `/recommend` | Body: `{"title": "...", "top_n": 10}` → returns similar titles |

**Example:**
```bash
curl -X POST http://127.0.0.1:5000/recommend \
  -H "Content-Type: application/json" \
  -d '{"title": "Stranger Things", "top_n": 5}'
```

## Limitations

- No quantitative evaluation metric (e.g. Precision@K) since the dataset has no user interaction/rating history — validation here is qualitative (spot-checking that recommended genres/themes align with the input title)
- Content-based only; does not account for collaborative signals (what similar users watched)

## Author

**Muh. Ade Saputra** — [GitHub](https://github.com/adesaputraa12)