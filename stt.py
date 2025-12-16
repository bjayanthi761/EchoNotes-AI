import whisper
import os

def transcribe_audio(audio_path, model_choice="Local Whisper"):
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Audio file not found at: {audio_path}")
        
    # Use 'base' model for efficiency, or 'tiny' for speed if needed
    model_name = "base"
    
    try:
        model = whisper.load_model(model_name)
        result = model.transcribe(audio_path)
        
        transcript = result['text']
        segments = result.get('segments', [])
    
    except Exception as e:
        raise RuntimeError(f"Whisper failed to transcribe. Ensure FFmpeg is installed. Details: {e}")

    return transcript, segments
