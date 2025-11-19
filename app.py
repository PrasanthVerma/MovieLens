from flask import Flask, render_template, request
from recommender import recommend_with_posters, get_all_titles

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    recommendations = []
    error = None
    selected_movie = None

    if request.method == "POST":
        selected_movie = request.form.get("movie_title", "").strip()
        if selected_movie:
            recommendations = recommend_with_posters(selected_movie, top_n=8)
            if not recommendations:
                error = f"Movie '{selected_movie}' not found in dataset or API."
        else:
            error = "Please enter a movie title."

    all_titles = get_all_titles()
    return render_template(
        "index.html",
        recommendations=recommendations,
        error=error,
        selected_movie=selected_movie,
        all_titles=all_titles,
    )

if __name__ == "__main__":
    app.run(debug=True)
