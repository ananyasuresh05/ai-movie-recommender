# 🎬 AI Movie Recommendation System

An intelligent **AI-powered movie recommendation web application** built using **Natural Language Processing, Semantic Similarity, and Flask**.

This system allows users to discover movies in two ways:

• Selecting a movie to find similar ones  
• Describing a movie using natural language  

Example query:

> "space adventure movie with aliens"

The system understands the meaning and returns relevant films such as Avatar or Interstellar.

---

# 🚀 Live Features

✅ AI-powered movie recommendations  
✅ Natural language movie search  
✅ Trending movies on homepage  
✅ Movie posters using TMDB API  
✅ Autocomplete movie search  
✅ Interactive Flask web interface  

---

# 🧠 How the AI System Works

The recommendation engine combines **Content-Based Filtering** and **Semantic Similarity**.

### Step 1 — Dataset Processing
Movie metadata is taken from the TMDB dataset and important fields are combined:

• overview  
• genres  
• keywords  
• cast  
• crew  

These fields are merged into a single **tags column** representing the movie's content.

---

### Step 2 — Text Vectorization

Movie tags are converted into **vector embeddings** using:
**SentenceTransformers**
*Model: all-MiniLM-L6-v2*


This converts movie descriptions into numerical vectors representing meaning.

---

### Step 3 — Similarity Calculation

To recommend movies:

This converts movie descriptions into numerical vectors representing meaning.

---

### Step 3 — Similarity Calculation

To recommend movies:
**Cosine Similarity**

is used to compare vector embeddings and identify movies with similar themes.

---

### Step 4 — Natural Language Search

When users type something like:
*"mind bending dream movie"*

the query is embedded using the same model and compared against movie vectors.

This allows the system to understand **semantic meaning instead of exact keywords**.

---

# 🗂 Dataset Used

The project uses the **TMDB 5000 Movie Dataset**.

Files:
•tmdb_5000_movies.csv
•tmdb_5000_credits.csv


These datasets contain:

• movie metadata  
• cast and crew  
• genres  
• keywords  
• descriptions  


Download it from Kaggle:

https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata

Place the files inside the `data/` folder:

data/
├── tmdb_5000_movies.csv
└── tmdb_5000_credits.csv

---

# 🖥️ Web Application

The recommendation engine is deployed using **Flask**.

Users can:

1️⃣ Select a movie from dropdown  
2️⃣ Describe a movie using natural language  
3️⃣ See trending movies on page load  

Movie posters are fetched using the **TMDB API**.

---

# 🎥 Application Demo

Recommendation Demo

![Demo2](demo2.gif)

---

# 🧰 Tech Stack

**Programming**

Python

**Machine Learning**

SentenceTransformers  
Scikit-learn  
Cosine Similarity

**Backend**

Flask

**Frontend**

HTML  
CSS  

**API**

TMDB API

---

# 📁 Project Structure

            movie_ai_project
            │
            ├── app.py
            ├── movies.pkl
            ├── similarity.pkl
            ├── embeddings.pkl
            │
            ├── demo1.gif
            ├── demo2.gif
            │
            ├── requirements.txt
            ├── README.md
            │
            ├── data
            │   ├── tmdb_5000_movies.csv
            │   └── tmdb_5000_credits.csv
            │
            ├── notebooks
            │   ├── 01_data_understanding.ipynb
            │   ├── 02_data_preprocessing.ipynb
            │   └── 03_feature_engineering_and_similarity.ipynb
            │
            ├── static
            │   └── style.css
            │
            ├── templates
            │   └── index.html
            │
            └── .ipynb_checkpoints

    
---

# ⚙️ Installation

Clone the repository:
    *git clone https://github.com/yourusername/movie-ai-recommender.git*

Navigate to the project:
    *cd movie-ai-recommender*


Install requirements:
    *pip install -r requirements.txt*

Run the application:
    *python app.py*


Open browser:
    *http://127.0.0.1:5000/*


---

# 🔑 TMDB API Setup

Create a free API key from:

https://www.themoviedb.org/settings/api

Add it inside **app.py**:
*TMDB_API_KEY = "your_api_key_here"*


---

# 📈 Future Improvements

• Deep learning recommendation models  
• User-based collaborative filtering  
• Movie ratings prediction  
• Deploying the application online  
• User accounts and watch history  

---

# 👨‍💻 Author

Ananya M 

Final Year BSc Computer Science  
Aspiring Data Analyst / ML Enthusiast

---

# ⭐ If you like this project

Consider giving it a **star** on GitHub!