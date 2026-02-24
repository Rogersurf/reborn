# app/ui/upload_view.py

import streamlit as st

def render_upload():
    st.header("Upload Course PDF")
    return st.file_uploader("Upload Deep Learning material", type="pdf")