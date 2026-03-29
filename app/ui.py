import streamlit as st
import requests

#What’s happening?
#User types question
#Sends POST request to FastAPI
#Displays answer + sources

st.title("🧠 Local RAG System")

query = st.text_input("Ask something:")

if st.button("Submit"):
    if query:
        response = requests.post(
            "http://127.0.0.1:8000/ask",
            json={"query": query}
        )

        data = response.json()

        st.subheader("Answer:")
        st.write(data["answer"])

        st.subheader("Sources:")
        for s in data["sources"]:
            st.write("-", s)

#run->   streamlit run app/ui.py