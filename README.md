# Deteksi Objek YOLO dengan Flask

Aplikasi web deteksi objek berbasis **Ultralytics YOLO** dan **Flask**, tersedia dalam dua mode:
1. **Upload Gambar** (`app.py` + `index.html`)
2. **Real-Time Kamera / Webcam** (`realtime/app.py` + `realtime/index.html`)

## Struktur Folder

```text
.
├── app.py                  # Server Flask untuk deteksi upload gambar
├── index.html              # Antarmuka web upload gambar
├── requirements.txt        # Daftar library Python
├── model/
│   ├── cat.pt              # Model YOLO custom (deteksi: cat)
│   ├── dog.pt              # Model YOLO custom (deteksi: dog)
│   └── coba.pt             # Model YOLO bawaan (deteksi gestur tangan)
└── realtime/
    ├── app.py              # Server Flask untuk deteksi webcam real-time
    ├── index.html          # Antarmuka web stream kamera
    └── model/
        ├── cat.pt
        ├── dog.pt
        └── coba.pt
```

---

## Cara Menjalankan di Laptop Lain Menggunakan VS Code

### 1. Clone Repository & Buka di VS Code
1. Buka terminal atau **Git Bash**, lalu clone repository ini:
   ```bash
   git clone https://github.com/wongsxs/yolo-flask-detector.git
   ```
2. Buka **VS Code** → klik **File** → **Open Folder...** → pilih folder `yolo-flask-detector`.

### 2. Buka Terminal & Buat Virtual Environment
1. Di VS Code, buka terminal dengan menekan `` Ctrl + ` `` (atau menu **Terminal** → **New Terminal**).
2. Buat dan aktifkan virtual environment `.venv`:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```
   > **Jika muncul error merah** *"running scripts is disabled on this system"* di PowerShell:
   > Klik ikon panah bawah (`v`) di sebelah tombol `+` pada terminal VS Code → pilih **Command Prompt**, lalu aktifkan dengan:
   > ```bat
   > .venv\Scripts\activate.bat
   > ```
3. Install semua library yang dibutuhkan:
   ```powershell
   pip install -r requirements.txt
   ```

### 3. Pilih Python Interpreter di VS Code
1. Tekan `Ctrl + Shift + P`.
2. Ketik **`Python: Select Interpreter`**.
3. Pilih interpreter yang berada di dalam `.venv` (`.\.venv\Scripts\python.exe`).

### 4. Jalankan Aplikasi

#### A. Versi Upload Gambar
1. Pastikan terminal berada di folder utama project dan `(.venv)` sudah aktif.
2. Jalankan:
   ```powershell
   python app.py
   ```
   *(Atau buka `app.py` lalu klik tombol **▶ Run** di pojok kanan atas VS Code).*
3. Tunggu hingga muncul `Model YOLO berhasil dimuat!` dan `Running on http://127.0.0.1:5000`.
4. Tahan **`Ctrl` + Klik** `http://127.0.0.1:5000` di terminal untuk membukanya di browser, lalu unggah gambar dan klik **Deteksi**.

#### B. Versi Real-Time Kamera (Webcam)
1. Hentikan server sebelumnya dengan menekan **`Ctrl + C`** di terminal (karena sama-sama menggunakan port `5000`).
2. Masuk ke folder `realtime` dan jalankan:
   ```powershell
   cd realtime
   python app.py
   ```
3. **`Ctrl` + Klik** `http://127.0.0.1:5000` di terminal untuk melihat deteksi kamera secara langsung.

---

## Mengganti Model YOLO
Untuk memakai file model `.pt` lain, salin file `.pt` ke folder `model/` (dan `realtime/model/`), lalu ubah variabel `MODEL_PATH` pada `app.py` dan `realtime/app.py`:
```python
MODEL_PATH = 'model/nama_model_anda.pt'
```
