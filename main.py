import streamlit as st
import subprocess
import sys

st.set_page_config(
    page_title="YouTube Learning Assistant",
    page_icon="🎥",
    layout="wide"
)

st.title("🎥 AI Tutorial to Project Studio")

st.markdown("### Analyze any YouTube video and generate learning concepts & software projects.")

video_url = st.text_input(
    "Paste YouTube Video URL",
    placeholder="https://youtu.be/xxxxxxxx"
)

if st.button("Analyze Video", use_container_width=True):

    if video_url == "":
        st.warning("Please enter a YouTube video link.")
    else:

        with st.spinner("Analyzing video... This may take a few minutes."):

            try:
                result = subprocess.run(
                    [sys.executable, "app.py", video_url],
                    capture_output=True,
                    text=True
                )

                if result.returncode == 0:

                    st.success("Analysis Completed!")

                    st.markdown("## Output")

                    st.markdown(result.stdout)

                else:
                    st.error(result.stderr)

            except Exception as e:
                st.error(e)