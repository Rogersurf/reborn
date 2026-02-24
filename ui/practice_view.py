# app/ui/practice_view.py

import streamlit as st

def render_practice(question):

    if not question:
        st.warning("No questions available.")
        return

    st.subheader(question.statement)

    choice = st.radio("Choose:", question.options)

    if st.button("Submit"):
        if choice and choice.startswith(question.correct_answer):
            st.success("Correct!")
        else:
            st.error("Incorrect")
            st.write(question.explanation)