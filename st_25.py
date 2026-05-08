import streamlit as st

st.title('st.session_state')

# 고기 1근 -> 3인분 ... 4 (150g) 6인분(100g)
# 1근 -> 0.6kg
# 1kg -> 1.667근


def geun_on_change():
    geun = st.session_state['geun']
    st.session_state['kg'] = geun * 0.6
    st.session_state['skg'] = geun * 0.6

def kg_on_change():
    kg = st.session_state['kg']
    st.session_state['geun'] = kg * 1.667
    st.session_state['skg'] = kg

def skg_on_change():
    skg = st.session_state['skg']
    st.session_state['kg'] = skg
    st.session_state['geun'] = skg * 1.667

if 'geun' not in st.session_state:
    st.session_state['geun'] = 1.0
if 'kg' not in st.session_state:
    st.session_state['kg'] = 0.6
if 'skg' not in st.session_state:
    st.session_state['skg'] = 0.6

st.number_input("근:", key='geun', on_change=geun_on_change)
st.number_input("kg:", key='kg', on_change=kg_on_change)
st.slider('kg', 0, 100, None, key='skg', on_change=skg_on_change)