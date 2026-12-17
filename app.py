
import streamlit as st

from incident_agent import (
    handle_incident,
    learn_from_resolution,
    learn_from_feedback
)

st.set_page_config(
    page_title="On-Call Incident Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 On-Call Incident Agent")
st.write("AI-powered incident analysis with tribal knowledge.")


# SESSION STATE

if "incident" not in st.session_state:
    st.session_state.incident = ""

if "analysis" not in st.session_state:
    st.session_state.analysis = ""

if "memories" not in st.session_state:
    st.session_state.memories = []

if "feedback_submitted" not in st.session_state:
    st.session_state.feedback_submitted = False


# INCIDENT INPUT

incident = st.text_area(
    "Describe the incident",
    placeholder=(
        "Application server crashed. "
        "Users cannot access the website."
    ),
    height=150,
    key="incident_input"
)


# ANALYZE INCIDENT

if st.button("Analyze Incident", type="primary"):

    if incident.strip():

        with st.spinner("Searching memory and analyzing incident..."):

            try:
                analysis, memories = handle_incident(incident)

                st.session_state.incident = incident
                st.session_state.analysis = analysis
                st.session_state.memories = memories
                st.session_state.feedback_submitted = False

                # Reset feedback fields for the new incident
                for key in [
                    "engineer_feedback",
                    "feedback_correction",
                    "confirmed_root_cause",
                    "confirmed_solution",
                    "confirmed_outcome"
                ]:
                    if key in st.session_state:
                        del st.session_state[key]

                st.success("Incident analysis completed!")

            except Exception as e:
                st.error(f"Analysis failed: {e}")

    else:
        st.warning("Please enter an incident.")


# DISPLAY RESULTS

if st.session_state.analysis:

    st.divider()

    st.subheader("📊 AI Incident Analysis")

    st.markdown(st.session_state.analysis)

    st.divider()


    # HINDSIGHT RETRIEVED MEMORIES

    st.subheader("🧠 Retrieved Historical Memories")

    if st.session_state.memories:

        for index, memory in enumerate(
            st.session_state.memories,
            start=1
        ):

            with st.expander(f"Historical Memory {index}"):

                if isinstance(memory, str) and memory.strip():
                    st.markdown(memory)
                else:
                    st.write(repr(memory))

    else:
        st.info("No historical memories were retrieved.")

    st.divider()


    # ENGINEER FEEDBACK

    st.subheader("🧑‍💻 Engineer Feedback")

    st.write(
        "After testing the suggested solution, "
        "tell the agent whether it worked."
    )

    st.info(
        "The feedback will be linked to the latest incident "
        "analysis shown above. Test the suggested solution "
        "before submitting feedback."
    )

    feedback = st.radio(
        "Did the suggested solution work?",
        ["Worked", "Didn't work"],
        key="engineer_feedback"
    )

    correction = st.text_area(
        "Correction or explanation",
        placeholder=(
            "Describe what happened or what solution "
            "actually worked."
        ),
        key="feedback_correction"
    )

    if st.button("Submit Engineer Feedback"):

        if correction.strip():

            try:
                message = learn_from_feedback(
                    st.session_state.incident,
                    st.session_state.analysis,
                    feedback,
                    correction
                )

                st.success(message)
                st.session_state.feedback_submitted = True

            except Exception as e:
                st.error(f"Could not save feedback: {e}")

        else:
            st.warning("Please enter your feedback explanation.")

    st.divider()


    # TEACH THE AGENT

    st.subheader("📚 Teach the Agent")

    st.write(
        "Enter confirmed incident details "
        "so the agent can remember the resolution."
    )

    root_cause = st.text_input(
        "Confirmed root cause",
        key="confirmed_root_cause"
    )

    solution = st.text_area(
        "What solution fixed the problem?",
        key="confirmed_solution"
    )

    outcome = st.text_input(
        "Outcome",
        key="confirmed_outcome"
    )

    if st.button("Save to Tribal Memory"):

        if (
            root_cause.strip()
            and solution.strip()
            and outcome.strip()
        ):

            try:
                message = learn_from_resolution(
                    st.session_state.incident,
                    root_cause,
                    solution,
                    outcome
                )

                st.success(message)

            except Exception as e:
                st.error(f"Could not save: {e}")

        else:
            st.warning("Please fill in all three fields.")

else:

    st.info(
        "Enter an incident above and click "
        "'Analyze Incident' to begin."
    )
