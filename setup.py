from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

__version__ = "0.0.1"

REPO_NAME = "netflix-content-recommender"
AUTHOR_NAME = "adesaputraa12"
SRC_REPO = "netflix_recommender"

setup(
    name=SRC_REPO,
    version=__version__,
    author=AUTHOR_NAME,
    description="Content-based recommender system for Netflix titles using TF-IDF and cosine similarity.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url=f"https://github.com/{AUTHOR_NAME}/{REPO_NAME}",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
)