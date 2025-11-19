import os
import re
import requests
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.stem.porter import PorterStemmer

# ========= CONFIG =========
# Put your TMDb API key here
TMDB_API_KEY = "6e37410e9db29b31259ce3a04ae4fc22"  # <- REPLACE THIS
TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMAGE_BASE = "https://image.tmdb.org/t/p/w500"

# Path to CSV
CSV_PATH = os.path.join(os.path.dirname(__file__), "refined_df.csv")

# ========= DATA & MODEL LOADING =========
movies_df = pd.read_csv(CSV_PATH)

ps = PorterStemmer()

def preprocess_and_stem(text):
    if not isinstance(text, str):
        text = ""
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    tokens = text.split()
    stemmed = [ps.stem(t) for t in tokens]
    return " ".join(stemmed)

movies_df["tags_processed"] = movies_df["tags"].fillna("").apply(preprocess_and_stem)

cv = CountVectorizer(max_features=5000, stop_words="english")
vectors = cv.fit_transform(movies_df["tags_processed"]).toarray()

similarity = cosine_similarity(vectors)

# ========= TMDb HELPER FUNCTIONS =========
def _tmdb_search_movie(title):
    """Search TMDb by movie title and return first result dict or None."""
    if not TMDB_API_KEY or TMDB_API_KEY == "YOUR_TMDB_API_KEY":
        # API key not set, just return None
        return None

    try:
        params = {
            "api_key": TMDB_API_KEY,
            "query": title,
            "include_adult": False,
        }
        resp = requests.get(f"{TMDB_BASE_URL}/search/movie", params=params, timeout=5)
        if resp.status_code != 200:
            return None
        data = resp.json()
        results = data.get("results") or []
        if not results:
            return None
        return results[0]  # best match
    except Exception:
        return None

def fetch_poster_url(title):
    """Return a full poster URL for a given movie title, or None."""
    movie_data = _tmdb_search_movie(title)
    if not movie_data:
        return None
    poster_path = movie_data.get("poster_path")
    if not poster_path:
        return None
    return f"{TMDB_IMAGE_BASE}{poster_path}"

# ========= RECOMMENDER FUNCTIONS =========
def recommend(movie_title, top_n=10):
    """Basic recommender (titles + scores)."""
    matched = movies_df[movies_df["title"].str.lower() == str(movie_title).lower()]
    if matched.empty:
        return []
    movie_index = matched.index[0]

    distances = list(enumerate(similarity[movie_index]))
    distances = sorted(distances, key=lambda x: x[1], reverse=True)
    top = distances[1 : top_n + 1]

    recommendations = []
    for idx, score in top:
        recommendations.append((movies_df.loc[idx, "title"], float(score)))
    return recommendations

def recommend_with_posters(movie_title, top_n=10):
    """Return list of dicts: {title, score, poster_url}."""
    base_recs = recommend(movie_title, top_n=top_n)
    recs_with_posters = []
    for title, score in base_recs:
        poster_url = fetch_poster_url(title)
        recs_with_posters.append(
            {
                "title": title,
                "score": float(score),
                "poster_url": poster_url,
            }
        )
    return recs_with_posters

def get_all_titles():
    return movies_df["title"].dropna().tolist()
