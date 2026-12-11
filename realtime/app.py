import cv2
from flask import Flask, Response, send_from_directory
from ultralytics import YOLO

app = Flask(__name__)

# sesuaikan nama sesuaii model yang anda milikii, jangan pakai rename dulu, jangan pakai best.pt
MODEL_PATH = 'model/best.pt'
yolo_model = YOLO(MODEL_PATH)

def video_stream_generator():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Tidak dapat membuka kamera.")
        return

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            # Jalankan inferensi YOLO langsung pada frame
            results = yolo_model(frame, imgsz=640, verbose=False)
            
            # Gambar bounding box otomatis menggunakan bawaan Ultralytics
            annotated_frame = results[0].plot()

            # Encode frame ke format JPEG
            ret, buffer = cv2.imencode('.jpg', annotated_frame)
            if not ret:
                continue

            frame_bytes = buffer.tobytes()

            # Format standar multipart MJPEG untuk tag <img> HTML
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
    finally:
        cap.release()

@app.route('/video_stream')
def video_stream():
    return Response(
        video_stream_generator(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

if __name__ == '__main__':
    # use_reloader=False mencegah Flask membuka kamera dua kali saat debug=True
    app.run(debug=True, use_reloader=False, host='0.0.0.0', port=5000)
