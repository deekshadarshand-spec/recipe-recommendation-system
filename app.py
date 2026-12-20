
import streamlit as st
from src.recommender import RecipeRecommender, load_recipes

st.set_page_config(
    page_title="PantryPal | Discover Your Next Meal",
    page_icon="🥗",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #f8f8f3;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

/* Hide default Streamlit elements */

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header[data-testid="stHeader"] {
    background: transparent;
}

/* Hero */

.hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(120deg, #102e25, #205b43, #367b53);
    padding: 55px 45px;
    border-radius: 25px;
    color: white;
    margin-bottom: 30px;
    animation: fadeUp 0.9s ease both;
}

.hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: 53px;
    color: white;
    margin-bottom: 12px;
}

.hero p {
    color: #d8eee0;
    font-size: 17px;
    max-width: 600px;
}

.hero-label {
    background: rgba(255,255,255,0.13);
    border: 1px solid rgba(255,255,255,0.25);
    padding: 8px 15px;
    border-radius: 30px;
    font-size: 12px;
    letter-spacing: 1px;
}

.hero-circle {
    position: absolute;
    width: 220px;
    height: 220px;
    border-radius: 50%;
    background: rgba(255,255,255,0.08);
    right: 8%;
    top: 10%;
    animation: float 5s ease-in-out infinite;
}

/* Animations */

@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(25px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-18px); }
}

@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: .55; }
}

/* Section headings */

.section-heading {
    font-family: 'Playfair Display', serif;
    color: #173c2b;
    font-size: 30px;
    margin-top: 25px;
    margin-bottom: 8px;
}

.section-sub {
    color: #788078;
    font-size: 14px;
    margin-bottom: 20px;
}

/* Recipe cards */

.recipe-card {
    background: white;
    padding: 22px;
    border: 1px solid #e8ece5;
    border-radius: 18px;
    margin-bottom: 15px;
    transition: transform .25s ease, box-shadow .25s ease;
    animation: fadeUp .6s ease both;
}

.recipe-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 30px rgba(27,65,42,.10);
}

.recipe-name {
    font-family: 'Playfair Display', serif;
    font-size: 23px;
    font-weight: 700;
    color: #173c2b;
}

.recipe-meta {
    color: #758078;
    font-size: 13px;
    margin-top: 8px;
}

.tag {
    display: inline-block;
    padding: 5px 11px;
    margin: 5px 4px 5px 0;
    background: #edf5ed;
    color: #28623e;
    border-radius: 30px;
    font-size: 11px;
    font-weight: 600;
}

.match {
    color: #277747;
    font-size: 25px;
    font-weight: 800;
}

.stButton > button[kind="primaryFormSubmit"],
.stButton > button[kind="primary"] {
    background: #205b43;
    color: white;
    border-radius: 12px;
    border: none;
    padding: 10px 20px;
    transition: .2s;
}

.stButton > button:hover {
    transform: translateY(-2px);
    border-color: #28623e;
}

div[data-testid="stForm"] {
    background: white;
    border: 1px solid #e8ece5;
    border-radius: 18px;
    padding: 20px;
}

div[data-testid="stSidebar"] {
    background: #edf3eb;
}

div[data-testid="stMetric"] {
    background: #edf5ed;
    border-radius: 14px;
    padding: 15px;
}

