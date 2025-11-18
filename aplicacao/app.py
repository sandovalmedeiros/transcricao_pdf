import streamlit as st
import os
from tts_utils import text_to_audio
from file_utils import read_pdf

def main():
    st.title("Text to Audio Converter (PDF Only)")
    
    uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
    
    if uploaded_file is not None:
        file_content = read_pdf(uploaded_file)
        st.text_area("File Content", file_content, height=300)

        voice_option = st.selectbox("Select Voice Option", ["Voice 1", "Voice 2", "Voice 3"])
        speed = st.slider("Select Transcription Speed", min_value=0.5, max_value=2.0, value=1.0)

        if st.button("Convert to Audio"):
            output_audio_path = "output_audio.mp3"
            text_to_audio(file_content, output_audio_path, voice_option, speed)
            st.audio(output_audio_path, format='audio/mp3')
            st.success("Audio generated successfully!")

if __name__ == "__main__":
    main()
    
    
    