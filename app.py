
import streamlit as st

from main import SupervisorAgent

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔎",
    layout="centered"
)

st.title("AI Research Assistant")

st.write(
    "A simple multi-agent system "
    "for organising research tasks."
)

st.divider()

topic = st.text_input(
    "Enter your research topic",
    placeholder="Example: Renewable Energy"
)

if st.button("Start Research"):

    if topic.strip():

        supervisor = SupervisorAgent()

        try:
            with st.spinner("Working on your topic..."):
                report = supervisor.run_task(topic)
        except Exception as e:
            print(e)
            st.error("Couldn't get results. Please try again later.")
            st.stop()

        st.subheader("Research Report")

        for finding in report["findings"]:
            st.write("•", finding)

        st.success(report["status"])

    else:
        st.warning("Please enter a research topic.")
def load_css(file_name):
    with open(file_name) as f:
        css = f.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )



def load_css(file_name):
    with open(file_name) as f:
        css = f.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )


def load_css(file_name):
    with open(file_name) as f:
        css = f.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )


load_css("style.css")