.footer {
    text-align: center;
    padding: 25px;
    color: #849087;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- DATA ----------------

@st.cache_data
def get_data():
    return load_recipes()


@st.cache_resource
def get_engine():
    return RecipeRecommender(get_data())


try:
    recipes_df = get_data()
    engine = get_engine()
except Exception as error:
    st.error(f"Unable to load project data: {error}")
    st.stop()


# ---------------- HERO ----------------

st.markdown("""
<div class="hero">
    <div class="hero-circle"></div>
    <span class="hero-label">YOUR PERSONAL RECIPE DISCOVERY</span>
    <h1>Cook Something<br>Wonderful. ✨</h1>
    <p>
        Your kitchen has possibilities.
        Tell us what's in your pantry and discover
        delicious recipes waiting to be made.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("## 🥗 PantryPal")

    st.caption("Your intelligent cooking companion")

    st.divider()

    st.markdown("### Refine your discovery")

    cuisine = st.selectbox(
        "🌍 Cuisine",
        ["All"] + sorted(recipes_df["cuisine"].unique().tolist())
    )

    diet = st.selectbox(
        "🥬 Dietary preference",
        ["All"] + sorted(recipes_df["diet"].unique().tolist())
    )

    course = st.selectbox(
        "🍽️ Meal type",
        ["All"] + sorted(recipes_df["course"].unique().tolist())
    )

    max_time = st.slider(
        "⏱️ Maximum cooking time",
        5, 120, 60, 5
    )

    st.divider()

    st.markdown("### About PantryPal")

    st.caption(
        "Discover meals using ingredients you already have. "
        "Reduce waste and enjoy cooking."
    )


# ---------------- SEARCH ----------------

st.markdown(
    '<div class="section-heading">What is in your pantry?</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-sub">Enter your available ingredients and let us find your next favourite meal.</div>',
    unsafe_allow_html=True
)

with st.form("recipe_search"):

    ingredients = st.text_area(
        "Your ingredients",
        placeholder="Tomato, onion, rice, garlic, potato...",
        height=100
    )

    search_button = st.form_submit_button(
        "✨ Discover Recipes",
        type="primary",
        use_container_width=True
    )


# ---------------- SESSION ----------------

if "results" not in st.session_state:
    st.session_state.results = None

if "last_query" not in st.session_state:
    st.session_state.last_query = ""

if "favourites" not in st.session_state:
    st.session_state.favourites = []


if search_button:

    if not ingredients.strip():

        st.warning("Please enter some ingredients first.")

    else:

        with st.spinner("✨ Discovering delicious possibilities..."):

            results = engine.recommend(
                ingredients,
                top_k=5,
                cuisine=cuisine,
                diet=diet,
                course=course,
                max_time=max_time
            )

            st.session_state.results = results
            st.session_state.last_query = ingredients


# ---------------- RESULTS ----------------

if st.session_state.results is not None:

    results = st.session_state.results

    st.divider()

    st.markdown(
        '<div class="section-heading">Your Recipe Discoveries 🍃</div>',
        unsafe_allow_html=True
    )

    st.caption(
        f"Ingredient search: {st.session_state.last_query}"
    )

    if results.empty:

        st.info(
            "No matching recipes found. Try changing your filters "
            "or adding more ingredients."
        )

    else:

        st.success(
            f"We discovered {len(results)} recipes for you!"
        )

        for index, row in results.iterrows():

            st.markdown(
                f"""
                <div class="recipe-card">
                    <div class="recipe-name">
                        {row['name']}
                    </div>

                    <div>
                        <span class="tag">{row['cuisine']}</span>
                        <span class="tag">{row['diet']}</span>
                        <span class="tag">{row['course']}</span>
                    </div>

                    <div class="recipe-meta">
                        ⏱️ {row['prep_time']} minutes
                    </div>

                    <div class="recipe-meta">
                        Ingredient similarity score
                    </div>

                    <div class="match">
                        {row['match_percent']}%
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            with st.expander(
                f"Explore {row['name']} recipe"
            ):

                col1, col2 = st.columns(2)

                with col1:

                    st.markdown("### 🥕 Ingredients")

                    st.write(row["ingredients"])

                with col2:

                    st.markdown("### 👨‍🍳 Instructions")

                    st.write(row["instructions"])

                missing = row.get(
                    "missing_ingredients", ""
                )

                if missing:

                    st.info(
                        f"Other ingredients that may be needed: {missing}"
                    )

                recipe_name = row["name"]

                if recipe_name in st.session_state.favourites:

                    if st.button(
                        "💔 Remove Favourite",
                        key=f"remove_{index}"
                    ):

                        st.session_state.favourites.remove(
                            recipe_name
                        )

                        st.rerun()

                else:

                    if st.button(
                        "❤️ Save Favourite",
                        key=f"save_{index}"
                    ):

                        st.session_state.favourites.append(
                            recipe_name
                        )

                        st.rerun()


# ---------------- FAVOURITES ----------------

st.divider()

st.markdown(
    '<div class="section-heading">❤️ Your Favourites</div>',
    unsafe_allow_html=True
)

if st.session_state.favourites:

    for favourite in st.session_state.favourites:

        st.markdown(f"❤️ {favourite}")

else:

    st.caption("Your favourite recipes will appear here.")


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    <h3>🥗 PantryPal</h3>
    Made with love for food, creativity and sustainability.
    <br><br>
    Recipe Recommendation System Based on Available Ingredients
    <br>
    © 2026 PantryPal
</div>
""", unsafe_allow_html=True)
