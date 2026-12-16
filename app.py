import streamlit as st
from learn_data import learning_paths
from portfolio_data import portfolio_module
from profile_data import profile_module
from search_module import gig_finder

st.set_page_config(
    page_title="Skill2Earn 2.0",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Skill2Earn")
st.caption("Learn Skills. Build Your Portfolio. Discover Opportunities.")

st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Explore Skill2Earn",
    [
        "🏠 Home",
        "🔍 Smart Gig Finder",
        "📚 Learn",
        "💼 Portfolio",
        "👤 Skill Profile"
    ]
)

if menu == "🏠 Home":
    st.header("Welcome to Skill2Earn!")
    st.subheader("Learn → Build → Discover → Grow")

    col1, col2, col3 = st.columns(3)
    col1.metric("Learning Paths", len(learning_paths))
    col2.metric("Sample Opportunities", "5")
    col3.metric("AI Model", "Param 2")

    st.info("Choose a module from the sidebar to begin.")

elif menu == "🔍 Smart Gig Finder":
    gig_finder()

elif menu == "📚 Learn":
    st.header("📚 Skill Learning Hub")

    selected = st.selectbox(
        "Choose a learning path",
        list(learning_paths.keys())
    )

    st.subheader(selected)

    for i, step in enumerate(learning_paths[selected], 1):
        st.checkbox(step, key=f"{selected}_{i}")

elif menu == "💼 Portfolio":
    portfolio_module()

elif menu == "👤 Skill Profile":
    profile_module()
