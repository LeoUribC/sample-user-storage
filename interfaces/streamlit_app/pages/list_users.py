import streamlit as st

from mi_app.services import UserService
from mi_app.storage import JSONStorage
from pathlib import Path

storage = JSONStorage(Path("data/database.json"))
service = UserService(storage)

st.title("Users")

users = service.storage.load()  # Get all users (assuming ids are sequential)

data = [
    {
        "id": u.id,
        "name": u.name,
        "email": u.email,
    }
    for u in users
]

st.dataframe(data)