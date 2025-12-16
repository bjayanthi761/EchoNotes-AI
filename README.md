🎙 Smart Transcribe AI

AI-Powered Voice-to-Notes Application

Smart Transcribe AI transforms spoken audio into clear, structured notes and summaries using state-of-the-art AI models. Designed for students, professionals, and educators, the app makes note-taking effortless during lectures, meetings, and interviews.

🚀 Hackathon Highlights

✅ Real-time speech-to-text
✅ AI-generated notes & summaries
✅ Clean, fast Streamlit UI
✅ Uses Google Gemini 2.5 Flash for reasoning
✅ Scalable & deployment-ready
✅ Practical real-world use case

💡 Problem Statement

Manual note-taking during lectures or meetings is:

Time-consuming

Error-prone

Distracting

Important information is often missed.

🎯 Our Solution

Smart Transcribe AI automatically:

Converts speech to text

Cleans and structures content

Generates readable notes and summaries

All in a single click, using AI.

🧠 Key Features

🎤 Live microphone recording

📁 Audio file upload (MP3, WAV, M4A)

📝 Accurate transcription using Whisper

🤖 Smart summarization using Gemini AI

✏ Editable transcript before AI processing

⚡ Lightweight & fast UI

🛠 Tech Stack
Layer	Technology
Language	Python
Frontend	Streamlit
Speech-to-Text	Whisper
AI Model	Google Gemini 2.5 Flash
Audio Processing	pydub, FFmpeg
Deployment	Streamlit Cloud
📁 Project Structure
smart_transcribe_ai_app/
│
├── app.py               # Streamlit UI & app logic
├── stt.py               # Whisper speech-to-text
├── ai_notes.py          # Gemini AI integration
├── utils.py             # Audio handling utilities
├── requirements.txt     # Python dependencies
├── packages.txt         # FFmpeg installation
├── .streamlit/
│   └── secrets.toml     # API keys
└── README.md

⚙ How It Works

User records or uploads audio

Audio is normalized using FFmpeg

Whisper converts speech → text

User can edit the transcript

Gemini 2.5 Flash generates:

Structured notes

Short summary

Output is displayed instantly

🤖 Gemini API (Model Used)

This project uses Google Gemini 2.5 Flash, a fast and efficient large language model optimized for real-time applications.

Why Gemini 2.5 Flash?

⚡ High-speed inference

🧠 Strong reasoning & summarization

💰 Cost-efficient for long text inputs

🎯 Perfect for lecture & meeting notes

🧠 How Gemini Is Used in Code

API key is loaded securely via Streamlit Secrets

A structured prompt tells Gemini to act as a note-taking assistant

Transcribed text is sent to Gemini 2.5 Flash

Gemini returns:

Bullet-point notes

A concise summary

Output is displayed in the UI

📌 Gemini is used only for text understanding, not speech recognition.

🔧 Setup Instructions
1️⃣ Clone Repository
git clone https://github.com/glakshmisneha/smart_transcribe_ai_app.git
cd smart_transcribe_ai_app

2️⃣ Create Virtual Environment
python -m venv venv


Activate:

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

3️⃣ Install Dependencies
pip install -r requirements.txt


Ensure FFmpeg is installed.

4️⃣ Add Gemini API Key

Create .streamlit/secrets.toml:

GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"

5️⃣ Run the App
streamlit run app.py


Open:

http://localhost:8501

🌍 Deployment

This app is deployment-ready using Streamlit Community Cloud:

Push code to GitHub

Connect repo in Streamlit Cloud

Add API key in Secrets

Deploy 🚀

🧪 Use Cases

📚 Online classes & lectures

🧑‍💼 Meetings & interviews

🎤 Podcasts & voice notes

🧠 Study & revision notes
