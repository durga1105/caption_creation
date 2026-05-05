import os
import random
from flask import Flask, request, jsonify, render_template
from werkzeug.utils import secure_filename
from database import init_db, insert_caption

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB max

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize DB
init_db()

def mock_detect_emotion():
    emotions = ['happy', 'sad', 'neutral', 'excited', 'relaxed']
    return random.choice(emotions)

def generate_caption(emotion, background, location, keyword):
    templates = [
        "Feeling {emotion} at the {background} in {location}! ✨ #{keyword} #vibes",
        "A {emotion} day exploring the {background} around {location}. 📸 #{keyword}",
        "Vibing in {location}. The {background} is amazing and I'm feeling so {emotion}. 💫 #{keyword}",
        "Nothing beats a {emotion} mood at the {background} in {location}. #{keyword} #life",
        "Captured this {emotion} moment at the {background}, {location}. 🌟 #{keyword}"
    ]
    template = random.choice(templates)
    return template.format(emotion=emotion, background=background, location=location, keyword=keyword)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate', methods=['POST'])
def generate():
    if 'image' not in request.files:
        return jsonify({'error': 'No image part'}), 400
    
    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No selected image'}), 400

    background = request.form.get('background', 'city')
    location = request.form.get('location', 'Unknown')
    keyword = request.form.get('keyword', 'photo')

    if file:
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # Mock ML Processing
        emotion = mock_detect_emotion()
        
        # Caption Generation
        caption = generate_caption(emotion, background, location, keyword)

        # Save to Database
        insert_caption(filename, emotion, background, location, keyword, caption)

        return jsonify({
            'emotion': emotion,
            'caption': caption,
            'image_url': f'/static/uploads/{filename}'
        })

if __name__ == '__main__':
    app.run(debug=True)
