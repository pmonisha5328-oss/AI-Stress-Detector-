🧠 AI-Powered Stress Detection Web Application
🌟 Features
Multi-Modal Stress Detection
📝 Text Analysis (NLP) – Sentiment analysis + keyword-based stress scoring using TextBlob

🎤 Voice Input – Speech-to-text conversion followed by emotional analysis

📷 Facial Expression Detection – Real-time emotion recognition via webcam using OpenCV + FER

Dynamic Stress Output
Generates a stress level classification:

🟢 Low

🟡 Moderate

🔴 High

With live feedback displayed to the user.

🌿 Response-Driven Solutions
Unlike traditional detectors, this app acts on the results:

🎵 Calming Music Therapy – Curated playlists based on stress level

📚 Self-Help Book Recommendations – Direct Amazon links for instant access

🌸 Interactive Calm Zone – Guided relaxation experience

⚙️ Tech Stack
Layer	Technology
Frontend	HTML5, CSS3 (Glassmorphism UI), JavaScript
Backend	Flask (Python)
NLP	TextBlob
Computer Vision	OpenCV, FER
Real-time Streaming	JavaScript WebRTC / Camera API
🚀 Installation
Prerequisites
Python 3.8 or higher

pip package manager

Webcam (for facial detection)
#Run the Flask application
python app.py
