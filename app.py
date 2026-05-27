import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(layout="wide")
st.title("Telecom Hotspot Map")

with open("bubble_nearby_pop_map.html", "r", encoding="utf-8") as f:
    html_data = f.read()

components.html(html_data, height=850, scrolling=True)
