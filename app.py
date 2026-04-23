import base64
import cv2
import numpy as np
from flask import Flask, render_template, request, jsonify
from ultralytics import YOLO

app = Flask(__name__)

print("⏳ Loading SlopeWatch ONNX Model...")
try:
    # PERHATIKAN: Task sekarang adalah 'detect' (Object Detection)
    model = YOLO('slopewatch_nano_640.onnx', task='detect')
    print("✅ Model Loaded Successfully!")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    model = None

def process_image(image_bytes):
    nparr = np.frombuffer(image_bytes, np.uint8)
    img_cv2 = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    # Inference menggunakan resolusi 640px untuk ketajaman maksimal
    results = model(img_cv2, imgsz=640, conf=0.45)
    
    # Plotting Bounding Box hasil deteksi
    res_plotted = results[0].plot()
    
    # Pengecekan: Apakah ada kotak deteksi longsor/retakan?
    landslide_detected = len(results[0].boxes) > 0 if results[0].boxes is not None else False
    
    # Konversi gambar ke format Base64 untuk dikirim ke HTML
    _, buffer = cv2.imencode('.jpg', res_plotted, [int(cv2.IMWRITE_JPEG_QUALITY), 75])
    img_str = base64.b64encode(buffer).decode("utf-8")
    
    return img_str, landslide_detected

# --- ROUTES ---
@app.route('/')
def home(): return render_template('index.html')

@app.route('/methodology')
def methodology(): return render_template('methodology.html')

@app.route('/demo')
def demo(): return render_template('demo.html')

@app.route('/author')
def author(): return render_template('author.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    if not model: return jsonify({'error': 'Model not initialized'}), 500
    if 'file' not in request.files: return jsonify({'error': 'No image provided'}), 400
    
    file = request.files['file']
    try:
        img_str, is_landslide = process_image(file.read())
        return jsonify({
            'image': img_str,
            'landslide_detected': is_landslide,
            'model_used': 'YOLOv8 Nano (640px)'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=7860)