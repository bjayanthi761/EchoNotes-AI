import streamlit as st
from stt import transcribe_audio
from ai_notes import generate_notes_summary
from utils import save_uploaded_file, save_mic_recorder_audio, format_timestamps, convert_audio
from streamlit_mic_recorder import mic_recorder 
import os
import time

st.set_page_config(page_title="SMART TRANSCRIBE AI", page_icon="🎙", layout="wide")
st.title("🎙 SMART TRANSCRIBE AI — Voice to Notes Assistant")

st.sidebar.header("Settings")
model_choice = st.sidebar.selectbox("STT Model", ["Local Whisper"])
summary_tone = st.sidebar.selectbox("Summary Tone", ["concise", "academic", "email-ready", "bullet-points", "detailed"])
summary_length = st.sidebar.selectbox("Summary Length", ["short", "medium", "long"])
delete_after = st.sidebar.checkbox("Delete uploaded files after processing", value=True)

def process_audio(file_path, key):
    st.audio(file_path, format='audio/wav') 
    
    converted_path = None
    transcript_text = ""

    with st.spinner("Processing audio..."):
        try:
            # 1. Convert/Standardize audio format using FFmpeg/pydub
            converted_path = convert_audio(file_path)
            # 2. Transcribe audio using Whisper
            transcript, segments = transcribe_audio(converted_path, model_choice) 
            transcript_text = format_timestamps(transcript, segments)
            st.success("Transcription successful!")
        except Exception as e:
            st.error(f"Error during STT or conversion: {e}")
            transcript_text = f"Transcription failed. Error: {e}" 
            converted_path = file_path 

    edited_transcript = st.text_area("Transcript (editable)", 
                                     value=transcript_text, 
                                     height=300, key=f"transcript_area_{key}")

    if st.button("Generate Notes & Summary", key=f"generate_{key}"):
        with st.spinner("Generating notes and summary..."):
            try:
                # 3. Generate notes using Gemini API
                notes, summary = generate_notes_summary(edited_transcript, summary_tone, summary_length)
                
                st.markdown("### 📝 AI Notes")
                st.code(notes, language='markdown') 
                st.download_button("Download Notes (.txt)", notes, file_name=f"notes_{key}.txt")

                st.markdown("### 📌 Summary")
                st.write(summary) 
                st.download_button("Download Summary (.txt)", summary, file_name=f"summary_{key}.txt")
                
                st.download_button("Download Transcript (.txt)", edited_transcript, file_name=f"transcript_{key}.txt")

            except Exception as e:
                st.error(f"Error generating notes/summary. Check API Key. Details: {e}")

    # 4. Cleanup
    if delete_after:
        if os.path.exists(file_path):
            os.remove(file_path)
        if converted_path and converted_path != file_path and os.path.exists(converted_path):
             os.remove(converted_path)


# --- Live Recording Section ---
st.markdown("### 🎤 Or record audio live")
audio_output = mic_recorder(
    start_prompt="Start Recording",
    stop_prompt="Stop Recording",
    format="wav",
    callback=None,
    key='recorder'
)

if audio_output is not None and 'bytes' in audio_output:
    wav_audio_data = audio_output['bytes']
    if wav_audio_data:
        st.subheader("Processing recorded audio...")
        temp_path = save_mic_recorder_audio(wav_audio_data)
        time.sleep(1) 
        process_audio(temp_path, "recorded_live")


# --- Uploaded Files Section ---
st.markdown("### ⬆️ Upload Audio File(s)")
uploaded_files = st.file_uploader("Upload audio files", type=["wav", "mp3", "m4a", "ogg", "flac"], accept_multiple_files=True)
if uploaded_files:
    for audio_file in uploaded_files:
        st.subheader(f"Processing: {audio_file.name}")
        file_path = save_uploaded_file(audio_file)
        # Process one file at a time for simplicity
        process_audio(file_path, audio_file.name)
        break
