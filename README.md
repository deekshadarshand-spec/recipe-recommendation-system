# recipe-recommendation-system
Recipe Recommendation System Based on Available Ingredients

# 🥗 Recipe Recommendation System Based on Available Ingredients

## 📌 Project Overview

The Recipe Recommendation System is a machine learning-based application that recommends recipes based on ingredients available to the user.

Users enter the ingredients they have, and the system identifies suitable recipes using text processing, TF-IDF feature extraction, cosine similarity and K-Nearest Neighbours (KNN).

The goal is to reduce food waste and make cooking easier.

## 🎯 Objectives

- Recommend recipes using available ingredients.
- Reduce food wastage.
- Provide relevant recipe suggestions.
- Help users discover different cuisines.
- Make recipe searching simple and interactive.

## 🚀 Features

- Ingredient-based recipe recommendations.
- Cuisine filtering.
- Diet filtering.
- Meal type filtering.
- Preparation time filtering.
- Recipe ingredient and instruction details.
- Ingredient match percentage.
- Favourite recipe selection.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Streamlit | Web application |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| TF-IDF | Text feature extraction |
| Cosine Similarity | Recipe matching |
| KNN | Nearest-neighbour recommendations |

## ⚙️ Recommendation Workflow

1. User enters available ingredients.
2. The system preprocesses the input text.
3. TF-IDF converts recipe ingredients into numerical vectors.
4. Cosine distance measures ingredient similarity.
5. KNN identifies the closest matching recipes.
6. The system displays the top five recommendations.

## 📂 Project Structure

```text
recipe-recommendation-system/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   └── recipes.csv
│
└── src/
    ├── __init__.py
    └── recommender.py
```

## 💻 Run Locally

Install the required libraries:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
streamlit run app.py
```

## 🌐 Deployment

This project can be deployed using Streamlit Community Cloud.

1. Push the project to GitHub.
2. Open https://share.streamlit.io/
3. Sign in using GitHub.
4. Select the repository.
5. Select `app.py` as the main file.
6. Deploy the application.

## 🌱 Social Impact

This project supports responsible consumption and production by helping users make better use of ingredients they already have.

It is aligned with:

**United Nations Sustainable Development Goal 12 – Responsible Consumption and Production.**

## 👨‍💻 Project Status

Initial working implementation with a sample recipe dataset.

Future improvements may include:
- Larger recipe datasets.
- Transformer-based sentence embeddings.
- Recipe images.
- User accounts and persistent favourites.
- More advanced recommendation techniques.
