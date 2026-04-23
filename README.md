# SlopeWatch AI

![SlopeWatch AI](https://img.shields.io/badge/AI-SlopeWatch_AI-amber?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-Flask-green?style=for-the-badge) ![YOLOv8](https://img.shields.io/badge/Model-YOLO_V8_ONNX-blue?style=for-the-badge)

**SlopeWatch AI** mengusung konsep teknologi pencegahan *(Early Warning)* untuk alam sekitar, dengan membuat sebuah terobosan berupa sistem Peringatan Dini Tanah Longsor (Landslide Detection/Identification). Menggunakan ketajaman komputer visi mutakhir (YOLOv8 Nano versi terekspor format .onnx). Sistem cerdas memetakan secara aktif area visual yang rawan runtuh/retak ke tanah menggunakan Bounding Box area berbahaya.

## 🚀 Live Demo
Tidak perlu menginstall apa-apa, program peringatan awal ini dapat Anda cobakan sampelnya via platform Cloud Space Hugging Face berikut:  
👉 **[SlopeWatch AI di Hugging Face Space](https://mariouskono-slopewatch.hf.space/)**

## 🎯 Fitur Utama
- **Pendekteksian Object Longsoran**: Meneliti topografi bukit/struktur tebing yang dikirim melalui gambar (*Object Detection* Task), mencocokkannya ke dataset *landslide* spesifik YOLO.
- **Resolusi Definisi Tinggi Cepat**: Kecepatan *inference* yang dapat mensintesis ketajaman gambar input tinggi sekalipun berukuran 640px berkat arsitektur Ultralytics Nano ONNX yang di *tuning* dengan apik.
- **Antarmuka (UI) Eksklusif dan Cepat**: Pembuatan kerangka desain tema *(Ambar, Tanah Bumi, dan Biru Gelap)* dengan penyesuaian fungsional Light Mode serta Dark Mode native per User.

## 🛠️ Stack Teknologi Terkait
- **Bahasa Punggowo Sistem:** Python + Framework Micro (Flask Web)
- **Otak AI / Computer Vison:** Ultralytics (YOLO) & OpenCV Python
- **Format File Kompatibel:** ONNX Runtime
- **Frontend Layering:** Framework Tailwind CSS

## 💻 Cara Penggunaan di Lokal (Host PC)
Tertarik menjalankan dan merasakan ketajaman AI ini di komputer desktop lokal yang Anda miliki? Cukup lewati beberapa step sederhana di bawah:

1. **Download Repositorinya (Clone ke Local Folder Anda)**:
   ```bash
   git clone https://github.com/mariouskono/slopewatch-ai.git
   cd slopewatch-ai
   ```

2. **Setelin Modul Environtment-nya**:
   Menghindari tercampurnya package sistem lama Anda. (Direkomendasikan)
   ```bash
   python -m venv env
   # Pengguna Windows User:
   env\Scripts\activate
   # Pengguna Lain (Mac/Linux):
   source env/bin/activate
   ```

3. **Install Requirements / Dependensi**:
   Unduh daftar paket python secara otomatis:
   ```bash
   pip install -r requirements.txt
   ```

4. **Kalkulasikan & Operasikan Webnya**:
   Inisiasi file utamanya untuk menjalankan backend server YOLO AI:
   ```bash
   python app.py
   ```

5. **Hujan Prediksi Melalui Peramban Internet Anda**:
   Navigasikan ke jendela browser lalu akses IP loopback standard: `http://127.0.0.1:7860/` atau `http://localhost:7860/`.

## 🧑‍💻 Author
**Bertnardo Mario Uskono**  
*Email:* bertnardouskono@gmail.com  
*GitHub:* [mariouskono](https://github.com/mariouskono)
