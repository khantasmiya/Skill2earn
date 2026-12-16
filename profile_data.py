
import streamlit as st

def profile_module():
    st.header("👤 My Skill Profile")
    st.write("Track your skills and learning journey.")

    if "my_skills" not in st.session_state:
        st.session_state.my_skills = []

    skill = st.text_input("Enter a skill")

    if st.button("Add Skill"):
        if skill.strip():
            if skill.strip() not in st.session_state.my_skills:
                st.session_state.my_skills.append(skill.strip())
                st.success("Skill added!")
            else:
                st.warning("This skill is already in your profile.")

    st.subheader("My Skills")

    if st.session_state.my_skills:
        for item in st.session_state.my_skills:
            st.write("✅", item)
    else:
        st.info("You haven't added any skills yet.")

    st.metric("Total skills added", len(st.session_state.my_skills))
