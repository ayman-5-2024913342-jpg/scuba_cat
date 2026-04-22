from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

# Main Application Route
@app.route('/')
def index():
    return render_template('index.html')

# Trainer Route
@app.route('/trainer')
def trainer():
    return render_template('trainer.html')

# Enhanced Static File Handling
@app.route('/static/<path:path>')
def send_static(path):
    response = send_from_directory('static', path)
    
    # Core MIME types for media and AI models
    if path.endswith('.mp3'):
        response.mimetype = "audio/mpeg"
    elif path.endswith('.json'):
        response.mimetype = "application/json"
    elif path.endswith('.bin'):
        # TensorFlow.js weights are binary files
        response.mimetype = "application/octet-stream"
        
    return response

if __name__ == '__main__':
    # Run with SSL (adhoc) to allow webcam access on local Wi-Fi
    app.run(host='0.0.0.0', port=5000, debug=True, ssl_context='adhoc')