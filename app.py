from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/static/<path:path>')
def send_static(path):
    return send_from_directory('static', path)

if __name__ == '__main__':
    # host='0.0.0.0' makes it accessible on the network
    # ssl_context='adhoc' enables HTTPS
    app.run(host='0.0.0.0', port=5000, debug=True, ssl_context='adhoc')