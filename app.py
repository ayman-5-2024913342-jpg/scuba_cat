from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/static/<path:path>')
def send_static(path):
    response = send_from_directory('static', path)
    # Explicitly set MIME type for audio to prevent mobile playback issues
    if path.endswith('.mp3'):
        response.mimetype = "audio/mpeg"
    return response

if __name__ == '__main__':
    # host='0.0.0.0' makes it visible on your Wi-Fi network
    # ssl_context='adhoc' is MANDATORY for mobile webcam access
    app.run(host='0.0.0.0', port=5000, debug=True, ssl_context='adhoc')