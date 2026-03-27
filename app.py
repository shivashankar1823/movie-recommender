import streamlit as st
import pickle
import requests

# Load data
movies = pickle.load(open('artificats/movie_list.pkl', 'rb'))
similarity = pickle.load(open('artificats/similarity.pkl', 'rb'))

API_KEY = "97c6a18d"

# Fetch poster using OMDb
def fetch_poster(movie_name):
    url = f"http://www.omdbapi.com/?t={movie_name}&apikey={API_KEY}"
    data = requests.get(url).json()
    
    if data["Response"] == "True":
        return data["Poster"]
    else:
        return None

# Recommendation function
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = similarity[index]
    
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    
    recommended_movies = []
    posters = []
    
    for i in movie_list:
        movie_name = movies.iloc[i[0]].title
        recommended_movies.append(movie_name)
        posters.append(fetch_poster(movie_name))
    
    return recommended_movies, posters

# UI
st.title("🎬 Movie Recommendation System")

selected_movie = st.selectbox("Select a movie", movies['title'].values)

if st.button("Recommend"):
    names, posters = recommend(selected_movie)
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    cols = [col1, col2, col3, col4, col5]
    
    for i in range(5):
        with cols[i]:
            st.text(names[i])
            if posters[i]:
                st.image(posters[i])