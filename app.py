import os
import cv2
import base64
import numpy as np
from flask import Flask, request, jsonify, send_from_directory
from ultralytics import YOLO

app = Flask(__name__)
MODEL_PATH = 'model/best.pt'

try:
    yolo_model = YOLO(MODEL_PATH)
    print("Model YOLO berhasil dimuat!")
except Exception as e:
    print(f"Error loading model: {e}")
    yolo_model = None

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if yolo_model is None:
        return jsonify({"error": "Model tidak berhasil dimuat."}), 500

    if 'file' not in request.files:
        return jsonify({"error": "Tidak ada file yang di-upload."}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "Nama file tidak valid."}), 400

    try:
        image_bytes = file.read()
        nparr = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        if img is None:
            return jsonify({"error": "Gagal membaca gambar."}), 400

        # Jalankan inferensi YOLO
        results = yolo_model(img)
        detections = []

        for result in results:
            for box in result.boxes:
                # Ambil index [0] karena xyxy berbentuk [[x1, y1, x2, y2]]
                coords = [round(x, 2) for x in box.xyxy[0].tolist()]
                conf = round(float(box.conf[0]), 4)
                cls_id = int(box.cls[0])
                class_name = yolo_model.names[cls_id]

                detections.append({
                    "box": coords,
                    "class": class_name,
                    "confidence": conf
                })

        # Gambar bounding box otomatis menggunakan bawaan Ultralytics
        annotated_img = results[0].plot()
        _, buffer = cv2.imencode('.jpg', annotated_img)
        img_base64 = base64.b64encode(buffer).decode('utf-8')

        return jsonify({
            "detections": detections,
            "image": f"data:image/jpeg;base64,{img_base64}"
        })

    except Exception as e:
        print(f"Inference Error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
