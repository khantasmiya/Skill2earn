import streamlit as st
import requests
import numpy as np
import os
import json

API_URL = "https://api-3cf4b59f.bharatgen.com/v1/embeddings"

def get_api_key():
    key = os.environ.get("PARAM_API_KEY")
    if not key:
        try:
            key = st.secrets["PARAM_API_KEY"]
        except Exception:
            key = None
    return key

def get_embedding(text, api_key):
    response = requests.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        json={
            "model": "param2-embedding",
            "input": text
        },
        timeout=60
    )
    response.raise_for_status()
    return response.json()["data"][0]["embedding"]

def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    if denominator == 0:
        return 0.0
    return float(np.dot(a, b) / denominator)

def gig_finder():
    st.header("🔍 Smart Gig Finder")
    st.write("Describe your skills in your own words.")

    with open("skill2earn_gigs.json", "r", encoding="utf-8") as f:
        gigs = json.load(f)

    query = st.text_input(
        "What can you do?",
        placeholder="Example: I can teach biology and create notes"
    )

    if st.button("Find Opportunities"):
        api_key = get_api_key()

        if not api_key:
            st.error("API key not configured.")
        elif not query.strip():
            st.warning("Please enter your skills.")
        else:
            try:
                with st.spinner("Finding your matches..."):
                    query_vector = get_embedding(query, api_key)

                    results = []
                    for gig in gigs:
                        score = cosine_similarity(
                            query_vector,
                            gig["embedding"]
                        )
                        results.append((score, gig))

                    results.sort(key=lambda x: x[0], reverse=True)

                st.success("Matching opportunities found!")

                for score, gig in results[:3]:
                    with st.container(border=True):
                        st.subheader(gig["title"])
                        st.write("Category:", gig["category"])
                        st.write("Skills:", gig["skills"])
                        st.write("Budget:", gig["budget"])
                        st.write("Duration:", gig["duration"])
                        st.caption(
                            f"Similarity score: {score:.4f}"
                        )

            except Exception as e:
                st.error(f"Search error: {e}")
