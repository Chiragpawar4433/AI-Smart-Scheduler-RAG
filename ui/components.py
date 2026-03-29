import streamlit as st

from modules.vision.vision_parser import parse_timetable
from modules.agents.scheduler_agent import schedule_tasks
from modules.speech.speech_to_text import speech_to_text
from modules.agents.parser_agent import parse_voice_task


# ---------------------------------------------------
# SESSION STATE INITIALIZATION (IMPORTANT)
# ---------------------------------------------------
def initialize_session_state():
    if "tasks" not in st.session_state:
        st.session_state["tasks"] = []

    if "schedule" not in st.session_state:
        st.session_state["schedule"] = []

    if "fixed_schedule" not in st.session_state:
        st.session_state["fixed_schedule"] = []


# ---------------------------------------------------
# Upload Timetable Section
# ---------------------------------------------------
def upload_section():

    st.sidebar.subheader("📅 Upload Timetable")

    image = st.sidebar.file_uploader(
        "Upload timetable image",
        type=["png", "jpg", "jpeg"],
        key="timetable_upload"
    )

    if image:

        st.sidebar.success("Image uploaded")

        # Reset file pointer (important)
        image.seek(0)

        try:
            with st.spinner("Analyzing timetable using AI..."):
                extracted = parse_timetable(image)

            st.session_state["fixed_schedule"] = extracted

            st.sidebar.markdown("### Extracted Schedule")
            st.sidebar.write(extracted)

        except Exception as e:
            st.sidebar.error("Failed to process timetable")
            st.sidebar.write(str(e))


# ---------------------------------------------------
# Voice Task Input
# ---------------------------------------------------
def voice_task_section():

    st.sidebar.subheader("🎙 Voice Task Input")

    if st.sidebar.button("Record Task", key="voice_record_btn"):

        st.sidebar.info("Listening...")

        try:
            text = speech_to_text()

            if text:

                st.sidebar.write("You said:", text)

                task = parse_voice_task(text)

                st.session_state["tasks"].append(task)

                st.sidebar.success("Voice Task Added ✅")

            else:
                st.sidebar.warning("Could not recognize voice")

        except Exception as e:
            st.sidebar.error("Voice processing failed")
            st.sidebar.write(str(e))


# ---------------------------------------------------
# Manual Task Entry
# ---------------------------------------------------
def task_entry_section():

    st.sidebar.subheader("📝 Add Tasks")

    task = st.sidebar.text_input(
        "Task name",
        key="task_name_input"
    )

    duration = st.sidebar.slider(
        "Duration (minutes)",
        min_value=30,
        max_value=240,
        step=30,
        key="task_duration_slider"
    )

    if st.sidebar.button("Add Task", key="add_task_btn"):

        if task.strip() == "":
            st.sidebar.warning("Enter a task name")
            return

        st.session_state["tasks"].append({
            "task_name": task,
            "duration": duration
        })

        st.sidebar.success("Task Added ✅")

    # Show current tasks
    if st.session_state["tasks"]:

        st.sidebar.markdown("### Current Tasks")

        for t in st.session_state["tasks"]:
            st.sidebar.write(
                f"• {t['task_name']} ({t['duration']} min)"
            )


# # ---------------------------------------------------
# # Schedule Output Section
# # ---------------------------------------------------
# def schedule_output_section():

#     st.subheader("🤖 AI Generated Schedule")

#     if st.button("Generate AI Schedule", key="generate_schedule_btn"):

#         tasks = st.session_state.get("tasks", [])

#         if not tasks:
#             st.warning("Please add tasks first")
#             return

#         try:
#             with st.spinner("AI is creating optimized schedule..."):
#                 schedule = schedule_tasks(tasks)

#             st.session_state["schedule"] = schedule

#         except Exception as e:
#             st.error("Scheduling failed")
#             st.write(str(e))

#     # Display schedule
#     if st.session_state["schedule"]:

#         for item in st.session_state["schedule"]:

#             st.markdown(
#                 f"""
#                 ✅ **{item['task']}**  
#                 ⏰ {item['start']} → {item['end']}
#                 """
#             )

# ---------------------------------------------------
# Schedule Output Section
# ---------------------------------------------------
def schedule_output_section():

    st.subheader("🤖 AI Generated Schedule")

    tasks = st.session_state.get("tasks", [])
    fixed_schedule = st.session_state.get("fixed_schedule", [])

    # ---------- Generate Schedule ----------
    if st.button("Generate AI Schedule", key="generate_schedule_btn"):

        if not tasks:
            st.warning("Please add tasks first")
            return

        with st.spinner("Creating optimized schedule..."):

            schedule = schedule_tasks(
                tasks=tasks,
                fixed_schedule=fixed_schedule
            )

        st.session_state["schedule"] = schedule

    # ---------- Display Fixed Schedule ----------
    if fixed_schedule:

        st.markdown("### 📚 Fixed Timetable")

        for item in fixed_schedule:
            st.info(
                f"{item.get('day','')} "
                f"{item.get('start_time','')} - {item.get('end_time','')} → "
                f"{item.get('subject','')}"
            )

    # ---------- Display Generated Schedule ----------
    if st.session_state["schedule"]:

        st.markdown("### 📅 Optimized Task Plan")

        for item in st.session_state["schedule"]:
            st.success(
                f"{item['start']} - {item['end']} → {item['task']}"
            )

            
# ---------------------------------------------------
# Chatbot Section
# ---------------------------------------------------
def chatbot_section():

    st.subheader("💬 AI Productivity Assistant")

    user_input = st.text_input(
        "Ask something like: 'How to stay productive?'",
        key="chatbot_input"
    )

    if st.button("Ask AI", key="chatbot_btn"):

        if user_input.strip() == "":
            st.warning("Please enter a question")
            return

        # (Placeholder — later connect to LLM agent)
        response = (
            "Focus on high priority tasks during your peak energy hours. "
            "Break large tasks into smaller sessions and take regular breaks."
        )

        st.write(response)