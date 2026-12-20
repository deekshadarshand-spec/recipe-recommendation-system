
from pathlib import Path
import re

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors
from sklearn.metrics.pairwise import cosine_similarity


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "recipes.csv"


def clean_text(value):
    """Normalize ingredient and recipe text."""
    if pd.isna(value):
        return ""

    value = str(value).lower()
    value = re.sub(r"[^a-z0-9,\s]", " ", value)
    value = re.sub(r"\s+", " ", value)

    return value.strip()


def load_recipes():
    """Load and validate the recipe dataset."""
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Recipe dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)

    required_columns = [
        "name",
        "cuisine",
        "diet",
        "course",
        "prep_time",
        "ingredients",
        "instructions"
    ]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Dataset is missing columns: {missing_columns}"
        )

    df = df.dropna(subset=["name", "ingredients"]).copy()

    for column in [
        "name",
        "cuisine",
        "diet",
        "course",
        "ingredients",
        "instructions"
    ]:
        df[column] = df[column].fillna("").astype(str)

    df["prep_time"] = pd.to_numeric(
        df["prep_time"], errors="coerce"
    ).fillna(30)

    df["ingredients_clean"] = df["ingredients"].apply(clean_text)

    return df.reset_index(drop=True)


class RecipeRecommender:
    """Recommend recipes using TF-IDF, cosine similarity and KNN."""

    def __init__(self, recipes):
        self.recipes = recipes.copy()

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            token_pattern=r"(?u)\b[a-zA-Z][a-zA-Z]+\b"
        )

        self.recipe_vectors = self.vectorizer.fit_transform(
            self.recipes["ingredients_clean"]
        )

        self.knn = NearestNeighbors(
            metric="cosine",
            algorithm="brute"
        )

        self.knn.fit(self.recipe_vectors)

    def recommend(
        self,
        available_ingredients,
        top_k=5,
        cuisine="All",
        diet="All",
        course="All",
        max_time=120
    ):
        """Return recipes ranked by ingredient similarity."""

        query = clean_text(available_ingredients)

        if not query:
            return pd.DataFrame()

        query_vector = self.vectorizer.transform([query])

        distances, indices = self.knn.kneighbors(
            query_vector,
            n_neighbors=len(self.recipes)
        )

        similarity_scores = 1 - distances[0]

        results = []

        available_tokens = set(query.split())

        for index, score in zip(indices[0], similarity_scores):

            recipe = self.recipes.iloc[index]

            if cuisine != "All" and recipe["cuisine"] != cuisine:
                continue

            if diet != "All" and recipe["diet"] != diet:
                continue

            if course != "All" and recipe["course"] != course:
                continue

            if recipe["prep_time"] > max_time:
                continue

            recipe_tokens = set(
                recipe["ingredients_clean"].split()
            )

            missing = sorted(recipe_tokens - available_tokens)

            result = recipe.to_dict()

            result["match_percent"] = round(
                float(score) * 100, 1
            )

            result["missing_ingredients"] = ", ".join(missing)

            results.append(result)

            if len(results) >= top_k:
                break

        return pd.DataFrame(results)
