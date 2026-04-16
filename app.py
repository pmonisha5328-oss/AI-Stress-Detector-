from flask import Flask, render_template, request, jsonify
from textblob import TextBlob
import base64
import cv2
import numpy as np
from fer import FER

app = Flask(__name__)

# ----------------- LOAD FACE EMOTION MODEL -----------------
emotion_detector = FER(mtcnn=True)

# ----------------- ROUTES -----------------

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/choose')
def choose():
    return render_template('choose.html')

@app.route('/text')
def text():
    return render_template('text.html')

@app.route('/voice')
def voice():
    return render_template('voice.html')

@app.route('/face')
def face():
    return render_template('face.html')

@app.route('/calm')
def calm():
    return render_template('calm.html')

@app.route('/calm_voice')
def calm_voice():
    level = request.args.get('level', 'low')
    return render_template('calm_voice.html', level=level)

@app.route('/calm_music')
def calm_music():
    return render_template('calm_music.html')

@app.route('/books')
def books():
    return render_template('books.html')

@app.route('/feedback')
def feedback():
    return render_template('feedback.html')

@app.route('/thankyou')
def thankyou():
    return render_template('thankyou.html')

# ----------------- FACE STRESS ANALYSIS -----------------

@app.route("/analyze_face", methods=["POST"])
def analyze_face():
    try:
        data = request.json["image"]

        # Decode base64 image
        encoded_data = data.split(",")[1]
        image_bytes = base64.b64decode(encoded_data)

        np_img = np.frombuffer(image_bytes, np.uint8)
        frame = cv2.imdecode(np_img, cv2.IMREAD_COLOR)

        # Detect emotions
        results = emotion_detector.detect_emotions(frame)

        if not results:
            return jsonify({"stress": "No Face Detected"})

        emotions = results[0]["emotions"]
        dominant_emotion = max(emotions, key=emotions.get)

        # Emotion → Stress mapping
        stress_map = {
            "happy": "Low",
            "neutral": "Low",
            "surprise": "Medium",
            "sad": "Medium",
            "angry": "High",
            "fear": "High",
            "disgust": "High"
        }

        stress_level = stress_map.get(dominant_emotion, "Medium")

        return jsonify({
            "stress": stress_level,
            "emotion": dominant_emotion
        })

    except Exception as e:
        return jsonify({"stress": "Error", "error": str(e)})

# ----------------- TEXT STRESS ANALYSIS -----------------

@app.route('/analyze', methods=['POST'])
def analyze():
    user_text = request.json['text'].lower()

    blob = TextBlob(user_text)
    polarity = blob.sentiment.polarity

    high_stress_words = [
        "exhausted", "breakdown", "panic", "anxious", "depressed",
        "hopeless", "overwhelmed", "burnout", "cry", "crying",
        "hectic", "tired", "insomnia", "stress", "pressure"
    ]

    moderate_stress_words = [
        "worried", "confused", "uncertain", "overthinking",
        "nervous", "uneasy", "restless"
    ]

    keyword_score = 0

    for word in high_stress_words:
        if word in user_text:
            keyword_score += 25

    for word in moderate_stress_words:
        if word in user_text:
            keyword_score += 15

    sentiment_score = int(abs(polarity) * 40)
    stress_percentage = min(100, keyword_score + sentiment_score)

    if stress_percentage >= 70:
        level = "high"
        message = "I sense intense emotional stress. You deserve rest and care."
    elif stress_percentage >= 40:
        level = "moderate"
        message = "You seem overwhelmed. Small breaks can help."
    else:
        level = "low"
        message = "You seem calm. Keep taking care of yourself."

    return jsonify({
        "level": level,
        "percentage": stress_percentage,
        "message": message
    })

# ----------------- RUN -----------------

if __name__ == '__main__':
    app.run(debug=True)
