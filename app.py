from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import cv2
import numpy as np
from qreader import QReader
import os

app = Flask(__name__, static_folder='static', template_folder='templates')
CORS(app)

qreader = QReader()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/reader')
def reader():
    return render_template('reader.html')

@app.route('/generator')
def generator():
    return render_template('generator.html')  # placeholder

@app.route('/scan', methods=['POST'])
def scan_qr():
    try:
        if 'image' not in request.files:
            return jsonify({"result": "No file uploaded"}), 400

        file = request.files['image']
        npimg = np.frombuffer(file.read(), np.uint8)
        image = cv2.imdecode(npimg, cv2.IMREAD_COLOR)

        if image is None:
            print("❌ Could not decode image from upload.")
            return jsonify({"result": "Image decode error"}), 400

        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        decoded = qreader.detect_and_decode(image=image_rgb)

        print("✅ Decoded:", decoded)
        return jsonify({"result": decoded[0] if decoded else "Not decoded"})
    except Exception as e:
        print("🔥 Error in /scan:", str(e))
        return jsonify({"result": "Error while scanning"}), 500

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('.', path)

if __name__ == '__main__':
    app.run(debug=True)
