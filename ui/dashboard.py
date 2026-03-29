# import streamlit as st

# def show_dashboard():

#     st.title("AI Smart Scheduler")

#     col1, col2, col3 = st.columns(3)

#     col1.metric("Tasks Today",6)
#     col2.metric("Completed",3)
#     col3.metric("Productivity Score","75%")

#     st.subheader("Today's Schedule")

#     st.write("""
#     5:00 - 7:00 Study OS  
#     7:00 - 7:30 Break  
#     7:30 - 9:00 Project Work  
#     """)

#---------------------2

import streamlit as st

from ui.components import (
    upload_section,
    task_entry_section,
    schedule_output_section,
    chatbot_section,
    voice_task_section,
    initialize_session_state
)


def render_dashboard():
    initialize_session_state()

    st.title("🧠 AI Smart Scheduler")
    st.markdown("AI powered productivity planning")

    col1, col2 = st.columns([1, 3])

    # ---------------- Sidebar Inputs ----------------

    with col1:

        st.sidebar.header("Inputs")

        # Upload timetable image
        upload_section()

        st.sidebar.divider()

        # Voice task input
        voice_task_section()

        st.sidebar.divider()

        # Manual task input
        task_entry_section()

    # ---------------- Main Dashboard ----------------

    with col2:

        st.subheader("AI Schedule Suggestions")

        schedule_output_section()

        st.divider()

        chatbot_section()