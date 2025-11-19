# MovieLens Flask Recommender with Posters (TMDb)

This project wraps your content-based movie recommender in a modern
UI and fetches posters using the TMDb API.

## Files

- `app.py` – Flask app (routes + templates), uses `recommend_with_posters`.
- `recommender.py` – Vectorization, cosine similarity, and TMDb helpers.
- `refined_df.csv` – Your dataset (place in the project root).
- `templates/layout.html` – Base layout.
- `templates/index.html` – Main page with movie search + poster cards.
- `static/css/styles.css` – Styling.
- `static/js/script.js` – Minor UX enhancement.

## Setup

1. Create a virtual environment (optional):

   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

2. Install dependencies:

   ```bash
   pip install flask pandas scikit-learn nltk requests
   ```

3. Get a TMDb API key:
   - Go to https://www.themoviedb.org
   - Create an account, request an API key (v3).
   - Copy the key.

4. Open `recommender.py` and replace:

   ```python
   TMDB_API_KEY = "YOUR_TMDB_API_KEY"
   ```

   with your actual key string.

5. Put your `refined_df.csv` file into the **same folder as `app.py`**.

6. Run the app:

   ```bash
   python app.py
   ```

7. Visit `http://127.0.0.1:5000/` in your browser.

When you search for a movie and view the recommendations, the app will:
- Get similar titles using your content-based engine.
- Call TMDb's Search endpoint by title.
- Display the first matching poster (if available).
