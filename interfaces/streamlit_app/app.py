import streamlit as st

st.set_page_config(
    page_title="User Manager",
    page_icon="👥",
    layout="wide"
)

st.title("User Management Dashboard")

st.markdown(
"""
Sistema de gestión de usuarios usando:

- Streamlit GUI
- Servicios de la aplicación
- Persistencia en JSON
"""
)