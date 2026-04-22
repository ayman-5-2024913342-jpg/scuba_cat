from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/trainer')
def trainer():
    return render_template('trainer.html')

@app.route('/static/<path:path>')
def send_static(path):
    response = send_from_directory('static', path)
    # Explicit MIME types to ensure browser/TFJS compatibility
    if path.endswith('.json'):
        response.mimetype = "application/json"
    elif path.endswith('.bin'):
        response.mimetype = "application/octet-stream"
    elif path.endswith('.mp3'):
        response.mimetype = "audio/mpeg"
    return response

if __name__ == '__main__':
    # adhoc SSL is required for webcam access on mobile/other devices
    app.run(host='0.0.0.0', port=5000, debug=True, ssl_context='adhoc')