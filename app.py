import pickle
import streamlit as st
import pandas as pd
import pickle
import joblib

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    
    recommended_movies = []
    for i in movies_list:
       recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

movies_dict = pickle.load(open('movie_dict.pkl','rb'))
movies = pd.DataFrame(movies_dict)

similarity = joblib.load('similarity_compressed.pkl')

st.title('Movie Recommender System')
st.caption("Get similar movie recommendations instantly!")

selected_movie_name = st.selectbox(
'select a movie you like:',
movies['title'].values)

if st.button('Recommend'):
    recommendations = recommend(selected_movie_name)
    st.subheader('Top 5 Recommended Movies:')
    for i in recommendations:
        st.write(i)





