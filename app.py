import os

import streamlit as st
from dotenv import load_dotenv
from tavily import TavilyClient

# Load .env
load_dotenv()

# Read API key
api_key = os.getenv("TAVILY_API_KEY")

# Create Tavily client
client = TavilyClient(api_key=api_key)

# Streamlit UI
st.title("🔍 Tavily Web Search")

query = st.text_input("Enter your search")

if st.button("Search"):

    if query:

        response = client.search(
            query=query,
            max_results=5
        )

        st.success("Search Complete")

        for result in response["results"]:

            st.subheader(result["title"])

            st.write(result["url"])

            st.write(result["content"])

            st.divider()