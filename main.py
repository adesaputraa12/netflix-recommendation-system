"""
main.py
-------
Entry point untuk menjalankan training pipeline secara manual/CLI.

Cara pakai:
    python main.py
"""

from netflix_recommender import logger
from netflix_recommender.pipeline.training_pipeline import TrainingPipeline

STAGE_NAME = "Training Pipeline"

if __name__ == "__main__":
    try:
        logger.info(f">>>>>> Stage: {STAGE_NAME} started <<<<<<")
        pipeline = TrainingPipeline()
        pipeline.run()
        logger.info(f">>>>>> Stage: {STAGE_NAME} completed <<<<<<\n\nx==========x")
    except Exception as e:
        logger.exception(e)
        raise e