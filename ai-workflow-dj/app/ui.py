import streamlit as st
from app.parser import parse_command
from app.workflow_builder import build_workflow
import json

def run_ui():
    st.set_page_config(page_title="AI Workflow DJ", layout="wide")
    st.title("🪄 AI Workflow DJ")
    st.markdown("Describe a workflow and let AI compose it into an automation.")

    input_text = st.text_area("🗣️ Describe your automation:",
                              "When a support ticket mentions 'refund', tag it urgent, notify Sarah, and summarize the thread.",
                              height=150)
    if st.button("🎼 Compose Workflow"):
        with st.spinner("Composing automation..."):
            try:
                parsed = json.loads(parse_command(input_text))
                workflow = build_workflow(parsed)
                st.code(workflow, language="json")
            except Exception as e:
                st.error(f"Error: {e}")
