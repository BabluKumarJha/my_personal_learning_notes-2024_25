import pickle

import pandas as pd
import streamlit as st

movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))





# def fetch_poster(movie_id):
#     api_key = ''
#     url = f'https://www.omdbapi.com/?i={movie_id}&apikey={api_key}'
#     response = requests.get(url)
#     data = response.json()
#     if data.get("Poster") and data["Poster"] != "N/A":
#         return data["Poster"]
#
#     for Poster in data["Poster"]:
#         if Poster == "N/A":
#             print(Poster)
#     return Poster #, st.image(data['Poster'])



import requests

# def fetch_poster(movie_id):
#     api_key = ''
#     url = f"https://www.omdbapi.com/?i={movie_id}&apikey={api_key}"
#     print(url)
#     try:
#         response = requests.get(url, timeout=10)
#         response.raise_for_status()
#         data = response.json()
#         if data.get("Response") == "True":
#             return data.get("Poster", None)
#         else:
#             print(f"Movie not found: {data.get('Error')}")
#             return None
#     except requests.exceptions.RequestException as e:
#         print(f"Error fetching data: {e}")
#         return None


# MDb API Key
API_KEY = ''

def fetch_poster(movie_id):
    url = f"https://www.omdbapi.com/?i={movie_id}&apikey={API_KEY}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        if data.get("Response") == "True" and data.get("Poster") != "N/A":
            return data["Poster"]
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
    return "https://via.placeholder.com/300x450?text=No+Poster+Available"




def recommendation(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]]['imdb_id']
        recommended_movies.append(movies.iloc[i[0]]['title'])
        # fetch poster via API
        recommended_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_posters




st.title('Movie Recommendation System')



# inserted select box for movies list.
selected_movie_name = st.selectbox(
    'Select Movies from given list',
    movies['title'].values
)



# insert button
if st.button('Recommend'):
    names, posters = recommendation(selected_movie_name)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(names[0])
        st.image(posters[0])

    with col2:
        st.text(names[1])
        st.image(posters[1])

    with col3:
        st.text(names[2])
        st.image(posters[2])

    with col4:
        st.text(names[3])
        st.image(posters[3])

    with col5:
        st.text(names[4])
        st.image(posters[4])


print(movies.columns.tolist())
st.image(fetch_poster('tt0114709'))
