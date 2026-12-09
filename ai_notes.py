from google import genai
import os

def generate_notes_summary(transcript, tone, length):
    # This environment variable will be read from Streamlit Secrets
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        # Crucial error to guide the user to the correct place
        raise ValueError("GEMINI_API_KEY is not set. Please add it to Streamlit Secrets.")
    
    try:
        client = genai.Client(api_key=api_key)
        
        prompt = f"""
        You are a professional note-taking assistant. Your task is to analyze the following transcript and generate structured notes and a summary.

        --- INPUT TRANSCRIPT ---
        {transcript}
        --- END TRANSCRIPT ---

        Constraints:
        - Summary Tone: {tone}
        - Summary Length: {length}

        RESPOND ONLY WITH THE GENERATED NOTES AND SUMMARY. Use the exact following headings to separate the output:
        NOTES:
        SUMMARY:
        """
        
        response = client.models.generate_content(
            model='gemini-2.5-flash-lite',
            contents=prompt
        )

        full_text = response.text
        if "NOTES:" in full_text and "SUMMARY:" in full_text:
            notes = full_text.split("NOTES:")[1].split("SUMMARY:")[0].strip()
            summary = full_text.split("SUMMARY:")[1].strip()
        else:
            notes = f"## AI Notes\n\n- Could not parse structured response. Full Output:\n{full_text}"
            summary = "Summary generation failed due to unexpected model output format."
        
        return notes, summary

    except Exception as e:
        raise RuntimeError(f"Gemini API call failed. Details: {e}")
