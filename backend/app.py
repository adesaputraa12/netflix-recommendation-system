"""
app.py
------
Backend Flask REST API untuk Netflix Content-Based Recommender System.

Endpoint:
    GET  /health              -> cek status server
    GET  /titles               -> daftar semua judul (untuk autocomplete)
    POST /recommend             -> body: {"title": "...", "top_n": 10}
                                    response: {"recommendations": [...]}

Cara jalanin:
    python backend/app.py
"""

import sys
import os

from flask import Flask, request, jsonify
from flask_cors import CORS

sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from netflix_recommender.pipeline.prediction_pipeline import PredictionPipeline

app = Flask(__name__)
CORS(app)

# Load model & data sekali saat server start (bukan setiap request)
prediction_pipeline = PredictionPipeline()


@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "ok"}), 200


@app.route("/titles", methods=["GET"])
def get_all_titles():
    titles = prediction_pipeline.get_all_titles()
    return jsonify({"titles": titles}), 200


@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json(silent=True)

    if not data or "title" not in data:
        return jsonify({"error": "Field 'title' wajib diisi di body request."}), 400

    title = data.get("title")
    top_n = data.get("top_n", None)

    result = prediction_pipeline.predict(title=title, top_n=top_n)

    if "error" in result:
        return jsonify(result), 404

    return jsonify(result), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)