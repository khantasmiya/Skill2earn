
import streamlit as st

def portfolio_module():
    st.header("💼 My Portfolio")
    st.write("Show the world what you can create!")

    if "projects" not in st.session_state:
        st.session_state.projects = []

    with st.form("project_form"):
        name = st.text_input("Project name")
        description = st.text_area("Project description")
        skills = st.text_input("Skills used")
        link = st.text_input("Project link (optional)")

        submitted = st.form_submit_button("Add Project")

        if submitted:
            if name.strip() and description.strip():
                st.session_state.projects.append({
                    "name": name,
                    "description": description,
                    "skills": skills,
                    "link": link
                })
                st.success("Project added!")
            else:
                st.warning("Please enter a project name and description.")

    st.subheader("My Projects")

    if not st.session_state.projects:
        st.info("No projects added yet.")
    else:
        for project in st.session_state.projects:
            with st.container(border=True):
                st.subheader(project["name"])
                st.write(project["description"])
                st.caption("Skills: " + project["skills"])

                if project["link"].strip():
                    st.markdown(f"[View Project]({project['link']})")
