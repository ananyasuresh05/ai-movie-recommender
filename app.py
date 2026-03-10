import pickle
import requests
import numpy as np

from flask import Flask, render_template, request
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

app = Flask(__name__)

# Load saved data
movies = pickle.load(open('movies.pkl','rb'))
similarity = pickle.load(open('similarity.pkl','rb'))
embeddings = pickle.load(open('embeddings.pkl','rb'))

# Load semantic model
model = SentenceTransformer('all-MiniLM-L6-v2')


# ----------------------------
# Fetch movie poster
# ----------------------------

def fetch_poster(movie_id):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=549b465d3f2eef282071ae9d8d2d7ee1&language=en-US"

    data = requests.get(url)
    data = data.json()

    poster_path = data['poster_path']

    return "https://image.tmdb.org/t/p/w500/" + poster_path


# ----------------------------
# Trending movies
# ----------------------------

def get_trending_movies():

    url = f"https://api.themoviedb.org/3/trending/movie/day?api_key=549b465d3f2eef282071ae9d8d2d7ee1"

    data = requests.get(url).json()

    trending_movies = []
    trending_posters = []

    for movie in data['results'][:10]:

        title = movie['title']
        poster = "https://image.tmdb.org/t/p/w500/" + movie['poster_path']

        trending_movies.append(title)
        trending_posters.append(poster)

    return trending_movies, trending_posters


# ----------------------------
# Movie similarity recommender
# ----------------------------

def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movies_list:

        movie_id = movies.iloc[i[0]].movie_id

        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_posters


# ----------------------------
# Natural language search
# ----------------------------

def search_movies(query, top_n=5):

    query_embedding = model.encode([query])

    similarities = cosine_similarity(query_embedding, embeddings)[0]

    movie_indices = similarities.argsort()[-top_n:][::-1]

    recommended_movies = []
    recommended_posters = []

    for idx in movie_indices:

        movie_id = movies.iloc[idx].movie_id

        recommended_movies.append(movies.iloc[idx].title)
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_posters


# ----------------------------
# Main route
# ----------------------------

@app.route('/', methods=['GET','POST'])
def index():

    movie_list = movies['title'].values

    recommended_movies = []
    recommended_posters = []

    trending_movies = []
    trending_posters = []

    if request.method == 'POST':

        selected_movie = request.form.get('movie')
        query = request.form.get('query')

        if selected_movie:

            recommended_movies, recommended_posters = recommend(selected_movie)

        elif query:

            recommended_movies, recommended_posters = search_movies(query)

    else:

        trending_movies, trending_posters = get_trending_movies()

    return render_template(
        'index.html',
        movie_list=movie_list,
        recommended_movies=recommended_movies,
        recommended_posters=recommended_posters,
        trending_movies=trending_movies,
        trending_posters=trending_posters
    )


if __name__ == "__main__":
    app.run(debug=True)