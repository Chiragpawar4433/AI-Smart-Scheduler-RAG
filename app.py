# import streamlit as st
# from modules.agents.scheduler_agent import schedule_tasks

# st.set_page_config(layout="wide")

# st.title("AI Smart Scheduler")

# menu = st.sidebar.selectbox(
#     "Menu",
#     ["Dashboard","Add Task","Upload Timetable","Voice Input","AI Chat"]
# )

# if menu == "Dashboard":

#     col1, col2, col3 = st.columns(3)

#     col1.metric("Tasks Today",5)
#     col2.metric("Completed",2)
#     col3.metric("Productivity Score","70%")

# if menu == "Add Task":

#     task = st.text_input("Enter task")

#     if st.button("Generate Schedule"):

#         schedule = schedule_tasks(task)

#         st.write(schedule)

# if menu == "Upload Timetable":

#     img = st.file_uploader("Upload timetable image")

#     if img:
#         st.image(img)

# if menu == "Voice Input":

#     audio = st.file_uploader("Upload voice")

#     if audio:
#         st.success("Voice uploaded")

# if menu == "AI Chat":

#     user_input = st.chat_input("Ask scheduler")

#     if user_input:
#         st.write(schedule_tasks(user_input))

#------2

import config
import streamlit as st
from ui.dashboard import render_dashboard

def load_css():

    with open("ui/styles.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


st.set_page_config(
    page_title="AI Smart Scheduler",
    page_icon="📅",
    layout="wide"
)

load_css()

render_dashboard()