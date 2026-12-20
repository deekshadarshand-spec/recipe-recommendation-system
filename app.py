
from __future__ import annotations

import streamlit as st
from src.recommender import RecipeRecommender, load_recipes

st.set_page_config(
    page_title="PantryPal | Recipe Finder",
    page_icon="🥗",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background: #fbfaf7;
}
.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}
.hero {
    padding: 2rem;
    border-radius: 22px;
    background: linear-gradient(120deg,#163c32,#28624e);
    color: white;
    margin-bottom: 1.4rem;
}
.hero h1 {
    color: white;
    font-size: 2.55rem;
}
.hero p {
    color: #e4f0e8;
    font-size: 1.05rem;
}
.pill {
    display: inline-block;
    background: #edf4ef;
    color: #23553e;
    border-radius: 20px;
    padding: 3px 9px;
    margin: 3px 4px;
    font-size: .78rem;
}
</style>

<div class="hero">
    <h1>🥗 PantryPal</h1>
    <p>Turn the ingredients you already have into something delicious.</p>
</div>
""", unsafe_allow_html=True)


@st.cache_data
def get_data():
    return load_recipes()


@st.cache_resource
def get_engine():
    return RecipeRecommender(get_data())


try:
    recipes_df = get_data()
    engine = get_engine()
except Exception as exc:
    st.error(f"Could not load the recipe dataset: {exc}")
    st.stop()


with st.sidebar:
    st.header("🍽️ Refine your search")

    cuisine_options = ["All"] + sorted(
        recipes_df["cuisine"].dropna().astype(str).unique().tolist()
    )
    diet_options = ["All"] + sorted(
        recipes_df["diet"].dropna().astype(str).unique().tolist()
    )
    course_options = ["All"] + sorted(
        recipes_df["course"].dropna().astype(str).unique().tolist()
    )

    cuisine = st.selectbox("Cuisine", cuisine_options)
    diet = st.selectbox("Diet", diet_options)
    course = st.selectbox("Meal type", course_options)

    max_time = st.slider(
        "Maximum preparation time (minutes)",
        5, 120, 60, 5
    )

    st.divider()
    st.caption(
        "Always check the full ingredient list for allergies "
        "and dietary needs."
    )


st.subheader("What's in your kitchen?")
st.write(
    "Enter ingredients separated by commas. "
    "You can also describe what you have."
)

with st.form("ingredient_search"):
    ingredients_text = st.text_area(
        "Available ingredients",
        placeholder="e.g. tomato, onion, rice, garlic, green chilli",
        height=90,
        label_visibility="collapsed"
    )

    left, right = st.columns([1, 4])

    with left:
        submitted = st.form_submit_button(
            "✨ Find recipes",
            type="primary",
            use_container_width=True
        )

    with right:
        st.caption("Tip: include ingredients you want to use up first.")


if "results" not in st.session_state:
    st.session_state.results = None

if "last_query" not in st.session_state:
    st.session_state.last_query = ""


if submitted:
    if not ingredients_text.strip():
        st.warning("Please enter at least one ingredient.")
        st.session_state.results = None

    else:
        with st.spinner("Finding recipes..."):
            st.session_state.results = engine.recommend(
                ingredients_text,
                top_k=5,
                cuisine=cuisine,
                diet=diet,
                course=course,
                max_time=max_time
            )

            st.session_state.last_query = ingredients_text.strip()


if st.session_state.results is not None:

    results = st.session_state.results

    st.divider()
    st.subheader("Your recipe matches")

    st.caption(f"Based on: {st.session_state.last_query}")

    if results.empty:
        st.info(
            "No recipes match those filters. "
            "Try changing your filters."
        )

    else:
        st.success(
            f"Found {len(results)} recipe suggestion(s)."
        )

        for idx, row in results.iterrows():

            with st.container(border=True):

                col1, col2 = st.columns([3, 1])

                with col1:
                    st.markdown(f"### {row['name']}")

                    st.markdown(
                        f"<span class='pill'>{row['cuisine']}</span>"
                        f"<span class='pill'>{row['diet']}</span>"
                        f"<span class='pill'>{row['course']}</span>",
                        unsafe_allow_html=True
                    )

                    st.write(row.get("description", ""))

                    st.caption(
                        f"⏱️ {row['prep_time']} min · "
                        f"Ingredient match: {row['match_percent']}%"
                    )

                with col2:
                    st.metric(
                        "Match",
                        f"{row['match_percent']}%"
                    )

                missing = row.get("missing_ingredients", "")

                if missing:
                    st.caption(f"May also need: {missing}")

                with st.expander("View ingredients and cooking steps"):

                    st.markdown("**Ingredients**")
                    st.write(row["ingredients"])

                    st.markdown("**Instructions**")
                    st.write(row["instructions"])

                save_key = f"save_{row['name']}"

                if save_key not in st.session_state:
                    st.session_state[save_key] = False

                st.checkbox(
                    "Save to favourites",
                    key=save_key
                )

        saved = [
            r["name"]
            for _, r in results.iterrows()
            if st.session_state.get(f"save_{r['name']}", False)
        ]

        if saved:
            st.markdown("#### ❤️ Saved from these results")
            st.write(", ".join(saved))


st.divider()

with st.expander("About this project"):

    st.write(
        "PantryPal is an ingredient-based recipe recommendation system. "
        "It preprocesses recipe text, represents recipes as vectors, "
        "compares the user's ingredients with recipe vectors using "
        "cosine similarity, and ranks the closest matches using "
        "nearest-neighbour search."
    )

    st.caption(
        f"Recipe catalogue currently contains "
        f"{len(recipes_df):,} starter recipes."
    )

st.caption(
    "PantryPal · Recipe Recommendation Based on Available Ingredients"
)
