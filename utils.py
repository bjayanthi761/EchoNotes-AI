import os
import uuid
from pydub import AudioSegment

# Setup upload directory
UPLOAD_DIR = "uploads"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR, exist_ok=True)

def save_uploaded_file(uploaded_file):
    """Saves a streamlit uploaded file object to disk."""
    unique_filename = str(uuid.uuid4()) + os.path.splitext(uploaded_file.name)[1]
    file_path = os.path.join(UPLOAD_DIR, unique_filename)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return file_path

def save_mic_recorder_audio(wav_data):
    """Saves the raw WAV bytes from mic_recorder to disk."""
    unique_filename = str(uuid.uuid4()) + ".wav"
    file_path = os.path.join(UPLOAD_DIR, unique_filename)
    with open(file_path, "wb") as f:
        f.write(wav_data)
    return file_path

def format_timestamps(transcript, segments):
    """Formats the transcript with timestamps from Whisper segments."""
    if not segments:
        return transcript
        
    formatted = "## Transcript with Timestamps\n\n"
    for segment in segments:
        start_time = segment.get('start', 0)
        text = segment.get('text', '').strip()
        formatted += f"[{start_time:.2f}s] {text}\n"
    return formatted

def convert_audio(input_path, output_format="wav"):
    """Converts audio to a standard format (WAV) using pydub and FFmpeg."""
    output_filename = os.path.splitext(os.path.basename(input_path))[0] + f"_converted.{output_format}"
    output_path = os.path.join(UPLOAD_DIR, output_filename)
    
    if os.path.splitext(input_path)[1].lower() == f".{output_format}":
        return input_path
    
    try:
        audio = AudioSegment.from_file(input_path)
        audio.export(output_path, format=output_format)
        return output_path
    except Exception as e:
        print(f"Audio conversion failed with pydub/FFmpeg. Returning original file path. Error: {e}")
        return input_path
