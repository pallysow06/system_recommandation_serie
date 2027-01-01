import streamlit as st
import pickle 
import requests
movies = pickle.load(open('models/movies_list.pkl','rb'))
similarity = pickle.load(open('models/similarity.pkl','rb'))


st.header("Systeme de Recommandation de Film")


movies_list = movies['title'].values
selectvalues =st.selectbox("Selectionner un film",movies_list)

def poster(film_id):
    url = "https://api.themoviedb.org/3/movie/{}?api_key=c7ec19ffdd3279641fb606d19ceb9bb1&language=en-US".format(film_id)
    data=requests.get(url)
    data=data.json()
    poster_path = data['poster_path']
    full_path = "https://image.tmdb.org/t/p/w500/"+poster_path
    return full_path



def recommand(movie):
    index = movies[movies['title']==movie].index[0]
    distance = sorted(list(enumerate(similarity[index])),reverse=True,key=lambda vect:vect[1])
    recomander_film =[]
    recomander_poster=[]
    #de 1 a six pour elimner le film lui mmecr il sera recommander
    for i in distance[1:6]:
        film_id =movies.iloc[i[0]].id
        recomander_film.append(movies.iloc[i[0]].title)
        recomander_poster.append(poster(film_id))
    return  recomander_film , recomander_poster


if st.button("voir Recommandations"):
    movies_names,movies_poster = recommand(selectvalues)
    col1, col2, col3, col4, col5 =st.columns(5)
    with col1:
        st.text(movies_names[0])
        st.image(movies_poster[0])
    with col2:
        st.text(movies_names[1])
        st.image(movies_poster[1])
    with col3:
        st.text(movies_names[2]) 
        st.image(movies_poster[2])
    with col4:
        st.text(movies_names[3]) 
        st.image(movies_poster[3])
    with col5:
        st.text(movies_names[4])
        st.image(movies_poster[4])
       