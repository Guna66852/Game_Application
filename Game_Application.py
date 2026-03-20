import streamlit as st
st.title('Welcome to the Game Application Process')
st.subheader('Enter the players list')

if 'Players_list' not in st.session_state:
    st.session_state.Players_list = []

Name=st.text_input('Name')
Age=st.number_input('Age',min_value=0,max_value=100)
Gender=st.radio('Gender',['Male','Female'])
Number=st.number_input('Number',min_value=0,max_value=12)
Zone=st.text_input('Zone')
Mandal=st.text_input('Mandal')
District=st.text_input('District')
if st.button('Submit'):
    if Name == "" or Age == 0 or Gender == "" or Number == 0 or Zone == "" or Mandal == "" or District == "":

        st.error("Please fill all the fields")
    else:
        player={
            "Name":Name,
            "Age":Age,
            "Number":Number,
            "Gender":Gender,
            "Zone":Zone,
            "Mandal":Mandal,
            "District":District
        }
        st.session_state.Players_list.append(player)
        st.success("Player added successfully")
st.subheader('Players List')
if st.button('Show_Players'):
    for player in st.session_state.Players_list:
        st.write(player)