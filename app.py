from pathlib import Path

import streamlit as st
import pandas as pd


# =========================================================
# 1. PAGE LAYOUT & BEAUTIFUL BACKGROUND INJECTION
# =========================================================
st.set_page_config(page_title="Indian Cinema Recommender", layout="centered")

# Bulletproof high-resolution cinematic backdrop URL
bg_img_url = "https://unsplash.com"

st.markdown(
    f"""
    <style>
    /* Absolute target fix for modern Streamlit layout blocks */
    [data-testid="stAppViewContainer"] {{
        background-image: url("{bg_img_url}");
        background-attachment: fixed;
        background-size: cover;
        background-position: center;
    }}
    
    /* Frosted dark overlay framework to maintain element readability */
    .block-container {{
        background-color: rgba(12, 12, 16, 0.92);
        padding: 2.5rem !important;
        border-radius: 16px;
        box-shadow: 0px 10px 40px rgba(0, 0, 0, 0.9);
        border: 1px solid rgba(255, 193, 7, 0.3); /* Indian Cinema Gold accent */
    }}
    
    /* Global contrast color adjustments */
    h1, h2, h3, p, span, label {{
        color: #ffffff !important;
    }}
    
    h1 {{
        color: #FFC107 !important; /* Gold Headline text */
    }}
    </style>
    """,
    unsafe_allow_html=True
)


















# =========================================================
# 1. PAGE LAYOUT & CONFIGURATION
# =========================================================
st.set_page_config(page_title="Film Recommendation Dashboard", layout="centered")

st.title("🎬 Film Recommendation Dashboard")
st.markdown("Customize your cinematic choices below and hit **Recommend** to find the top films!")

# =========================================================
# 2. SAFE DATA LOADING & DATA TYPE FIXES
# =========================================================
def find_column(columns, *keywords):
    column_names = [str(col).strip() for col in columns]
    normalized_lookup = {str(col).strip().lower(): col for col in column_names}

    for keyword in keywords:
        key = keyword.strip().lower()
        if key in normalized_lookup:
            return normalized_lookup[key]

    for column in column_names:
        normalized_column = str(column).strip().lower()
        if any(keyword.lower() in normalized_column for keyword in keywords):
            return column

    return None


try:
    base_dir = Path(__file__).resolve().parent
    data_candidates = [base_dir / 'cleaned_analysis_data.csv', base_dir / 'indian_movies.csv']
    data_path = next((path for path in data_candidates if path.exists()), None)

    if data_path is None:
        st.error("Could not find a movie dataset file in the app folder.")
        st.stop()

    df = pd.read_csv(data_path)
    df.columns = [str(col).strip() for col in df.columns]

    GENRE_COL = find_column(df.columns, 'genre', 'genres')
    TITLE_COL = find_column(df.columns, 'movie', 'title', 'name')
    RATING_COL = find_column(df.columns, 'rating', 'score')
    YEAR_COL = find_column(df.columns, 'year')
    LANG_COL = find_column(df.columns, 'language', 'lang', 'lingua')

    if not GENRE_COL:
        st.error(f"Could not find a genre column. Available fields: {df.columns.tolist()}")
        st.stop()

    df[GENRE_COL] = df[GENRE_COL].fillna('Unknown').astype(str).str.strip()

    if LANG_COL:
        df[LANG_COL] = df[LANG_COL].fillna('Unknown').astype(str).str.strip()

except Exception as e:
    st.error(f"Failed to read your CSV spreadsheet file. Error details: {e}")
    st.stop()

# =========================================================
# 3. INTERACTIVE DASHBOARD CONTROLS
# =========================================================
st.write("---")
st.subheader("🎯 Customize Your Preferences")

# Build a neat side-by-side input column framework
col1, col2 = st.columns(2)

with col1:
    # Clean up dropdown values by filtering out any empty strings
    genre_options = sorted([g for g in df[GENRE_COL].unique() if str(g).strip() != ""])
    user_genre = st.selectbox("Select Preferred Genre:", options=genre_options)
    
    # Add Language dropdown filter selector if present
    if LANG_COL in df.columns:
        lang_options = sorted([l for l in df[LANG_COL].unique() if str(l).strip() != ""])
        user_lang = st.selectbox("Select Preferred Language:", options=lang_options)

with col2:
    # Numerical Conversion Fix for the Rating column
    if RATING_COL in df.columns:
        df[RATING_COL] = pd.to_numeric(df[RATING_COL], errors='coerce').fillna(0.0)
        user_rating = st.slider("Minimum Rating Score:", min_value=0.0, max_value=10.0, value=7.0, step=0.1)
    
    # Numerical Conversion Fix for the Year column
    if YEAR_COL in df.columns:
        df[YEAR_COL] = pd.to_numeric(df[YEAR_COL], errors='coerce').fillna(2000).astype(int)
        min_year = int(df[YEAR_COL].min())
        max_year = int(df[YEAR_COL].max())
        user_years = st.slider("Release Year Range:", min_value=min_year, max_value=max_year, value=(min_year, max_year))

st.write("") # Layout spacing element container block

# =========================================================
# 4. RECOMMENDATION BUTTON & SORT FILTER MATRIX
# =========================================================
if st.button("🚀 Get Recommendations", type="primary"):
    # Create a sandboxed processing copy of the data frame pool
    pool = df.copy()
    
    # Apply user filter constraints layers
    pool = pool[pool[GENRE_COL] == user_genre]
    
    if LANG_COL in pool.columns:
        pool = pool[pool[LANG_COL] == user_lang]
        
    if RATING_COL in pool.columns:
        pool = pool[pool[RATING_COL] >= user_rating]
        # Sort descending so highest rated films display first
        pool = pool.sort_values(by=RATING_COL, ascending=False)
        
    if YEAR_COL in pool.columns:
        pool = pool[(pool[YEAR_COL] >= user_years[0]) & (pool[YEAR_COL] <= user_years[1])]
        
    # Render final output matrix tables onto web app screen view panel
    if pool.empty:
        st.warning("⚠️ No movies match all of your criteria. Try lowering your required rating score threshold!")
    else:
        recommendations = pool.head(5)
        st.success(f"🎉 Found {len(recommendations)} excellent matches for you!")
        
        # Pull layout displaying columns dynamically to match your sheet keys
        display_cols = [col for col in [TITLE_COL, GENRE_COL, RATING_COL, YEAR_COL, LANG_COL] if col and col in df.columns]
        st.dataframe(recommendations[display_cols], use_container_width=True, hide_index=True)

