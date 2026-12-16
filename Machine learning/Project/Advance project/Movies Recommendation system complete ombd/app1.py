import streamlit as st
import pandas as pd
import numpy as np
import pickle
import requests

# Load data
movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
# similarity = pickle.load(open('similarity.pkl', 'rb'))

data_1 = np.load('similarity.npz')
similarity = data_1['similarity']


# OMDb API Key
API_KEY = ''


# Fetch movie poster from OMDb API
def fetch_poster(movie_id):
    url = f"https://www.omdbapi.com/?i={movie_id}&apikey={API_KEY}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        if data.get("Response") == "True" and data.get("Poster") != "N/A":
            return data["Poster"]
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
    return "https://via.placeholder.com/300x450?text=No+Poster+Available"


# Recommend similar movies
def recommend(movie_title):
    idx = movies[movies['title'] == movie_title].index[0]
    distances = similarity[idx]
    movie_indices = sorted(list(enumerate(distances)), key=lambda x: x[1], reverse=True)[1:6]

    recommended_titles = []
    recommended_posters = []

    for i in movie_indices:
        movie_id = movies.iloc[i[0]]['imdb_id']
        recommended_titles.append(movies.iloc[i[0]]['title'])
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_titles, recommended_posters


# Streamlit UI
st.title('🎬 Movie Recommendation System')
selected_movie = st.selectbox('Pick a movie:', movies['title'].values)

if st.button('Recommend'):
    titles, posters = recommend(selected_movie)

    cols = st.columns(5)
    for i in range(5):
        with cols[i]:
            st.text(titles[i])
            st.image(posters[i])