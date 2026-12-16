import streamlit as st
import requests
import numpy as np
import json
import os

st.set_page_config(page_title="Skill2Earn", page_icon="🚀", layout="wide")

st.title("🚀 Skill2Earn")
st.subheader("Learn Skills. Build Your Portfolio. Discover Opportunities.")

API_URL = "https://api-3cf4b59f.bharatgen.com/v1/embeddings"
API_KEY = os.environ.get("PARAM_API_KEY")

with open("skill2earn_gigs.json", "r", encoding="utf-8") as f:
    gigs = json.load(f)

def get_embedding(text):
    response = requests.post(
        API_URL,
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={"model": "param2-embedding", "input": text},
        timeout=60
    )
    response.raise_for_status()
    return response.json()["data"][0]["embedding"]

def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

query = st.text_input(
    "What skills do you have?",
    placeholder="Example: I can design posters using Canva"
)

if st.button("Find Opportunities"):
    if not API_KEY:
        st.error("API key not configured.")
    elif query.strip():
        with st.spinner("Finding relevant opportunities..."):
            query_embedding = get_embedding(query)

            results = []
            for gig in gigs:
                score = cosine_similarity(
                    query_embedding, gig["embedding"]
                )
                results.append((float(score), gig))

            results.sort(key=lambda x: x[0], reverse=True)

        st.success("Matching opportunities found!")

        for score, gig in results[:3]:
            st.subheader(gig["title"])
            st.write("Category:", gig["category"])
            st.write("Budget:", gig["budget"])
            st.write("Duration:", gig["duration"])
            st.caption(f"Similarity score: {score:.4f}")
            st.divider()
    else:
        st.warning("Please enter your skills.")
